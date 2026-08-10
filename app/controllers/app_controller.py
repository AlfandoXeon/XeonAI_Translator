import threading
from PyQt6.QtCore import QObject, pyqtSignal
from ..models.translation_model import TranslationRequest
from ..services.translator_service import TranslationError


class WorkerSignals(QObject):
    """Signals for thread-safe communication between worker threads and the UI."""
    translation_success = pyqtSignal(object, str, str)  # result, source_name, target_name
    translation_failure = pyqtSignal(str)  # error message
    network_update = pyqtSignal(str, str)  # text, color


class AppController:
    def __init__(self, view, translator_service, history_model, github_service, network_service, settings_model, state, logger):
        self.view = view
        self.translator = translator_service
        self.history = history_model
        self.github = github_service
        self.network = network_service
        self.settings = settings_model
        self.state = state
        self.logger = logger
        self._closed = False
        self.signals = WorkerSignals()

    def connect_signals(self):
        """Connect worker signals to UI slots. Call after view is initialized."""
        self.signals.translation_success.connect(self._translation_success)
        self.signals.translation_failure.connect(self._translation_failure)
        self.signals.network_update.connect(self._on_network_update)

    def translate_text(self, source_text, source_name, target_name):
        source_code = self.view.language_code(source_name)
        target_code = self.view.language_code(target_name)
        source_text = source_text.strip()
        if not source_text:
            self.view.show_error("Masukkan teks yang ingin diterjemahkan.")
            return
        if len(source_text) > self.view.max_input_chars:
            self.view.show_error(f"Teks terlalu panjang. Maksimal {self.view.max_input_chars:,} karakter.")
            return
        if source_code != "auto" and source_code == target_code:
            self.view.show_error("Bahasa sumber dan tujuan tidak boleh sama.")
            return
        self.state.is_translating = True
        self.view.set_translating(True)
        self.view.clear_error()
        request = TranslationRequest(source_text, source_code, target_code)
        threading.Thread(target=self._translation_worker, args=(request, source_name, target_name), daemon=True).start()

    def _translation_worker(self, request, source_name, target_name):
        try:
            self.logger.info("Translation requested: %s -> %s", request.source_code, request.target_code)
            result = self.translator.translate(request)
            if self._closed:
                return
            self.signals.translation_success.emit(result, source_name, target_name)
        except TranslationError as exc:
            msg = str(exc)
            self.logger.warning("Translation failed: %s", msg)
            if not self._closed:
                self.signals.translation_failure.emit(msg)
        except Exception:
            self.logger.exception("Unexpected translation error")
            if not self._closed:
                self.signals.translation_failure.emit("Terjadi kesalahan yang tidak terduga.")

    def _translation_success(self, result, source_name, target_name):
        try:
            self.history.save(source_name, target_name, result.source_code, result.target_code, result.source_text, result.translated_text)
            self.view.show_translation(result.translated_text)
            self.view.show_status("Translation completed", "success")
            self.view.refresh_history_if_visible()
            self.logger.info("Translation successful and history saved")
        except Exception:
            self.logger.exception("Failed to save translation history")
            self.view.show_translation(result.translated_text)
            self.view.show_status("Translation completed, history save failed", "warning")
        finally:
            self.state.is_translating = False
            self.view.set_translating(False)

    def _translation_failure(self, message):
        self.state.is_translating = False
        self.view.set_translating(False)
        self.view.show_error(message)
        self.view.show_status("Translation failed", "error")

    def _on_network_update(self, text, color):
        if self.view:
            self.view.update_network_status(text, color)

    def load_history(self, query="", sort_by="newest"):
        try:
            rows = self.history.search(query, sort_by=sort_by) if query else self.history.get_all(sort_by=sort_by)
            self.view.render_history(rows)
        except Exception:
            self.logger.exception("History load failed")
            self.view.show_error("History tidak dapat dimuat.")

    def delete_history(self, history_id):
        self.history.delete(history_id)
        self.load_history(self.view.history_search_value(), self.view.history_sort_value())
        self.view.show_status("History deleted", "success")

    def clear_history(self):
        self.history.clear_all()
        self.load_history()
        self.view.show_status("All history cleared", "success")

    def load_about(self):
        self.view.set_about_loading(True)
        threading.Thread(target=self._about_worker, daemon=True).start()

    def _about_worker(self):
        info = self.github.get_developer_info()
        if not self._closed:
            # Use signal or direct call since about data is lightweight
            self.signals.translation_failure.disconnect  # no-op placeholder
            pass

    def start_network_monitor(self):
        if self.network:
            threading.Thread(target=self._network_ping_worker, daemon=True).start()

    def _network_ping_worker(self):
        import time
        while not self._closed:
            try:
                text, color = self.network.check_ping()
                if not self._closed:
                    self.signals.network_update.emit(text, color)
            except Exception:
                pass
            time.sleep(1)

    def load_language_preferences(self):
        if self.settings and self.view and self.view.translator:
            try:
                src = self.settings.get("last_source_language", "Auto Detect")
                tgt = self.settings.get("last_target_language", "English")
                if src:
                    self.view.translator.set_source_language(src)
                if tgt:
                    self.view.translator.set_target_language(tgt)
            except Exception:
                self.logger.exception("Failed to load language preferences")

    def save_language_preferences(self, source_name, target_name):
        if self.settings:
            try:
                self.settings.set("last_source_language", source_name)
                self.settings.set("last_target_language", target_name)
            except Exception:
                self.logger.exception("Failed to save language preferences")

    def close(self):
        self._closed = True
