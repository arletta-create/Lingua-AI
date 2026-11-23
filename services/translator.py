
from openai import OpenAI
from config import get_settings


MODEL_NAME = "gpt-4o"


def translate_text(text: str) -> str:

    if not text or not text.strip():
        raise ValueError("Tekst do tłumaczenia nie może być pusty.")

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
                    "Jesteś profesjonalnym tłumaczem "
                    "języka polskiego na angielski. "
                    "Tłumacz wiernie znaczenie, ale używaj "
                    "naturalnego, współczesnego angielskiego. "
                    "Zachowuj ton i intencję oryginału. "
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
