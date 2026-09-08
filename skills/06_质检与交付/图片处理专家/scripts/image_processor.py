# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont


SUPPORTED_FORMATS = {
    ".jpg": "JPEG",
    ".jpeg": "JPEG",
    ".png": "PNG",
    ".gif": "GIF",
    ".bmp": "BMP",
    ".webp": "WEBP",
    ".tiff": "TIFF",
}

POSITION_MAP = {
    "top-left": (10, 10),
    "top-right": None,
    "bottom-left": (10, None),
    "bottom-right": (None, None),
    "center": (None, None),
}


class ImageProcessor:
    def compress(self, input_path, output_path, quality=80, **kwargs):
        img = Image.open(input_path)
        if img.mode in ("RGBA", "LA", "P"):
            img = img.convert("RGB")
        save_opts = {}
        fmt = self._get_format(output_path)
        if fmt == "JPEG":
            save_opts["quality"] = quality
            save_opts["optimize"] = True
        elif fmt == "PNG":
            save_opts["optimize"] = True
        elif fmt == "WEBP":
            save_opts["quality"] = quality
        img.save(output_path, format=fmt, **save_opts)

    def crop(self, input_path, output_path, rect=None, **kwargs):
        img = Image.open(input_path)
        if not rect:
            raise ValueError("crop 命令需要 --rect 参数，格式 'left,top,right,bottom'")
        parts = [int(x.strip()) for x in rect.split(",")]
        if len(parts) != 4:
            raise ValueError("rect 格式错误，应为 'left,top,right,bottom'")
        box = tuple(parts)
        cropped = img.crop(box)
        cropped.save(output_path)

    def rotate(self, input_path, output_path, angle=90, flip=None, **kwargs):
        img = Image.open(input_path)
        if flip == "horizontal":
            img = img.transpose(Image.FLIP_LEFT_RIGHT)
        elif flip == "vertical":
            img = img.transpose(Image.FLIP_TOP_BOTTOM)
        if not flip or (flip and angle):
            if angle:
                img = img.rotate(-angle, expand=True, fillcolor=0)
        img.save(output_path)

    def convert(self, input_path, output_path, format=None, **kwargs):
        img = Image.open(input_path)
        fmt = format.upper() if format else self._get_format(output_path)
        if fmt == "JPEG" and img.mode in ("RGBA", "LA", "P"):
            bg = Image.new("RGB", img.size, (255, 255, 255))
            if img.mode == "P":
                img = img.convert("RGBA")
            bg.paste(img, mask=img.split()[-1] if img.mode == "RGBA" else None)
            img = bg
        img.save(output_path, format=fmt)

    def watermark(self, input_path, output_path, text=None, watermark_image=None, position="bottom-right", opacity=128, font_size=36, **kwargs):
        img = Image.open(input_path).convert("RGBA")
        overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)

        if text:
            try:
                font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", font_size)
            except (OSError, IOError):
                try:
                    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", font_size)
                except (OSError, IOError):
                    font = ImageFont.load_default()
            bbox = draw.textbbox((0, 0), text, font=font)
            tw = bbox[2] - bbox[0]
            th = bbox[3] - bbox[1]
            x, y = self._calc_position(position, img.size, tw, th)
            draw.text((x, y), text, fill=(255, 255, 255, opacity), font=font)
        elif watermark_image:
            wm = Image.open(watermark_image).convert("RGBA")
            wm_w = min(img.width // 4, wm.width)
            ratio = wm_w / wm.width
            wm_h = int(wm.height * ratio)
            wm = wm.resize((wm_w, wm_h))
            blended = Image.new("RGBA", wm.size)
            for idx, alpha in enumerate(wm.split()[-1].getdata()):
                blended.putpixel((idx % wm_w, idx // wm_w), (*wm.getpixel((idx % wm_w, idx // wm_w))[:3], int(alpha * opacity / 255)))
            x, y = self._calc_position(position, img.size, wm_w, wm_h)
            overlay.paste(blended, (x, y))
        else:
            raise ValueError("watermark 命令需要 --text 或 --watermark-image 参数")

        result = Image.alpha_composite(img, overlay)
        result.convert("RGB").save(output_path)

    def resize(self, input_path, output_path, size=None, width=None, height=None, keep_ratio=True, **kwargs):
        img = Image.open(input_path)
        if size:
            parts = size.lower().split("x")
            if len(parts) == 2:
                width, height = int(parts[0]), int(parts[1])
        if width and height and keep_ratio:
            img.thumbnail((width, height), Image.Resampling.LANCZOS)
        elif width and height:
            img = img.resize((width, height), Image.Resampling.LANCZOS)
        elif width:
            ratio = width / img.width
            new_h = int(img.height * ratio)
            img = img.resize((width, new_h), Image.Resampling.LANCZOS)
        elif height:
            ratio = height / img.height
            new_w = int(img.width * ratio)
            img = img.resize((new_w, height), Image.Resampling.LANCZOS)
        else:
            raise ValueError("resize 命令需要 --size、--width 或 --height 参数")
        img.save(output_path)

    def process(self, command, input_path, output_path, **kwargs):
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"找不到文件：{input_path}")
        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        method = getattr(self, command, None)
        if not method:
            raise ValueError(f"不支持的命令：{command}")
        method(input_path, output_path, **kwargs)

    def _get_format(self, path):
        ext = os.path.splitext(path)[1].lower()
        return SUPPORTED_FORMATS.get(ext, "JPEG")

    def _calc_position(self, position, img_size, elem_w, elem_h):
        iw, ih = img_size
        if position == "top-left":
            return (10, 10)
        elif position == "top-right":
            return (iw - elem_w - 10, 10)
        elif position == "bottom-left":
            return (10, ih - elem_h - 10)
        elif position == "bottom-right":
            return (iw - elem_w - 10, ih - elem_h - 10)
        elif position == "center":
            return ((iw - elem_w) // 2, (ih - elem_h) // 2)
        return (10, 10)
