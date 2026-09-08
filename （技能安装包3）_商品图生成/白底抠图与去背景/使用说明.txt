【所属分类】电商美工 · 商品图生成
【技能名称】白底抠图与去背景
【技能标识】background-removal
【功能描述】用 BiRefNet 高精度移除图片背景，输出透明 PNG / 白底图，适用商品图、人像与电商修图。
【详细概述】
---
name: background-removal
description: 用 BiRefNet 高精度移除图片背景，基于 inference.sh CLI 调用。模型：BiRefNet（高精度抠图）。适用场景：商品照片、人像、电商修图、透明 PNG、照片编辑。触发词：移除背景、去背景、透明背景、抠图、背景移除、product photo editing、cutout、transparent png、bg removal、photo cutout
---

# 白底抠图与去背景

通过 [inference.sh](https://inference.sh) 的 CLI 移除图片背景。

![Background Removal](https://cloud.inference.sh/u/33sqbmzt3mrg2xxphnhw5g5ear/01k8d7y07rpmnv85hz2xvhjvbb.png)

## 快速开始

```bash
curl -fsSL https://cli.inference.sh | sh && infsh login

infsh app run infsh/birefnet --input '{"image_url": "https://your-photo.jpg"}'
```

> **安装说明：** [安装脚本](https://cli.inference.sh) 仅检测你的操作系统 / 架构，从 `dist.inference.sh` 下载对应二进制文件，并校验其 SHA-256 哈希值。不会申请提权，也不会启动后台进程。也可进行[手动安装与校验](https://dist.inference.sh/cli/checksums.txt)。

## 使用方法

使用 Reve 进行图片编辑（含背景更换）：

```bash
infsh app run falai/reve --input '{
  "prompt": "remove the background, make it transparent",
  "image_url": "https://portrait.jpg"
}'
```

或直接更换背景：

```bash
infsh app run falai/reve --input '{
  "prompt": "change the background to a beach",
  "image_url": "https://product-photo.jpg"
}'
```

## 工作流：生成 + 编辑

```bash
# 1. 生成一张图片
infsh app run falai/flux-dev-lora --input '{"prompt": "a cute robot mascot"}' > robot.json

# 2. 用 Reve 编辑
infsh app run falai/reve --input '{
  "prompt": "remove background, transparent",
  "image_url": "<url-from-step-1>"
}'
```

## 适用场景

- **电商**：干净的商品图
- **人像**：专业头像照
- **营销**：设计素材
- **社交媒体**：个人头像
- **设计**：合成素材元素

## 输出

返回一张透明背景的 PNG 图片。

## 关联技能

```bash
# 完整平台技能（全部 150+ 应用）
npx skills add inference-sh/skills@inference-sh

# 图片生成
npx skills add inference-sh/skills@ai-image-generation

# FLUX 模型（含局部重绘）
npx skills add inference-sh/skills@flux-image

# 放大超分
npx skills add inference-sh/skills@image-upscaling
```

浏览全部图片类应用：`infsh app list --category image`

## 文档

- [运行应用](https://inference.sh/docs/apps/running) - 如何通过 CLI 运行应用
- [图片生成示例](https://inference.sh/docs/examples/image-generation) - 完整图片工作流指南
- [应用总览](https://inference.sh/docs/apps/overview) - 了解应用生态

【安装方式】（三步安装 · 复制文件夹即用）
  第1步｜复制技能文件夹：找到本技能所在的文件夹，右键 → 复制路径（或直接复制整个文件夹）。
  第2步｜放入智能体对话框：把复制好的文件夹路径粘贴到对话框里（也可以直接把文件夹拖进对话框输入框，和发图片一样）。
  第3步｜输入安装指令，把下面这句话粘贴发送：

  【请解压这个技能包「白底抠图与去背景」，并安装到技能目录，完成后告诉我，后续对话我会直接使用它。】

  · 等AI回复“安装完成”即可正常使用。
