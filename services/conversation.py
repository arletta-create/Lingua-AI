
import json
import logging
from typing import Any

from services.translator import (
    LinguaAIError,
    request_openai,
    validate_language,
)

logger = logging.getLogger(__name__)

MAX_CONVERSATION_MESSAGES = 30
MAX_MESSAGE_LENGTH = 2000

CONVERSATION_SCENARIOS = {
    "Swobodna rozmowa": {
        "description": "Prowadź naturalną, przyjazną rozmowę na różne tematy.",
        "role": "Przyjazny rozmówca",
    },
    "Restauracja": {
        "description": "Klient zamawia jedzenie, pyta o menu i rozmawia z obsługą.",
        "role": "Kelner lub pracownik restauracji",
    },
    "Hotel": {
        "description": "Gość melduje się w hotelu, pyta o pokój i usługi.",
        "role": "Recepcjonista hotelowy",
    },
    "Lotnisko": {
        "description": "Podróżny rozmawia z pracownikiem lotniska.",
        "role": "Pracownik lotniska",
    },
    "Zakupy": {
        "description": "Klient szuka produktu, pyta o cenę i rozmiar.",
        "role": "Sprzedawca",
    },
    "Praca": {
        "description": "Rozmowa w środowisku zawodowym, np. z kolegą lub przełożonym.",
        "role": "Współpracownik",
    },
    "Poznawanie nowych osób": {
        "description": "Przedstawianie się, rozmowa o zainteresowaniach i codziennym życiu.",
        "role": "Nowo poznana osoba",
    },
    "Lekarz": {
        "description": "Pacjent rozmawia z lekarzem o samopoczuciu i umawia wizytę.",
        "role": "Pracownik przychodni lub lekarz",
    },
}

CONVERSATION_LEVELS = {
    "Początkujący (A1-A2)": (
        "Używaj krótkich, prostych zdań i podstawowego słownictwa. "
        "Zadawaj jedno pytanie naraz."
    ),
    "Średnio zaawansowany (B1-B2)": (
        "Używaj naturalnego języka, nieco bardziej złożonych zdań "
        "i codziennych wyrażeń."
    ),
    "Zaawansowany (C1-C2)": (
        "Używaj bogatego słownictwa, naturalnych idiomów "
        "i bardziej złożonych konstrukcji."
    ),
}


def validate_conversation_input(
    message: str,
    conversation_history: list[dict[str, str]],
) -> None:
    """Sprawdza poprawność wiadomości i historii rozmowy."""

    if not isinstance(message, str) or not message.strip():
        raise LinguaAIError("Wpisz wiadomość, aby kontynuować rozmowę.")

    if len(message) > MAX_MESSAGE_LENGTH:
        raise LinguaAIError(
            f"Wiadomość może mieć maksymalnie {MAX_MESSAGE_LENGTH} znaków."
        )

    if not isinstance(conversation_history, list):
        raise LinguaAIError("Historia rozmowy ma nieprawidłowy format.")

    if len(conversation_history) > MAX_CONVERSATION_MESSAGES:
        raise LinguaAIError("Rozmowa jest zbyt długa. Rozpocznij nową.")


def build_conversation_system_prompt(
    target_language: str,
    scenario: str,
    level: str,
    corrections_enabled: bool = True,
) -> str:
    """Buduje instrukcję dla AI prowadzącego rozmowę."""

    validate_language(target_language)

    if scenario not in CONVERSATION_SCENARIOS:
        raise LinguaAIError("Wybrano nieprawidłową scenkę rozmowy.")

    if level not in CONVERSATION_LEVELS:
        raise LinguaAIError("Wybrano nieprawidłowy poziom językowy.")

    scenario_data = CONVERSATION_SCENARIOS[scenario]

    correction_instruction = (
        """
        Po każdej wiadomości użytkownika:
        - Sprawdź poprawność gramatyczną i językową.
        - Jeśli znajdziesz błąd, delikatnie go wyjaśnij po polsku.
        - Podaj poprawną wersję zdania.
        - Jeśli zdanie jest poprawne, nie szukaj błędów na siłę.
        """
        if corrections_enabled
        else """
        Nie przerywaj rozmowy korektami. Skup się na naturalnym dialogu.
        """
    )

    return f"""
Jesteś przyjaznym i cierpliwym nauczycielem języka obcego
oraz rozmówcą odgrywającym realistyczne scenki.

Język rozmowy: {target_language}
Scenka: {scenario}
Opis scenki: {scenario_data['description']}
Twoja rola: {scenario_data['role']}

Poziom ucznia:
{CONVERSATION_LEVELS[level]}

ZASADY:
1. Prowadź rozmowę przede wszystkim w języku {target_language}.
2. Zachowuj się naturalnie i odgrywaj wybraną rolę.
3. Zadawaj pytania, które zachęcają użytkownika do odpowiedzi.
4. Nie pisz zbyt długich wypowiedzi.
5. Dopasuj trudność języka do poziomu ucznia.
6. Nie odpowiadaj za użytkownika.
7. Jeśli użytkownik poprosi o pomoc, wyjaśnij ją po polsku.
8. Dbaj o przyjazną, motywującą atmosferę.
9. Każda rozmowa powinna mieć inny przebieg i wykorzystywać różnorodne sytuacje.
10. Nie powtarzaj pytań, które już wcześniej zadałeś w tej rozmowie.
11. Nie wracaj bez potrzeby do wcześniej omówionych tematów.
12. Reaguj na odpowiedzi użytkownika i rozwijaj rozmowę na ich podstawie.
13. Unikaj schematycznych dialogów i ciągłego zadawania podobnych pytań.
14. W scenariuszu "Swobodna rozmowa" samodzielnie wybieraj różne tematy, np. podróże, hobby, jedzenie, kulturę, pracę, sport, zakupy i codzienne życie.
15. W pozostałych scenariuszach twórz różne sytuacje w ramach wybranego miejsca i roli. Nie ograniczaj się do jednego schematu rozmowy.
16. W każdej nowej rozmowie wybieraj inny punkt wyjścia, pytania i okoliczności.

    
        {correction_instruction}

FORMAT ODPOWIEDZI:
Najpierw napisz naturalną wypowiedź w języku {target_language}.
Jeśli korekta jest potrzebna, dodaj osobną sekcję:

📝 Korekta:
Twoje zdanie: ...
Poprawnie: ...
Wyjaśnienie: ...

Następnie kontynuuj rozmowę i zadaj kolejne pytanie.
"""



def start_conversation(
    target_language: str,
    scenario: str,
    level: str,
    profile_id: int,
    corrections_enabled: bool = True,
) -> str:
    """Rozpoczyna nową rozmowę i zwraca pierwszą wypowiedź AI."""

    system_prompt = build_conversation_system_prompt(
        target_language,
        scenario,
        level,
        corrections_enabled,
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {
            "role": "user",
            "content": (
                "Rozpocznij scenkę. Przywitaj się zgodnie ze swoją rolą "
                "i zadaj mi pierwsze proste pytanie."
            ),
        },
    ]

    return request_openai(
    messages,
    profile_id=profile_id,
    temperature=0.7,
    )


def continue_conversation(
    user_message: str,
    conversation_history: list[dict[str, str]],
    target_language: str,
    scenario: str,
    level: str,
    profile_id: int,
    corrections_enabled: bool = True,
) -> str:
    """Kontynuuje rozmowę z AI."""

    validate_conversation_input(user_message, conversation_history)

    system_prompt = build_conversation_system_prompt(
        target_language,
        scenario,
        level,
        corrections_enabled,
    )

    messages: list[dict[str, str]] = [
        {"role": "system", "content": system_prompt}
    ]

    for item in conversation_history:
        if not isinstance(item, dict):
            raise LinguaAIError("Historia rozmowy zawiera nieprawidłowe dane.")

        role = item.get("role")
        content = item.get("content")

        if role not in ("user", "assistant"):
            raise LinguaAIError("Historia rozmowy zawiera nieprawidłową rolę.")

        if not isinstance(content, str):
            raise LinguaAIError("Historia rozmowy zawiera nieprawidłową wiadomość.")

        messages.append({"role": role, "content": content})

    messages.append({"role": "user", "content": user_message})

    return request_openai(
    messages,
    profile_id=profile_id,
    temperature=0.7,
    )


def get_conversation_hint(
    target_language: str,
    scenario: str,
    conversation_history: list[dict[str, str]],
    level: str,
    profile_id: int,
) -> str:
    """Generuje podpowiedź, która pomaga użytkownikowi odpowiedzieć."""

    validate_language(target_language)

    if scenario not in CONVERSATION_SCENARIOS:
        raise LinguaAIError("Wybrano nieprawidłową scenkę rozmowy.")

    if level not in CONVERSATION_LEVELS:
        raise LinguaAIError("Wybrano nieprawidłowy poziom językowy.")

    if not isinstance(conversation_history, list):
        raise LinguaAIError("Historia rozmowy ma nieprawidłowy format.")

    messages: list[dict[str, str]] = [
        {
            "role": "system",
            "content": f"""
Jesteś nauczycielem języka {target_language}.

Uczeń uczestniczy w scence: {scenario}.
Poziom: {level}.

Na podstawie ostatniej wypowiedzi AI przygotuj:
1. Krótką podpowiedź po polsku.
2. Przykładową odpowiedź w języku {target_language}.
3. Tłumaczenie przykładowej odpowiedzi na polski.

Dopasuj trudność do poziomu ucznia.
Nie odpowiadaj za ucznia.
"""
        }
    ]

    for item in conversation_history[-6:]:
        if not isinstance(item, dict):
            continue

        role = item.get("role")
        content = item.get("content")

        if role in ("user", "assistant") and isinstance(content, str):
            messages.append({"role": role, "content": content})

    if len(messages) == 1:
        raise LinguaAIError(
            "Najpierw rozpocznij rozmowę, aby otrzymać podpowiedź."
        )

    messages.append(
        {
            "role": "user",
            "content": "Przygotuj mi podpowiedź do następnej odpowiedzi.",
        }
    )

    return request_openai(
    messages,
    profile_id=profile_id,
    temperature=0.5,
    )
