# 依赖说明

## 核心依赖库

| 库名称 | 版本要求 | 用途 |
|--------|----------|------|
| Pillow | >=9.0.0 | 图片处理核心库（压缩/裁剪/旋转/格式转换/水印） |
| pyqrcode | >=1.2.1 | 二维码生成库（备用方案） |
| pypng | >=0.20220715 | PNG图片支持（配合pyqrcode使用） |
| qrcode | >=7.4.2 | 二维码生成库（主要方案） |
| python-barcode | >=0.15.1 | 条形码生成库 |

## 自动安装

运行以下命令自动检测并安装缺失的依赖：

```bash
python3 scripts/install_deps.py
```

该脚本会：
1. 检测当前 Python 版本
2. 检查已安装的库
3. 仅安装缺失的库
4. 输出安装结果

## 手动安装

如果自动安装失败，可以手动运行：

```bash
pip install Pillow pyqrcode pypng qrcode python-barcode
```

## 系统要求

- Python 3.8 或更高版本
- Linux/macOS/Windows 均支持
- 网络连接（仅首次安装依赖时需要）

## 注意事项

- 所有依赖均为开源库，无外部API调用
- 安装后可离线使用所有功能
- Pillow 已预编译，通常安装很快
