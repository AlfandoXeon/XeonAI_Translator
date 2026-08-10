from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QLabel,
    QPushButton, QFrame, QStackedWidget, QSizePolicy
)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon, QPixmap
from ..utils.constants import APP_NAME, APP_VERSION, COLORS, ICON_PATH
from ..utils.fonts import ui_font


GLOBAL_QSS = f"""
    QMainWindow {{
        background-color: {COLORS["bg"]};
    }}
    QWidget {{
        color: {COLORS["text"]};
    }}
    QToolTip {{
        background-color: {COLORS["card"]};
        color: {COLORS["text"]};
        border: 1px solid {COLORS["border"]};
        padding: 6px;
        font-size: 11px;
    }}
    QScrollBar:vertical {{
        background: {COLORS["bg"]};
        width: 10px;
        margin: 0;
        border: none;
    }}
    QScrollBar::handle:vertical {{
        background: {COLORS["card2"]};
        min-height: 30px;
        border-radius: 5px;
    }}
    QScrollBar::handle:vertical:hover {{
        background: {COLORS["primary"]};
    }}
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
        height: 0;
    }}
    QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
        background: none;
    }}
    QScrollBar:horizontal {{
        background: {COLORS["bg"]};
        height: 10px;
        margin: 0;
        border: none;
    }}
    QScrollBar::handle:horizontal {{
        background: {COLORS["card2"]};
        min-width: 30px;
        border-radius: 5px;
    }}
    QScrollBar::handle:horizontal:hover {{
        background: {COLORS["primary"]};
    }}
    QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
        width: 0;
    }}
    QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {{
        background: none;
    }}
    QComboBox {{
        background-color: {COLORS["card2"]};
        color: {COLORS["text"]};
        border: 1px solid {COLORS["border"]};
        border-radius: 6px;
        padding: 8px 32px 8px 12px;
        font-size: 13px;
    }}
    QComboBox:hover {{
        border-color: {COLORS["primary"]};
    }}
    QComboBox::drop-down {{
        subcontrol-origin: padding;
        subcontrol-position: top right;
        width: 30px;
        border: none;
        background: transparent;
    }}
    QComboBox::down-arrow {{
        image: url(images/down_arrow.png);
        width: 12px;
        height: 12px;
    }}
    QComboBox QAbstractItemView {{
        background-color: {COLORS["card2"]};
        color: {COLORS["text"]};
        border: 1px solid {COLORS["border"]};
        selection-background-color: {COLORS["primary"]};
        selection-color: #000000;
        padding: 4px;
        outline: none;
    }}
    QLineEdit {{
        background-color: {COLORS["card"]};
        color: {COLORS["text"]};
        border: 1px solid {COLORS["border"]};
        border-radius: 6px;
        padding: 8px 12px;
        font-size: 13px;
        selection-background-color: {COLORS["primary"]};
    }}
    QLineEdit:focus {{
        border-color: {COLORS["primary"]};
    }}
    QPlainTextEdit {{
        background-color: {COLORS["card"]};
        color: {COLORS["text"]};
        border: 1px solid {COLORS["border"]};
        border-radius: 6px;
        padding: 12px;
        font-size: 14px;
        selection-background-color: {COLORS["primary"]};
    }}
    QPlainTextEdit:focus {{
        border-color: {COLORS["primary"]};
    }}
"""


class NavButton(QPushButton):
    """Custom navigation button for the sidebar."""
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self._active = False
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedHeight(44)
        self.setFont(ui_font(11, "medium"))
        self._update_style()

    def set_active(self, active: bool):
        self._active = active
        self._update_style()

    def _update_style(self):
        if self._active:
            self.setStyleSheet(f"""
                QPushButton {{
                    background-color: {COLORS["card"]};
                    color: {COLORS["text"]};
                    border: none;
                    border-radius: 8px;
                    text-align: left;
                    padding-left: 18px;
                    font-size: 13px;
                }}
            """)
        else:
            self.setStyleSheet(f"""
                QPushButton {{
                    background-color: transparent;
                    color: {COLORS["muted"]};
                    border: none;
                    border-radius: 8px;
                    text-align: left;
                    padding-left: 18px;
                    font-size: 13px;
                }}
                QPushButton:hover {{
                    background-color: {COLORS["card2"]};
                    color: {COLORS["text"]};
                }}
            """)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"{APP_NAME} {APP_VERSION}")
        self.setMinimumSize(960, 640)
        self.resize(1180, 760)
        self.setStyleSheet(GLOBAL_QSS)
        self._set_icon()

        # Central widget
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Body: Sidebar + Content
        body = QWidget()
        body_layout = QHBoxLayout(body)
        body_layout.setContentsMargins(0, 0, 0, 0)
        body_layout.setSpacing(0)

        # Sidebar
        self.sidebar = QFrame()
        self.sidebar.setFixedWidth(240)
        self.sidebar.setStyleSheet(f"background-color: {COLORS['surface']};")
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(14, 0, 14, 0)
        sidebar_layout.setSpacing(0)

        # Brand header
        brand = QWidget()
        brand_layout = QVBoxLayout(brand)
        brand_layout.setContentsMargins(6, 24, 6, 20)
        brand_layout.setSpacing(0)

        title = QLabel("Xeon-AI")
        title.setFont(ui_font(22, "bold"))
        title.setStyleSheet(f"color: #F8FAFC; background: transparent;")
        brand_layout.addWidget(title)

        subtitle = QLabel("T R A N S L A T O R")
        subtitle.setFont(ui_font(10, "bold"))
        subtitle.setStyleSheet(f"color: {COLORS['primary']}; background: transparent;")
        brand_layout.addWidget(subtitle)

        line = QFrame()
        line.setFixedHeight(2)
        line.setStyleSheet(f"background-color: {COLORS['primary']};")
        brand_layout.addSpacing(10)
        brand_layout.addWidget(line)

        sidebar_layout.addWidget(brand)

        # Nav buttons (without emojis)
        self.nav_buttons = {}
        for key, label in (("translator", "Translator"), ("history", "History"), ("api_docs", "API Documentation"), ("about", "About Developer")):
            btn = NavButton(label)
            sidebar_layout.addWidget(btn)
            sidebar_layout.addSpacing(4)
            self.nav_buttons[key] = btn

        sidebar_layout.addStretch()

        # Bottom tagline
        tagline = QLabel("Fast • Clean • Private History")
        tagline.setFont(ui_font(8))
        tagline.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; padding: 8px;")
        sidebar_layout.addWidget(tagline)
        sidebar_layout.addSpacing(14)

        body_layout.addWidget(self.sidebar)

        # Content area (stacked widget)
        self.stacked = QStackedWidget()
        self.stacked.setStyleSheet(f"background-color: {COLORS['bg']};")
        body_layout.addWidget(self.stacked)

        main_layout.addWidget(body, 1)

        # Status bar
        status_bar = QFrame()
        status_bar.setFixedHeight(36)
        status_bar.setStyleSheet(f"background-color: {COLORS['surface']};")
        status_layout = QHBoxLayout(status_bar)
        status_layout.setContentsMargins(18, 0, 18, 0)
        status_layout.setSpacing(0)

        self.status_label = QLabel("Ready")
        self.status_label.setFont(ui_font(9))
        self.status_label.setStyleSheet(f"color: {COLORS['muted']}; background: transparent;")
        status_layout.addWidget(self.status_label, 1, Qt.AlignmentFlag.AlignLeft)

        self.network_label = QLabel("-- ms")
        self.network_label.setFont(ui_font(9, "medium"))
        self.network_label.setStyleSheet(f"color: {COLORS['muted']}; background: transparent;")
        self.network_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        status_layout.addWidget(self.network_label, 1, Qt.AlignmentFlag.AlignCenter)

        version_label = QLabel(f"Xeon-AI v{APP_VERSION}")
        version_label.setFont(ui_font(9))
        version_label.setStyleSheet(f"color: {COLORS['muted']}; background: transparent;")
        status_layout.addWidget(version_label, 1, Qt.AlignmentFlag.AlignRight)

        main_layout.addWidget(status_bar)

    def _set_icon(self):
        try:
            icon = QIcon(str(ICON_PATH))
            self.setWindowIcon(icon)
        except Exception:
            pass

    def set_nav_active(self, key):
        for k, btn in self.nav_buttons.items():
            btn.set_active(k == key)

    def update_network_status(self, text, color):
        self.network_label.setText(text)
        self.network_label.setStyleSheet(f"color: {color}; background: transparent;")
