# 图片处理专家 - 使用指南

## 快速入门

### 1. 安装依赖（首次使用）
```bash
python3 scripts/install_deps.py
```

### 2. 运行命令
```bash
python3 scripts/main.py <命令> [参数]
```

## 功能列表

### 1. 图片压缩 `compress`
减小图片文件大小，适合上传到网站/发送消息时使用。

```bash
python3 scripts/main.py compress --input photo.jpg --output small.jpg --quality 75
```

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--input` | 输入图片路径 | 必填 |
| `--output` | 输出图片路径 | output/目录 |
| `--quality` | 压缩质量（1-100），值越小体积越小 | 80 |

### 2. 图片裁剪 `crop`
裁掉图片不需要的部分，保留指定区域。

```bash
python3 scripts/main.py crop --input photo.jpg --rect "100,100,500,500" --output cropped.jpg
```

`--rect` 的格式是 "左,上,右,下"（像素值），表示裁剪的区域范围。

### 3. 图片旋转 `rotate`
将图片旋转指定角度。

```bash
python3 scripts/main.py rotate --input photo.jpg --angle 90 --output rotated.jpg
```

翻转功能：
```bash
# 左右翻转
python3 scripts/main.py rotate --input photo.jpg --flip horizontal --output flipped.jpg
# 上下翻转
python3 scripts/main.py rotate --input photo.jpg --flip vertical --output flipped.jpg
```

### 4. 格式转换 `convert`
将图片从一种格式转换为另一种（JPG ↔ PNG ↔ WebP 等）。

```bash
# JPG 转 PNG
python3 scripts/main.py convert --input photo.jpg --format png --output photo.png
# PNG 转 JPG
python3 scripts/main.py convert --input logo.png --format jpg --output logo.jpg
```

支持的格式：jpg/jpeg, png, gif, bmp, webp, tiff

### 5. 添加水印 `watermark`
给图片加文字或图片水印。

```bash
# 文字水印
python3 scripts/main.py watermark --input photo.jpg --text "版权所有" --output watermarked.jpg
# 图片水印
python3 scripts/main.py watermark --input photo.jpg --watermark-image logo.png --output watermarked.jpg
```

可选参数：
- `--position`: 水印位置（top-left/top-right/bottom-left/bottom-right/center）
- `--opacity`: 透明度（0-255，越小越透明）
- `--font-size`: 文字大小（默认36）

### 6. 调整尺寸 `resize`
修改图片的宽度和高度。

```bash
# 指定长宽（保持比例）
python3 scripts/main.py resize --input photo.jpg --size "800x600" --output resized.jpg
# 只指定宽度，高度自动按比例缩放
python3 scripts/main.py resize --input photo.jpg --width 800 --output resized.jpg
# 只指定高度
python3 scripts/main.py resize --input photo.jpg --height 600 --output resized.jpg
```

### 7. 生成二维码 `qrcode`
将网址或文本内容生成二维码图片。

```bash
# 生成网址二维码
python3 scripts/main.py qrcode --text "https://example.com" --output qrcode.png
```

### 8. 批量处理 `batch`
一次性处理整个目录的图片。

```bash
# 批量压缩
python3 scripts/main.py batch --input-dir ./photos --operation compress --quality 75
# 批量转换格式
python3 scripts/main.py batch --input-dir ./photos --operation convert --format webp
```

| 参数 | 说明 |
|------|------|
| `--input-dir` | 输入目录 |
| `--output-dir` | 输出目录（默认 output/） |
| `--operation` | 操作类型（compress/convert/resize/watermark） |
| `--ext` | 匹配特定扩展名（如 jpg） |
| `--recursive` | 递归处理子目录 |

## 输出目录
默认所有输出文件保存到 `output/` 目录，可通过 `--output` 或 `--output-dir` 参数指定其他路径。
