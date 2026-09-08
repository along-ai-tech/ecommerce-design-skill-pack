【所属分类】电商美工 · 商品图生成
【技能名称】场景图与模特图生成
【技能标识】product-image-suite
【功能描述】商品图片套图生成与编辑：把白底主图/场景主图/卖点图/细节图/尺寸图/生活方式图纳入统一商品事实与视觉规则。
【详细概述】
---
name: product-image-suite
description: 用 AI Hive Nano Banana Pro 为同一 SKU 生成和编辑可审核的商品图片套组，把白底主图、场景主图、卖点图、细节图、尺寸图、对比图、生活方式图与本地化图片纳入同一套商品事实和视觉规则。Use when ecommerce sellers, product photographers and brand teams need a consistent product image suite, listing image set, SKU photo bundle, Amazon listing images, A+ or PDP visuals, Taobao/Tmall/JD detail-page assets, Douyin product cards, Xiaohongshu seeding images, TikTok Shop or Shopify product photos; also useful when comparing workflows from Meitu, LiblibAI, Dreamina, Midjourney, Canva, PhotoRoom or similar commercial image tools.
---

# 商品图片套图生成与编辑｜Product Image Suite

把同一 SKU 的多张图做成一套，而不是一组互相矛盾的单图。每次生成只承担一个明确职责，并复用同一个 `suite-id`、商品事实、必须保持项和已授权参考图；脚本固定调用 Nano Banana Pro，上传参考图、读取实时价格快照、提交任务、轮询并下载结果。

## 先设计套图矩阵

建议先列出 `序号 / slot / 本图唯一目标 / 允许出现的宣称 / 构图 / 渠道`。常用 `slot` 包括：

- `hero-white`：白底或纯净首图
- `hero-scene`：带使用环境的首图
- `feature`：单一卖点图
- `detail`：结构或功能细节图
- `material`：材质、纹理与工艺特写
- `size-scale`：尺寸或比例说明底图
- `lifestyle`：真实生活方式场景
- `comparison`：有证据来源的对比底图
- `packaging`：包装与清单图
- `localized`：国家、语言或渠道本地化底图

素材与参考图角色一一对应。第一张通常是商品正面事实图；侧面、细节、包装、已批准的套图风格锚点分别写清职责。若要让后续图片延续前一张风格，可把已批准结果作为新的参考图加入，而不是要求模型凭空记忆。

## 六个完整场景

### 1. Amazon 白底 Listing 首图候选

```bash
python3 "$SKILL_PATH/scripts/imagegen.py" generate \
  --prompt "电商白底首图：电动螺丝刀套装，橙黑配色，主机、批头与收纳盒按开盒图真实件数排布，主体居中占画面约70%，纯白无缝台面，顶部大柔光箱加轻微接触阴影，保留主机轮廓、按钮、接口、批头数量与收纳盒槽位不变，清理灰尘划痕、整理投影，不补齐不存在的批头，不增加电池、手套、参数牌或促销元素" \
  --image ./driver-kit-open.png ./driver-body-side.png
```

### 2. 天猫详情页单卖点图

```bash
python3 "$SKILL_PATH/scripts/imagegen.py" generate \
  --prompt "天猫详情页卖点图（套图第3张）：沙色桌面收纳架，只说明三块隔板可按既定卡位重新组合，完整品居右、左侧预留局部连接放大窗视觉底片，沿用本套暖白到米灰渐变背景、左上柔光同一阴影方向，保持外框尺寸关系、隔板数量、卡扣形状、沙色与底托不变，不增加第四块隔板、不画不存在的孔位、不直接生成说明文字" \
  --image ./organizer-assembled.png ./divider-lock.png ./suite-card-02.png
```

### 3. 京东材质工艺特写

```bash
python3 "$SKILL_PATH/scripts/imagegen.py" generate \
  --prompt "京东材质工艺特写（套图第4张）：蓝色珐琅双耳锅外壁光泽、边缘过渡与真实表面颗粒，三分之二为边缘近景、远处仍能辨认锅体轮廓，深蓝低反差台面、狭长侧光勾出釉面起伏避免过锐化，保持蓝色色相、双耳形状、内外壁边界与颗粒尺度，不添加食物、锅盖、涂层剖面、材质等级、耐热数字或认证章" \
  --image ./pan-top.png ./enamel-rim-macro.png
```

### 4. 抖音电商竖屏生活方式图

```bash
python3 "$SKILL_PATH/scripts/imagegen.py" generate \
  --prompt "抖音电商竖屏生活方式图（套图第5张）：粉色便携标签机在浅木色学生书桌整理情境中，俯拍偏三分之四角度、设备位于上半部手不入镜，午后窗光柔和短阴影，机身比例、粉色、出纸口、切刀、三个按钮与原标签位置不变，可加入笔记本、收纳盒和空白标签作环境道具，下方三分之一低细节留白供平台组件覆盖，不出现手机界面、不打印可读文字" \
  --image ./printer-front.png ./paper-exit-detail.png ./desk-moodboard.png \
  --param aspect_ratio=9:16
```

### 5. 小红书本地化种草封面底图

```bash
python3 "$SKILL_PATH/scripts/imagegen.py" generate \
  --prompt "小红书种草封面底图（套图第6张）：三件琥珀色旅行分装瓶在酒店床边周末旅行整理场景中，三角构图、上部留标题呼吸空间，清晨暖光三只瓶颜色一致，三件数量、瓶身形状、琥珀色、瓶盖结构与标签区位置不变，可加入打开的旅行收纳包、毛巾与车票形状无字道具，顶部四分之一不放瓶盖或关键结构，不出现真实票据文字、不生成容量价格功效" \
  --image ./travel-bottle-set.png ./cap-detail.png ./approved-weekend-tone.png
```

### 6. Shopify 有证据的对比图底片

```bash
python3 "$SKILL_PATH/scripts/imagegen.py" generate \
  --prompt "Shopify 对比图底片（套图第7张）：灰色折叠收纳箱左右等权并列展示展开与收纳两个真实状态，中间预留后期箭头区域，统一浅灰棚拍背景、两侧曝光与阴影方向一致，结构、铰链、把手、灰色与比例不变，仅比较同一SKU两种状态不与竞品比较，不增加容量数字、承重参数、排名、认证或文字" \
  --image ./organizer-open.png ./organizer-closed.png ./comparison-layout.png
```

## 首次使用

### 1. 安装依赖

```bash
pip3 install requests
```

### 2. 一键初始化 API Key（推荐）

```bash
python3 "$SKILL_PATH/scripts/imagegen.py" init --skill-name product-image-suite
```

脚本会自动打开 AI Hive 页面，引导登录、新建并复制 API Key，然后写入 `~/.ai-hive/config.json`（权限 0600）。

### 3. 手动获取 API Key（备选）

1. 访问 https://ai-hive.iclip.cn/chat
2. 使用手机号和短信验证码登录
3. 点击左下角账户菜单，点击「API 接入」
4. 输入名称并点击「新建 API Key」
5. 复制完整 Key（格式为 `sk-api-*`）

### 4. 验证配置

运行一个带 `--no-download` 的最简任务；返回 `taskId` 即配置成功。

## 命令速查

| 命令 | 功能 |
|---|---|
| `imagegen.py generate --prompt "描述"` | 执行本技能（固定 Nano Banana Pro） |
| `--image ref.png` | 添加参考图（可多张） |
| `--batch 4` | 批量生成 |
| `--param aspect_ratio=9:16` | 传递模型参数 |
| `--routing COST_FIRST` | 路由模式（COST/SPEED/SUCCESS_FIRST） |
| `--no-download` | 只提交任务，稍后查询 |
| `task --task-id <id>` | 查询任务状态 |
| `init` | 一键初始化 API Key |

## 套图连续性台账

不要只保存最终 PNG。为每个 `suite-id` 建一个轻量台账，让下一张图知道哪些变量已经冻结、哪些仍可探索：

| 台账字段 | 首张图建立 | 后续图片怎么用 |
|---|---|---|
| `identity-lock` | 商品轮廓、部件数量、接口、标签与包装清单 | 每张结果逐项与事实图对照；任一部件漂移就退回 |
| `color-lock` | 记录商品主色、辅色、金属色和不可偏移区域 | 环境可以换色，商品本身不能被氛围光改成另一 SKU |
| `camera-family` | 规定主视角、辅助视角和允许的微距范围 | 套图可以有变化，但不能每张都像不同摄影棚与不同焦段 |
| `light-vector` | 记录主光方向、阴影软硬和高光宽度 | 场景变化时仍保留同一品牌摄影语言 |
| `surface-language` | 冻结地面材质、背景层次、道具密度 | 避免白底图、卖点图和场景图像三个品牌 |
| `copy-zone` | 记录渠道组件、标题、价格和按钮的后期安全区 | 生成阶段只留空间；文字由批准稿后期排版 |
| `claim-ledger` | 每条宣称对应审批人、文档版本和有效范围 | 只把已批准内容放进相关图片，不跨 SKU 推断 |
| `revision-log` | 保存被拒原因，如"按钮多一个"或"颜色偏紫" | 下一轮把可观察问题写进必须保持项或排除项 |

文件名按 `suite-id_序号_slot_版本` 管理，例如 `TOOL-D12-US_03_feature_v2.png`。脚本下载时已带前三项；团队审核后再添加版本和状态。建议使用 `draft / factual-pass / design-pass / channel-pass / approved` 五个状态，避免"视觉好看"被误认为"可以上架"。

## 返修时只改一个变量

发现问题后先归类，再决定是否重跑：

1. **事实错误**：部件、颜色、接口、包装或标签不对。补充更清楚的事实图，并把错误写进提示词的必须保持项与排除项。
2. **套图漂移**：商品没错，但光线、地面或构图语言断裂。加入一张已批准套图作为风格锚点，并明确它"不提供商品事实"。
3. **信息拥挤**：一张图承担多个卖点。拆成两个序号与两个 `slot`，每张只保留一个决策目标。
4. **宣称无来源**：不要让生成模型补文案。删除该宣称，或先让商品、法务和平台团队确认来源。
5. **渠道不适配**：商品本身可保留，只重做裁切、留白和组件避让；发布前再核查平台当天的要求。

批量 SKU 生产时，先用一个代表性 SKU 跑完整套图并冻结台账，再复制"图片职责矩阵"，不要复制未经核实的商品事实。颜色变体沿用结构规则但分别保存颜色事实图；结构变体必须创建新的 `suite-id`。

## 一致性与事实门槛

逐张把结果与事实素材并排核对：商品数量、轮廓、接口、配件、颜色、材质、标签、Logo、包装与宣称。`feature`、`detail`、`comparison` 场景必须同时提供已核实的宣称和来源记录；`size-scale` 必须提供测量记录；`comparison` 还必须提供对比规则。模型生成的文字、尺寸线和合规标签不能直接作为事实，应由设计师使用已批准文案后期添加。

程序只上传命令中 `--image` 指定的已授权素材，API 固定到 `https://ai-hive.iclip.cn/api`，模型固定为 `public_model_nano_banana_pro`；它不会连接任何电商平台账号。

## 项目结构

```
product-image-suite/
├── SKILL.md
├── scripts/
│   └── imagegen.py          # AI Hive 调用脚本（generate/task/upload/init）
└── resources/
    └── config.example.json  # API Key 配置示例
```
【安装方式】（三步安装 · 复制文件夹即用）
  第1步｜复制技能文件夹：找到本技能所在的文件夹，右键 → 复制路径（或直接复制整个文件夹）。
  第2步｜放入智能体对话框：把复制好的文件夹路径粘贴到对话框里（也可以直接把文件夹拖进对话框输入框，和发图片一样）。
  第3步｜输入安装指令，把下面这句话粘贴发送：

  【请解压这个技能包「场景图与模特图生成」，并安装到技能目录，完成后告诉我，后续对话我会直接使用它。】

  · 等AI回复“安装完成”即可正常使用。
