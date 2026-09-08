# -*- coding: utf-8 -*-
import os
import glob
from PIL import Image
from image_processor import ImageProcessor


IMAGE_EXTENSIONS = ("*.jpg", "*.jpeg", "*.png", "*.gif", "*.bmp", "*.webp", "*.tiff")


class BatchProcessor:
    def process(self, input_dir, output_dir, operation, ext=None, recursive=False, **kwargs):
        if not os.path.isdir(input_dir):
            raise FileNotFoundError(f"找不到目录：{input_dir}")
        os.makedirs(output_dir, exist_ok=True)

        files = self._collect_files(input_dir, ext, recursive)
        if not files:
            return "没有找到可处理的图片文件"

        processor = ImageProcessor()
        success = 0
        failed = 0
        for src in files:
            try:
                rel = os.path.relpath(src, input_dir)
                if recursive:
                    sub_out = os.path.join(output_dir, os.path.dirname(rel))
                    os.makedirs(sub_out, exist_ok=True)
                else:
                    sub_out = output_dir
                base = os.path.splitext(os.path.basename(src))[0]
                if operation == "compress":
                    dst_ext = kwargs.get("format", os.path.splitext(src)[1].lstrip(".") or "jpg")
                    dst = os.path.join(sub_out, f"{base}_compressed.{dst_ext}")
                elif operation == "convert":
                    dst_ext = kwargs.get("format", "jpg")
                    dst = os.path.join(sub_out, f"{base}_converted.{dst_ext}")
                elif operation == "resize":
                    dst_ext = os.path.splitext(src)[1].lstrip(".") or "jpg"
                    dst = os.path.join(sub_out, f"{base}_resized.{dst_ext}")
                elif operation == "watermark":
                    dst_ext = os.path.splitext(src)[1].lstrip(".") or "jpg"
                    dst = os.path.join(sub_out, f"{base}_watermarked.{dst_ext}")
                else:
                    dst = os.path.join(sub_out, f"{base}_{operation}.{os.path.splitext(src)[1].lstrip('.') or 'jpg'}")

                processor.process(
                    command=operation,
                    input_path=src,
                    output_path=dst,
                    **kwargs,
                )
                success += 1
            except Exception:
                failed += 1

        return f"共 {len(files)} 个文件，成功 {success} 个，失败 {failed} 个，输出目录：{output_dir}"

    def _collect_files(self, input_dir, ext=None, recursive=False):
        if ext:
            patterns = [f"*.{ext.lstrip('.')}"]
        else:
            patterns = list(IMAGE_EXTENSIONS)
        files = []
        for pattern in patterns:
            if recursive:
                files.extend(glob.glob(os.path.join(input_dir, "**", pattern), recursive=True))
            else:
                files.extend(glob.glob(os.path.join(input_dir, pattern)))
        return sorted(set(files))
