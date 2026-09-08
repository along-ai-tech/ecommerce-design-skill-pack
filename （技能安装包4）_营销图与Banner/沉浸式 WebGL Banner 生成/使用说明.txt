【所属分类】电商美工 · 营销图与Banner
【技能名称】沉浸式 WebGL Banner 生成
【技能标识】chenjin-banner
【功能描述】把图片转成带深度感的单文件 HTML 沉浸式网页 Banner，含视差、粒子、对焦动画，零外部依赖。
【详细概述】
---
slug: chenjin-banner
displayName: 沉浸式 WebGL Banner 生成
version: 1.0.0
license: MIT
summary: 输入一张图片（或用内置 Demo 场景），输出零依赖单文件 HTML 沉浸式 Banner，内含深度图位移、视差滚动、对焦动画、粒子系统四种特效。
description: |
  把一张图片变成带深度感的沉浸式网页 Banner。
  输入：本地图片路径 / 图片 URL，或使用内置程序化生成的 Demo 夜景场景；可选标题副标题、色调偏好、特效开关、输出路径。
  输出：单文件 index.html（CSS/JS 全内联、零外部依赖），组合四种特效——深度图位移（WebGL fragment shader，鼠标驱动）、视差滚动、加载对焦拉焦动画、Canvas 2D 粒子系统，并附右上角实时调参控制面板。
  适用边界：面向支持 WebGL 1.0 的现代浏览器；深度图默认由图片亮度近似自动生成，追求精确深度效果需自备 MiDaS / Depth Anything 生成的深度图；粒子数上限 200；纯前端产物，不含服务端逻辑。
tags:
  - WebGL特效
  - 视差滚动
  - 沉浸式Banner
  - 前端动效
  - 粒子效果
allowed-tools:
  - Bash
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Agent
  - AskUserQuestion
---

# Immersive Banner — 沉浸式 WebGL Banner 生成器

生成带深度感的沉浸式 Banner，单文件 HTML，零外部依赖。

## 核心特效

| # | 特效 | 实现方式 | 关键参数 |
|---|------|---------|---------|
| 1 | **Depth Map Displacement** | WebGL fragment shader，灰度深度图控制像素位移 | `displacement`: 0-80，默认 30 |
| 2 | **Parallax Scrolling** | 滚动时图像微量偏移，shader 内 scrollY 驱动 | `parallaxStrength`: 0-50，默认 20 |
| 3 | **Focus Pull Animation** | 加载时模拟镜头拉焦，前景模糊→主体清晰 | 持续 2.5s，cubic-bezier 缓动 |
| 4 | **Floating Particles** | Canvas 2D 粒子系统，布朗运动 | `particleCount`: 0-200，`particleSize`: 1-10 |

## 工作流程

### Phase 1: 需求确认

向用户确认以下信息（如已提供则跳过）：

1. **图片来源**：用户提供图片路径 / URL / 使用内置程序生成的 demo 场景
2. **Banner 用途**：首页 hero、产品展示、活动页、纯展示 demo 等
3. **标题/副标题**：Banner 上显示的文字（可选）
4. **色调偏好**：暗色/亮色/跟随图片（默认暗色）
5. **输出路径**：默认 `~/Desktop/banner-output/`
6. **特效偏好**：全部启用 / 选择性启用（默认全部）

### Phase 2: 场景构建

根据用户需求，生成单文件 `index.html`，包含以下模块：

#### 2.1 WebGL Depth Displacement Engine

```glsl
// 核心 shader 结构
precision mediump float;
varying vec2 v_uv;
uniform sampler2D u_image;     // 原图
uniform sampler2D u_depth;     // 深度图（灰度）
uniform vec2 u_mouse;          // 鼠标位置 -1..1
uniform float u_intensity;     // 位移强度
uniform float u_time;          // 动画时间
uniform float u_focusBlur;     // 对焦模糊度 0-1
uniform float u_scrollY;       // 滚动偏移

void main() {
  float depth = texture2D(u_depth, v_uv).r;
  // 鼠标驱动位移
  vec2 disp = u_mouse * depth * u_intensity * 0.003;
  // 呼吸动效
  disp += vec2(sin(u_time * 0.5 + v_uv.y * 3.0), cos(u_time * 0.4 + v_uv.x * 3.0)) * 0.001 * depth;
  vec4 color = texture2D(u_image, v_uv + disp);
  // 对焦模拟 + 暗角
  gl_FragColor = color;
}
```

#### 2.2 自动深度图生成

如果用户没有提供深度图，从原图自动生成：

1. **亮度提取**：`0.299R + 0.587G + 0.114B`
2. **高斯模糊**：box blur，半径 = `min(w,h) / 60`
3. **中心偏移**：中心 = 近（亮），边缘 = 远（暗）
4. **归一化**：映射到 0-255

> **注意**：自动生成的深度图是近似的。如果用户追求精确效果，建议使用 MiDaS / Depth Anything 生成真实深度图。

#### 2.3 粒子系统

```
粒子属性：
- 位置 (x, y)
- 速度 (vx, vy) + 布朗运动扰动
- 旋转 + 旋转速度
- 透明度 + 衰减
- 形状：圆形（余烬）/ 椭圆（花瓣）/ 菱形
- 颜色：暖色系 6 种随机
```

#### 2.4 UI 层

- Banner 标题/副标题（CSS animation fadeUp）
- 右上角控制面板（实时调节各特效参数）
- 底部 badge

#### 2.5 图片加载

支持三种方式：
1. **拖拽上传**：拖入图片自动加载
2. **文件选择**：点击按钮选择
3. **内置 Demo**：程序化生成夜景场景（星空+山脉+月亮+萤火虫）

### Phase 3: 定制与增强

根据用户具体需求，可以增加以下增强项：

| 增强项 | 说明 |
|--------|------|
| **自定义粒子形状** | SVG 路径 / emoji 作为粒子 |
| **音频响应** | Web Audio API 驱动粒子/位移强度 |
| **陀螺仪支持** | 移动端 DeviceOrientation 替代鼠标 |
| **多图切换** | 淡入淡出切换多张 banner 图 |
| **文字打字机效果** | 标题逐字显示 |
| **自定义深度图** | 支持用户同时上传原图+深度图 |
| **响应式适配** | 移动端/平板自适应布局 |

只在用户明确要求时添加增强项，默认不加。

### Phase 4: 输出与验证

1. 输出单文件 `index.html` 到指定路径
2. 自动在浏览器中打开预览
3. 告知用户如何调整参数

## 技术约束

- **单文件**：所有 CSS/JS 内联，无外部依赖
- **WebGL 1.0**：兼容性最广
- **性能**：requestAnimationFrame，粒子数 ≤ 200
- **图片格式**：支持 jpg/png/webp，通过 FileReader 读取为 dataURL
- **深度图**：灰度图，白=近（位移大），黑=远（位移小）

## 示例用法

```
用户：帮我做个 banner，用这张图 ~/Desktop/hero.jpg
→ 读取图片，自动生成深度图，输出带全部特效的 index.html

用户：做个暗色系的产品展示 banner，标题"New Collection"
→ 使用内置 demo 场景 + 自定义标题

用户：做个 banner，只要粒子效果和视差，不要深度位移
→ 选择性启用特效
```

【安装方式】（三步安装 · 复制文件夹即用）
  第1步｜复制技能文件夹：找到本技能所在的文件夹，
       右键 → 复制路径（或直接复制整个文件夹）。
  第2步｜放入智能体对话框：把复制好的文件夹路径粘贴到对话框里
       （也可以直接把文件夹拖进对话框输入框，和发图片一样）。
  第3步｜输入安装指令，把下面这句话粘贴发送：

  【请解压这个技能包「沉浸式 WebGL Banner 生成」，并安装到技能目录，
  完成后告诉我，后续对话我会直接使用它。】

  · 等AI回复"安装完成"即可正常使用。

