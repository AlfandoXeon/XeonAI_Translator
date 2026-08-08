import tkinter as tk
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
from app.views.app_view import AppView

class XeonAIApplication:
    def __init__(self):
        self.logger=configure_logging(); register_fonts(); self.root=tk.Tk(); self.state=AppState(); self.db=DatabaseManager(DB_PATH); self.db.connect(); self.history=HistoryModel(self.db); self.settings=SettingsModel(self.db); self.translator=TranslatorService(); self.github=GitHubService(); self.network=NetworkService(); self.view=None; self.controller=None
        self.controller=AppController(None,self.translator,self.history,self.github,self.network,self.settings,self.state,self.logger); self.view=AppView(self.root,self.controller); self.controller.view=self.view
        self.controller.load_language_preferences()
        self.controller.start_network_monitor()
        self.root.protocol("WM_DELETE_WINDOW",self.shutdown); self.root.title(f"{APP_NAME} {APP_VERSION}"); self.logger.info("Application started")
    def run(self): self.root.mainloop()
    def shutdown(self):
        if self.state.is_translating: self.controller.close()
        else: self.controller.close()
        try:self.network.close()
        except Exception:pass
        try:self.translator.close()
        except Exception:pass
        try:self.github.close()
        except Exception:pass
        try:self.db.close()
        except Exception:pass
        self.logger.info("Application closed")
        self.root.destroy()

if __name__=="__main__": XeonAIApplication().run()
