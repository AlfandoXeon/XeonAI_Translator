import requests
from urllib.parse import quote
from ..models.translation_model import TranslationRequest, TranslationResult

class TranslationError(Exception):
    pass

class TranslatorService:
    """Translation provider abstraction. Default provider: MyMemory public endpoint."""
    ENDPOINT = "https://api.mymemory.translated.net/get"

    def __init__(self, timeout=15):
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "XeonAI-Translater/1.0"})

    def translate(self, request: TranslationRequest) -> TranslationResult:
        if not request.source_text.strip():
            raise TranslationError("Teks input masih kosong.")
        source = request.source_code if request.source_code != "auto" else "autodetect"
        target = request.target_code
        if source == target and request.source_code != "auto":
            return TranslationResult(request.source_text, request.source_text, source, target)
        params = {"q": request.source_text, "langpair": f"{source}|{target}"}
        try:
            response = self.session.get(self.ENDPOINT, params=params, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
        except requests.RequestException as exc:
            raise TranslationError("Tidak dapat terhubung ke layanan translation. Periksa koneksi internet.") from exc
        except ValueError as exc:
            raise TranslationError("Respons layanan translation tidak valid.") from exc

        status = data.get("responseStatus")
        translated = data.get("responseData", {}).get("translatedText", "")
        if status not in (200, "200") or not translated:
            detail = data.get("responseDetails") or "Layanan translation gagal memproses permintaan."
            raise TranslationError(detail)
        detected = data.get("responseData", {}).get("detectedLanguage") or source
        return TranslationResult(request.source_text, translated, detected, target)

    def close(self):
        self.session.close()
