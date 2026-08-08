import tkinter as tk
from tkinter import messagebox
from .main_window import MainWindow
from .translator_view import TranslatorView
from .history_view import HistoryView
from .about_view import AboutView
from .api_docs_view import ApiDocsView
from ..utils.constants import COLORS, MAX_INPUT_CHARS

class AppView:
    def __init__(self,root,controller):
        self.root=root; self.controller=controller; self.max_input_chars=MAX_INPUT_CHARS
        self.window=MainWindow(root)
        self.window.nav_buttons["translator"].config(command=self.show_translator)
        self.window.nav_buttons["history"].config(command=self.show_history)
        self.window.nav_buttons["api_docs"].config(command=self.show_api_docs)
        self.window.nav_buttons["about"].config(command=self.show_about)
        self.translator=TranslatorView(self.window.content,controller)
        self.history=HistoryView(self.window.content,controller)
        self.about=AboutView(self.window.content,controller)
        self.api_docs=ApiDocsView(self.window.content,controller)
        self.show_translator()
    def show_translator(self): self._hide_all(); self.translator.show(); self.window.set_nav_active("translator"); self.controller.state.current_view="translator"
    def show_history(self): self._hide_all(); self.history.show(); self.window.set_nav_active("history"); self.controller.state.current_view="history"; self.controller.load_history(self.history.search_var.get().strip(), self.history.sort_code())
    def show_about(self): self._hide_all(); self.about.show(); self.window.set_nav_active("about"); self.controller.state.current_view="about"
    def show_api_docs(self): self._hide_all(); self.api_docs.show(); self.window.set_nav_active("api_docs"); self.controller.state.current_view="api_docs"
    def _hide_all(self): self.translator.hide(); self.history.hide(); self.about.hide(); self.api_docs.hide()
    def language_code(self,name): return self.translator.language_code(name)
    def set_translating(self,busy): self.translator.set_translating(busy)
    def show_translation(self,text): self.translator.show_translation(text)
    def show_error(self,msg): self.translator.show_error(msg)
    def clear_error(self): self.translator.clear_error()
    def show_status(self,text,kind="info"):
        color={"success":COLORS["success"],"warning":COLORS["warning"],"error":COLORS["danger"]}.get(kind,COLORS["muted"]); self.window.status_label.config(text=text,fg=color)
    def refresh_history_if_visible(self):
        if self.controller.state.current_view=="history": self.controller.load_history(self.history.search_var.get().strip(), self.history.sort_code())
    def render_history(self,rows): self.history.render(rows)
    def history_search_value(self): return self.history.search_var.get().strip()
    def history_sort_value(self): return self.history.sort_code()
    def confirm(self,title,message): return messagebox.askyesno(title,message,parent=self.root)
    def set_about_loading(self,busy): self.about.set_loading(busy)
    def render_about(self,info): self.about.render(info)
    def update_network_status(self,text,color): self.window.update_network_status(text,color)
