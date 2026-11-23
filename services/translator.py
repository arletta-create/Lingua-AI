
from openai import OpenAI
from config import get_settings


MODEL_NAME = "gpt-4o"


SUPPORTED_LANGUAGES = {
    "Angielski": "English",
    "Niemiecki": "German",
    "Hiszpański": "Spanish",
    "Francuski": "French",
    "Włoski": "Italian"
}


def translate_text(text: str, target_language: str = "English") -> str:

    if not text or not text.strip():
        raise ValueError("Tekst do tłumaczenia nie może być pusty.")

    if target_language not in SUPPORTED_LANGUAGES.values():
        raise ValueError("Wybrany język docelowy nie jest obsługiwany.")

    settings = get_settings()

    client = OpenAI(
        api_key=settings["openai_api_key"]
    )

    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0.3,
        messages=[
            {
                "role": "system",
                "content": (
                    "Jesteś profesjonalnym tłumaczem. "
                    f"Tłumacz tekst z języka polskiego na {target_language}. "
                    "Tłumacz wiernie znaczenie, ale używaj "
                    "naturalnego, współczesnego języka. "
                    "Zachowuj ton i intencję oryginału. "
                    "Uwzględniaj poprawną gramatykę, "
                    "ortografię i naturalne zwroty. "
                    "Nie dodawaj komentarzy ani wyjaśnień. "
                    "Zwróć wyłącznie gotowe tłumaczenie."
                )
            },
            {
                "role": "user",
                "content": text
            }
        ]
    )

    result = response.choices[0].message.content

    if not result or not result.strip():
        raise RuntimeError(
            "Nie udało się wygenerować tłumaczenia."
        )

    return result.strip()
