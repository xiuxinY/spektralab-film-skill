# SpektraLab Film Simulation Skill (`spektralab-film`)

[中文](README.md) | **English**

> Give your AI Agent (Claude Code, Codex, Cursor, Antigravity, Orca, etc.) authentic **spectral film simulation & darkroom print emulation** on macOS via the free, open-source **[SpektraLab](https://github.com/JamesQiu2005/SpektraLab)** engine — **no subscriptions, no flat LUT overlays, and zero film-code memorization required**.

---

## Before / After Showcase (Left: Digital Original · Right: SpektraLab)

All samples below were developed non-destructively through SpektraLab v2.5.0 using this Skill's autonomous look selector:

| Night Neon · `CineStill 800T + Kodak 2383 (135)` | Sunny Travel · `Kodak Gold 200 + Ektacolor Edge (120)` |
| :---: | :---: |
| <img src="assets/night_ts_split.jpg" width="400" alt="Night Neon CineStill 800T Split" /> | <img src="assets/day_skyline_split.jpg" width="400" alt="Sunny Harbor Kodak Gold 200 Split" /> |

| Overcast Pastel · `Fuji Pro 400H + Crystal Archive II (120)` | Morning Slide · `Fuji Velvia 50 Positive (4×5)` |
| :---: | :---: |
| <img src="assets/fuji_bridge_split.jpg" width="400" alt="Overcast Bridge Fuji Pro 400H Split" /> | <img src="assets/slide_empire_split.jpg" width="400" alt="Morning Skyline Velvia 50 Split" /> |

| Holiday Cine · `Kodak Vision3 500T + Kodak 2393 (135)` | Street B&W · `Kodak Tri-X 400 + Ilford RC (135)` |
| :---: | :---: |
| <img src="assets/cine_macys_split.jpg" width="400" alt="Holiday Lights Vision3 500T Split" /> | <img src="assets/bw_dumbo_split.jpg" width="400" alt="DUMBO Bridge Tri-X 400 Split" /> |

| Natural Light Portrait (AI Test Base) · `Kodak Portra 400 + Portra Endura (120)` |
| :---: |
| <img src="assets/portrait_ai_split.jpg" width="400" alt="AI Portrait Portra 400 Split" /> |

---

## Why This Skill?

Rather than paying recurring subscriptions for mobile film-filter apps that apply flat color LUTs and artificial grain overlays, the free open-source macOS app **[SpektraLab](https://github.com/JamesQiu2005/SpektraLab)** physically models real photochemical emulsions, darkroom print papers, format-dependent grain (`135` / `120` / `65mm` / `4×5`), and optical halation.

Facing **121 film stocks × 9 papers × multiple camera formats** can still be overwhelming. This Skill wraps SpektraLab's built-in CLI & MCP server into an **autonomous AI film colorist**:

- **Zero-Config Autonomous Selection**: Drop photos and simply say *"give these a film look"* (or describe a vibe like *"warm nostalgic travel"*, *"Wong Kar-wai neon night"*, *"clean Japanese pastel"*). The Agent inspects the photos first (subject, lighting, dynamic range, texture) and automatically chooses the best **film + paper/DI + camera format**.
- **Full 121-Stock Style Mapping**: Complete style-family taxonomy and 12 high-frequency presets covering all 121 films and 9 papers (`references/style-mapping.md`).
- **Visual Preview QA**: Renders previews (`render_preview`) for the Agent to verify skin tones, highlight rolloff, shadows, and halation before full-res export.
- **Strictly Non-Destructive**: Imports by `reference` into a single persistent workspace catalog (`~/Pictures/SpektraLab/AgentWorkspace.spkcatalog`), never modifies originals, and always exports to a separate directory.
- **CLI + MCP Dual Backend**: Works out of the box with the zero-dependency `scripts/spektra.py` helper, or alongside SpektraLab's native stdio MCP server.

---

## Prerequisites (macOS)

1. Install free, open-source **[SpektraLab v2.5.0+](https://github.com/JamesQiu2005/SpektraLab/releases)** into `/Applications/SpektraLab.app`.
2. Open SpektraLab → **Settings › General › Agents** → enable **Allow agents to use SpektraLab**.
3. Python 3.9+ (standard library only — zero pip dependencies).

---

## Installation

### Option 1: Install as an Agent Skill (Recommended)

Clone into your agent's skills directory:

```bash
# Generic Agent Skills (Codex / Antigravity / Orca / etc.)
git clone https://github.com/xiuxinY/spektralab-film-skill.git ~/.agents/skills/spektralab-film

# Or Claude Code
git clone https://github.com/xiuxinY/spektralab-film-skill.git ~/.claude/skills/spektralab-film
```

### Option 2: Optional Native MCP Config

If your client also supports MCP servers, register SpektraLab's built-in stdio MCP server:

```json
{
  "mcpServers": {
    "spektralab": {
      "command": "/Applications/SpektraLab.app/Contents/MacOS/SpektraLab",
      "args": ["mcp"]
    }
  }
}
```

---

## Quick CLI Usage (`scripts/spektra.py`)

```bash
# 1. Verify SpektraLab & agent access
python3 scripts/spektra.py check

# 2. Search across all 121 stocks & 9 papers
python3 scripts/spektra.py stocks --query portra

# 3. Non-destructive batch develop & export
python3 scripts/spektra.py develop-batch \
  --input /path/to/photo1.jpg /path/to/photo2.heic \
  --out /path/to/film_exports \
  --film cinestill_800t \
  --paper kodak_2383 \
  --develop-json '{"film_frame":"135","auto_exposure":true,"auto_exposure_method":"protect_highlights","grain_active":true,"grain_amount":0.95,"halation_active":true,"halation_amount":1.6}' \
  --recipe "JPEG · sRGB"
```

---

## Repository Layout

```text
spektralab-film-skill/
├── SKILL.md                     # Agent Skill instructions & 6-step autonomous workflow
├── scripts/
│   └── spektra.py               # Zero-dependency CLI wrapper (check, stocks, preview, develop-batch)
├── references/
│   ├── style-mapping.md         # Top-level style/scene/format router covering all 121 films & 9 papers
│   └── stocks.md                # Categorized reference IDs for all stocks, papers & export recipes
├── assets/                      # Split before/after showcase images
├── README.md                    # Chinese documentation (default)
├── README.en.md                 # English documentation
└── LICENSE                      # MIT License
```

## License & Credits

- Skill & scripts: [MIT License](LICENSE).
- Powered by [SpektraLab](https://github.com/JamesQiu2005/SpektraLab) (C++/Metal spectral film simulation engine derived from `spektrafilm`). Film & paper names are trademarks of their respective owners.
