from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QScrollArea, QPlainTextEdit, QApplication
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from ..utils.constants import COLORS
from ..utils.fonts import ui_font

CODE_EXAMPLES = {
    "python": (
        "Python (deep-translator)",
        """from deep_translator import GoogleTranslator

# Translate Indonesian to English
result = GoogleTranslator(
    source="id",
    target="en"
).translate("Halo dunia!")

print("Result:", result)
# Output: Hello World!


# Auto-detect source language
result = GoogleTranslator(
    source="auto",
    target="ja"
).translate("Good morning!")

print("Result:", result)
# Output: おはようございます！


# Get all supported languages
languages = GoogleTranslator().get_supported_languages(as_dict=True)
print(f"{len(languages)} languages available")"""
    ),
    "javascript": (
        "JavaScript (fetch)",
        """// Using Google Translate via unofficial API endpoint
const text = "Halo dunia!";
const sourceLang = "id";
const targetLang = "en";

const url = `https://translate.googleapis.com/translate_a/single?client=gtx&sl=${sourceLang}&tl=${targetLang}&dt=t&q=${encodeURIComponent(text)}`;

fetch(url)
  .then(res => res.json())
  .then(data => {
    const translated = data[0].map(x => x[0]).join("");
    console.log("Result:", translated);
  })
  .catch(err => console.error("Error:", err));"""
    ),
    "curl": (
        "cURL (Terminal)",
        """# Translate using Google Translate endpoint
curl -s "https://translate.googleapis.com/translate_a/single?client=gtx&sl=id&tl=en&dt=t&q=Halo%20dunia!" \\
  | python -m json.tool"""
    ),
}


class ApiDocsView(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.active_lang = "python"
        self.setStyleSheet(f"background-color: {COLORS['bg']};")
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(34, 28, 34, 24)
        layout.setSpacing(0)

        # Header
        title = QLabel("API Documentation")
        title.setFont(ui_font(24, "bold"))
        title.setStyleSheet(f"color: {COLORS['text']}; background: transparent; border: none;")
        layout.addWidget(title)
        desc = QLabel("Integration guide, code examples, and usage reference for developers.")
        desc.setFont(ui_font(10))
        desc.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; border: none;")
        layout.addWidget(desc)
        layout.addSpacing(18)

        # Scrollable content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setStyleSheet(f"background: {COLORS['bg']}; border: none;")

        content = QWidget()
        content.setStyleSheet(f"background: {COLORS['bg']};")
        cl = QVBoxLayout(content)
        cl.setContentsMargins(0, 0, 10, 0)
        cl.setSpacing(16)

        # Endpoint card
        self._build_endpoint_card(cl)

        # Code examples card
        self._build_code_card(cl)

        # Parameters card
        self._build_params_card(cl)

        cl.addStretch()
        scroll.setWidget(content)
        layout.addWidget(scroll, 1)

    def _build_endpoint_card(self, parent_layout):
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['card']};
                border: 1px solid {COLORS['border']};
                border-radius: 10px;
            }}
        """)
        cl = QVBoxLayout(card)
        cl.setContentsMargins(20, 16, 20, 16)

        top = QHBoxLayout()
        badge = QLabel("LIBRARY")
        badge.setFont(ui_font(9, "bold"))
        badge.setStyleSheet(f"""
            color: #000000;
            background-color: {COLORS['success']};
            border-radius: 4px;
            padding: 4px 10px;
            border: none;
        """)
        top.addWidget(badge)

        endpoint = QLabel("deep-translator  ·  GoogleTranslator")
        endpoint.setFont(ui_font(12, "bold"))
        endpoint.setStyleSheet(f"color: {COLORS['primary']}; background: transparent; border: none;")
        top.addWidget(endpoint)
        top.addStretch()
        cl.addLayout(top)
        cl.addSpacing(8)

        desc = QLabel(
            "Python library for Google Translate. No API key required. Supports 130+ languages with auto-detection. "
            "Install via: pip install deep-translator"
        )
        desc.setFont(ui_font(9))
        desc.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; border: none;")
        desc.setWordWrap(True)
        cl.addWidget(desc)

        parent_layout.addWidget(card)

    def _build_code_card(self, parent_layout):
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['card']};
                border: 1px solid {COLORS['border']};
                border-radius: 10px;
            }}
        """)
        cl = QVBoxLayout(card)
        cl.setContentsMargins(20, 16, 20, 16)

        header = QHBoxLayout()
        t = QLabel("Code Snippets")
        t.setFont(ui_font(12, "bold"))
        t.setStyleSheet(f"color: {COLORS['text']}; background: transparent; border: none;")
        header.addWidget(t)
        header.addStretch()

        self.copy_btn = QPushButton("Copy Snippet")
        self.copy_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.copy_btn.setFont(ui_font(9, "medium"))
        self.copy_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['card2']};
                color: {COLORS['text']};
                border: none;
                border-radius: 6px;
                padding: 6px 14px;
                font-size: 12px;
            }}
            QPushButton:hover {{
                background-color: {COLORS['primary']};
                color: #000000;
            }}
        """)
        self.copy_btn.clicked.connect(self._copy_code)
        header.addWidget(self.copy_btn)
        cl.addLayout(header)
        cl.addSpacing(10)

        # Tab buttons
        tabs = QHBoxLayout()
        tabs.setSpacing(8)
        self.tab_buttons = {}
        for key, (label, _) in CODE_EXAMPLES.items():
            btn = QPushButton(label)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setFont(ui_font(9, "medium"))
            btn.clicked.connect(lambda checked, k=key: self._select_tab(k))
            tabs.addWidget(btn)
            self.tab_buttons[key] = btn
        tabs.addStretch()
        cl.addLayout(tabs)
        cl.addSpacing(10)

        # Code display
        self.code_text = QPlainTextEdit()
        self.code_text.setReadOnly(True)
        self.code_text.setFont(QFont("Consolas", 10))
        self.code_text.setMinimumHeight(280)
        self.code_text.setStyleSheet(f"""
            QPlainTextEdit {{
                background-color: #060B12;
                color: #E2E8F0;
                border: 1px solid {COLORS['border']};
                border-radius: 8px;
                padding: 14px;
                font-family: Consolas, monospace;
                font-size: 12px;
            }}
        """)
        cl.addWidget(self.code_text)

        self._select_tab("python")
        parent_layout.addWidget(card)

    def _build_params_card(self, parent_layout):
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['card']};
                border: 1px solid {COLORS['border']};
                border-radius: 10px;
            }}
        """)
        cl = QVBoxLayout(card)
        cl.setContentsMargins(20, 16, 20, 16)

        t = QLabel("Constructor Parameters")
        t.setFont(ui_font(12, "bold"))
        t.setStyleSheet(f"color: {COLORS['text']}; background: transparent; border: none;")
        cl.addWidget(t)
        cl.addSpacing(12)

        params = [
            ("source", "String", "Required", "Kode bahasa sumber (contoh: 'id', 'en', 'auto' untuk deteksi otomatis)."),
            ("target", "String", "Required", "Kode bahasa tujuan (contoh: 'en', 'ja', 'ko')."),
            ("text", "String", "Required", "Teks yang ingin diterjemahkan (dikirim ke metode .translate())."),
        ]

        for name, ptype, req, desc_text in params:
            row = QFrame()
            row.setStyleSheet(f"""
                QFrame {{
                    background-color: {COLORS['card2']};
                    border: 1px solid {COLORS['border']};
                    border-radius: 8px;
                }}
            """)
            rl = QVBoxLayout(row)
            rl.setContentsMargins(14, 10, 14, 10)

            top = QHBoxLayout()
            n = QLabel(name)
            n.setFont(ui_font(10, "bold"))
            n.setStyleSheet(f"color: {COLORS['primary']}; background: transparent; border: none;")
            top.addWidget(n)
            tp = QLabel(f"type: {ptype}")
            tp.setFont(ui_font(8))
            tp.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; border: none;")
            top.addWidget(tp)
            top.addStretch()

            req_bg = COLORS["warning"] if req == "Required" else COLORS["muted"]
            req_fg = "#000000" if req == "Required" else "#ffffff"
            req_lbl = QLabel(req)
            req_lbl.setFont(ui_font(7, "bold"))
            req_lbl.setStyleSheet(f"color: {req_fg}; background-color: {req_bg}; border-radius: 3px; padding: 2px 6px; border: none;")
            top.addWidget(req_lbl)
            rl.addLayout(top)

            d = QLabel(desc_text)
            d.setFont(ui_font(9))
            d.setStyleSheet(f"color: {COLORS['text']}; background: transparent; border: none;")
            d.setWordWrap(True)
            rl.addWidget(d)
            cl.addWidget(row)

        parent_layout.addWidget(card)

    def _select_tab(self, key):
        self.active_lang = key
        for k, btn in self.tab_buttons.items():
            active = k == key
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {COLORS['primary'] if active else COLORS['card2']};
                    color: {"#000000" if active else COLORS['muted']};
                    border: none;
                    border-radius: 6px;
                    padding: 6px 14px;
                    font-size: 12px;
                }}
                QPushButton:hover {{
                    background-color: {COLORS['primary'] if active else COLORS['indigo']};
                    color: {"#000000" if active else "#ffffff"};
                }}
            """)
        self.code_text.setPlainText(CODE_EXAMPLES[key][1])

    def _copy_code(self):
        code = self.code_text.toPlainText()
        QApplication.clipboard().setText(code)
        self.copy_btn.setText("Copied!")
        self.copy_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['success']};
                color: #000000;
                border: none;
                border-radius: 6px;
                padding: 6px 14px;
                font-size: 12px;
            }}
        """)
        from PyQt6.QtCore import QTimer
        QTimer.singleShot(2000, self._reset_copy_btn)

    def _reset_copy_btn(self):
        self.copy_btn.setText("Copy Snippet")
        self.copy_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['card2']};
                color: {COLORS['text']};
                border: none;
                border-radius: 6px;
                padding: 6px 14px;
                font-size: 12px;
            }}
            QPushButton:hover {{
                background-color: {COLORS['primary']};
                color: #000000;
            }}
        """)
