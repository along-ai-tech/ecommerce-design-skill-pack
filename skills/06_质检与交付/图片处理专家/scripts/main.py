# -*- coding: utf-8 -*-
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from image_processor import ImageProcessor
from batch_processor import BatchProcessor
from qr_generator import QRCodeGenerator

FRIENDLY_ERRORS = {
    "UnidentifiedImageError": "这个文件格式损坏或不受支持，请换一个图片试试",
    "FileNotFoundError": "找不到指定的文件，请检查路径是否正确",
    "OSError": "图片格式转换失败，这种格式不支持透明通道，已自动去除透明背景后保存",
    "KeyError": "不支持的图片格式，请使用 JPG/PNG/GIF/BMP/WebP 等常见格式",
    "ValueError": "参数设置有问题，请检查输入的参数是否正确",
}


def friendly_error(error):
    error_type = type(error).__name__
    for key, msg in FRIENDLY_ERRORS.items():
        if key in error_type or key in str(error):
            return msg
    return f"处理时出了点问题：{str(error)[:100]}"


def main():
    parser = argparse.ArgumentParser(
        prog="image-processing-expert",
        description="图片处理专家 - 面向大众的图片处理工具",
    )
    parser.add_argument(
        "command",
        choices=[
            "compress",
            "crop",
            "rotate",
            "convert",
            "watermark",
            "resize",
            "qrcode",
            "batch",
        ],
        help="要执行的操作",
    )

    parser.add_argument("--input", "-i", help="输入图片路径")
    parser.add_argument("--output", "-o", help="输出图片路径（默认生成在 output/ 目录）")
    parser.add_argument("--inputs", nargs="+", help="多个输入文件路径（用于批量合并等场景）")
    parser.add_argument(
        "--input-dir", help="批量处理的输入目录（处理目录下所有图片）"
    )
    parser.add_argument(
        "--output-dir", help="批量处理的输出目录（默认 output/）"
    )
    parser.add_argument(
        "--quality",
        "-q",
        type=int,
        default=80,
        help="压缩质量（1-100，默认80）",
    )
    parser.add_argument(
        "--rect",
        help="裁剪区域，格式为 'left,top,right,bottom' 像素值",
    )
    parser.add_argument(
        "--angle",
        type=float,
        default=90,
        help="旋转角度（顺时针，默认90）",
    )
    parser.add_argument(
        "--flip",
        choices=["horizontal", "vertical"],
        help="翻转方向（horizontal=左右翻转，vertical=上下翻转）",
    )
    parser.add_argument(
        "--format",
        "-f",
        choices=["jpg", "jpeg", "png", "gif", "bmp", "webp", "tiff", "pdf"],
        help="目标图片格式",
    )
    parser.add_argument(
        "--text",
        "-t",
        help="水印文字内容（watermark/qrcode 命令）或二维码文本",
    )
    parser.add_argument(
        "--watermark-image",
        help="用作水印的图片路径",
    )
    parser.add_argument(
        "--position",
        default="bottom-right",
        choices=[
            "top-left",
            "top-right",
            "bottom-left",
            "bottom-right",
            "center",
        ],
        help="水印位置（默认右下角）",
    )
    parser.add_argument(
        "--opacity",
        type=int,
        default=128,
        help="水印透明度（0-255，默认128半透明）",
    )
    parser.add_argument(
        "--font-size",
        type=int,
        default=36,
        help="水印文字大小（默认36）",
    )
    parser.add_argument(
        "--size",
        "-s",
        help="目标尺寸，格式为 '宽x高'，例如 '800x600'",
    )
    parser.add_argument(
        "--width",
        type=int,
        help="目标宽度（与 --height 配合使用，或单独使用以等比缩放）",
    )
    parser.add_argument(
        "--height",
        type=int,
        help="目标高度（与 --width 配合使用，或单独使用以等比缩放）",
    )
    parser.add_argument(
        "--keep-ratio",
        action="store_true",
        default=True,
        help="保持宽高比（默认开启）",
    )
    parser.add_argument(
        "--operation",
        choices=["compress", "convert", "resize", "watermark"],
        help="批量处理的操作类型",
    )
    parser.add_argument(
        "--ext",
        default=None,
        help="批量处理时匹配的文件扩展名（默认处理所有图片）",
    )
    parser.add_argument(
        "--recursive",
        action="store_true",
        help="是否递归处理子目录",
    )

    args = parser.parse_args()

    if len(sys.argv) < 2:
        parser.print_help()
        sys.exit(1)

    output_dir = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "output"
    )
    os.makedirs(output_dir, exist_ok=True)

    try:
        if args.command == "qrcode":
            if not args.text:
                print("错误：生成二维码需要指定 --text 参数")
                print("例如：--text 'https://example.com'")
                sys.exit(1)
            qr_gen = QRCodeGenerator()
            output_path = args.output or os.path.join(output_dir, "qrcode.png")
            qr_gen.generate(args.text, output_path)
            print(f"二维码已生成：{output_path}")

        elif args.command == "batch":
            if not args.input_dir:
                print("错误：批量处理需要指定 --input-dir 参数")
                sys.exit(1)
            if not args.operation:
                print("错误：批量处理需要指定 --operation 参数（compress/convert/resize/watermark）")
                sys.exit(1)

            batch = BatchProcessor()
            kwargs = _extract_kwargs(args)
            result = batch.process(
                input_dir=args.input_dir,
                output_dir=args.output_dir or output_dir,
                operation=args.operation,
                ext=args.ext,
                recursive=args.recursive,
                **kwargs,
            )
            print(f"批量处理完成：{result}")

        else:
            if not args.input:
                print(f"错误：{args.command} 命令需要指定 --input 参数")
                sys.exit(1)

            processor = ImageProcessor()
            output_path = args.output
            if not output_path:
                base_name = os.path.splitext(os.path.basename(args.input))[0]
                suffix = args.command
                if args.format:
                    ext = args.format
                else:
                    ext = os.path.splitext(args.input)[1].lstrip(".")
                    ext = ext if ext else "jpg"
                suffix_label = ""
                if args.command == "compress":
                    suffix_label = "_compressed"
                elif args.command == "crop":
                    suffix_label = "_cropped"
                elif args.command == "rotate" or args.command == "flip":
                    suffix_label = "_rotated"
                elif args.command == "convert":
                    suffix_label = "_converted"
                elif args.command == "watermark":
                    suffix_label = "_watermarked"
                elif args.command == "resize":
                    suffix_label = "_resized"
                output_path = os.path.join(
                    output_dir, f"{base_name}{suffix_label}.{ext}"
                )

            kwargs = _extract_kwargs(args)
            processor.process(
                command=args.command,
                input_path=args.input,
                output_path=output_path,
                **kwargs,
            )
            print(f"处理完成，输出文件：{output_path}")

    except FileNotFoundError as e:
        print(friendly_error(e))
        sys.exit(1)
    except Exception as e:
        print(friendly_error(e))
        sys.exit(1)


def _extract_kwargs(args):
    kwargs = {}
    for key, val in vars(args).items():
        if val is not None and key not in (
            "command",
            "input",
            "output",
            "inputs",
            "input_dir",
            "output_dir",
            "operation",
            "ext",
            "recursive",
        ):
            kwargs[key] = val
    return kwargs


if __name__ == "__main__":
    main()
