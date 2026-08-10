from deep_translator import GoogleTranslator
from deep_translator.exceptions import (
    TranslationNotFound,
    LanguageNotSupportedException,
    RequestError,
    TooManyRequests,
    NotValidPayload,
)
from ..models.translation_model import TranslationRequest, TranslationResult


class TranslationError(Exception):
    pass


class TranslatorService:
    """Translation provider using deep-translator (Google Translate engine)."""

    def __init__(self):
        pass

    def translate(self, request: TranslationRequest) -> TranslationResult:
        text = request.source_text.strip()
        if not text:
            raise TranslationError("Teks input masih kosong.")

        source = request.source_code if request.source_code != "auto" else "auto"
        target = request.target_code

        if source == target and source != "auto":
            return TranslationResult(text, text, source, target)

        try:
            translator = GoogleTranslator(source=source, target=target)
            translated = translator.translate(text)
        except LanguageNotSupportedException:
            raise TranslationError("Bahasa tidak didukung. Silakan pilih bahasa yang berbeda.")
        except NotValidPayload:
            raise TranslationError("Teks input tidak valid untuk diterjemahkan.")
        except TooManyRequests:
            raise TranslationError("Terlalu banyak permintaan. Silakan coba lagi nanti.")
        except RequestError:
            raise TranslationError("Tidak dapat terhubung ke layanan translation. Periksa koneksi internet.")
        except TranslationNotFound:
            raise TranslationError("Terjemahan tidak ditemukan untuk teks ini.")
        except Exception as exc:
            raise TranslationError(f"Terjadi kesalahan translation: {exc}")

        if not translated:
            raise TranslationError("Layanan translation mengembalikan hasil kosong.")

        detected = source
        return TranslationResult(text, translated, detected, target)

    def close(self):
        pass
