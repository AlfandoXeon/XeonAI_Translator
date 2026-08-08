from dataclasses import dataclass

@dataclass
class TranslationRequest:
    source_text: str
    source_code: str
    target_code: str

@dataclass
class TranslationResult:
    source_text: str
    translated_text: str
    source_code: str
    target_code: str
