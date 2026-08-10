from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QComboBox, QPlainTextEdit, QFrame, QCompleter, QSizePolicy
from PyQt6.QtCore import Qt, QStringListModel, QSortFilterProxyModel
from PyQt6.QtGui import QFont
from ..utils.constants import COLORS, LANGUAGES, MAX_INPUT_CHARS
from ..utils.fonts import ui_font


class SearchableComboBox(QComboBox):
    """QComboBox with live search filtering via QCompleter."""
    def __init__(self, items, parent=None):
        super().__init__(parent)
        self.setEditable(True)
        self.addItems(items)
        self.setInsertPolicy(QComboBox.InsertPolicy.NoInsert)

        # Completer for search
        completer = QCompleter(items)
        completer.setCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        completer.setFilterMode(Qt.MatchFlag.MatchContains)
        completer.setCompletionMode(QCompleter.CompletionMode.PopupCompletion)
        self.setCompleter(completer)

        # When user picks from completer popup, update combo selection
        self.lineEdit().returnPressed.connect(self._validate_text)

    def _validate_text(self):
        text = self.currentText().strip()
        idx = self.findText(text, Qt.MatchFlag.MatchFixedString)
        if idx >= 0:
            self.setCurrentIndex(idx)

    def focusOutEvent(self, event):
        text = self.currentText().strip()
        idx = self.findText(text, Qt.MatchFlag.MatchFixedString)
        if idx >= 0:
            self.setCurrentIndex(idx)
        else:
            # Reset to first item if invalid
            self.setCurrentIndex(0)
        super().focusOutEvent(event)


def _action_button(text, bg, fg, hover_bg, hover_fg, font_weight="medium", padding="10px 22px"):
    btn = QPushButton(text)
    btn.setCursor(Qt.CursorShape.PointingHandCursor)
    btn.setFont(ui_font(11, font_weight))
    btn.setStyleSheet(f"""
        QPushButton {{
            background-color: {bg};
            color: {fg};
            border: none;
            border-radius: 8px;
            padding: {padding};
            font-size: 13px;
        }}
        QPushButton:hover {{
            background-color: {hover_bg};
            color: {hover_fg};
        }}
        QPushButton:disabled {{
            background-color: {COLORS["border"]};
            color: {COLORS["muted"]};
        }}
    """)
    return btn


class TranslatorView(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.max_input_chars = MAX_INPUT_CHARS
        self.setStyleSheet(f"background-color: {COLORS['bg']};")
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(34, 28, 34, 24)
        layout.setSpacing(0)

        # Header
        title = QLabel("Translator")
        title.setFont(ui_font(24, "bold"))
        title.setStyleSheet(f"color: {COLORS['text']}; background: transparent;")
        layout.addWidget(title)

        desc = QLabel("Translate text quickly without clutter.")
        desc.setFont(ui_font(10))
        desc.setStyleSheet(f"color: {COLORS['muted']}; background: transparent;")
        layout.addWidget(desc)
        layout.addSpacing(18)

        # Language bar
        lang_bar = QHBoxLayout()
        lang_bar.setSpacing(12)

        source_values = list(LANGUAGES.keys())
        target_values = [k for k in LANGUAGES.keys() if k != "Auto Detect"]

        self.source_combo = SearchableComboBox(source_values)
        self.source_combo.setFont(ui_font(11))
        self.source_combo.setMinimumWidth(200)
        self.source_combo.currentTextChanged.connect(self._on_language_change)
        lang_bar.addWidget(self.source_combo, 1)

        self.swap_btn = _action_button("⇄", COLORS["card2"], COLORS["text"], COLORS["primary"], "#000000", "bold", "8px 16px")
        self.swap_btn.setFixedSize(48, 40)
        self.swap_btn.setFont(ui_font(16, "bold"))
        self.swap_btn.clicked.connect(self.swap_languages)
        lang_bar.addWidget(self.swap_btn)

        self.target_combo = SearchableComboBox(target_values)
        self.target_combo.setFont(ui_font(11))
        self.target_combo.setMinimumWidth(200)
        self.target_combo.currentTextChanged.connect(self._on_language_change)
        lang_bar.addWidget(self.target_combo, 1)

        layout.addLayout(lang_bar)
        layout.addSpacing(14)

        # Section labels
        labels_row = QHBoxLayout()
        lbl_input = QLabel("INPUT")
        lbl_input.setFont(ui_font(8, "semibold"))
        lbl_input.setStyleSheet(f"color: {COLORS['muted']}; background: transparent;")
        labels_row.addWidget(lbl_input, 1)
        labels_row.addSpacing(12)
        lbl_output = QLabel("TRANSLATION")
        lbl_output.setFont(ui_font(8, "semibold"))
        lbl_output.setStyleSheet(f"color: {COLORS['muted']}; background: transparent;")
        labels_row.addWidget(lbl_output, 1)
        layout.addLayout(labels_row)
        layout.addSpacing(6)

        # Text areas
        text_row = QHBoxLayout()
        text_row.setSpacing(12)

        self.input_text = QPlainTextEdit()
        self.input_text.setFont(QFont("Inter", 13))
        self.input_text.setPlaceholderText("Ketik atau tempel teks di sini...")
        self.input_text.textChanged.connect(self._on_input)
        text_row.addWidget(self.input_text, 1)

        self.output_text = QPlainTextEdit()
        self.output_text.setFont(QFont("Inter", 13))
        self.output_text.setReadOnly(True)
        self.output_text.setPlaceholderText("Terjemahan akan muncul di sini...")
        self.output_text.setStyleSheet(f"""
            QPlainTextEdit {{
                background-color: {COLORS['card']};
                color: {COLORS['text']};
                border: 1px solid {COLORS['border']};
                border-radius: 6px;
                padding: 12px;
                font-size: 14px;
            }}
        """)
        text_row.addWidget(self.output_text, 1)

        layout.addLayout(text_row, 1)
        layout.addSpacing(8)

        # Character counter
        self.counter = QLabel("0 / 5,000")
        self.counter.setFont(ui_font(9))
        self.counter.setStyleSheet(f"color: {COLORS['muted']}; background: transparent;")
        layout.addWidget(self.counter)
        layout.addSpacing(14)

        # Action buttons
        actions = QHBoxLayout()
        actions.setSpacing(10)
        actions.addStretch()

        self.clear_btn = _action_button("Clear", COLORS["card2"], COLORS["text"], COLORS["border"], COLORS["text"])
        self.clear_btn.clicked.connect(self.clear)
        actions.addWidget(self.clear_btn)

        self.copy_btn = _action_button("Copy Result", COLORS["card2"], COLORS["text"], COLORS["border"], COLORS["text"])
        self.copy_btn.clicked.connect(self.copy_result)
        actions.addWidget(self.copy_btn)

        self.translate_btn = _action_button("Translate", COLORS["primary"], "#000000", COLORS["primary_hover"], "#000000", "bold")
        self.translate_btn.clicked.connect(self.translate)
        actions.addWidget(self.translate_btn)

        actions.addStretch()
        layout.addLayout(actions)
        layout.addSpacing(8)

        # Error label
        self.error_label = QLabel("")
        self.error_label.setFont(ui_font(9))
        self.error_label.setStyleSheet(f"color: {COLORS['danger']}; background: transparent;")
        self.error_label.setWordWrap(True)
        layout.addWidget(self.error_label)

    def _on_input(self):
        value = len(self.input_text.toPlainText())
        color = COLORS["danger"] if value > self.max_input_chars else COLORS["muted"]
        self.counter.setText(f"{value:,} / {self.max_input_chars:,}")
        self.counter.setStyleSheet(f"color: {color}; background: transparent;")

    def _on_language_change(self):
        if self.controller:
            self.controller.save_language_preferences(self.source_combo.currentText(), self.target_combo.currentText())

    def language_code(self, name):
        return LANGUAGES.get(name, "auto")

    def set_source_language(self, name):
        idx = self.source_combo.findText(name, Qt.MatchFlag.MatchFixedString)
        if idx >= 0:
            self.source_combo.setCurrentIndex(idx)

    def set_target_language(self, name):
        idx = self.target_combo.findText(name, Qt.MatchFlag.MatchFixedString)
        if idx >= 0:
            self.target_combo.setCurrentIndex(idx)

    def translate(self):
        self._on_language_change()
        self.controller.translate_text(
            self.input_text.toPlainText(),
            self.source_combo.currentText(),
            self.target_combo.currentText()
        )

    def show_translation(self, text):
        self.output_text.setPlainText(text)

    def clear(self):
        self.input_text.clear()
        self.output_text.clear()
        self.clear_error()
        self._on_input()

    def copy_result(self):
        from PyQt6.QtWidgets import QApplication
        text = self.output_text.toPlainText().strip()
        if text:
            QApplication.clipboard().setText(text)
            self.controller.view.show_status("Translation copied to clipboard", "success")

    def swap_languages(self):
        if self.source_combo.currentText() == "Auto Detect":
            return
        source = self.source_combo.currentText()
        target = self.target_combo.currentText()
        self.set_source_language(target)
        self.set_target_language(source)
        self._on_language_change()

    def set_translating(self, busy):
        self.translate_btn.setEnabled(not busy)
        self.translate_btn.setText("Translating…" if busy else "Translate")
        self.clear_btn.setEnabled(not busy)
        self.copy_btn.setEnabled(not busy)
        self.swap_btn.setEnabled(not busy)
        self.source_combo.setEnabled(not busy)
        self.target_combo.setEnabled(not busy)

    def show_error(self, msg):
        self.error_label.setText(msg)

    def clear_error(self):
        self.error_label.setText("")
