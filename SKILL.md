---
name: spektralab-film
description: Apply authentic spectral film simulation and darkroom print emulation to photos using SpektraLab on macOS (121 film stocks, 9 papers, Digital Intermediate, halation, grain, Layer 2 GPU edits, autonomous zero-config look selection, visual preview QA, and non-destructive full-res export). Use whenever the user asks for film emulation, analog film look, 胶片模拟, 胶片感, 冲扫质感, Kodak Portra / Gold / Ektar / Vision3 / CineStill / Fujifilm Pro 400H / Velvia / Provia / Ilford / Tri-X, or SpektraLab.
---

# SpektraLab Film Simulation Skill

Use this skill to develop photos with **SpektraLab** (`/Applications/SpektraLab.app`, v2.5.0+) — a free, open-source macOS spectral film & darkroom print simulator supporting **121 film stocks**, **9 papers / cine print films**, **Digital Intermediate** scanning, physical grain & halation, real-time Layer 2 GPU grading, and non-destructive full-resolution export.

## Backends & Prerequisites

SpektraLab 2.5.0+ natively ships **both** an official CLI and an official stdio MCP server (it launches hidden automatically if not open):

1. **Primary (Scriptable & Batch-Friendly): CLI + bundled helper script**
   - Binary: `/Applications/SpektraLab.app/Contents/MacOS/SpektraLab cli <tool> ['{json}']`
   - Helper script: `python3 <skill_dir>/scripts/spektra.py` (override binary path via `SPEKTRALAB_BIN` if installed elsewhere)
   - Prefer `spektra.py` for preview decoding (writes `render_preview` JPEG to disk for visual inspection), stock search, and repeatable batch processing.
2. **Interactive Alternative: `spektralab` MCP Server**
   - Command: `/Applications/SpektraLab.app/Contents/MacOS/SpektraLab mcp`
   - Exposes the exact same 21 tools over stdio MCP (great for interactive single-photo exploration).

**Prerequisite**: In SpektraLab, open **Settings › General › Agents** and enable **Allow agents to use SpektraLab**. If a call exits with code `2` (refused), ask the user to turn on that toggle and stop.

## Non-Destructive Guardrails (Always Enforce)

- **Never modify, overwrite, or delete original photos.** SpektraLab stores edits inside its own library database and never mutates source files.
- **Import by reference** (`mode: "reference"`) or link a folder (`open_source`) so originals stay untouched where they are.
- **Never call `trash_images`** unless the user explicitly asks to remove items from a SpektraLab library.
- **Only edit photos the user explicitly specified.**
- **Always export into a separate output directory** (e.g., `<source_folder>/film_exports/` or the user's chosen path). `export_images` creates missing folders and appends `-2` instead of overwriting existing files.

## Standard Workflow (6 Steps)

### 1. Preflight Check
Verify SpektraLab is reachable and Agent access is enabled:
```bash
python3 scripts/spektra.py check
```

### 2. Autonomous Look Selection (Zero-Config Auto-Routing)
**Core UX Rule — Never quiz the user on film stock codes or camera formats.** Most users will either describe a *mood/feeling* or say *nothing at all* ("give this photo a film look"). You are the film colorist — **choose the best `film` + `paper/DI` + `film_frame` + develop baseline yourself**:

- **Case A — User gives only photos (no style specified)**:
  1. **Visually inspect the source photo(s) first** (for batches, inspect representative frames per scene/lighting group).
  2. Diagnose 4 visual signals from the photo and route via **`references/style-mapping.md`**:
     - **Subject**: Portraits/couples (skin-safe: `kodak_portra_400`, `fujifilm_pro_400h`) · Pure landscape/architecture (`kodak_ektar_100`, `fujifilm_provia_100f`, `fujifilm_velvia_50`, `fujifilm_neopan_acros_100_ii`) · Street/documentary (`kodak_gold_200`, `kodak_vision3_250d`, `kodak_tri_x_400`) · Food/cozy indoor (`kodak_portra_800`, `kodak_gold_200`).
     - **Lighting & Color Temp**: Golden/sunny daylight (daylight negative `D` or slide) · Overcast/soft light (`fujifilm_pro_400h` / `fujifilm_eterna_250d`) · Dim warm indoor (`kodak_portra_800` / `kodak_vision3_500t`) · Night neon / streetlights / festive lights (`cinestill_800t` or `kodak_vision3_500t` + `kodak_2383` + subtle halation).
     - **Dynamic Range**: High contrast / strong backlight → avoid narrow-latitude slides; use negative + `digital_intermediate: true` or print with `edr: true` + `auto_exposure_method: "protect_highlights"`. Flat/even light → punchier print paper (`kodak_endura_premier` / `kodak_2383`) or slide film adds depth.
     - **Camera Format (`film_frame`)**: Portraits/refined travel → `120` (fine medium-format grain) · Street/retro/night → `135` (classic 35mm grain) · Epic landscape/architecture → `4x5` (ultra-fine detail).
  3. **Batch Coherence**: For multiple photos from the same trip/scene, group by lighting (daytime vs. night) and keep a cohesive stock + paper combo per group so the set feels shot on the same rolls.
- **Case B — User describes a feeling/vibe** (e.g., "warm nostalgic travel", "Japanese pastel", "cinematic", "neon Wong Kar-wai night", "high-contrast street B&W"):
  - Map directly via the 12 core presets and 6 stock families in `references/style-mapping.md`, then inspect the photo to tune exposure/halation/format for that frame.
- **Always explain your choice briefly in plain language** in your final report (e.g., chosen film + paper + format and *why* it fits the photo), making it effortless for the user to ask for a variation ("warmer", "less grain", "try B&W").

**Strict compatibility rules (SpektraLab refuses mismatched combos):**
- **Slide / positive films** (`positive: true`): scanned directly — **do NOT pass `paper` or `digital_intermediate: true`**.
- **Color negative & cine negative films**: pair with a color paper (`colour paper` / `cine print film`) **OR** set `digital_intermediate: true`.
- **B&W negative films** (`monochrome: true`): pair ONLY with `ilford_multigrade_iv_rc` (no `digital_intermediate`).

### 3. Open / Import Photos Non-Destructively
- **Whole folder already isolated**: call `open_source` with `{"path": "/abs/path/to/folder"}` (links in place, zero copying).
- **Selected files across folders or repeatable batch runs**: reuse a single persistent workspace catalog (`~/Pictures/SpektraLab/AgentWorkspace.spkcatalog`, handled automatically by `scripts/spektra.py develop-batch`) with `import_images` in `mode: "reference"` — **avoid creating throwaway `/tmp` catalogs**, because SpektraLab retains created catalogs in its sidebar source list.
- Retrieve `<source_id>/<image_id>` strings with `list_images` (filter by exact file `path` when working inside a shared workspace catalog).

### 4. Develop (Layer 1) & Polish (Layer 2)
Always tune **Layer 1** (spectral film/darkroom) before **Layer 2** (fast GPU adjustments):

1. **Optional Pre-Film Decode (`set_decode`)**:
   - RAW files only: `white_balance`, `temperature` (2000–10000K), `tint` (-150..150), `lens_correction`.
   - Any file: `scene_curve` (pre-film tonal shaping).
2. **Layer 1 Film & Darkroom (`set_develop`)**:
   - Required look: `applies_film: true`, `film: "<id>"`, and `paper: "<id>"` (or `digital_intermediate: true`).
   - Exposure metering: `auto_exposure: true` + `auto_exposure_method` (`"balanced"` | `"center"` | `"protect_highlights"` | `"protect_shadows"`), or `auto_exposure: false` + `film_exposure_ev` (-8..8).
   - Format & texture: `film_frame` (`"135"`, `"120"`, `"65mm 120"`, `"4x5"`), `grain_active`, `grain_amount` (0..2), `halation_active`, `halation_amount` (0..4), `antihalation_removed` (boolean).
   - Enlarger print control (prints only): `print_brightness_stops` (-3..3), `y_filter_shift` (-1..1), `m_filter_shift` (-1..1), `preflash_exposure` (0..0.2), `edr` (boolean).
3. **Layer 2 Post-Print Grading (`set_edit`)** — real-time GPU pass, does **not** re-develop film:
   - Tone: `exposure` (-3..3), `contrast` (-50..50), `highlights` (-100..100), `shadows` (-100..100), `whites` (-50..50), `blacks` (-50..50).
   - Color: `temperature` (-100..100), `tint` (-100..100), `vibrance` (-100..100), `saturation` (-100..100), `hsl` (8 bands), `color_balance`, `vignette`, `lut`.
   - Pass `reset: true` when replacing an earlier Layer 2 pass.
4. **Optional Geometry (`set_geometry`)**:
   - `target: "print"` (default) crops/straightens the finished image (`aspect`: `original`, `r3x2`, `r4x5`, `r16x9`, `r9x16`, `square`, etc.; `angle` -45..45; `quarter_turns` 0..3).

### 5. Visual QA via `render_preview` (Mandatory Before Final Export)
Render a preview JPEG and **inspect it visually** before exporting full-resolution files:
```bash
python3 scripts/spektra.py preview "<source>/<image>" --out "/tmp/preview.jpg" --max-edge 1280
```
Check highlight rolloff, skin tone neutrality, shadow detail, and grain/halation balance; iterate Layer 1/2 if needed.

### 6. Export & Report
Export full-resolution developed files to a dedicated output folder:
```bash
python3 scripts/spektra.py develop-batch \
  --input "/path/to/photo1.jpg" "/path/to/photo2.jpg" \
  --out "/path/to/output_dir" \
  --film kodak_portra_400 \
  --paper kodak_portra_endura \
  --develop-json '{"film_frame":"120","auto_exposure":true,"auto_exposure_method":"balanced","grain_active":true,"grain_amount":0.85}' \
  --recipe "JPEG · sRGB"
```
Default recipes (`list_recipes`): `JPEG · sRGB` (default, Q95), `JPEG · Display P3`, `HEIF · Display P3`, `TIFF 16-bit · ProPhoto`, `PNG · sRGB`.

## Troubleshooting

| Symptom / Exit Code | Cause | Fix |
|---|---|---|
| Exit code `2` (refused) | Agent access disabled, invalid arg, read-only source (Capture One), or export already running | Confirm **Settings › General › Agents › Allow agents to use SpektraLab** is on; check JSON schema via `SpektraLab cli tools` |
| Paper rejected for film | Slide film paired with paper, or B&W/color mismatch | Omit `paper` for slides; use `ilford_multigrade_iv_rc` for B&W; color paper or `digital_intermediate: true` for color negatives |
| `set_decode` WB/lens ignored | Source file is JPEG/HEIF/PNG/TIFF (non-RAW) | Use `set_develop` (`y_filter_shift`/`m_filter_shift`) or `set_edit` (`temperature`/`tint`) instead |
| Image looks unchanged | `applies_film` is `false` | Pass `"applies_film": true` in `set_develop` |

## Additional References
- **Top-level style/scene/camera-format mapping (all 121 films + 9 papers)**: read `references/style-mapping.md`.
- **Full categorized ID list**: read `references/stocks.md`.
- **Live JSON schema of all 21 tools**: `/Applications/SpektraLab.app/Contents/MacOS/SpektraLab cli tools`.
