import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from app.controllers.app_controller import AppController
from app.database.database import DatabaseManager
from app.models.history_model import HistoryModel
from app.models.settings_model import SettingsModel
from app.services.translator_service import TranslatorService
from app.services.github_service import GitHubService
from app.services.network_service import NetworkService
from app.utils.constants import APP_NAME, APP_VERSION, DB_PATH
from app.utils.fonts import register_fonts
from app.utils.logging_config import configure_logging
from app.utils.state import AppState
from app.views.main_window import MainWindow
from app.views.app_view import AppView


class XeonAIApplication:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.app.setStyle("Fusion")

        self.logger = configure_logging()
        register_fonts()

        self.state = AppState()
        self.db = DatabaseManager(DB_PATH)
        self.db.connect()
        self.history = HistoryModel(self.db)
        self.settings = SettingsModel(self.db)
        self.translator = TranslatorService()
        self.github = GitHubService()
        self.network = NetworkService()

        # Create controller (view=None initially)
        self.controller = AppController(
            None, self.translator, self.history, self.github,
            self.network, self.settings, self.state, self.logger
        )

        # Create main window and view
        self.window = MainWindow()
        self.view = AppView(self.window, self.controller)
        self.controller.view = self.view

        # Connect signals for thread-safe UI updates
        self.controller.connect_signals()

        # Load preferences and start monitoring
        self.controller.load_language_preferences()
        self.controller.start_network_monitor()

        self.logger.info("Application started (PyQt6 + deep-translator)")

    def run(self):
        self.window.show()
        exit_code = self.app.exec()
        self.shutdown()
        sys.exit(exit_code)

    def shutdown(self):
        self.controller.close()
        try:
            self.network.close()
        except Exception:
            pass
        try:
            self.translator.close()
        except Exception:
            pass
        try:
            self.github.close()
        except Exception:
            pass
        try:
            self.db.close()
        except Exception:
            pass
        self.logger.info("Application closed")


if __name__ == "__main__":
    XeonAIApplication().run()
