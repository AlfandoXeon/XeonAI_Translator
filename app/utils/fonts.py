import ctypes
import os
import platform
import tkinter.font as tkfont
from pathlib import Path
from .constants import FONT_DIR

_FONT_FILES = {
    "Inter": FONT_DIR / "Inter-Regular.otf",
    "Inter Medium": FONT_DIR / "Inter-Medium.otf",
    "Inter SemiBold": FONT_DIR / "Inter-SemiBold.otf",
    "Inter Bold": FONT_DIR / "Inter-Bold.otf",
}


def register_fonts() -> None:
    if platform.system() != "Windows":
        return
    FR_PRIVATE = 0x10
    for path in _FONT_FILES.values():
        if path.exists():
            try:
                ctypes.windll.gdi32.AddFontResourceExW(str(path), FR_PRIVATE, 0)
            except Exception:
                pass


def ui_font(size: int, weight: str = "normal"):
    family = "Inter"
    if weight == "bold":
        family = "Inter Bold"
    elif weight == "semibold":
        family = "Inter SemiBold"
    elif weight == "medium":
        family = "Inter Medium"
    return (family, size)
