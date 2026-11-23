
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


def get_client():
    """Tworzy klienta OpenAI."""
    settings = get_settings()

    return OpenAI(
        api_key=settings["openai_api_key"]
    )


def translate_text(text: str, target_language: str = "English") -> str:
    """Tłumaczy tekst polski na wybrany język."""

    if not text or not text.strip():
        raise ValueError("Tekst do tłumaczenia nie może być pusty.")

    if target_language not in SUPPORTED_LANGUAGES.values():
        raise ValueError("Wybrany język docelowy nie jest obsługiwany.")

    client = get_client()

    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0.3,
        messages=[
            {
                "role": "system",
                "content": (
                    "Jesteś profesjonalnym tłumaczem. "
                    f"Tłumacz tekst z języka polskiego na {target_language}. "
                    "Używaj naturalnego, współczesnego języka. "
                    "Zachowuj znaczenie, ton i intencję oryginału. "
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
        raise RuntimeError("Nie udało się wygenerować tłumaczenia.")

    return result.strip()


def correct_text(text: str, target_language: str = "English") -> str:
    """
    Poprawia tekst w wybranym języku obcym.
    Zwraca poprawioną wersję oraz wyjaśnienie błędów.
    """

    if not text or not text.strip():
        raise ValueError("Tekst do korekty nie może być pusty.")

    if target_language not in SUPPORTED_LANGUAGES.values():
        raise ValueError("Wybrany język nie jest obsługiwany.")

    client = get_client()

    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0.2,
        messages=[
            {
                "role": "system",
                "content": (
                    f"Jesteś profesjonalnym nauczycielem języka {target_language}. "
                    "Sprawdzasz teksty napisane przez osoby uczące się tego języka. "
                    "Popraw błędy gramatyczne, ortograficzne, interpunkcyjne "
                    "oraz nienaturalne sformułowania. "
                    "Zachowaj pierwotne znaczenie i styl autora. "
                    "Nie zmieniaj poprawnych zdań bez potrzeby. "
                    "Odpowiedz po polsku, używając dokładnie następującej struktury:\n\n"
                    "POPRAWIONY TEKST:\n"
                    "[pełny poprawiony tekst]\n\n"
                    "WYJAŚNIENIE BŁĘDÓW:\n"
                    "[wypunktuj błędy i wyjaśnij po polsku, dlaczego zostały poprawione]\n\n"
                    "Jeśli tekst nie zawiera błędów, poinformuj o tym "
                    "i zaproponuj ewentualnie bardziej naturalne sformułowania."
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
        raise RuntimeError("Nie udało się wygenerować korekty tekstu.")

    return result.strip()

