# SpektraLab 胶片模拟 Skill（`spektralab-film`）

**中文** | [English](README.en.md)

> 为 AI Agent（Claude Code / Codex / Cursor / Antigravity / Orca 等）赋予 macOS **真实光谱胶片模拟与暗房印放能力**——基于免费开源的 **[SpektraLab](https://github.com/JamesQiu2005/SpektraLab)** 引擎，**零订阅、零滤镜套壳、不用背 121 款胶片型号**。

---

## 实测左右分屏对比（左：数码原图 · 右：SpektraLab 真实显影）

以下样片均通过本 Skill 的「看图自动选卷」管线，经 SpektraLab v2.5.0 无损渲染输出：

| 夜景霓虹 · `CineStill 800T + Kodak 2383 (135)` | 晴天旅拍 · `Kodak Gold 200 + Ektacolor Edge (120)` |
| :---: | :---: |
| <img src="assets/night_ts_split.jpg" width="400" alt="夜景霓虹 CineStill 800T 左右对比" /> | <img src="assets/day_skyline_split.jpg" width="400" alt="晴天旅拍 Kodak Gold 200 左右对比" /> |

| 阴天日系 · `Fuji Pro 400H + Crystal Archive II (120)` | 晨光风光正片 · `Fuji Velvia 50 正片直扫 (4×5)` |
| :---: | :---: |
| <img src="assets/fuji_bridge_split.jpg" width="400" alt="阴天建筑 Fuji Pro 400H 左右对比" /> | <img src="assets/slide_empire_split.jpg" width="400" alt="晨光风光 Velvia 50 左右对比" /> |

| 暖灯电影 · `Kodak Vision3 500T + Kodak 2393 (135)` | 银盐黑白 · `Kodak Tri-X 400 + Ilford RC (135)` |
| :---: | :---: |
| <img src="assets/cine_macys_split.jpg" width="400" alt="圣诞暖灯 Vision3 500T 左右对比" /> | <img src="assets/bw_dumbo_split.jpg" width="400" alt="经典建筑 Tri-X 400 黑白左右对比" /> |

| 自然光人像（AI 虚拟底图）· `Kodak Portra 400 + Portra Endura (120)` |
| :---: |
| <img src="assets/portrait_ai_split.jpg" width="400" alt="自然光人像 Portra 400 左右对比" /> |

---

## 为什么做这个 Skill？

相比按月/按年收费的手机胶片模拟 App（大多只是套一层偏色 LUT 和假噪点），免费开源的 macOS 软件 **[SpektraLab](https://github.com/JamesQiu2005/SpektraLab)** 直接从光学与化学暗房物理链路出发，真实模拟 **121 款胶片光谱感色曲线、9 款暗房相纸/电影印片、不同画幅（135 / 120 / 65mm / 4×5）的物理颗粒密度与点光源红光晕（Halation）**。

但面对 121 款胶片 × 9 款相纸，普通人很难知道每张图该配哪一套。本 Skill 把 SpektraLab 的官方 CLI 与 MCP 封装成一个**懂审美的 AI 胶片暗房修图师**：

- **零型号指令 · 看图自动选卷**：你不用懂任何相机和胶片编号——只要说一句想要的感觉（如「暖金复古」「日系清新」「王家卫夜景」「高反差黑白」），甚至**什么都不说直接丢照片**，AI 会先看图诊断主体、光线、色温与光比，自动替你配好最稳的「胶片 + 相纸/DI + 画幅」。
- **121 款胶片 × 9 款相纸全覆盖映射**：内置 12 大高频场景预设与 6 大胶片风格家族完整路由表（见 [`references/style-mapping.md`](references/style-mapping.md)）。
- **预览核片再导出**：先通过 `render_preview` 出预览图，由 AI 肉眼核查肤色、高光滚落、暗部层次和光晕强度，满意后再全尺寸导出。
- **严格无损不覆盖原片**：默认以引用模式（`mode: "reference"`）复用单一持久化工作目录（`~/Pictures/SpektraLab/AgentWorkspace.spkcatalog`），绝不修改原片、不污染软件侧边栏，成片单独另存导出。
- **CLI + MCP 双通道支持**：自带零依赖 Python 脚本 `scripts/spektra.py`（适合批处理），也可搭配 SpektraLab 原生 stdio MCP 服务器交互式直调。

---

## 前置准备（macOS）

1. 下载并安装免费开源的 **[SpektraLab v2.5.0+](https://github.com/JamesQiu2005/SpektraLab/releases)** 到 `/Applications/SpektraLab.app`。
2. 打开 SpektraLab → **Settings › General › Agents** → 勾选 **Allow agents to use SpektraLab**。
3. 本机具备 Python 3.9+（仅使用标准库，无需安装任何第三方依赖）。

---

## 快速安装

### 方式一：安装为 Agent Skill（推荐）

克隆到你使用的 AI Agent Skills 目录即可：

```bash
# 通用 Agent Skills 目录（Codex / Antigravity / Orca 等）
git clone https://github.com/xiuxinY/spektralab-film-skill.git ~/.agents/skills/spektralab-film

# 或 Claude Code 专属目录
git clone https://github.com/xiuxinY/spektralab-film-skill.git ~/.claude/skills/spektralab-film
```

安装完成后，直接对你的 AI 说：
- 「帮我把 `/path/to/photos` 里的照片做一下胶片模拟，你看着选最合适的胶片」
- 「把这张夜景做成王家卫胶片感，另存到桌面」

### 方式二：同时接入原生 MCP（可选）

如果你的客户端支持 MCP，也可以顺手把 SpektraLab 自带的 stdio MCP 配进去：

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

## 命令行快速用法（`scripts/spektra.py`）

```bash
# 1. 检查 SpektraLab 与 Agent 开关状态
python3 scripts/spektra.py check

# 2. 按关键词检索全部 121 款胶片与 9 款相纸
python3 scripts/spektra.py stocks --query portra

# 3. 无损批量引用导入 → 光谱显影 → 全尺寸导出
python3 scripts/spektra.py develop-batch \
  --input /path/to/photo1.jpg /path/to/photo2.heic \
  --out /path/to/film_exports \
  --film cinestill_800t \
  --paper kodak_2383 \
  --develop-json '{"film_frame":"135","auto_exposure":true,"auto_exposure_method":"protect_highlights","grain_active":true,"grain_amount":0.95,"halation_active":true,"halation_amount":1.6}' \
  --recipe "JPEG · sRGB"
```

---

## 目录结构

```text
spektralab-film-skill/
├── SKILL.md                     # Agent Skill 核心指令与 6 步自动选卷显影流程
├── scripts/
│   └── spektra.py               # 零依赖 CLI 封装（check / stocks / preview / develop-batch）
├── references/
│   ├── style-mapping.md         # 顶层风格/场景/画幅路由表（覆盖全部 121 款胶片与 9 款相纸）
│   └── stocks.md                # 全量胶片、相纸与导出配方 ID 速查表
├── assets/                      # 左右分屏实测对比样图
├── README.md                    # 中文文档（默认）
├── README.en.md                 # English documentation
└── LICENSE                      # MIT 开源协议
```

## 开源协议与致谢

- 本 Skill 与脚本采用 [MIT License](LICENSE) 开源。
- 底层胶片与暗房光谱引擎由免费开源项目 [SpektraLab](https://github.com/JamesQiu2005/SpektraLab)（基于 `spektrafilm` 派生的 C++/Metal 实现）提供；各胶片与相纸名称为对应厂商商标。
