from pathlib import Path

APP_NAME = "Xeon-AI Translator"
APP_VERSION = "1.0.0"
BASE_DIR = Path(__file__).resolve().parents[2]
DB_PATH = BASE_DIR / "translator.db"
ICON_PATH = BASE_DIR / "images" / "Icon_xeonTranslater.png"
FONT_DIR = BASE_DIR / "fonts"
LOG_DIR = BASE_DIR / "logs"
DEVELOPER_URL = "https://alfandoxeon.github.io/"
MAX_INPUT_CHARS = 5000
MAX_HISTORY = 10000

COLORS = {
    "bg": "#060B14",
    "surface": "#0B1320",
    "card": "#111C2E",
    "card2": "#18273E",
    "border": "#1E3454",
    "border_glow": "#38BDF8",
    "primary": "#38BDF8",
    "primary_hover": "#60A5FA",
    "indigo": "#6366F1",
    "text": "#F8FAFC",
    "muted": "#94A3B8",
    "success": "#34D399",
    "warning": "#FBBF24",
    "danger": "#F87171",
}

LANGUAGES = {
    "Auto Detect": "auto",
    "Indonesian": "id",
    "English": "en",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese (Simplified)": "zh-CN",
    "Chinese (Traditional)": "zh-TW",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Portuguese": "pt",
    "Italian": "it",
    "Russian": "ru",
    "Arabic": "ar",
    "Hindi": "hi",
    "Dutch": "nl",
    "Turkish": "tr",
    "Vietnamese": "vi",
    "Thai": "th",
    "Polish": "pl",
}

LANGUAGE_CODES = {v: k for k, v in LANGUAGES.items()}
