
"""Moduł treningu gramatyki Lingua AI."""

import copy
import json
import re
import unicodedata

from services.translator import (
    LinguaAIError,
    request_openai,
    validate_language,
    SUPPORTED_LANGUAGES,
)
from services.grammar_catalog import GRAMMAR_CATALOG

# ============================================================
# KONFIGURACJA
# ============================================================

GRAMMAR_LEVELS = ["A1-A2", "B1-B2", "C1-C2"]

GRAMMAR_EXERCISE_TYPES = {
    "Uzupełnianie zdań": "fill_blank",
    "Wybór poprawnej odpowiedzi": "multiple_choice",
}

GRAMMAR_TOPICS = [
    "Czasy gramatyczne",
    "Czasowniki",
    "Przedimki i rodzajniki",
    "Przyimki",
    "Szyk zdania",
    "Przymiotniki i przysłówki",
    "Tryby warunkowe",
    "Mowa zależna",
    "Strona bierna",
    "Gramatyka mieszana",
]

MAX_GRAMMAR_QUESTION_LENGTH = 1000
MAX_GRAMMAR_FIELD_LENGTH = 2000
MAX_GRAMMAR_EXERCISES = 10


# ============================================================
# WALIDACJA I FUNKCJE POMOCNICZE
# ============================================================

def _require_string(value, message):
    """Sprawdza, czy wartość jest niepustym tekstem."""
    if not isinstance(value, str) or not value.strip():
        raise LinguaAIError(message)

    return value.strip()


def normalize_language(target_language):
    """Sprawdza polską nazwę języka i zwraca nazwę angielską."""

    if not isinstance(target_language, str):
        raise LinguaAIError("Nazwa języka musi być tekstem.")

    target_language = target_language.strip()

    if target_language not in SUPPORTED_LANGUAGES:
        raise LinguaAIError("Wybrany język nie jest obsługiwany.")

    english_name = SUPPORTED_LANGUAGES[target_language]
    validate_language(english_name)

    return english_name


def validate_grammar_level(level):
    """Sprawdza poziom zaawansowania."""

    if not isinstance(level, str) or level not in GRAMMAR_LEVELS:
        raise LinguaAIError(
            "Wybierz poziom A1-A2, B1-B2 lub C1-C2."
        )

    return level


def validate_grammar_topic(topic):
    """Sprawdza temat gramatyczny."""

    if not isinstance(topic, str) or topic not in GRAMMAR_TOPICS:
        raise LinguaAIError(
            "Wybrany temat gramatyczny nie jest obsługiwany."
        )

    return topic


def validate_grammar_type(exercise_type):
    """Sprawdza rodzaj ćwiczenia."""

    if (
        not isinstance(exercise_type, str)
        or exercise_type not in GRAMMAR_EXERCISE_TYPES.values()
    ):
        raise LinguaAIError("Nieobsługiwany rodzaj ćwiczenia.")

    return exercise_type


def validate_grammar_answer(answer):
    """Sprawdza odpowiedź wpisaną przez użytkownika."""

    if not isinstance(answer, str):
        raise LinguaAIError("Odpowiedź musi być tekstem.")

    answer = answer.strip()

    if not answer:
        raise LinguaAIError(
            "Wpisz odpowiedź przed sprawdzeniem."
        )

    if len(answer) > MAX_GRAMMAR_FIELD_LENGTH:
        raise LinguaAIError("Odpowiedź jest zbyt długa.")

    return answer


def _normalize_comparison_text(value):
    """Normalizuje tekst do porównywania odpowiedzi i pytań."""

    value = unicodedata.normalize("NFKC", value)

    return re.sub(r"\s+", " ", value).strip().casefold()


def _validate_exercise_record(exercise, expected_type=None):
    """Sprawdza strukturę pojedynczego ćwiczenia."""

    if not isinstance(exercise, dict):
        raise LinguaAIError("Nieprawidłowe dane ćwiczenia.")

    required_fields = (
        "question",
        "answer",
        "explanation",
        "hint",
    )

    for field in required_fields:
        value = exercise.get(field)

        if not isinstance(value, str) or not value.strip():
            raise LinguaAIError(
                "Ćwiczenie zawiera brakujące lub nieprawidłowe dane."
            )

    if len(exercise["question"]) > MAX_GRAMMAR_QUESTION_LENGTH:
        raise LinguaAIError("Treść pytania jest zbyt długa.")

    if len(exercise["answer"]) > MAX_GRAMMAR_FIELD_LENGTH:
        raise LinguaAIError("Poprawna odpowiedź jest zbyt długa.")

    if len(exercise["explanation"]) > MAX_GRAMMAR_FIELD_LENGTH:
        raise LinguaAIError("Wyjaśnienie jest zbyt długie.")

    if len(exercise["hint"]) > MAX_GRAMMAR_FIELD_LENGTH:
        raise LinguaAIError("Podpowiedź jest zbyt długa.")

    exercise_type = exercise.get("type", expected_type)

    if expected_type is not None and exercise_type != expected_type:
        raise LinguaAIError("Nieprawidłowy rodzaj ćwiczenia.")

    if exercise_type == "fill_blank":

        if "_____" not in exercise["question"]:
            raise LinguaAIError(
                "Ćwiczenie z uzupełnianiem musi zawierać lukę _____."
            )

        options = exercise.get("options", [])

        if not isinstance(options, list) or options:
            raise LinguaAIError(
                "Ćwiczenie z uzupełnianiem nie powinno zawierać opcji."
            )

    elif exercise_type == "multiple_choice":

        options = exercise.get("options")

        if (
            not isinstance(options, list)
            or len(options) != 4
            or not all(
                isinstance(option, str) and option.strip()
                for option in options
            )
        ):
            raise LinguaAIError(
                "Ćwiczenie wyboru musi zawierać cztery odpowiedzi."
            )

        normalized_options = [
            _normalize_comparison_text(option)
            for option in options
        ]

        if len(set(normalized_options)) != 4:
            raise LinguaAIError(
                "Odpowiedzi w ćwiczeniu muszą być różne."
            )

        normalized_answer = _normalize_comparison_text(
            exercise["answer"]
        )

        if normalized_answer not in normalized_options:
            raise LinguaAIError(
                "Poprawna odpowiedź musi znajdować się na liście opcji."
            )

    else:
        raise LinguaAIError("Nieobsługiwany rodzaj ćwiczenia.")

    return exercise


# ============================================================
# GOTOWE ĆWICZENIA
# ============================================================

GRAMMAR_EXERCISES = GRAMMAR_CATALOG

# ============================================================
# KONTROLA SPÓJNOŚCI KATALOGU
# ============================================================

if set(GRAMMAR_EXERCISES) != set(SUPPORTED_LANGUAGES):
    raise RuntimeError(
        "Klucze GRAMMAR_EXERCISES muszą odpowiadać językom "
        "SUPPORTED_LANGUAGES."
    )


# ============================================================
# POBIERANIE GOTOWYCH ĆWICZEŃ
# ============================================================

def get_grammar_exercises(
    target_language,
    level=None,
    topic=None,
    exercise_type=None,
):
    """Pobiera gotowe ćwiczenia z opcjonalnymi filtrami."""

    normalize_language(target_language)

    if target_language not in GRAMMAR_EXERCISES:
        raise LinguaAIError(
            "Brak gotowych ćwiczeń dla wybranego języka."
        )

    if level is not None:
        validate_grammar_level(level)

    if topic is not None:
        validate_grammar_topic(topic)

    if exercise_type is not None:
        validate_grammar_type(exercise_type)

    result = []

    for exercise in GRAMMAR_EXERCISES[target_language]:

        if level is not None and exercise["level"] != level:
            continue

        if topic is not None and exercise["topic"] != topic:
            continue

        if (
            exercise_type is not None
            and exercise["type"] != exercise_type
        ):
            continue

        _validate_exercise_record(exercise)
        result.append(copy.deepcopy(exercise))

    return result


# ============================================================
# SPRAWDZANIE ODPOWIEDZI
# ============================================================

def check_grammar_answer(user_answer, exercise):
    """Sprawdza odpowiedź użytkownika."""

    answer = validate_grammar_answer(user_answer)

    _validate_exercise_record(exercise)

    correct_answer = exercise["answer"].strip()

    normalized_user = _normalize_comparison_text(answer)
    normalized_correct = _normalize_comparison_text(
        correct_answer
    )

    return {
        "is_correct": normalized_user == normalized_correct,
        "correct_answer": correct_answer,
        "explanation": exercise["explanation"].strip(),
    }


# ============================================================
# PODPOWIEDZI
# ============================================================

def get_grammar_hint(exercise):
    """Zwraca podpowiedź do ćwiczenia."""

    if not isinstance(exercise, dict):
        raise LinguaAIError("Nieprawidłowe dane ćwiczenia.")

    hint = exercise.get("hint")

    if not isinstance(hint, str) or not hint.strip():
        return (
            "Spróbuj przypomnieć sobie odpowiednią "
            "zasadę gramatyczną."
        )

    return hint.strip()


# ============================================================
# GENEROWANIE ĆWICZEŃ PRZEZ AI
# ============================================================

def generate_grammar_exercises(
    target_language,
    level,
    topic,
    exercise_type,
    profile_id: int,
    count=5,
):
    """Generuje nowe ćwiczenia gramatyczne przez AI."""

    english_language = normalize_language(target_language)

    validate_grammar_level(level)
    validate_grammar_topic(topic)
    validate_grammar_type(exercise_type)

    if (
        not isinstance(count, int)
        or isinstance(count, bool)
        or not 1 <= count <= MAX_GRAMMAR_EXERCISES
    ):
        raise LinguaAIError(
            f"Liczba ćwiczeń musi wynosić od 1 do "
            f"{MAX_GRAMMAR_EXERCISES}."
        )

    type_description = (
        "uzupełnianie brakującego fragmentu zdania"
        if exercise_type == "fill_blank"
        else "wybór jednej poprawnej odpowiedzi spośród czterech opcji"
    )

    system_prompt = """
Jesteś doświadczonym nauczycielem języków obcych.

Tworzysz poprawne merytorycznie ćwiczenia gramatyczne.
Wszystkie wyjaśnienia i podpowiedzi piszesz po polsku.

Zwracaj wyłącznie poprawny JSON. Bez Markdown.

Wymagany format:
{
  "exercises": [
    {
      "question": "Treść zadania w języku docelowym",
      "options": [],
      "answer": "Poprawna odpowiedź",
      "explanation": "Wyjaśnienie po polsku",
      "hint": "Podpowiedź po polsku"
    }
  ]
}

Dla multiple_choice pole options musi zawierać
dokładnie cztery różne odpowiedzi.
Pole answer musi być jedną z nich.

Dla fill_blank pole options musi być pustą listą.
W pytaniu zaznacz lukę za pomocą _____.

Nie umieszczaj odpowiedzi w treści pytania.
Każde ćwiczenie musi być inne, jednoznaczne i poprawne.
"""

    user_prompt = f"""
Przygotuj dokładnie {count} różnych ćwiczeń gramatycznych.

Język docelowy: {english_language}
Poziom: {level}
Temat: {topic}
Rodzaj ćwiczenia: {type_description}

Dostosuj trudność do poziomu.
Nie powtarzaj pytań ani konstrukcji.
Zadbaj o poprawność gramatyczną.
Wyjaśnienia i podpowiedzi napisz po polsku.
Każde ćwiczenie musi mieć jedną jednoznaczną odpowiedź.
"""

    response = request_openai(
        [
            {
                "role": "system",
                "content": system_prompt,
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ],
        profile_id=profile_id,
        temperature=0.4,
    )

    try:
        if not isinstance(response, str):
            raise ValueError("Odpowiedź AI nie jest tekstem.")

        cleaned_response = response.strip()

        if cleaned_response.startswith("```"):
            cleaned_response = re.sub(
                r"^```(?:json)?\s*",
                "",
                cleaned_response,
            )

            cleaned_response = re.sub(
                r"\s*```$",
                "",
                cleaned_response,
            )

        data = json.loads(cleaned_response)

        if not isinstance(data, dict):
            raise ValueError("Odpowiedź AI nie jest obiektem JSON.")

        exercises = data.get("exercises")

        if not isinstance(exercises, list):
            raise ValueError("Brak listy ćwiczeń.")

        validated_exercises = []
        seen_questions = set()

        for raw_exercise in exercises:

            if not isinstance(raw_exercise, dict):
                continue

            question = raw_exercise.get("question")
            answer = raw_exercise.get("answer")
            explanation = raw_exercise.get("explanation")
            hint = raw_exercise.get("hint")
            options = raw_exercise.get("options", [])

            if not all(
                isinstance(value, str) and value.strip()
                for value in (
                    question,
                    answer,
                    explanation,
                    hint,
                )
            ):
                continue

            question = question.strip()
            answer = answer.strip()
            explanation = explanation.strip()
            hint = hint.strip()

            if len(question) > MAX_GRAMMAR_QUESTION_LENGTH:
                continue

            if len(answer) > MAX_GRAMMAR_FIELD_LENGTH:
                continue

            if len(explanation) > MAX_GRAMMAR_FIELD_LENGTH:
                continue

            if len(hint) > MAX_GRAMMAR_FIELD_LENGTH:
                continue

            normalized_question = _normalize_comparison_text(
                question
            )

            if (
                not normalized_question
                or normalized_question in seen_questions
            ):
                continue

            candidate = {
                "id": f"ai_{len(validated_exercises) + 1}",
                "level": level,
                "topic": topic,
                "type": exercise_type,
                "question": question,
                "options": options,
                "answer": answer,
                "explanation": explanation,
                "hint": hint,
            }

            try:
                _validate_exercise_record(
                    candidate,
                    expected_type=exercise_type,
                )

            except LinguaAIError:
                continue

            seen_questions.add(normalized_question)
            validated_exercises.append(candidate)

            if len(validated_exercises) == count:
                break

        if len(validated_exercises) != count:
            raise ValueError(
                f"AI zwróciło tylko {len(validated_exercises)} "
                f"z {count} wymaganych, unikalnych i poprawnych "
                "strukturalnie ćwiczeń."
            )

        return validated_exercises

    except (
        json.JSONDecodeError,
        AttributeError,
        TypeError,
        ValueError,
    ) as error:

        raise LinguaAIError(
            "Nie udało się poprawnie przygotować wymaganej "
            "liczby ćwiczeń przez AI. Spróbuj ponownie."
        ) from error


