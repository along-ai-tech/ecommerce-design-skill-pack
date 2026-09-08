# -*- coding: utf-8 -*-
import sys
import subprocess
import platform


CORE_DEPS = [
    "Pillow>=8.0.0",
    "pyqrcode>=1.2.1",
    "pypng>=0.0.20",
    "qrcode>=7.0.0",
    "python-barcode>=0.14.0",
]


def install_deps():
    python_bin = sys.executable
    pip_cmd = [python_bin, "-m", "pip"]
    print(f"当前系统：{platform.system()} {platform.machine()}")
    print(f"Python 版本：{platform.python_version()}")
    print("正在检查依赖...")

    missing = []
    for pkg in CORE_DEPS:
        pkg_name = pkg.split(">=")[0]
        try:
            __import__(pkg_name.replace("-", "_"))
        except ImportError:
            missing.append(pkg)

    if not missing:
        print("所有依赖已安装，无需额外操作。")
        return

    print(f"需要安装 {len(missing)} 个库：{', '.join(missing)}")
    print("正在安装，请稍候...")
    try:
        subprocess.check_call(
            [*pip_cmd, "install", "--quiet", *missing],
            stdout=subprocess.DEVNULL,
        )
        print("安装完成！图片处理专家已就绪。")
    except subprocess.CalledProcessError:
        print("安装失败，请检查网络连接后重试")
        sys.exit(1)
    except FileNotFoundError:
        print("未找到 pip，请确认 Python 环境已正确配置")
        sys.exit(1)


if __name__ == "__main__":
    install_deps()
