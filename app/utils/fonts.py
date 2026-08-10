from PyQt6.QtGui import QFont, QFontDatabase
from pathlib import Path
from .constants import FONT_DIR

_FONT_FILES = {
    "Inter": FONT_DIR / "Inter-Regular.otf",
    "Inter Medium": FONT_DIR / "Inter-Medium.otf",
    "Inter SemiBold": FONT_DIR / "Inter-SemiBold.otf",
    "Inter Bold": FONT_DIR / "Inter-Bold.otf",
}

_fonts_registered = False


def register_fonts() -> None:
    global _fonts_registered
    if _fonts_registered:
        return
    for path in _FONT_FILES.values():
        if path.exists():
            QFontDatabase.addApplicationFont(str(path))
    _fonts_registered = True


def ui_font(size: int, weight: str = "normal") -> QFont:
    family = "Inter"
    font = QFont(family, size)
    if weight == "bold":
        font.setWeight(QFont.Weight.Bold)
    elif weight == "semibold":
        font.setWeight(QFont.Weight.DemiBold)
    elif weight == "medium":
        font.setWeight(QFont.Weight.Medium)
    else:
        font.setWeight(QFont.Weight.Normal)
    return font
