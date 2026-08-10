from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QScrollArea, QComboBox, QLineEdit, QGridLayout, QSizePolicy
)
from PyQt6.QtCore import Qt
from ..utils.constants import COLORS
from ..utils.fonts import ui_font
from ..utils.helpers import truncate, format_date_header, format_time_only

SORT_OPTIONS = {
    "Terbaru": "newest",
    "Terlama": "oldest",
    "Bahasa Sumber": "source",
    "Bahasa Tujuan": "target",
}


def _card_button(text, bg, fg, hover_bg, hover_fg):
    btn = QPushButton(text)
    btn.setCursor(Qt.CursorShape.PointingHandCursor)
    btn.setFont(ui_font(9, "medium"))
    btn.setStyleSheet(f"""
        QPushButton {{
            background-color: {bg};
            color: {fg};
            border: none;
            border-radius: 6px;
            padding: 5px 14px;
            font-size: 11px;
        }}
        QPushButton:hover {{
            background-color: {hover_bg};
            color: {hover_fg};
        }}
    """)
    return btn


class HistoryCard(QFrame):
    """A single history entry card widget."""
    def __init__(self, row, controller, parent=None):
        super().__init__(parent)
        self.row = row
        self.controller = controller
        self.setStyleSheet(f"""
            HistoryCard {{
                background-color: {COLORS["card"]};
                border: 1px solid {COLORS["border"]};
                border-radius: 8px;
            }}
            HistoryCard:hover {{
                border-color: {COLORS["primary"]};
            }}
        """)
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 12, 14, 10)
        layout.setSpacing(4)

        # Top row: language pair + time
        top = QHBoxLayout()
        lang = QLabel(f"{self.row['source_language']}  →  {self.row['target_language']}")
        lang.setFont(ui_font(9, "bold"))
        lang.setStyleSheet(f"color: {COLORS['primary']}; background: transparent; border: none;")
        top.addWidget(lang)
        top.addStretch()
        time_lbl = QLabel(format_time_only(self.row['created_at']))
        time_lbl.setFont(ui_font(8))
        time_lbl.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; border: none;")
        top.addWidget(time_lbl)
        layout.addLayout(top)

        # Source text
        src = QLabel(truncate(self.row['source_text'], 110))
        src.setFont(ui_font(10, "medium"))
        src.setStyleSheet(f"color: {COLORS['text']}; background: transparent; border: none;")
        src.setWordWrap(True)
        layout.addWidget(src)

        # Translated text
        tgt = QLabel(truncate(self.row['translated_text'], 130))
        tgt.setFont(ui_font(9))
        tgt.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; border: none;")
        tgt.setWordWrap(True)
        layout.addWidget(tgt)

        # Actions
        actions = QHBoxLayout()
        actions.addStretch()
        btn_open = _card_button("Open", COLORS["card2"], COLORS["text"], COLORS["primary"], "#ffffff")
        btn_open.clicked.connect(lambda: self._open())
        actions.addWidget(btn_open)
        btn_del = _card_button("Delete", COLORS["card2"], COLORS["danger"], COLORS["danger"], "#ffffff")
        btn_del.clicked.connect(lambda: self.controller.delete_history(self.row['id']))
        actions.addWidget(btn_del)
        layout.addLayout(actions)

    def _open(self):
        self.controller.view.show_translator()
        tv = self.controller.view.translator
        tv.input_text.setPlainText(self.row['source_text'])
        tv.show_translation(self.row['translated_text'])
        tv.set_source_language(self.row['source_language'])
        tv.set_target_language(self.row['target_language'])
        tv._on_input()


class HistoryView(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.setStyleSheet(f"background-color: {COLORS['bg']};")
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(34, 28, 34, 24)
        layout.setSpacing(0)

        # Header
        header = QHBoxLayout()
        title_box = QVBoxLayout()
        title = QLabel("History")
        title.setFont(ui_font(24, "bold"))
        title.setStyleSheet(f"color: {COLORS['text']}; background: transparent; border: none;")
        title_box.addWidget(title)
        desc = QLabel("Kelola, cari, dan telusuri riwayat terjemahan Anda.")
        desc.setFont(ui_font(10))
        desc.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; border: none;")
        title_box.addWidget(desc)
        header.addLayout(title_box, 1)

        clear_btn = QPushButton("Clear All")
        clear_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        clear_btn.setFont(ui_font(9, "medium"))
        clear_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS["card2"]};
                color: {COLORS["danger"]};
                border: none;
                border-radius: 6px;
                padding: 8px 18px;
                font-size: 12px;
            }}
            QPushButton:hover {{
                background-color: {COLORS["danger"]};
                color: #ffffff;
            }}
        """)
        clear_btn.clicked.connect(self._clear_all)
        header.addWidget(clear_btn, 0, Qt.AlignmentFlag.AlignTop)
        layout.addLayout(header)
        layout.addSpacing(16)

        # Controls: Search + Sort
        controls = QHBoxLayout()
        controls.setSpacing(12)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Cari riwayat terjemahan...")
        self.search_input.setFont(ui_font(10))
        self.search_input.textChanged.connect(self._on_filter_change)
        controls.addWidget(self.search_input, 1)

        sort_lbl = QLabel("Urutkan:")
        sort_lbl.setFont(ui_font(9, "medium"))
        sort_lbl.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; border: none;")
        controls.addWidget(sort_lbl)

        self.sort_combo = QComboBox()
        self.sort_combo.addItems(list(SORT_OPTIONS.keys()))
        self.sort_combo.setFont(ui_font(9))
        self.sort_combo.setFixedWidth(160)
        self.sort_combo.currentTextChanged.connect(self._on_filter_change)
        controls.addWidget(self.sort_combo)

        layout.addLayout(controls)
        layout.addSpacing(16)

        # Scrollable history list
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.scroll.setStyleSheet(f"background-color: {COLORS['bg']}; border: none;")

        self.list_widget = QWidget()
        self.list_widget.setStyleSheet(f"background-color: {COLORS['bg']};")
        self.list_layout = QVBoxLayout(self.list_widget)
        self.list_layout.setContentsMargins(0, 0, 10, 0)
        self.list_layout.setSpacing(0)
        self.list_layout.addStretch()

        self.scroll.setWidget(self.list_widget)
        layout.addWidget(self.scroll, 1)

    def search_value(self):
        return self.search_input.text().strip()

    def sort_code(self):
        return SORT_OPTIONS.get(self.sort_combo.currentText(), "newest")

    def _on_filter_change(self):
        self.controller.load_history(self.search_value(), self.sort_code())

    def _clear_all(self):
        from PyQt6.QtWidgets import QMessageBox
        result = QMessageBox.question(
            self, "Hapus Semua Riwayat?",
            "Tindakan ini tidak dapat dibatalkan.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if result == QMessageBox.StandardButton.Yes:
            self.controller.clear_history()

    def render(self, rows):
        # Clear existing
        while self.list_layout.count():
            item = self.list_layout.takeAt(0)
            w = item.widget()
            if w:
                w.deleteLater()

        if not rows:
            empty_box = QWidget()
            empty_box.setStyleSheet(f"background-color: {COLORS['bg']};")
            el = QVBoxLayout(empty_box)
            el.setAlignment(Qt.AlignmentFlag.AlignCenter)
            t = QLabel("Tidak ada riwayat terjemahan")
            t.setFont(ui_font(13, "bold"))
            t.setAlignment(Qt.AlignmentFlag.AlignCenter)
            t.setStyleSheet(f"color: {COLORS['text']}; background: transparent; border: none;")
            el.addWidget(t)
            s = QLabel("Terjemahkan teks di halaman utama untuk menyimpan riwayat.")
            s.setFont(ui_font(10))
            s.setAlignment(Qt.AlignmentFlag.AlignCenter)
            s.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; border: none;")
            el.addWidget(s)
            self.list_layout.addWidget(empty_box, 1)
            return

        # Group by date
        groups = {}
        for row in rows:
            date_key = format_date_header(row["created_at"])
            if date_key not in groups:
                groups[date_key] = []
            groups[date_key].append(row)

        for date_key, group_rows in groups.items():
            self._render_date_group(date_key, group_rows)

        self.list_layout.addStretch()

    def _render_date_group(self, date_title, rows):
        # Date header
        header = QHBoxLayout()
        date_lbl = QLabel(date_title)
        date_lbl.setFont(ui_font(11, "bold"))
        date_lbl.setStyleSheet(f"color: {COLORS['primary_hover']}; background: transparent; border: none;")
        header.addWidget(date_lbl)
        count_lbl = QLabel(f"({len(rows)})")
        count_lbl.setFont(ui_font(9))
        count_lbl.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; border: none;")
        header.addWidget(count_lbl)
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setStyleSheet(f"color: {COLORS['border']};")
        header.addWidget(line, 1)

        header_widget = QWidget()
        header_widget.setStyleSheet("background: transparent; border: none;")
        header_widget.setLayout(header)
        self.list_layout.addWidget(header_widget)

        # 2-column grid
        grid = QGridLayout()
        grid.setSpacing(10)
        for idx, row in enumerate(rows):
            r = idx // 2
            c = idx % 2
            card = HistoryCard(row, self.controller)
            grid.addWidget(card, r, c)

        grid_widget = QWidget()
        grid_widget.setStyleSheet("background: transparent; border: none;")
        grid_widget.setLayout(grid)
        self.list_layout.addWidget(grid_widget)
