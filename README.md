# SpektraLab Film Simulation Skill (`spektralab-film`)

> Give your AI Agent (Claude Code, Codex, Cursor, Antigravity, Orca, etc.) authentic **spectral film simulation & darkroom print emulation** on macOS via the free, open-source **[SpektraLab](https://github.com/JamesQiu2005/SpektraLab)** engine — **zero film-code memorization required**.

[中文说明](#中文说明) | [English](#english)

---

## Before / After Showcase (Left: Digital Original · Right: SpektraLab)

All samples below were developed non-destructively through SpektraLab v2.5.0 using this Skill's autonomous look selector.

| Night Neon · `CineStill 800T + Kodak 2383 (135)` | Sunny Travel · `Kodak Gold 200 + Ektacolor Edge (120)` |
| :---: | :---: |
| <img src="assets/night_ts_split.jpg" width="420" alt="Night Neon CineStill 800T Split" /> | <img src="assets/day_skyline_split.jpg" width="420" alt="Sunny Harbor Kodak Gold 200 Split" /> |

| Street B&W · `Kodak Tri-X 400 + Ilford RC (135)` | Portrait (AI Test Base) · `Kodak Portra 400 + Portra Endura (120)` |
| :---: | :---: |
| <img src="assets/bw_dumbo_split.jpg" width="420" alt="DUMBO Bridge Tri-X 400 Split" /> | <img src="assets/portrait_ai_split.jpg" width="420" alt="AI Portrait Portra 400 Split" /> |

---

<a id="english"></a>
## English

### Why This Skill?

Instead of flat LUTs or fake grain overlays, **[SpektraLab](https://github.com/JamesQiu2005/SpektraLab)** simulates real photochemical film emulsions, darkroom print papers, format-dependent grain (`135` / `120` / `65mm` / `4x5`), and optical halation.

However, facing **121 film stocks × 9 papers × multiple camera formats** can be overwhelming. This Skill wraps SpektraLab's native CLI & MCP server into an **autonomous AI film colorist**:

- **Zero-Config Autonomous Selection**: Just drop photos and say *"give these a film look"* (or describe a vibe like *"warm nostalgic travel"*, *"Wong Kar-wai neon night"*, *"clean Japanese pastel"*). The Agent inspects the photos first (subject, lighting, dynamic range, texture) and automatically picks the ideal **film + paper/DI + camera format**.
- **Full 121-Stock Style Mapping**: Complete style-family taxonomy and 12 high-frequency presets covering all 121 films and 9 papers (`references/style-mapping.md`).
- **Visual Preview QA**: Renders downscaled previews (`render_preview`) for the Agent to inspect skin tones, highlight rolloff, shadows, and halation before full-res export.
- **Strictly Non-Destructive**: Imports by `reference` into a single persistent workspace catalog (`~/Pictures/SpektraLab/AgentWorkspace.spkcatalog`), never modifies original photos, and always exports to a separate folder.
- **CLI + MCP Dual Backend**: Works out of the box via the zero-dependency `scripts/spektra.py` wrapper, or alongside SpektraLab's built-in stdio MCP server.

### Prerequisites (macOS)

1. Install free, open-source **[SpektraLab v2.5.0+](https://github.com/JamesQiu2005/SpektraLab/releases)** into `/Applications/SpektraLab.app`.
2. Open SpektraLab → **Settings › General › Agents** → enable **Allow agents to use SpektraLab**.
3. Python 3.9+ (uses standard library only — zero pip dependencies).

### Installation

#### Option 1: Install as an Agent Skill (Recommended)

Clone into your agent's skills directory:

```bash
# Claude Code / Codex / Open Agent Skills
git clone https://github.com/xiuxinY/spektralab-film-skill.git ~/.agents/skills/spektralab-film

# Or for Claude Code specifically
git clone https://github.com/xiuxinY/spektralab-film-skill.git ~/.claude/skills/spektralab-film
```

#### Option 2: Optional Native MCP Config

If your client also supports MCP servers, add SpektraLab's built-in stdio MCP server:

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

### Quick CLI Usage (`scripts/spektra.py`)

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

### Repository Layout

```text
spektralab-film-skill/
├── SKILL.md                     # Agent Skill instructions & 6-step autonomous workflow
├── scripts/
│   └── spektra.py               # Zero-dependency CLI wrapper (check, stocks, preview, develop-batch)
├── references/
│   ├── style-mapping.md         # Top-level style/scene/format router covering all 121 films & 9 papers
│   └── stocks.md                # Categorized reference IDs for all stocks, papers & export recipes
├── assets/                      # Split before/after showcase images
├── README.md
└── LICENSE                      # MIT
```

---

<a id="中文说明"></a>
## 中文说明

### 这是什么？

这是一个为 AI Agent（Claude Code / Codex / Cursor / Antigravity / Orca 等）打造的 **SpektraLab 真实光谱胶片模拟 Skill**。

相比普通手机滤镜或套壳 LUT，开源免费的 macOS 软件 **[SpektraLab](https://github.com/JamesQiu2005/SpektraLab)** 能真实模拟 **121 款胶片光谱发色、9 款暗房相纸/电影印片、135/120/4×5 画幅颗粒以及物理红光晕（Halation）**。

本 Skill 解决了普通人面对 121 款胶片不会选的痛点：
- **零型号指令 · 看图自动选卷**：你不用懂任何相机和胶片型号——只要说一句想要的感觉（如「暖金复古」「日系清新」「王家卫夜景」「高级黑白」），甚至**什么都不说直接扔照片**，AI 会先看图诊断主体、光线与光比，自动替你选好最合适的「胶片 + 相纸/DI + 画幅」。
- **121 款胶片 × 9 款相纸全覆盖映射**：内置 12 大高频场景预设与全量 121 款胶片风格家族路由表（见 `references/style-mapping.md`）。
- **预览核片再导出**：先调用 `render_preview` 让 AI 肉眼核对肤色、高光滚落和颗粒，满意后再全尺寸导出。
- **严格无损不覆盖原片**：默认以引用模式（`mode: "reference"`）复用单一持久化目录 `~/Pictures/SpektraLab/AgentWorkspace.spkcatalog`，不改动原图、不污染侧边栏。

### 3 步快速上手（macOS）

1. **安装 SpektraLab**：前往 [JamesQiu2005/SpektraLab](https://github.com/JamesQiu2005/SpektraLab/releases) 下载安装免费开源的 **v2.5.0+**。
2. **开启 Agent 开关**：打开 SpektraLab → **Settings › General › Agents** → 勾选 **Allow agents to use SpektraLab**。
3. **安装本 Skill**：
   ```bash
   git clone https://github.com/xiuxinY/spektralab-film-skill.git ~/.agents/skills/spektralab-film
   ```
   安装后直接对你的 AI 说：「帮我把 `/path/to/photos` 里的照片做一下胶片模拟」即可！

### License & Credits

- Skill & scripts: [MIT License](LICENSE).
- Powered by [SpektraLab](https://github.com/JamesQiu2005/SpektraLab) (C++/Metal spectral film simulation engine derived from `spektrafilm`). Film & paper names are trademarks of their respective owners.
