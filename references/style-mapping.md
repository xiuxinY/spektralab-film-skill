# SpektraLab 顶层胶片风格映射表（121 款胶片 × 9 款相纸 × 相机画幅）

> 本文档是 `spektralab-film` Skill 的**顶层风格路由表**：当 用户 用「场景 / 氛围 / 风格词 / 相机质感」提出修图需求时，优先按本表映射出最稳妥的 **胶片（Film） + 相纸/直扫（Paper/DI） + 画幅（Film Frame） + 显影基线参数**。

---

## 一、核心心法：三层组合决定最终画面（不用背 121 款）

在 SpektraLab 里，照片的胶片感由 **3 个独立维度** 共同决定：

1. **胶片（Film，121 款）= 色彩基因与宽容度**：决定肤色偏向、高光滚落、色彩倾向（暖金 / 青绿 / 浓郁 / 钨丝冷暖 / 黑白反差）与原生颗粒性格。
2. **画幅（`film_frame`，“相机感”）= 颗粒密度与光学微反差**：
   - `8mm` / `110` / `APS`：超小底，颗粒粗犷、复古胶片家庭录像/傻瓜机氛围。
   - `135`（经典 35mm 胶片机，如 Leica M / Contax T2 / Nikon FM2）：**日常最常用基线**，颗粒感清晰自然、有真实街拍味。
   - `120`（中画幅，如 Hasselblad / Mamiya 7 / Contax 645）：**人像与旅行精修首选**，颗粒更细密、立体感与空气感强。
   - `65mm 120`：IMAX / 宽画幅电影底片感，细腻大气。
   - `4x5` / `5x7` / `8x10`（大画幅座机）：几乎无粗颗粒，极致细腻与油画般影调过渡，适合风光与建筑大片。
3. **输出介质（Paper / DI，9 款相纸 + Digital Intermediate）= 最终反差与暗部气质**：
   - **反转正片（Slide，29 款）**：直接扫描，**不配相纸**，本身就高反差、通透浓烈。
   - **彩色/电影负片（74 款）**：可二选一：
     - **暗房放大相纸 / 电影印片**：有真实暗房印放反差与高光滚落（风格更鲜明）。
     - **Digital Intermediate（`digital_intermediate: true`）**：胶转磁直扫负片，动态范围最宽、色彩最干净克制、适合后期微调。
   - **黑白负片（18 款）**：唯一配 `ilford_multigrade_iv_rc`（银盐黑白相纸）。

---

## 二、12 大高频场景/风格直达映射（日常覆盖 90% 需求）

| # | 风格标签（口语触发词） | 适用画面 | 首选胶片（主推 / 备选） | 最佳相纸 / 输出 | 推荐画幅 | 关键显影基线 |
|---|---|---|---|---|---|---|
| **01** | **奶油自然人像 / 温柔暖调** | 人像、情侣合影、婚礼、日常家庭 | `kodak_portra_400` / `kodak_portra_160` | `kodak_portra_endura` | `120`（细腻）或 `135` | `auto_exposure: true`（人像可 `+0.3 EV` 更通透），`grain_amount: 0.8` |
| **02** | **阳光暖金旅拍 / 怀旧复古** | 晴天街头、落日、咖啡馆、旅游打卡 | `kodak_gold_200` / `kodak_ultramax_400` | `kodak_endura_premier` 或 `kodak_ektacolor_edge` | `135` | `grain_amount: 1.0`，黄金暖调、略带生活烟火气 |
| **03** | **日系清新 / 滨田英明 / 淡青通透** | 阴天人像、海边、校园、干净日常 | `fujifilm_pro_400h` / `fujifilm_pro_160s` | `fujifilm_crystal_archive_typeii` | `120` | 亮部清透、暗部微青绿；可略提 `shadows`、微压反差 |
| **04** | **浓郁风光 / 蓝天夕阳大片** | 山海风光、秋叶、建筑、强阳光旅行 | `kodak_ektar_100` | `kodak_ultra_endura` | `120` 或 `4x5` | 极细颗粒、高色密；含人像时用 Layer 2 微降橙/红饱和度 |
| **05** | **反转片通透 / 国家地理经典色** | 极限风光、蓝天雪山、明艳街景、静物 | `fujifilm_provia_100f` / `fujifilm_velvia_50` / `kodak_kodachrome_64` | **不配相纸（正片直扫）** | `120` 或 `135` | 务必 `auto_exposure_method: "protect_highlights"` 防高光溢出 |
| **06** | **夜景霓虹 / 赛博红光晕 / 圣诞灯饰** | 城市夜景、时代广场、圣诞彩灯、雨夜街头 | `cinestill_800t` / `kodak_vision3_500t` | `kodak_2383`（或 `kodak_2393` 更深黑） | `135` | `halation_active: true`, `halation_amount: 1.2–1.8`；用 `vision3_500t` 时可开 `antihalation_removed: true` 模拟除碳红晕 |
| **07** | **好莱坞电影感（日景叙事）** | 城市人文、公路旅行、室内自然光故事感 | `kodak_vision3_250d` / `kodak_vision3_50d` | `kodak_2383` 或 `digital_intermediate: true` | `65mm 120` 或 `135` | 经典电影青蓝阴影 + 温暖高光；动态范围极大时用 `DI` |
| **08** | **日系电影感 / 柔和叙事（富士电影）** | 阴雨街头、室内窗光、文艺纪录片感 | `fujifilm_eterna_250d` / `fujifilm_eterna_500` | `kodak_2383` 或 `digital_intermediate: true` | `135` / `65mm 120` | 低饱和温柔高光、克制影调，适合情绪向故事片 |
| **09** | **高感暗光 / 室内氛围抓拍** | 餐厅美食、Livehouse、昏暗室内、傍晚 | `kodak_portra_800` / `fujifilm_superia_xtra_800` / `kodak_portra_800_push1` | `kodak_supra_endura` | `135` | 保留自然粗颗粒与暗部温暖质感，不过度磨平 |
| **10** | **经典街拍黑白 / 高反差纪实** | 街头人文、光影剪影、纪实抓拍 | `kodak_tri_x_400` / `ilford_hp5_plus_400` | `ilford_multigrade_iv_rc` | `135` | `tri_x_400` 颗粒硬朗高反差；`hp5_plus_400` 灰度宽容更柔和 |
| **11** | **极致细腻黑白 / 建筑与静物** | 极简建筑、美术馆、静物、精致人像 | `fujifilm_neopan_acros_100_ii` / `ilford_delta_100` / `kodak_tmax_100` | `ilford_multigrade_iv_rc` | `120` 或 `4x5` | `grain_amount: 0.6–0.8`，极致丝滑灰度与通透金属/石材纹理 |
| **12** | **黑白电影 / 暗夜粗颗粒情绪** | 深夜街头、摇滚/演出、强戏剧张力 | `kodak_double_x_5222` / `ilford_delta_3200` / `kodak_tmax_p3200` | `ilford_multigrade_iv_rc` | `135` | `double_x_5222` 经典黑白电影银幕感；`3200` 系列主打粗粝暗夜颗粒 |

---

## 三、9 款相纸与 Digital Intermediate 风格速查

| 输出 ID | 名称 | 适用胶片 | 性格与视觉效果 | 什么时候选 |
|---|---|---|---|---|
| `kodak_portra_endura` | Kodak Portra Endura | 彩色/电影负片 | 反差最柔和、肤色最讨喜、高光绵软 | 人像、婚礼、需要温柔奶油感时 |
| `kodak_supra_endura` | Kodak Supra Endura | 彩色/电影负片 | 反差与饱和度均衡中性 | 通用万金油、不确定选哪张纸时 |
| `kodak_endura_premier` | Kodak Endura Premier | 彩色/电影负片 | 现代通透、锐度与饱和度略高于 Supra | 现代旅拍、日常清晰质感 |
| `kodak_ultra_endura` | Kodak Ultra Endura | 彩色/电影负片 | 高饱和、高反差、色彩浓烈 | 搭配 Ektar / 风景建筑拉满冲击力 |
| `kodak_ektacolor_edge` | Kodak Ektacolor Edge | 彩色/电影负片 | 90 年代冲印店温暖复古味 | 搭配 Gold / Ultramax 做老相册感 |
| `fujifilm_crystal_archive_typeii` | Fujifilm Crystal Archive Type II | 彩色/电影负片 | 清脆干净、青绿层次优雅 | 搭配富士彩负做日系冲印店质感 |
| `kodak_2383` | Kodak Vision 2383 | 彩色/电影负片 | 经典院线电影印片、青暗部+暖高光 | 电影感标配（配 Vision3 / CineStill / Eterna） |
| `kodak_2393` | Kodak Vision Premier 2393 | 彩色/电影负片 | 比 2383 黑位更深、饱和度更浓 | 暗调夜景、强戏剧对比电影感 |
| `digital_intermediate: true` | Digital Intermediate（直扫） | 彩色/电影负片 | 跳过相纸，宽动态、中性低反差 | 逆光大光比、想要最干净克制的胶片基底 |
| `ilford_multigrade_iv_rc` | Ilford Multigrade IV RC | **仅黑白负片** | 经典暗房多反差黑白相纸 | 所有 18 款黑白胶片唯一标配 |

---

## 四、全量 121 款胶片风格家族图谱（100% 全覆盖）

### 家族 1：专业人像与温柔肤色系（20 款，彩色负片）
特点：高宽容度、肤色自然柔和、高光不易死白。
- **Kodak Portra 现代系**：`kodak_portra_160`（极细洁净）、`kodak_portra_400`（全能王者）、`kodak_portra_800`（暖调高感）、`kodak_portra_800_push1`（迫冲+1档更有反差颗粒）、`kodak_portra_800_push2`（迫冲+2档强颗粒夜景）、`kodak_portra_100t`（钨丝灯室内人像）
- **Kodak Portra 经典 NC/VC & 老专业卷**：`kodak_portra_160nc` / `kodak_portra_400nc`（Natural Color 更低饱和克制）、`kodak_portra_160vc` / `kodak_portra_400vc`（Vivid Color 更明艳）、`kodak_vericolor_iii`（经典老婚纱柔和奶油感）、`kodak_pro_100` / `kodak_pro_400mc` / `kodak_profoto_100` / `kodak_pro_image_100`（平价高性价比暖调人像）
- **Fujifilm 专业人像系**：`fujifilm_pro_400h`（日系清透神卷）、`fujifilm_pro_160s`（极柔自然肤色）、`fujifilm_pro_160c`（略高反差艳丽）、`fujifilm_npl_160`（钨丝室内人像）、`fujifilm_pro_800z`（富士高感室内人像）

### 家族 2：日常旅拍、消费复古与高饱和彩负（29 款，彩色负片）
特点：鲜明年代感、冲印店复古味或高饱和视觉张力。
- **柯达暖金日常系**：`kodak_gold_200`（经典暖金阳光）、`kodak_ultramax_400`（偏冷蓝天+暖肤日常）、`kodak_royal_gold_100` / `kodak_royal_gold_200` / `kodak_royal_gold_400`（90年代细腻升级版 Gold）、`kodak_high_definition_200` / `kodak_high_definition_400`（清晰高锐度日常）
- **柯达高饱和风光/纪实系**：`kodak_ektar_100`（极致细粒高饱和）、`kodak_ultra_color_100uc` / `kodak_ultra_color_400uc`（浓烈色彩）、`kodak_supra_200` / `kodak_supra_400` / `kodak_royal_supra_200` / `kodak_royal_supra_400`（新闻纪实高清晰）、`kodak_ektapress_pj100` / `kodak_ektapress_pj800`（新闻摄影记者卷，偏写实反差）
- **富士绿调日常 & 复古 APS 系**：`fujifilm_c200` / `fujifilm_200` / `fujifilm_400` / `fujifilm_xtra_400`（经典日常绿调）、`fujifilm_superia_reala`（第四感色层、极佳混合光还原）、`fujifilm_superia_100` / `fujifilm_superia_200` / `fujifilm_true_definition_400`（清脆日系生活）、`fujifilm_superia_xtra_800` / `fujifilm_superia_1600`（经典暗光粗粒街拍）、`fujifilm_nexia_a200` / `fujifilm_nexia_400` / `fujifilm_nexia_800`（APS 傻瓜机年代复古感）

### 家族 3：夜景除碳红光晕系（1 款，彩色负片）
- `cinestill_800t`：基于电影钨丝卷去除碳层，霓虹与路灯边缘自带强烈暖红光晕，夜景人像/城市霓虹必选。

### 家族 4：院线电影负片系（24 款，电影负片）
特点：超高动态范围、极平滑的高光滚落；`D` = 日光平衡（5500K），`T` = 钨丝灯夜景平衡（3200K，日光下偏冷青）。
- **Kodak Vision3（现代院线标杆，4 款）**：`kodak_vision3_50d`（晴天极致细腻）、`kodak_vision3_250d`（日景全能电影感）、`kodak_vision3_200t`（室内/夜景精细）、`kodak_vision3_500t`（经典电影夜景王者）
- **Kodak Vision2（2000 年代经典胶片电影，6 款）**：`kodak_vision2_50d`、`kodak_vision2_100t`、`kodak_vision2_200t`、`kodak_vision2_250d`、`kodak_vision2_500t`、`kodak_vision2_expression_500t`（更低反差温柔暗部）
- **Kodak 初代 Vision / Verita（90 年代末复古电影，7 款）**：`kodak_verita_200d`、`kodak_vision_200t`、`kodak_vision_250d`、`kodak_vision_320t`、`kodak_vision_500t`、`kodak_vision_500t_5263`、`kodak_vision_800t`（高感夜景电影）
- **Fujifilm Eterna / 富士电影卷（日系温柔院线感，7 款）**：`fujifilm_f_64d`（晴天极细）、`fujifilm_eterna_vivid_160`（色彩更鲜明）、`fujifilm_eterna_250` / `fujifilm_eterna_250d`（柔和叙事日景）、`fujifilm_eterna_400` / `fujifilm_eterna_500`（低反差暗光电影）、`fujifilm_reala_500d`（日光高感精准肤色）

### 家族 5：反转正片 / 幻灯片系（29 款，正片直扫，不配相纸）
特点：色彩晶莹通透、黑位扎实、宽容度较窄，直出即有强烈视觉完成度。
- **富士极彩风光 & 标准正片（10 款）**：
  - 浓烈风光：`fujifilm_velvia_50`（传奇浓艳风光）、`fujifilm_velvia_100`、`fujifilm_velvia_100f`
  - 标准/人像正片：`fujifilm_provia_100f`（中性精准万能正片）、`fujifilm_provia_400f`（高感正片）、`fujifilm_astia_100f`（最柔和的人像正片）
  - 钨丝与消费日常正片：`fujifilm_64t_type_ii`（夜景/静物冷调）、`fujifilm_sensia_100` / `fujifilm_sensia_200` / `fujifilm_sensia_400`（清丽旅行正片）
- **柯达 Ektachrome 现代/经典正片（13 款）**：
  - 冷调通透日景：`kodak_ektachrome_100`、`kodak_ektachrome_e100_2`、`kodak_ektachrome_100d_7294`（电影反转片感）、`kodak_ektachrome_100_plus`、`kodak_ektachrome_e100g`（极细中性）、`kodak_ektachrome_e100vs`（Vivid Saturation 浓艳版）、`kodak_ektachrome_64`、`kodak_ektachrome_e200`、`kodak_ektachrome_400x`、`kodak_ektachrome_p1600`（迫冲高感颗粒）
  - 钨丝夜景正片：`kodak_ektachrome_64t`、`kodak_ektachrome_160t`、`kodak_ektachrome_320t`
- **柯达 Kodachrome & Elite Chrome 复古传奇正片（6 款）**：
  - 历史经典厚重暖红/深蓝：`kodak_kodachrome_25`（极细）、`kodak_kodachrome_64`（《国家地理》传奇色）、`kodak_kodachrome_200`（颗粒复古）
  - 消费级明艳正片：`kodak_elite_chrome_extra_color_100`、`kodak_elite_chrome_200`、`kodak_elite_chrome_400`

### 家族 6：黑白负片系（18 款，统一配 `ilford_multigrade_iv_rc`）
- **经典街拍/纪实反差（5 款）**：`kodak_tri_x_400`（硬朗高反差灵魂街拍）、`ilford_hp5_plus_400`（宽容温和全能街拍）、`fujifilm_neopan_400`（清脆黑位）、`kodak_plus_x_125`（复古中速细腻）、`ilford_fp4_plus_125`（经典中速宽灰度）
- **极致细腻/建筑/人像（6 款）**：`fujifilm_neopan_acros_100_ii`（现代最细腻、暗部干净）、`ilford_pan_f_plus_50`（极细高反差强光）、`ilford_delta_100` / `ilford_delta_400`（现代平板颗粒、高锐度）、`kodak_tmax_100` / `kodak_tmax_400`（现代高解析力）
- **特种光感 & 黑白电影（4 款）**：`kodak_double_x_5222`（奥本海默/经典好莱坞黑白电影卷）、`ilford_xp2_super_400`（C-41 工艺超顺滑低噪人像黑白）、`ilford_ortho_plus_80`（正色片，压暗红唇与暖色、高戏剧人像/建筑）、`ilford_sfx_200`（扩展红感/类红外黑天空特效）
- **暗夜高感粗颗粒（3 款）**：`ilford_delta_3200`、`kodak_tmax_p3200`、`fujifilm_neopan_1600`

---

## 五、零指令看图自动选卷协议（用户 不说型号时的默认决策法）

> 原则：**绝不反问 用户 要用什么胶片编号或相机画幅**。只要 用户 说「想要某种感觉」或什么都不说直接丢照片，Agent 必须先看图，按以下 4 步自动拍板，并在交付表格里用一句大白话交代选片理由。

### Step 1：先看原图（`read_file`），提取 4 个视觉信号
| 观察维度 | 看到的画面特征 | 自动路由倾向 |
|---|---|---|
| **主体** | 人像 / 情侣 / 家庭合影 | 肤色安全第一：`kodak_portra_400` / `fujifilm_pro_400h`，避开容易让皮肤偏红或高反差过重的 `ektar_100`、`velvia_50` |
| **主体** | 纯风光 / 建筑 / 城市天际线 | 色彩与层次优先：`kodak_ektar_100`、`fujifilm_provia_100f`、`fujifilm_velvia_50`（或极简建筑走 `acros_100_ii`） |
| **光线与时间** | 晴天顺光 / 黄金日落 | 暖金生活选 `kodak_gold_200`；现代电影感选 `kodak_vision3_250d`；通透人像选 `kodak_portra_400` |
| **光线与时间** | 阴天 / 散射光 / 海边 / 柔和街景 | 富士青绿空气感最出片：`fujifilm_pro_400h` 或 `fujifilm_eterna_250d` |
| **光线与时间** | 室内昏暗 / 餐厅美食 / 傍晚蓝调 | 暖调高感：`kodak_portra_800`；电影暗调：`kodak_vision3_500t` |
| **光线与时间** | 夜景霓虹 / 圣诞彩灯 / 雨夜车灯 | 要明显复古红光晕选 `cinestill_800t`；要克制高级电影夜景选 `kodak_vision3_500t` + `kodak_2383` |
| **光比/动态范围** | 强逆光 / 暗部与亮灯共存 | **避开正片**；用彩负/电影负片 + `digital_intermediate: true`（或相纸 + `edr: true` + `protect_highlights`） |
| **画面质感** | 精致人像 / 商业感 / 细节控 | 画幅选 `120`（中画幅细颗粒）；风光建筑大景选 `4x5` |
| **画面质感** | 街头抓拍 / 夜景氛围 / 复古生活 | 画幅选 `135`（经典 35mm 颗粒味） |

### Step 2：同组照片一致性策略
- 一批来自同一旅程/同一场活动的照片，**按「日景组 / 阴天组 / 夜景组」分桶**，每个桶内固定 1 套主胶片 + 相纸，确保整套图发朋友圈或相册时像用同一两卷胶片拍出来的。
- 如果单张图同时具备极强「彩色氛围」和「几何光影黑白潜力」，默认先出最稳妥的主打版（彩色优先，除非画面天生强光影剪影），并在回复里提示一句「这张也很适合黑白 `Tri-X 400`，需要我顺手出一版吗？」。

### Step 3：视觉核片再导出
- 必须经 `render_preview` 肉眼确认：肤色不偏绿/偏洋红、高光不死白、暗部不过糊、光晕与颗粒克制自然，再执行全尺寸 `export_images`。

### Step 4：用大白话回报
- 汇报时不堆砌晦涩参数，直接告诉 用户：**选了什么胶片+相纸+画幅**、**为什么适合这张图**，方便他一键微调（例如「颗粒再轻一点」「换更暖/更冷」「试试黑白」）。
