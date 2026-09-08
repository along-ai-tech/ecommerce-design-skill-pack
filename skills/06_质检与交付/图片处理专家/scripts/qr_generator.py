# -*- coding: utf-8 -*-
import os
try:
    import pyqrcode
    HAS_PYQRCODE = True
except ImportError:
    HAS_PYQRCODE = False
try:
    import qrcode
    HAS_QRCODE = True
except ImportError:
    HAS_QRCODE = False


class QRCodeGenerator:
    def generate(self, text, output_path, error_correction="M", box_size=10, border=4, **kwargs):
        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        if HAS_QRCODE:
            self._qrcode_lib(text, output_path, error_correction, box_size, border)
        elif HAS_PYQRCODE:
            self._pyqrcode_lib(text, output_path, box_size)
        else:
            raise ImportError("未安装二维码库，请运行 install_deps.py 安装依赖")

    def _qrcode_lib(self, text, output_path, error_correction, box_size, border):
        ec_map = {
            "L": qrcode.constants.ERROR_CORRECT_L,
            "M": qrcode.constants.ERROR_CORRECT_M,
            "Q": qrcode.constants.ERROR_CORRECT_Q,
            "H": qrcode.constants.ERROR_CORRECT_H,
        }
        qr = qrcode.QRCode(
            version=None,
            error_correction=ec_map.get(error_correction, qrcode.constants.ERROR_CORRECT_M),
            box_size=box_size,
            border=border,
        )
        qr.add_data(text)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        fmt = output_path.lower().endswith(".png") and "PNG" or "JPEG"
        if fmt == "JPEG":
            img = img.convert("RGB")
        img.save(output_path)

    def _pyqrcode_lib(self, text, output_path, box_size):
        qr = pyqrcode.create(text, error="M")
        if output_path.lower().endswith(".png"):
            qr.png(output_path, scale=box_size)
        else:
            qr.svg(output_path, scale=box_size)

    def generate_barcode(self, data, output_path, **kwargs):
        try:
            from barcode import Code128
            from barcode.writer import ImageWriter
        except ImportError:
            raise ImportError("未安装 barcode 库，请运行 install_deps.py 安装依赖")
        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        code = Code128(str(data), writer=ImageWriter())
        code.save(os.path.splitext(output_path)[0])
