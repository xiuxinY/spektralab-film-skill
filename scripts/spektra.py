#!/usr/bin/env python3
"""SpektraLab CLI wrapper for non-destructive film simulation workflows."""

import argparse
import base64
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

SPEKTRALAB_BIN = os.environ.get(
    "SPEKTRALAB_BIN",
    "/Applications/SpektraLab.app/Contents/MacOS/SpektraLab",
)
DEFAULT_CATALOG_DIR = Path(
    os.environ.get("SPEKTRALAB_CATALOG_DIR", str(Path.home() / "Pictures" / "SpektraLab"))
)
DEFAULT_CATALOG_NAME = os.environ.get("SPEKTRALAB_CATALOG_NAME", "AgentWorkspace")


def run_cli(tool: str, args: Optional[Dict[str, Any]] = None, timeout: int = 300) -> Dict[str, Any]:
    if not os.path.exists(SPEKTRALAB_BIN):
        raise RuntimeError(
            f"SpektraLab binary not found at {SPEKTRALAB_BIN}. "
            "Install SpektraLab 2.5.0+ or set SPEKTRALAB_BIN."
        )
    cmd = [SPEKTRALAB_BIN, "cli", tool]
    if args is not None:
        cmd.append(json.dumps(args, ensure_ascii=False))
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    stdout = proc.stdout.strip()
    stderr = proc.stderr.strip()

    if proc.returncode == 2:
        detail = stdout or stderr or "refused"
        raise PermissionError(
            f"SpektraLab refused tool '{tool}' (exit 2). "
            f"Enable Settings > General > Agents > Allow agents to use SpektraLab. Detail: {detail}"
        )
    if proc.returncode != 0:
        detail = stdout or stderr or f"exit code {proc.returncode}"
        raise RuntimeError(f"SpektraLab tool '{tool}' failed (exit {proc.returncode}): {detail}")

    data = json.loads(stdout)
    if isinstance(data, dict) and data.get("ok") is False:
        raise RuntimeError(f"SpektraLab tool '{tool}' error: {json.dumps(data, ensure_ascii=False)}")
    return data.get("result", data) if isinstance(data, dict) else data


def cmd_check(_: argparse.Namespace) -> int:
    stocks = run_cli("list_stocks")
    recipes = run_cli("list_recipes")
    sources = run_cli("list_sources")
    print(json.dumps({
        "ok": True,
        "binary": SPEKTRALAB_BIN,
        "films_count": len(stocks.get("films", [])),
        "papers_count": len(stocks.get("papers", [])),
        "recipes": [r.get("name") for r in recipes.get("recipes", [])],
        "sources_count": len(sources.get("sources", [])),
    }, ensure_ascii=False, indent=2))
    return 0


def cmd_stocks(ns: argparse.Namespace) -> int:
    data = run_cli("list_stocks")
    q = (ns.query or "").lower().strip()
    kind_filter = (ns.kind or "").lower().strip()

    films = []
    for f in data.get("films", []):
        if kind_filter and kind_filter not in f.get("kind", "").lower():
            continue
        if q and q not in f.get("id", "").lower() and q not in f.get("name", "").lower():
            continue
        films.append(f)

    papers = []
    if not kind_filter or "paper" in kind_filter or "print" in kind_filter:
        for p in data.get("papers", []):
            if q and q not in p.get("id", "").lower() and q not in p.get("name", "").lower():
                continue
            papers.append(p)

    print(json.dumps({"films": films, "papers": papers}, ensure_ascii=False, indent=2))
    return 0


def cmd_call(ns: argparse.Namespace) -> int:
    payload = json.loads(ns.json_args) if ns.json_args else None
    result = run_cli(ns.tool, payload)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


def extract_preview_bytes(result: Dict[str, Any]) -> bytes:
    for key in ("jpeg_base64", "data", "base64", "image_base64", "image"):
        val = result.get(key)
        if isinstance(val, str) and len(val) > 100:
            if "," in val[:64] and val.startswith("data:"):
                val = val.split(",", 1)[1]
            return base64.b64decode(val)
        if isinstance(val, dict):
            for sub in ("data", "base64", "jpeg_base64"):
                sv = val.get(sub)
                if isinstance(sv, str) and len(sv) > 100:
                    return base64.b64decode(sv)
    raise RuntimeError(f"Could not find base64 JPEG payload in render_preview result keys: {list(result.keys())}")


def cmd_preview(ns: argparse.Namespace) -> int:
    res = run_cli("render_preview", {
        "image": ns.image,
        "include_base64": True,
        "max_edge": ns.max_edge,
        "quality": ns.quality,
    })
    raw = extract_preview_bytes(res)
    out_path = Path(ns.out).expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(raw)
    meta = {k: v for k, v in res.items() if not isinstance(v, str) or len(v) < 200}
    meta["saved_to"] = str(out_path)
    meta["bytes"] = len(raw)
    print(json.dumps(meta, ensure_ascii=False, indent=2))
    return 0


def get_or_create_workspace(cat_parent: Path, cat_name: str) -> str:
    target_path = str((cat_parent / f"{cat_name}.spkcatalog").resolve())
    sources = run_cli("list_sources").get("sources", [])
    for src in sources:
        if src.get("path") == target_path or (src.get("name") == cat_name and src.get("status") == "ready"):
            run_cli("open_source", {"id": src["id"]})
            return src["id"]

    if os.path.exists(target_path):
        opened = run_cli("open_source", {"path": target_path})
        if isinstance(opened, dict) and opened.get("id"):
            return opened["id"]
    else:
        cat_parent.mkdir(parents=True, exist_ok=True)
        cat_res = run_cli("create_catalog", {"folder": str(cat_parent), "name": cat_name})
        if isinstance(cat_res, dict):
            sid = cat_res.get("id") or cat_res.get("source", {}).get("id")
            if sid:
                return sid

    sources = run_cli("list_sources").get("sources", [])
    selected = [s for s in sources if s.get("selected")]
    if selected:
        return selected[0]["id"]
    raise RuntimeError(f"Failed to locate workspace catalog '{cat_name}' at {target_path}")


def collect_target_files(input_paths: List[str]) -> set:
    targets = set()
    for p in input_paths:
        path_obj = Path(p).resolve()
        if path_obj.is_file():
            targets.add(str(path_obj))
        elif path_obj.is_dir():
            for child in path_obj.iterdir():
                if child.is_file() and not child.name.startswith("."):
                    targets.add(str(child.resolve()))
    return targets


def list_all_images(source_id: str) -> List[Dict[str, Any]]:
    all_imgs: List[Dict[str, Any]] = []
    offset = 0
    while True:
        res = run_cli("list_images", {"source": source_id, "limit": 500, "offset": offset})
        batch = res.get("images", [])
        all_imgs.extend(batch)
        if len(batch) < 500:
            break
        offset += 500
    return all_imgs


def cmd_develop_batch(ns: argparse.Namespace) -> int:
    input_paths = [str(Path(p).expanduser().resolve()) for p in ns.input]
    for p in input_paths:
        if not os.path.exists(p):
            raise FileNotFoundError(f"Input path does not exist: {p}")

    out_dir = Path(ns.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    cat_parent = Path(ns.catalog_dir).expanduser().resolve() if ns.catalog_dir else DEFAULT_CATALOG_DIR
    cat_name = ns.catalog_name or DEFAULT_CATALOG_NAME
    source_id = get_or_create_workspace(cat_parent, cat_name)

    run_cli("import_images", {
        "source": source_id,
        "paths": input_paths,
        "mode": "reference",
    })

    target_files = collect_target_files(input_paths)
    all_images = list_all_images(source_id)
    images = [
        img for img in all_images
        if not img.get("trashed") and str(Path(img.get("path", "")).resolve()) in target_files
    ]
    if not images:
        raise RuntimeError(f"No imported images matched target paths in workspace '{cat_name}'")

    dev_base: Dict[str, Any] = {"applies_film": True, "film": ns.film}
    if ns.paper:
        dev_base["paper"] = ns.paper
    if ns.di:
        dev_base["digital_intermediate"] = True
    if ns.develop_json:
        dev_base.update(json.loads(ns.develop_json))

    edit_base = json.loads(ns.edit_json) if ns.edit_json else None
    geom_base = json.loads(ns.geometry_json) if ns.geometry_json else None

    image_ids: List[str] = []
    previews_saved: List[str] = []
    preview_dir = Path(ns.preview_dir).expanduser().resolve() if ns.preview_dir else None
    if preview_dir:
        preview_dir.mkdir(parents=True, exist_ok=True)

    for img in images:
        img_id = img["id"]
        image_ids.append(img_id)

        dev_payload = dict(dev_base)
        dev_payload["image"] = img_id
        run_cli("set_develop", dev_payload)

        if edit_base:
            ep = dict(edit_base)
            ep["image"] = img_id
            run_cli("set_edit", ep)

        if geom_base:
            gp = dict(geom_base)
            gp["image"] = img_id
            run_cli("set_geometry", gp)

        if preview_dir:
            pres = run_cli("render_preview", {
                "image": img_id,
                "include_base64": True,
                "max_edge": ns.preview_max_edge,
                "quality": 85,
            })
            raw = extract_preview_bytes(pres)
            stem = Path(img.get("file_name") or img.get("name") or img_id.split("/")[-1]).stem
            pfile = preview_dir / f"{stem}_preview.jpg"
            pfile.write_bytes(raw)
            previews_saved.append(str(pfile))

    export_payload: Dict[str, Any] = {
        "images": image_ids,
        "folder": str(out_dir),
    }
    if ns.recipe:
        export_payload["recipe"] = ns.recipe
    export_res = run_cli("export_images", export_payload, timeout=600)

    print(json.dumps({
        "ok": True,
        "source_id": source_id,
        "catalog": str(cat_parent / f"{cat_name}.spkcatalog"),
        "processed_count": len(image_ids),
        "film": ns.film,
        "paper": ns.paper,
        "digital_intermediate": ns.di,
        "previews": previews_saved,
        "export": export_res,
    }, ensure_ascii=False, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="SpektraLab CLI helper")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_check = sub.add_parser("check", help="Verify SpektraLab binary and agent access")
    p_check.set_defaults(func=cmd_check)

    p_stocks = sub.add_parser("stocks", help="Search film stocks and papers")
    p_stocks.add_argument("--kind", help="Filter by kind substring (e.g. negative, slide, cine, b&w, paper)")
    p_stocks.add_argument("--query", help="Search substring in stock id or name")
    p_stocks.set_defaults(func=cmd_stocks)

    p_call = sub.add_parser("call", help="Invoke any SpektraLab CLI tool directly")
    p_call.add_argument("tool", help="Tool name from `SpektraLab cli tools`")
    p_call.add_argument("json_args", nargs="?", help="JSON object arguments")
    p_call.set_defaults(func=cmd_call)

    p_prev = sub.add_parser("preview", help="Render and save a preview JPEG for visual inspection")
    p_prev.add_argument("image", help="Image id (<source>/<image>)")
    p_prev.add_argument("--out", required=True, help="Output JPEG path")
    p_prev.add_argument("--max-edge", type=int, default=1280)
    p_prev.add_argument("--quality", type=int, default=85)
    p_prev.set_defaults(func=cmd_preview)

    p_batch = sub.add_parser("develop-batch", help="Non-destructive reference import -> develop -> export pipeline")
    p_batch.add_argument("--input", nargs="+", required=True, help="Absolute paths to photo files or folders")
    p_batch.add_argument("--out", required=True, help="Export output folder")
    p_batch.add_argument("--film", required=True, help="Film stock id from list_stocks")
    p_batch.add_argument("--paper", help="Paper id from list_stocks (omit for slides or --di)")
    p_batch.add_argument("--di", action="store_true", help="Scan color negative as Digital Intermediate instead of printing")
    p_batch.add_argument("--recipe", default="JPEG · sRGB", help="Export recipe name from list_recipes")
    p_batch.add_argument("--develop-json", help="Extra JSON fields for set_develop")
    p_batch.add_argument("--edit-json", help="JSON fields for set_edit (Layer 2)")
    p_batch.add_argument("--geometry-json", help="JSON fields for set_geometry")
    p_batch.add_argument("--preview-dir", help="Optional folder to save preview JPEGs")
    p_batch.add_argument("--preview-max-edge", type=int, default=1280)
    p_batch.add_argument("--catalog-dir", help="Persistent directory for the workspace catalog (default: ~/Pictures/SpektraLab)")
    p_batch.add_argument("--catalog-name", default=DEFAULT_CATALOG_NAME, help="Workspace catalog name (default: AgentWorkspace)")
    p_batch.set_defaults(func=cmd_develop_batch)

    ns = parser.parse_args()
    try:
        return ns.func(ns)
    except Exception as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
