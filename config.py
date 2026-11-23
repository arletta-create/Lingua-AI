
import os
from dotenv import load_dotenv

load_dotenv()


def get_settings():
    api_key = os.getenv("OPENAI_API_KEY", "").strip()

    if not api_key:
        raise ValueError(
            "Brakuje klucza OPENAI_API_KEY. "
            "Dodaj go do pliku .env."
        )

    return {
        "openai_api_key": api_key
    }
