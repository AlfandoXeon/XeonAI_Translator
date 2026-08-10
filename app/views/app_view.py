from PyQt6.QtWidgets import QMessageBox
from .main_window import MainWindow
from .translator_view import TranslatorView
from .history_view import HistoryView
from .about_view import AboutView
from .api_docs_view import ApiDocsView
from ..utils.constants import COLORS, MAX_INPUT_CHARS


class AppView:
    def __init__(self, window: MainWindow, controller):
        self.window = window
        self.controller = controller
        self.max_input_chars = MAX_INPUT_CHARS

        # Create views
        self.translator = TranslatorView(controller)
        self.history = HistoryView(controller)
        self.about = AboutView(controller)
        self.api_docs = ApiDocsView(controller)

        # Add to stacked widget
        self.window.stacked.addWidget(self.translator)
        self.window.stacked.addWidget(self.history)
        self.window.stacked.addWidget(self.api_docs)
        self.window.stacked.addWidget(self.about)

        # Connect nav buttons
        self.window.nav_buttons["translator"].clicked.connect(self.show_translator)
        self.window.nav_buttons["history"].clicked.connect(self.show_history)
        self.window.nav_buttons["api_docs"].clicked.connect(self.show_api_docs)
        self.window.nav_buttons["about"].clicked.connect(self.show_about)

        self.show_translator()

    def show_translator(self):
        self.window.stacked.setCurrentWidget(self.translator)
        self.window.set_nav_active("translator")
        self.controller.state.current_view = "translator"

    def show_history(self):
        self.window.stacked.setCurrentWidget(self.history)
        self.window.set_nav_active("history")
        self.controller.state.current_view = "history"
        self.controller.load_history(self.history.search_value(), self.history.sort_code())

    def show_about(self):
        self.window.stacked.setCurrentWidget(self.about)
        self.window.set_nav_active("about")
        self.controller.state.current_view = "about"

    def show_api_docs(self):
        self.window.stacked.setCurrentWidget(self.api_docs)
        self.window.set_nav_active("api_docs")
        self.controller.state.current_view = "api_docs"

    def language_code(self, name):
        return self.translator.language_code(name)

    def set_translating(self, busy):
        self.translator.set_translating(busy)

    def show_translation(self, text):
        self.translator.show_translation(text)

    def show_error(self, msg):
        self.translator.show_error(msg)

    def clear_error(self):
        self.translator.clear_error()

    def show_status(self, text, kind="info"):
        color = {
            "success": COLORS["success"],
            "warning": COLORS["warning"],
            "error": COLORS["danger"],
        }.get(kind, COLORS["muted"])
        self.window.status_label.setText(text)
        self.window.status_label.setStyleSheet(f"color: {color}; background: transparent;")

    def refresh_history_if_visible(self):
        if self.controller.state.current_view == "history":
            self.controller.load_history(self.history.search_value(), self.history.sort_code())

    def render_history(self, rows):
        self.history.render(rows)

    def history_search_value(self):
        return self.history.search_value()

    def history_sort_value(self):
        return self.history.sort_code()

    def confirm(self, title, message):
        result = QMessageBox.question(
            self.window, title, message,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        return result == QMessageBox.StandardButton.Yes

    def set_about_loading(self, busy):
        self.about.set_loading(busy)

    def render_about(self, info):
        self.about.render(info)

    def update_network_status(self, text, color):
        self.window.update_network_status(text, color)
