<div align="center">

# ⚡ Xeon-AI Translator

**A modern, aesthetic, and powerful desktop translation application built with Python & PyQt6.**

![Python Version](https://img.shields.io/badge/python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)
![Version](https://img.shields.io/badge/version-2.0.0-38BDF8?style=for-the-badge)

</div>

---

## ✨ Features

- **🌐 Fast & Accurate Translation**: Powered by **deep-translator** (Google Translate engine) supporting **130+ languages** with Auto Detection.
- **🔍 Searchable Language Dropdowns**: Instantly filter 130+ languages by typing into searchable comboboxes powered by `QCompleter`.
- **💾 Persistent Settings & History**: Automatically remembers last-used language pairs and saves complete translation history locally in SQLite.
- **🕒 Local Device Timezone**: Translation history formatted against exact device clock.
- **🎨 Glassmorphic Dark UI & QSS Styling**: Rich dark aesthetics with CSS-like QSS styling, hover effects, and smooth UI interactions.
- **📶 Real-Time Network Latency Indicator**: Dynamic 1-second ping status to Google Translate (`45 ms`, `210 ms`, `Offline`).
- **📖 API Documentation Tab**: Built-in developer guide with copyable code snippets in Python, JavaScript, and cURL.
- **👨‍💻 About Developer Dashboard**: Dedicated portfolio section highlighting developer skills and projects.
- **⚡ Portable `--onedir` EXE Compiler**: Includes `setupexe/build.bat` script for instant Windows executable compilation with custom logo icon.

---

## 🛠️ Tech Stack & Architecture

- **GUI Framework**: **PyQt6** with QSS dark theme and Fusion style
- **Translation Engine**: **deep-translator** (GoogleTranslator — no API key required)
- **Database**: SQLite3 (`PRAGMA journal_mode=WAL`)
- **HTTP Client**: `requests` (for network monitoring)
- **Threading**: Multi-threaded non-blocking translation via `pyqtSignal`
- **Packaging**: PyInstaller (`--onedir` mode for instant startup)

---

## 📁 Repository Structure

```
XeonAI_Translator/
├── app/
│   ├── controllers/      # App Controller with pyqtSignal threading
│   ├── database/         # SQLite Database Manager & Schema
│   ├── models/           # HistoryModel & SettingsModel
│   ├── services/         # TranslatorService (deep-translator) & NetworkService
│   ├── utils/            # Constants, Fonts (QFontDatabase), Helpers & Logging
│   └── views/            # PyQt6 Views (Translator, History, API Docs, About)
├── images/               # Application Logos & Icons (.png / .ico)
├── fonts/                # Inter font family (.otf)
├── setupexe/             # PyInstaller app.spec & build.bat compiler script
├── main.py               # Main Application Entry Point
├── requirements.txt      # Python Dependencies
├── .gitignore            # Git Ignore Rules
└── README.md             # Project Documentation
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+ installed on Windows.

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/AlfandoXeon/XeonAI_Translator.git
   cd XeonAI_Translator
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python main.py
   ```

---

## 📦 Building Executable (`.exe`)

To compile the application into a standalone Windows executable (`.exe`) with custom icon:

1. Open folder `setupexe/`.
2. Double click **`build.bat`** (or run `python -m PyInstaller --noconfirm setupexe/app.spec`).
3. The generated executable will be available at:
   ```
   dist/Xeon-AI Translator/Xeon-AI Translator.exe
   ```

---

## 👨‍💻 Developer & Credits

Developed with ❤️ by **Grateo Alfando Atmojo** (`@AlfandoXeon`).

- **Portfolio**: [https://alfandoxeon.github.io/](https://alfandoxeon.github.io/)
- **GitHub**: [@AlfandoXeon](https://github.com/AlfandoXeon)

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.
