from deep_translator import GoogleTranslator

def translate_to_english(text: str) -> str:
    """Translate any language → English (stable & accurate)"""

    try:
        return GoogleTranslator(
            source='auto',   # auto-detect language
            target='en'
        ).translate(text)

    except Exception as e:
        print("[Translation Error]", e)
        return text   # Safe fallback