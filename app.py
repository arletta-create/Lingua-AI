
import logging
import random
from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
from openai import OpenAI, AuthenticationError
from datetime import datetime
from services.challenges import get_or_create_daily_challenge

from services.history import (
    initialize_database,
    save_learning_activity,
    save_difficult_word,
    get_learning_history,
    get_learning_statistics,
    get_learning_statistics_by_type,
    get_learning_progress,
    get_difficult_words,
    get_learning_goals,
    save_learning_goals,
    get_daily_learning_progress,
    complete_daily_challenge,
)

from services.profiles import (
    initialize_profiles_database,
    get_profiles,
    create_profile,
    get_profile,
)

import streamlit as st
import streamlit.components.v1 as components

from services.translator import (
    translate_text,
    correct_text,
    naturalize_text,
    explain_language,
    SUPPORTED_LANGUAGES,
    SUPPORTED_STYLES,
    EXPLANATION_TYPES,
    LinguaAIError,
    MAX_TEXT_LENGTH,
)

from services.speech import (
    get_speech_player_html,
    MAX_SPEECH_TEXT_LENGTH,
)

from services.vocabulary import (
    generate_vocabulary_set,
    DEFAULT_WORD_COUNT,
    MIN_WORD_COUNT,
    MAX_WORD_COUNT,
)

from services.conversation import (
    CONVERSATION_SCENARIOS,
    CONVERSATION_LEVELS,
    MAX_CONVERSATION_MESSAGES,
    start_conversation,
    continue_conversation,
    get_conversation_hint,
)

from services.grammar import (
    GRAMMAR_LEVELS,
    GRAMMAR_TOPICS,
    GRAMMAR_EXERCISE_TYPES,
    get_grammar_exercises,
    check_grammar_answer,
    get_grammar_hint,
    generate_grammar_exercises,
)


# ============================================================
# KONFIGURACJA LOGOWANIA
# ============================================================

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "lingua_ai.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)

logger = logging.getLogger(__name__)


# ============================================================
# GOTOWE ZESTAWY SŁOWNICTWA
# ============================================================

READY_VOCABULARY = {
    "Podstawowe słówka": [
        ("dom", "house", "Haus", "casa", "maison", "casa"),
        ("woda", "water", "Wasser", "agua", "eau", "acqua"),
        ("jedzenie", "food", "Essen", "comida", "nourriture", "cibo"),
        ("dzień", "day", "Tag", "día", "jour", "giorno"),
        ("przyjaciel", "friend", "Freund", "amigo", "ami", "amico"),
    ],
    "Podróże": [
        ("lotnisko", "airport", "Flughafen", "aeropuerto", "aéroport", "aeroporto"),
        ("hotel", "hotel", "Hotel", "hotel", "hôtel", "hotel"),
        ("bilet", "ticket", "Fahrkarte", "billete", "billet", "biglietto"),
        ("pociąg", "train", "Zug", "tren", "train", "treno"),
        ("walizka", "suitcase", "Koffer", "maleta", "valise", "valigia"),
    ],
    "Jedzenie": [
        ("chleb", "bread", "Brot", "pan", "pain", "pane"),
        ("mleko", "milk", "Milch", "leche", "lait", "latte"),
        ("jabłko", "apple", "Apfel", "manzana", "pomme", "mela"),
        ("ser", "cheese", "Käse", "queso", "fromage", "formaggio"),
        ("kawa", "coffee", "Kaffee", "café", "café", "caffè"),
    ],
    "Praca": [
        ("biuro", "office", "Büro", "oficina", "bureau", "ufficio"),
        ("spotkanie", "meeting", "Besprechung", "reunión", "réunion", "riunione"),
        ("komputer", "computer", "Computer", "ordenador", "ordinateur", "computer"),
        ("dokument", "document", "Dokument", "documento", "document", "documento"),
        ("kalendarz", "calendar", "Kalender", "calendario", "calendrier", "calendario"),
    ],
    "Zakupy": [
        ("sklep", "shop", "Geschäft", "tienda", "magasin", "negozio"),
        ("cena", "price", "Preis", "precio", "prix", "prezzo"),
        ("pieniądze", "money", "Geld", "dinero", "argent", "denaro"),
        ("karta", "card", "Karte", "tarjeta", "carte", "carta"),
        ("torba", "bag", "Tasche", "bolsa", "sac", "borsa"),
    ],
    "Życie codzienne": [
        ("rano", "morning", "Morgen", "mañana", "matin", "mattina"),
        ("wieczór", "evening", "Abend", "tarde", "soir", "sera"),
        ("śniadanie", "breakfast", "Frühstück", "desayuno", "petit-déjeuner", "colazione"),
        ("rodzina", "family", "Familie", "familia", "famille", "famiglia"),
        ("praca", "work", "Arbeit", "trabajo", "travail", "lavoro"),
    ],
}

LANGUAGE_INDEX = {
    "English": 1,
    "German": 2,
    "Spanish": 3,
    "French": 4,
    "Italian": 5,
}


def get_ready_vocabulary(category, target_language):
    language_index = LANGUAGE_INDEX[target_language]
    return [
        {
            "word": item[language_index],
            "translation": item[0],
            "example": "",
            "example_translation": "",
        }
        for item in READY_VOCABULARY[category]
    ]


# ============================================================
# FUNKCJE POMOCNICZE TRENINGU SŁOWNICTWA
# ============================================================

def initialize_vocabulary_state():
    defaults = {
        "vocabulary_words": [],
        "vocabulary_index": 0,
        "vocabulary_source": None,
        "vocabulary_category": None,
        "vocabulary_language": None,
        "vocabulary_topic": None,
        "vocabulary_quiz_score": 0,
        "vocabulary_quiz_index": 0,
        "vocabulary_quiz_finished": False,
        "vocabulary_quiz_wrong": [],
        "vocabulary_quiz_current": None,
        "vocabulary_quiz_feedback": None,
        "vocabulary_training_type": None,
        "vocabulary_difficult_words": [],
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_vocabulary_training(words, source, category, language, topic=None):
    from datetime import datetime, timezone

    st.session_state["vocabulary_started_at"] = (
        datetime.now(timezone.utc).isoformat()
    )
    st.session_state["vocabulary_history_saved"] = False
    st.session_state["vocabulary_words"] = words
    st.session_state["vocabulary_index"] = 0
    st.session_state["vocabulary_source"] = source
    st.session_state["vocabulary_category"] = category
    st.session_state["vocabulary_language"] = language
    st.session_state["vocabulary_topic"] = topic
    st.session_state["vocabulary_quiz_score"] = 0
    st.session_state["vocabulary_quiz_index"] = 0
    st.session_state["vocabulary_quiz_finished"] = False
    st.session_state["vocabulary_quiz_wrong"] = []
    st.session_state["vocabulary_quiz_current"] = None
    st.session_state["vocabulary_quiz_feedback"] = None
    st.session_state["vocabulary_training_type"] = None
    st.session_state["show_vocabulary_translation"] = False
    st.session_state.pop("vocabulary_speech_html", None)
    st.session_state.pop("vocabulary_speech_word", None)


def get_quiz_options(correct_word, vocabulary_words, target_language):
    correct_answer = correct_word["translation"]
    candidates = []

    for word in vocabulary_words:
        translation = word["translation"]
        if translation.casefold() != correct_answer.casefold():
            candidates.append(translation)

    for category in READY_VOCABULARY:
        for word in get_ready_vocabulary(category, target_language):
            translation = word["translation"]
            if translation.casefold() != correct_answer.casefold():
                candidates.append(translation)

    unique_candidates = list({
        item.casefold(): item for item in candidates
    }.values())

    if len(unique_candidates) < 3:
        raise LinguaAIError(
            "Nie udało się przygotować czterech różnych odpowiedzi."
        )

    random.shuffle(unique_candidates)
    options = unique_candidates[:3] + [correct_answer]
    random.shuffle(options)
    return options


def prepare_quiz_question(target_language):
    words = st.session_state["vocabulary_words"]
    index = st.session_state["vocabulary_quiz_index"]

    if index >= len(words):
        st.session_state["vocabulary_quiz_finished"] = True
        return

    correct_word = words[index]

    st.session_state["vocabulary_quiz_current"] = {
        "word": correct_word["word"],
        "correct": correct_word["translation"],
        "options": get_quiz_options(
            correct_word,
            words,
            target_language,
        ),
    }

    st.session_state["vocabulary_quiz_feedback"] = None


def answer_quiz(answer):
    question = st.session_state["vocabulary_quiz_current"]

    if not question or st.session_state["vocabulary_quiz_feedback"] is not None:
        return

    index = st.session_state["vocabulary_quiz_index"]
    correct = answer == question["correct"]

    if correct:
        st.session_state["vocabulary_quiz_score"] += 1
        feedback = "correct"
    else:
        feedback = "wrong"
        wrong_word = st.session_state["vocabulary_words"][index]
        wrong_words = st.session_state["vocabulary_quiz_wrong"]

        if wrong_word not in wrong_words:
            wrong_words.append(wrong_word)

    st.session_state["vocabulary_quiz_feedback"] = {
        "status": feedback,
        "answer": answer,
        "correct": question["correct"],
    }


# ============================================================
# FUNKCJE POMOCNICZE TRENINGU GRAMATYKI V9
# ============================================================

def initialize_grammar_state():

    defaults = {
        "grammar_exercises": [],
        "grammar_index": 0,
        "grammar_score": 0,
        "grammar_answered": 0,
        "grammar_feedback": None,
        "grammar_wrong": [],
        "grammar_language": None,
        "grammar_level": None,
        "grammar_topic": None,
        "grammar_type": None,
        "grammar_source": None,
        "grammar_started_at": None,
        "grammar_history_saved": False,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_grammar_training(
    exercises,
    language,
    level,
    topic,
    exercise_type,
    source,
):
    st.session_state["grammar_exercises"] = exercises
    st.session_state["grammar_index"] = 0
    st.session_state["grammar_score"] = 0
    st.session_state["grammar_answered"] = 0
    st.session_state["grammar_feedback"] = None
    st.session_state["grammar_wrong"] = []
    st.session_state["grammar_language"] = language
    st.session_state["grammar_level"] = level
    st.session_state["grammar_topic"] = topic
    st.session_state["grammar_type"] = exercise_type
    st.session_state["grammar_source"] = source

    from datetime import datetime, timezone

    st.session_state["grammar_started_at"] = (
    datetime.now(timezone.utc).isoformat()
    )
    st.session_state["grammar_history_saved"] = False


def end_grammar_training():
    """Kończy bieżący trening gramatyki i czyści jego stan."""

    st.session_state["grammar_exercises"] = []
    st.session_state["grammar_index"] = 0
    st.session_state["grammar_score"] = 0
    st.session_state["grammar_answered"] = 0
    st.session_state["grammar_feedback"] = None
    st.session_state["grammar_wrong"] = []
    st.session_state["grammar_language"] = None
    st.session_state["grammar_level"] = None
    st.session_state["grammar_topic"] = None
    st.session_state["grammar_type"] = None
    st.session_state["grammar_source"] = None
    st.session_state["grammar_current_hint"] = None


def submit_grammar_answer(user_answer):
    exercises = st.session_state["grammar_exercises"]
    index = st.session_state["grammar_index"]

    if index >= len(exercises):
        return

    exercise = exercises[index]

    result = check_grammar_answer(
        user_answer,
        exercise,
    )

    st.session_state["grammar_answered"] += 1

    if result["is_correct"]:
        st.session_state["grammar_score"] += 1
    else:
        st.session_state["grammar_wrong"].append({
            "question": exercise["question"],
            "user_answer": user_answer,
            "correct_answer": result["correct_answer"],
            "explanation": result["explanation"],
        })

    st.session_state["grammar_feedback"] = result


# ============================================================
# KONFIGURACJA STRONY
# ============================================================


st.set_page_config(
    page_title="Lingua AI",
    page_icon="🌍",
    layout="wide",
)

# Wczytywanie stylów aplikacji
def load_css():
    css_path = Path(__file__).parent / "assets" / "style.css"

    if css_path.exists():
        with open(css_path, encoding="utf-8") as file:
            st.markdown(
                f"<style>{file.read()}</style>",
                unsafe_allow_html=True,
            )


load_css()

initialize_profiles_database()
initialize_database()


profiles = get_profiles()

if not profiles:
    st.error("Nie znaleziono żadnego profilu użytkownika.")
    st.stop()

profile_options = {
    profile["display_name"]: profile["id"]
    for profile in profiles
}

if (
    "active_profile_id" not in st.session_state
    or st.session_state["active_profile_id"]
    not in profile_options.values()
):
    st.session_state["active_profile_id"] = profiles[0]["id"]

active_profile_name = next(
    profile["display_name"]
    for profile in profiles
    if profile["id"] == st.session_state["active_profile_id"]
)

selected_profile_name = st.sidebar.selectbox(
    "👤 Aktywny profil",
    options=list(profile_options.keys()),
    index=list(profile_options.keys()).index(active_profile_name),
)

st.session_state["active_profile_id"] = profile_options[
    selected_profile_name
]

active_profile_id = st.session_state["active_profile_id"]

st.divider()

with st.expander("➕ Utwórz nowy profil"):
    new_profile_name = st.text_input(
        "Nazwa nowego profilu",
        max_chars=50,
        key="new_profile_name",
    )

    if st.button("Utwórz profil"):
        try:
            new_profile_id = create_profile(new_profile_name)

            st.session_state["active_profile_id"] = new_profile_id

            st.success(
                f"Profil „{new_profile_name.strip()}” został utworzony."
            )

            st.rerun()

        except ValueError as error:
            st.error(str(error))

st.divider()

if "openai_api_key" not in st.session_state:

    st.subheader("🔐 Logowanie do OpenAI")

    st.write(
        "Wprowadź swój klucz OpenAI API. "
        "Klucz będzie przechowywany wyłącznie w bieżącej sesji "
        "i nie zostanie zapisany w bazie danych."
    )

    with st.form("api_login_form"):
        api_key_input = st.text_input(
            "Twój klucz OpenAI API",
            type="password",
            placeholder="sk-...",
        )

        login_submitted = st.form_submit_button(
            "Zaloguj się"
        )

    if login_submitted:

        if not api_key_input.strip():
            st.error("Wprowadź klucz API.")

        else:
            try:
                client = OpenAI(
                    api_key=api_key_input.strip(),
                    timeout=30.0,
                    max_retries=2,
                )

                client.models.list()

                st.session_state["openai_api_key"] = (
                    api_key_input.strip()
                )

                st.success(
                    "Połączenie z OpenAI zostało zweryfikowane."
                )

                st.rerun()

            except AuthenticationError:
                st.error(
                    "Klucz API jest nieprawidłowy. "
                    "Sprawdź go i spróbuj ponownie."
                )

            except Exception:
                st.error(
                    "Nie udało się połączyć z OpenAI. "
                    "Sprawdź połączenie internetowe i uprawnienia klucza."
                )

    st.stop()

else:
    if st.sidebar.button("Wyloguj się"):
        st.session_state.pop("openai_api_key", None)
        st.rerun()



# =========================================
# LINGUA AI – EKRAN POWITALNY V12
# =========================================


# ============================================================
# WYBÓR TRYBU PRACY
# ============================================================

mode = st.sidebar.radio(
    "Wybierz, co chcesz zrobić:",
    [
        "Strona główna",
        "Tłumaczenie",
        "Korekta tekstu",
        "Naturalizacja tekstu",
        "Wyjaśnienie słownictwa i gramatyki",
        "Odsłuchiwanie wymowy",
        "Trening słownictwa",
        "Trening konwersacji",
        "Trening gramatyki",
        "Moje postępy",
        "Cele i wyzwania",
    ],
    horizontal=False,
    key="mode_selector",
)


# =========================================
# WSPÓLNY WYBÓR JĘZYKA DLA MODUŁÓW
# =========================================

selected_language = st.session_state.get(
    "main_language_selector",
    next(iter(SUPPORTED_LANGUAGES)),
)

target_language = SUPPORTED_LANGUAGES[selected_language]


# =========================================
# PULPIT GŁÓWNY V12
# =========================================

def navigate_to_mode(destination):
    st.session_state["mode_selector"] = destination

if mode == "Strona główna":
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(120deg, #171d38, #29204f, #123b46);
            border: 1px solid rgba(139, 92, 246, 0.35);
            border-radius: 20px;
            padding: 28px 32px;
            margin-bottom: 28px;
        ">
            <div style="
                color: #2dd4bf;
                font-size: 12px;
                font-weight: 700;
                letter-spacing: 2px;
                margin-bottom: 10px;
            ">
                LINGUA AI · YOUR LEARNING SPACE
            </div>
            <div style="
                color: #f1f5f9;
                font-size: 30px;
                font-weight: 750;
                margin-bottom: 10px;
            ">
                Witaj, {active_profile_name}! 👋
            </div>
            <div style="
                color: #cbd5e1;
                font-size: 15px;
                margin-bottom: 18px;
            ">
                Rozwijaj swoje umiejętności językowe każdego dnia.
                Małe kroki prowadzą do wielkich postępów.
            </div>
            <div style="
                display: inline-block;
                background: rgba(45, 212, 191, 0.12);
                border: 1px solid rgba(45, 212, 191, 0.3);
                color: #5eead4;
                border-radius: 20px;
                padding: 7px 14px;
                font-size: 13px;
            ">
                🌍 Twoja codzienna przestrzeń nauki języków
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


    st.markdown("## 🚀 Twoja przestrzeń nauki")
    st.write("Wybierz obszar, który chcesz dzisiaj rozwijać.")

    cards = [
        (
            "🌍",
            "Tłumaczenie",
            "Tłumacz teksty i poznawaj naturalne zwroty.",
            "Tłumaczenie",
        ),
        (
            "✍️",
            "Korekta tekstu",
            "Poprawiaj błędy i rozwijaj poprawność językową.",
            "Korekta tekstu",
        ),
        (
            "💬",
            "Naturalizacja",
            "Sprawiaj, aby Twoje wypowiedzi brzmiały naturalnie.",
            "Naturalizacja tekstu",
        ),
        (
            "📚",
            "Gramatyka",
            "Ćwicz zasady gramatyczne i sprawdzaj swoją wiedzę.",
            "Trening gramatyki",
        ),
        (
            "🧠",
            "Słownictwo",
            "Poznawaj nowe słowa i utrwalaj ich znaczenie.",
            "Trening słownictwa",
        ),
        (
            "🗣️",
            "Konwersacje",
            "Rozmawiaj z AI i przełamuj barierę językową.",
            "Trening konwersacji",
        ),
        (
            "🎧",
            "Wymowa",
            "Słuchaj i ćwicz prawidłową wymowę.",
            "Odsłuchiwanie wymowy",
        ),
        (
            "📖",
            "Wyjaśnienia",
            "Poznawaj znaczenie słów i zagadnienia językowe.",
            "Wyjaśnienie słownictwa i gramatyki",
        ),
        (
            "📊",
            "Moje postępy",
            "Obserwuj swoje wyniki i historię nauki.",
            "Moje postępy",
        ),
        (
            "🎯",
            "Cele i wyzwania",
            "Realizuj cele i codzienne wyzwania.",
            "Cele i wyzwania",
        ),
    ]

    for i in range(0, len(cards), 2):

        col1, col2 = st.columns(2)

        for column, card in zip(
            [col1, col2],
            cards[i:i + 2],
        ):

            emoji, title, description, destination = card

            with column:
                with st.container(border=True):

                    st.markdown(
                        f"### {emoji} {title}"
                    )

                    st.write(description)

                    st.button(
                        "Otwórz moduł →",
                        key=f"dashboard_{i}_{destination}",
                        use_container_width=True,
                        on_click=navigate_to_mode,
                        args=(destination,),
                    )

# ============================================================
# V9.0 - TRENING GRAMATYKI
# ============================================================

if mode == "Trening gramatyki":

    initialize_grammar_state()

    # Wybór języka treningu gramatyki
    selected_language = st.selectbox(
        "🌍 Wybierz język gramatyki:",
        list(SUPPORTED_LANGUAGES.keys()),
        key="grammar_language_choice",
    )

    target_language = SUPPORTED_LANGUAGES[selected_language]

    st.divider()
    st.header("📖 Trening gramatyki")

    st.write(
        "Ćwicz gramatykę wybranego języka. Rozwiązuj gotowe zadania "
        "lub generuj nowe ćwiczenia z pomocą AI."
    )

    active_exercises = st.session_state["grammar_exercises"]
    training_active = bool(active_exercises)

    level = st.selectbox(
        "Poziom zaawansowania:",
        GRAMMAR_LEVELS,
        disabled=training_active,
        key="grammar_level_choice",
    )

    topic = st.selectbox(
        "Temat gramatyczny:",
        GRAMMAR_TOPICS,
        disabled=training_active,
        key="grammar_topic_choice",
    )

    exercise_labels = list(GRAMMAR_EXERCISE_TYPES.keys())

    selected_exercise_label = st.selectbox(
        "Rodzaj ćwiczenia:",
        exercise_labels,
        disabled=training_active,
        key="grammar_type_choice",
    )

    selected_exercise_type = GRAMMAR_EXERCISE_TYPES[
        selected_exercise_label
    ]

    grammar_source = st.radio(
        "Źródło ćwiczeń:",
        ["Gotowe ćwiczenia", "Generuj ćwiczenia przez AI"],
        horizontal=True,
        disabled=training_active,
        key="grammar_source_choice",
    )

    if not training_active:

        if grammar_source == "Generuj ćwiczenia przez AI":

            grammar_count = st.slider(
                "Liczba ćwiczeń:",
                min_value=1,
                max_value=10,
                value=5,
                key="grammar_count",
            )

            st.caption(
                "Generowanie ćwiczeń korzysta z API OpenAI "
                "i może wiązać się z niewielkim kosztem."
            )

        else:
            grammar_count = None

        if st.button(
            "🚀 Rozpocznij trening gramatyki",
            type="primary",
            use_container_width=True,
        ):

            try:
                with st.spinner("Przygotowuję ćwiczenia..."):

                    if grammar_source == "Gotowe ćwiczenia":

                        exercises = get_grammar_exercises(
                            target_language=selected_language,
                            level=level,
                            topic=topic,
                            exercise_type=selected_exercise_type,
                        )

                    else:

                        exercises = generate_grammar_exercises(
                            target_language=selected_language,
                            level=level,
                            topic=topic,
                            exercise_type=selected_exercise_type,
                            profile_id=active_profile_id,
                            count=grammar_count,
                        )

                if not exercises:
                    st.warning(
                        "Nie znaleziono gotowych ćwiczeń dla wybranych "
                        "kryteriów. Spróbuj innego tematu lub skorzystaj "
                        "z generowania AI."
                    )
                else:

                    reset_grammar_training(
                        exercises=exercises,
                        language=selected_language,
                        level=level,
                        topic=topic,
                        exercise_type=selected_exercise_type,
                        source=grammar_source,
                    )

                    logger.info(
                        "Rozpoczęto trening gramatyki: język=%s, "
                        "poziom=%s, temat=%s, typ=%s, liczba=%s",
                        selected_language,
                        level,
                        topic,
                        selected_exercise_type,
                        len(exercises),
                    )

                    st.rerun()

            except LinguaAIError as error:
                st.error(str(error))
                logger.warning("Błąd treningu gramatyki: %s", error)

            except Exception:
                logger.exception(
                    "Nieoczekiwany błąd treningu gramatyki."
                )
                st.error(
                    "Nie udało się przygotować ćwiczeń. "
                    "Spróbuj ponownie."
                )

    else:
        if st.button(
            "⏹️ Zakończ trening",
            type="secondary",
            use_container_width=True,
            key="grammar_end_training",
        ):
            end_grammar_training()
            st.rerun()

        exercises = st.session_state["grammar_exercises"]
        index = st.session_state["grammar_index"]

        if index < len(exercises):

            exercise = exercises[index]
            feedback = st.session_state["grammar_feedback"]

            st.divider()

            st.caption(
                f"Język: {st.session_state['grammar_language']} · "
                f"Poziom: {st.session_state['grammar_level']} · "
                f"Temat: {st.session_state['grammar_topic']}"
            )

            st.progress((index + 1) / len(exercises))

            st.caption(
                f"Ćwiczenie {index + 1} z {len(exercises)}"
            )

            st.metric(
                "Poprawne odpowiedzi",
                st.session_state["grammar_score"],
            )

            st.subheader("✏️ Uzupełnij ćwiczenie")

            st.markdown(f"### {exercise['question']}")

            if feedback is None:

                if exercise["type"] == "multiple_choice":

                    options = exercise.get("options", [])

                    selected_answer = st.radio(
                        "Wybierz poprawną odpowiedź:",
                        options,
                        key=f"grammar_answer_{index}",
                    )

                else:

                    selected_answer = st.text_input(
                        "Twoja odpowiedź:",
                        key=f"grammar_answer_{index}",
                        placeholder="Wpisz brakujące słowo lub wyrażenie...",
                    )

                col1, col2 = st.columns(2)

                with col1:
                    if st.button(
                        "💡 Podpowiedź",
                        use_container_width=True,
                        key=f"grammar_hint_{index}",
                    ):
                        try:
                            hint = get_grammar_hint(exercise)
                            st.session_state["grammar_current_hint"] = hint
                        except LinguaAIError as error:
                            st.warning(str(error))

                with col2:
                    if st.button(
                        "Sprawdź odpowiedź",
                        type="primary",
                        use_container_width=True,
                        key=f"grammar_check_{index}",
                    ):

                        if not str(selected_answer).strip():
                            st.warning("Najpierw wpisz lub wybierz odpowiedź.")
                        else:
                            try:
                                submit_grammar_answer(selected_answer)
                                st.rerun()
                            except LinguaAIError as error:
                                st.error(str(error))

                if st.session_state.get("grammar_current_hint"):
                    st.info(
                        st.session_state["grammar_current_hint"]
                    )

            else:

                if feedback["is_correct"]:
                    st.success("🎉 Brawo! Odpowiedź jest poprawna.")
                else:
                    st.error(
                        f"Nie tym razem. Poprawna odpowiedź: "
                        f"**{feedback['correct_answer']}**"
                    )

                st.info(feedback["explanation"])

                if st.button(
                    "Następne ćwiczenie ➡️",
                    type="primary",
                    use_container_width=True,
                ):

                    st.session_state["grammar_index"] += 1
                    st.session_state["grammar_feedback"] = None
                    st.session_state["grammar_current_hint"] = None
                    st.rerun()

        else:

            score = st.session_state["grammar_score"]
            total = len(exercises)
            percentage = round(score / total * 100) if total else 0

            if not st.session_state["grammar_history_saved"]:
                from datetime import datetime, timezone

                completed_at = datetime.now(timezone.utc).isoformat()
                
                save_learning_activity(
                    activity_type="grammar_training",
                    profile_id=active_profile_id,
                    language=st.session_state["grammar_language"],
                    level=st.session_state["grammar_level"],
                    topic=st.session_state["grammar_topic"],
                    started_at=(
                        st.session_state["grammar_started_at"]
                        or completed_at
                    ),
                    completed_at=completed_at,
                    correct_count=score,
                    total_count=total,
                    score_percentage=percentage,
                    details={
                        "exercise_type": st.session_state["grammar_type"],
                        "source": st.session_state["grammar_source"],
                        "answered": st.session_state["grammar_answered"],
                        "wrong_answers": st.session_state["grammar_wrong"],
                    },
                )

                st.session_state["grammar_history_saved"] = True

            st.divider()
            st.subheader("🏆 Podsumowanie treningu")

            st.metric(
                "Poprawne odpowiedzi",
                f"{score} / {total}",
            )

            st.progress(percentage / 100)
            st.write(f"Twój wynik: **{percentage}%**")

            if percentage == 100:
                st.success("Doskonale! Wszystkie odpowiedzi poprawne! 🥇")
            elif percentage >= 70:
                st.success("Bardzo dobrze! Świetna robota! 👏")
            elif percentage >= 40:
                st.info("Dobry początek. Warto jeszcze poćwiczyć.")
            else:
                st.warning(
                    "Nie przejmuj się. Powtórz materiał i spróbuj ponownie."
                )

            wrong_answers = st.session_state["grammar_wrong"]

            if wrong_answers:

                st.subheader("📌 Ćwiczenia do powtórzenia")

                for item in wrong_answers:
                    with st.expander(item["question"]):
                        st.write(
                            f"Twoja odpowiedź: {item['user_answer']}"
                        )
                        st.write(
                            f"Poprawna odpowiedź: {item['correct_answer']}"
                        )
                        st.write(item["explanation"])

            if st.button(
                "🔄 Rozpocznij nowy trening",
                type="primary",
                use_container_width=True,
            ):
                st.session_state["grammar_exercises"] = []
                st.session_state["grammar_index"] = 0
                st.session_state["grammar_feedback"] = None
                st.session_state["grammar_current_hint"] = None
                st.rerun()


elif mode == "Moje postępy":
    st.divider()
    st.header("📊 Moje postępy")

    statistics = get_learning_statistics(
        active_profile_id,
        selected_language,
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Wykonane treningi",
            statistics["total_activities"],
        )

    with col2:
        st.metric(
            "Poprawne odpowiedzi",
            f'{statistics["correct_answers"]}/{statistics["total_answers"]}',
        )

    with col3:
        st.metric(
            "Skuteczność",
            f'{statistics["accuracy"]}%',
        )

    st.divider()

    st.subheader("📈 Postępy w czasie")

    progress = get_learning_progress(
        active_profile_id,
        selected_language,
    )

    if progress:
        
        chart_labels = []
        chart_values = []
        chart_colors = []

        for index, item in enumerate(progress):
            completed_at = datetime.fromisoformat(
                item["completed_at"]
            )

            chart_labels.append(
                f"Trening {index + 1} — "
                f"{completed_at.strftime('%d.%m.%Y')}"
            )

            score = item["score_percentage"]
            chart_values.append(score)

            if score >= 80:
                chart_colors.append("#16A34A")
            elif score >= 50:
                chart_colors.append("#E0A126")
            else:
                chart_colors.append("#DC4545")

        fig = go.Figure(
            go.Bar(
                x=chart_values,
                y=chart_labels,
                orientation="h",
                marker_color=chart_colors,
                text=[f"{score:.1f}%" for score in chart_values],
                textposition="outside",
                textfont=dict(size=14),
                cliponaxis=False,
            )
        )

        fig.update_layout(
            height=max(350, len(progress) * 65),
            xaxis=dict(
                title="Wynik treningu",
                range=[0, 115],
                ticksuffix="%",
            ),
            yaxis=dict(
                title="",
                autorange="reversed",
                automargin=True,
                tickfont=dict(size=13),
            ),
            margin=dict(l=30, r=70, t=25, b=55),
            showlegend=False,
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False},
        )

        st.caption(
            "Wykres pokazuje wyniki kolejnych treningów "
            "słownictwa i gramatyki."
        )
    else:
        st.info("Nie masz jeszcze wyników do wyświetlenia.")

    st.subheader("📚 Statystyki według rodzaju treningu")

    type_statistics = get_learning_statistics_by_type(
        active_profile_id,
        selected_language,
    )

    activity_names = {
        "vocabulary_quiz": "📖 Trening słownictwa",
        "grammar_training": "📝 Trening gramatyki",
        "conversation": "🗣️ Trening konwersacji",
    }

    if type_statistics:
        for item in type_statistics:
            activity_name = activity_names.get(
                item["activity_type"],
                item["activity_type"],
            )

            st.markdown(f"**{activity_name}**")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Liczba treningów",
                    item["total_activities"],
                )

            with col2:
                if item["total_answers"] > 0:
                    st.metric(
                        "Poprawne odpowiedzi",
                        f'{item["correct_answers"]}/{item["total_answers"]}',
                    )
                else:
                    st.metric("Poprawne odpowiedzi", "Brak punktacji")

            with col3:
                if item["scored_activities"] > 0:
                    st.metric(
                        "Średni wynik",
                        f'{item["average_score"]}%',
                    )
                else:
                    st.metric("Średni wynik", "Brak punktacji")

            st.divider()
    else:
        st.info("Nie masz jeszcze zapisanych treningów.")

        st.divider()

        st.subheader("📜 Historia treningów")

        learning_history = get_learning_history(
            active_profile_id,
            limit=20,
        )

        activity_names = {
            "vocabulary_quiz": "Trening słownictwa",
            "grammar_training": "Trening gramatyki",
            "conversation": "Trening konwersacji",
        }

        if learning_history:

            for item in learning_history:

                activity_name = activity_names.get(
                    item["activity_type"],
                    item["activity_type"],
                )

                completed_at = item.get("completed_at")

                if completed_at:
                    try:
                        formatted_date = datetime.fromisoformat(
                            completed_at
                        ).strftime("%d.%m.%Y %H:%M")
                    except (ValueError, TypeError):
                        formatted_date = completed_at
                else:
                    formatted_date = "Brak daty"

                score = item.get("score_percentage")

                if score is not None:
                    score_text = f"{score:.1f}%"
                else:
                    score_text = "Bez punktacji"

                with st.expander(
                    f"{activity_name} — {formatted_date}"
                ):

                    st.write(
                        f"**Język:** {item.get('language', '—')}"
                    )

                    st.write(
                        f"**Poziom:** {item.get('level') or '—'}"
                    )

                    if item.get("topic"):
                        st.write(
                            f"**Temat:** {item['topic']}"
                        )

                    if item.get("scenario"):
                        st.write(
                            f"**Scenka:** {item['scenario']}"
                        )

                    col1, col2 = st.columns(2)

                    with col1:
                        st.metric(
                            "Poprawne odpowiedzi",
                            f"{item.get('correct_count') or 0}/"
                            f"{item.get('total_count') or 0}",
                        )

                    with col2:
                        st.metric(
                            "Wynik",
                            score_text,
                        )

        else:
            st.info("Nie masz jeszcze zapisanej historii treningów.")

            st.divider()

            st.subheader("⭐ Moje trudne słówka")

            difficult_words = get_difficult_words(
                active_profile_id
            )

            if difficult_words:

                difficult_languages = sorted({
                    item["language"]
                    for item in difficult_words
                })

                selected_difficult_language = st.selectbox(
                    "Filtruj według języka:",
                    ["Wszystkie"] + difficult_languages,
                    key="difficult_words_language_filter",
                )

                if selected_difficult_language != "Wszystkie":
                    displayed_words = [
                        item
                        for item in difficult_words
                        if item["language"] == selected_difficult_language
                    ]
                else:
                    displayed_words = difficult_words

                for item in displayed_words:

                    last_error = item.get("last_error_at")

                    if last_error:
                        try:
                            formatted_error_date = datetime.fromisoformat(
                                last_error
                            ).strftime("%d.%m.%Y %H:%M")
                        except (ValueError, TypeError):
                            formatted_error_date = last_error
                    else:
                        formatted_error_date = "Brak daty"

                    with st.expander(
                        f"📖 {item['word']} — {item['error_count']} błędów"
                    ):

                        st.write(
                            f"**Język:** {item['language']}"
                        )

                        st.write(
                            f"**Liczba błędów:** {item['error_count']}"
                        )

                        st.write(
                            f"**Ostatni błąd:** {formatted_error_date}"
                        )

            else:
                st.info(
                    "Nie masz jeszcze zapisanych trudnych słówek. "
                    "Pojawią się tutaj podczas treningów."
                )

    
elif mode == "Cele i wyzwania":
    st.divider()
    st.header("🎯 Moje cele nauki")

    goals = get_learning_goals(active_profile_id)

    st.write("Ustal swoje dzienne cele nauki.")

    with st.form("learning_goals_form"):
        daily_minutes = st.number_input(
            "Cel dzienny — liczba minut nauki",
            min_value=1,
            max_value=600,
            value=goals["daily_minutes"],
            step=5,
        )

        daily_trainings = st.number_input(
            "Cel dzienny — liczba treningów",
            min_value=1,
            max_value=20,
            value=goals["daily_trainings"],
            step=1,
        )

        goals_submitted = st.form_submit_button(
            "Zapisz cele"
        )

    if goals_submitted:
        try:
            save_learning_goals(
                active_profile_id,
                int(daily_minutes),
                int(daily_trainings),
            )

            st.success("Twoje cele zostały zapisane.")
            st.rerun()

        except ValueError as error:
            st.error(str(error))

    st.divider()

    st.subheader("📊 Dzisiejszy postęp")

    daily_progress = get_daily_learning_progress(
        active_profile_id
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Czas nauki",
            f'{daily_progress["total_minutes"]} min',
            f'Cel: {daily_progress["minutes_goal"]} min',
        )

    with col2:
        st.metric(
            "Ukończone treningi",
            daily_progress["total_trainings"],
            f'Cel: {daily_progress["trainings_goal"]}',
        )

    with col3:
        st.metric(
            "Seria nauki",
            f'{daily_progress["streak"]} dni',
        )

    st.write("Realizacja dziennego celu")

    st.progress(
        daily_progress["overall_progress"] / 100
    )

    st.caption(
        f'Wykonanie celu: {daily_progress["overall_progress"]}%'
    )

    st.divider()

    st.subheader("🌟 Codzienne wyzwanie")

    challenge = get_or_create_daily_challenge(
        active_profile_id,
        selected_language,
    )

    st.write(f'**Język:** {selected_language}')
    st.info(challenge["challenge_text"])

    if challenge["completed"]:
        st.success("Gratulacje! Dzisiejsze wyzwanie jest ukończone.")

    else:
        if st.button(
            "Oznacz wyzwanie jako ukończone",
            key="complete_daily_challenge",
        ):
            complete_daily_challenge(
                active_profile_id,
                challenge["challenge_date"],
            )

            st.success("Wyzwanie zostało ukończone!")
            st.rerun()




# ============================================================
# V8.0 - TRENING KONWERSACJI
# ============================================================

elif mode == "Trening konwersacji":

    st.divider()
    st.header("🗣️ Trening konwersacji")

    st.write(
        "Ćwicz rozmowę w wybranym języku, odgrywaj scenki z życia "
        "codziennego i otrzymuj pomoc od AI."
    )

    conversation_defaults = {
        "conversation_history": [],
        "conversation_language": None,
        "conversation_scenario": None,
        "conversation_level": None,
        "conversation_corrections": True,
        "conversation_hint": None,
        "conversation_speech_html": None,
        "conversation_speech_index": None,
        "conversation_started_at": None,
        "conversation_history_saved": False,
        "conversation_completed_at": None,
    }

    for key, value in conversation_defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    conversation_active = bool(st.session_state["conversation_history"])

    # Wybór języka konwersacji
    selected_language = st.selectbox(
        "🌍 Wybierz język konwersacji:",
        list(SUPPORTED_LANGUAGES.keys()),
        key="conversation_language_choice",
        disabled=conversation_active,
    )

    target_language = SUPPORTED_LANGUAGES[selected_language]

    selected_scenario = st.selectbox(
        "Wybierz scenkę:",
        list(CONVERSATION_SCENARIOS.keys()),
        disabled=conversation_active,
        key="conversation_scenario_choice",
    )

    selected_level = st.selectbox(
        "Wybierz poziom zaawansowania:",
        list(CONVERSATION_LEVELS.keys()),
        disabled=conversation_active,
        key="conversation_level_choice",
    )

    corrections_enabled = st.checkbox(
        "Pokazuj korektę moich błędów",
        value=True,
        disabled=conversation_active,
        key="conversation_corrections_choice",
    )

    if not conversation_active:

        st.caption(
            "Wybierz język, scenkę i poziom, a następnie rozpocznij rozmowę."
        )

        if st.button(
            "🚀 Rozpocznij rozmowę",
            type="primary",
            use_container_width=True,
        ):

            try:
                with st.spinner("AI przygotowuje rozmowę..."):
                    first_reply = start_conversation(
                        target_language=target_language,
                        scenario=selected_scenario,
                        level=selected_level,
                        profile_id=active_profile_id,
                        corrections_enabled=corrections_enabled,
                    )

                st.session_state["conversation_history"] = [
                    {"role": "assistant", "content": first_reply}
                ]
                from datetime import datetime, timezone

                st.session_state["conversation_started_at"] = (
                datetime.now(timezone.utc).isoformat()
                )
                st.session_state["conversation_history_saved"] = False
                st.session_state["conversation_completed_at"] = None
                st.session_state["conversation_language"] = selected_language
                st.session_state["conversation_scenario"] = selected_scenario
                st.session_state["conversation_level"] = selected_level
                st.session_state["conversation_corrections"] = corrections_enabled
                st.session_state["conversation_hint"] = None
                st.session_state["conversation_speech_html"] = None
                st.session_state["conversation_speech_index"] = None

                logger.info(
                    "Rozpoczęto konwersację: język=%s, scenka=%s, poziom=%s",
                    selected_language,
                    selected_scenario,
                    selected_level,
                )
                st.rerun()

            except LinguaAIError as error:
                st.error(str(error))
                logger.warning("Błąd rozpoczęcia konwersacji: %s", error)

            except Exception:
                logger.exception("Nieoczekiwany błąd rozpoczęcia konwersacji.")
                st.error("Nie udało się rozpocząć rozmowy. Spróbuj ponownie.")

    else:

        active_language_label = st.session_state["conversation_language"]
        active_language = SUPPORTED_LANGUAGES[active_language_label]
        active_scenario = st.session_state["conversation_scenario"]
        active_level = st.session_state["conversation_level"]
        active_corrections = st.session_state["conversation_corrections"]

        st.caption(
            f"Język: {active_language_label} · "
            f"Scenka: {active_scenario} · Poziom: {active_level}"
        )

        if st.button("🔄 Rozpocznij nową rozmowę", use_container_width=True):
            
            if (
                st.session_state["conversation_history"]
                and not st.session_state.get("conversation_history_saved", False)
            ):
                from datetime import datetime, timezone

                completed_at = datetime.now(timezone.utc).isoformat()
                history = st.session_state["conversation_history"]

                save_learning_activity(
                    activity_type="conversation",
                    profile_id=active_profile_id,
                    language=st.session_state.get("conversation_language"),
                    level=st.session_state.get("conversation_level"),
                    scenario=st.session_state.get("conversation_scenario"),
                    started_at=(
                        st.session_state.get("conversation_started_at")
                        or completed_at
                    ),
                    completed_at=completed_at,
                    details={
                        "message_count": len(history),
                        "corrections_enabled": st.session_state.get(
                            "conversation_corrections"
                        ),
                        "messages": history,
                    },
                )

                st.session_state["conversation_history_saved"] = True
            
            st.session_state["conversation_history"] = []
            st.session_state["conversation_language"] = None
            st.session_state["conversation_scenario"] = None
            st.session_state["conversation_level"] = None
            st.session_state["conversation_hint"] = None
            st.session_state["conversation_speech_html"] = None
            st.session_state["conversation_speech_index"] = None
            st.rerun()

        st.divider()
        st.subheader("💬 Twoja rozmowa")

        for message_index, chat_message in enumerate(
            st.session_state["conversation_history"]
        ):

            with st.chat_message(chat_message["role"]):
                st.markdown(chat_message["content"])

                if chat_message["role"] == "assistant":

                    # Oddziel dialog od korekty językowej
                    speech_text = chat_message["content"].split(
                        "📝 Korekta:", 1
                    )[0].strip()

                    if (
                        speech_text
                        and len(speech_text) <= MAX_SPEECH_TEXT_LENGTH
                    ):

                        if st.button(
                            "🔊 Odsłuchaj odpowiedź",
                            key=f"conversation_speech_{message_index}",
                        ):
                            try:
                                st.session_state["conversation_speech_html"] = (
                                    get_speech_player_html(
                                        speech_text,
                                        active_language_label,
                                    )
                                )
                                st.session_state["conversation_speech_index"] = (
                                    message_index
                                )
                            except ValueError as error:
                                st.warning(str(error))

                        if (
                            st.session_state.get("conversation_speech_index")
                            == message_index
                            and st.session_state.get("conversation_speech_html")
                        ):
                            components.html(
                                st.session_state["conversation_speech_html"],
                                height=260,
                                scrolling=False,
                            )

        if st.button(
            "💡 Podpowiedź do następnej odpowiedzi",
            use_container_width=True,
        ):

            try:
                with st.spinner("AI przygotowuje podpowiedź..."):
                    hint = get_conversation_hint(
                        target_language=active_language,
                        scenario=active_scenario,
                        conversation_history=st.session_state["conversation_history"],
                        level=active_level,
                        profile_id=active_profile_id,
                    )
                st.session_state["conversation_hint"] = hint

            except LinguaAIError as error:
                st.error(str(error))

            except Exception:
                logger.exception("Nie udało się przygotować podpowiedzi.")
                st.error("Nie udało się przygotować podpowiedzi. Spróbuj ponownie.")

        if st.session_state.get("conversation_hint"):
            st.info(st.session_state["conversation_hint"])

        if len(st.session_state["conversation_history"]) >= MAX_CONVERSATION_MESSAGES:

            st.warning(
                "Ta rozmowa osiągnęła limit długości. "
                "Rozpocznij nową rozmowę, aby kontynuować naukę."
            )

        else:

            user_message = st.chat_input(
                "Napisz swoją odpowiedź...",
                max_chars=2000,
                key="conversation_chat_input",
            )

            if user_message:

                try:
                    with st.spinner("AI przygotowuje odpowiedź..."):
                        ai_reply = continue_conversation(
                            user_message=user_message,
                            conversation_history=st.session_state[
                                "conversation_history"
                            ],
                            target_language=active_language,
                            scenario=active_scenario,
                            level=active_level,
                            profile_id=active_profile_id,
                            corrections_enabled=active_corrections,
                        )

                    st.session_state["conversation_history"].append(
                        {"role": "user", "content": user_message}
                    )
                    st.session_state["conversation_history"].append(
                        {"role": "assistant", "content": ai_reply}
                    )
                    st.session_state["conversation_hint"] = None
                    st.session_state["conversation_speech_html"] = None
                    st.session_state["conversation_speech_index"] = None
                    st.rerun()

                except LinguaAIError as error:
                    st.error(str(error))
                    logger.warning("Błąd kontynuowania konwersacji: %s", error)

                except Exception:
                    logger.exception("Nieoczekiwany błąd podczas konwersacji.")
                    st.error("Nie udało się uzyskać odpowiedzi. Spróbuj ponownie.")


# ============================================================
# V7.0 - TRENING SŁOWNICTWA
# ============================================================

elif mode == "Trening słownictwa":

    initialize_vocabulary_state()

    st.markdown("### 🌍 Język nauki")

    selected_language = st.selectbox(
        "Wybierz język:",
        list(SUPPORTED_LANGUAGES.keys()),
        key="main_language_selector",
    )

    target_language = SUPPORTED_LANGUAGES[selected_language]

    st.divider()
    st.header("📚 Trening słownictwa")

    st.write(
        "Ucz się nowych słówek za pomocą fiszek i quizów. "
        "Wybierz gotowy zestaw lub stwórz własny z pomocą AI."
    )

    vocabulary_source = st.radio(
        "Skąd chcesz pobrać słówka?",
        ["Gotowy zestaw", "Własny zestaw AI"],
        horizontal=True,
        key="vocabulary_source_choice",
    )

    if vocabulary_source == "Gotowy zestaw":

        selected_category = st.selectbox(
            "Wybierz temat:",
            list(READY_VOCABULARY.keys()),
        )

        st.info(
            "Gotowe zestawy są dostępne bez korzystania z API OpenAI."
        )

        if st.button(
            "📖 Załaduj gotowy zestaw",
            type="primary",
            use_container_width=True,
        ):

            words = get_ready_vocabulary(
                selected_category,
                target_language,
            )

            reset_vocabulary_training(
                words,
                "Gotowy zestaw",
                selected_category,
                selected_language,
            )

    else:

        selected_topic = st.text_input(
            "Wpisz temat zestawu:",
            placeholder="Np. podróże, biznes, zdrowie, sport...",
            max_chars=120,
        )

        word_count = st.slider(
            "Liczba słówek:",
            min_value=MIN_WORD_COUNT,
            max_value=MAX_WORD_COUNT,
            value=DEFAULT_WORD_COUNT,
        )

        st.caption(
            "Generowanie zestawu wykorzystuje API OpenAI "
            "i może wiązać się z niewielkim kosztem."
        )

        if st.button(
            "✨ Wygeneruj zestaw AI",
            type="primary",
            use_container_width=True,
        ):

            if not selected_topic.strip():
                st.warning("Najpierw wpisz temat zestawu.")

            else:

                try:
                    with st.spinner("AI przygotowuje zestaw słówek..."):
                        words = generate_vocabulary_set(
                            topic=selected_topic,
                            target_language=target_language,
                            profile_id=active_profile_id,
                            count=word_count,
                        )

                    reset_vocabulary_training(
                        words,
                        "Własny zestaw AI",
                        None,
                        selected_language,
                        selected_topic,
                    )

                    st.success(
                        f"Przygotowano {len(words)} słówek!"
                    )

                    logger.info(
                        "Wygenerowano zestaw słówek AI: %s",
                        selected_topic,
                    )

                except LinguaAIError as error:
                    st.error(str(error))
                    logger.warning(
                        "Błąd generowania zestawu: %s",
                        error,
                    )

                except Exception:
                    logger.exception(
                        "Nieoczekiwany błąd generowania słownictwa."
                    )
                    st.error(
                        "Nie udało się wygenerować zestawu. Spróbuj ponownie."
                    )

    vocabulary_words = st.session_state["vocabulary_words"]

    if vocabulary_words:

        st.divider()

        st.success(
            f"Załadowano zestaw: {len(vocabulary_words)} słówek."
        )

        training_type = st.radio(
            "Wybierz sposób nauki:",
            ["Fiszki", "Quiz"],
            horizontal=True,
            key="vocabulary_training_choice",
        )

        if st.session_state["vocabulary_training_type"] != training_type:

            st.session_state["vocabulary_training_type"] = training_type
            st.session_state["vocabulary_index"] = 0
            st.session_state["vocabulary_quiz_score"] = 0
            st.session_state["vocabulary_quiz_index"] = 0
            st.session_state["vocabulary_quiz_finished"] = False
            st.session_state["vocabulary_quiz_wrong"] = []
            st.session_state["vocabulary_quiz_current"] = None
            st.session_state["vocabulary_quiz_feedback"] = None

        if training_type == "Fiszki":

            index = st.session_state["vocabulary_index"]
            current_word = vocabulary_words[index]

            st.progress((index + 1) / len(vocabulary_words))
            st.caption(
                f"Słówko {index + 1} z {len(vocabulary_words)}"
            )

            st.markdown("### Twoje słówko")
            st.markdown(f"## {current_word['word']}")

            if st.button(
                "🔊 Posłuchaj wymowy",
                use_container_width=True,
            ):

                try:
                    speech_html = get_speech_player_html(
                        current_word["word"],
                        selected_language,
                    )

                    st.session_state["vocabulary_speech_html"] = speech_html
                    st.session_state["vocabulary_speech_word"] = current_word["word"]

                except ValueError as error:
                    st.warning(str(error))

            if (
                st.session_state.get("vocabulary_speech_html")
                and st.session_state.get("vocabulary_speech_word")
                == current_word["word"]
            ):

                components.html(
                    st.session_state["conversation_speech_html"],
                    height=260,
                    scrolling=False,
                )

            if st.button(
                "👁️ Pokaż tłumaczenie",
                use_container_width=True,
            ):
                st.session_state["show_vocabulary_translation"] = True

            if st.session_state.get("show_vocabulary_translation"):

                st.success(
                    f"Tłumaczenie: {current_word['translation']}"
                )

                if current_word.get("example"):
                    st.markdown("**Przykładowe zdanie:**")
                    st.write(current_word["example"])
                    st.caption(current_word["example_translation"])

                if st.button(
                    "❌ To słówko sprawia mi trudność",
                    use_container_width=True,
                ):

                    difficult_words = st.session_state[
                        "vocabulary_difficult_words"
                    ]

                    if current_word not in difficult_words:
                        difficult_words.append(current_word)

                    st.info(
                        "Słówko dodano do listy trudniejszych słówek."
                    )

            st.divider()

            col1, col2 = st.columns(2)

            with col1:

                if st.button(
                    "⬅️ Poprzednie",
                    use_container_width=True,
                    disabled=index == 0,
                ):

                    st.session_state["vocabulary_index"] -= 1
                    st.session_state["show_vocabulary_translation"] = False
                    st.rerun()

            with col2:

                if st.button(
                    "Następne ➡️",
                    use_container_width=True,
                ):

                    if index < len(vocabulary_words) - 1:
                        st.session_state["vocabulary_index"] += 1
                        st.session_state["show_vocabulary_translation"] = False
                        st.rerun()
                    else:
                        st.success(
                            "Gratulacje! Przejrzałeś cały zestaw."
                        )

            difficult_words = st.session_state["vocabulary_difficult_words"]

            if difficult_words:

                st.divider()
                st.subheader("⭐ Trudniejsze słówka")

                for item in difficult_words:
                    st.write(
                        f"• {item['word']} — {item['translation']}"
                    )

                if st.button(
                    "🔁 Powtórz trudniejsze słówka",
                    use_container_width=True,
                ):

                    reset_vocabulary_training(
                        difficult_words,
                        "Powtórka",
                        None,
                        selected_language,
                    )

                    st.session_state["vocabulary_training_type"] = "Fiszki"
                    st.rerun()

        elif training_type == "Quiz":

            if not st.session_state["vocabulary_quiz_finished"]:

                if st.session_state["vocabulary_quiz_current"] is None:
                    prepare_quiz_question(target_language)

                question = st.session_state["vocabulary_quiz_current"]

                if question:

                    index = st.session_state["vocabulary_quiz_index"]

                    st.progress((index + 1) / len(vocabulary_words))
                    st.caption(
                        f"Pytanie {index + 1} z {len(vocabulary_words)}"
                    )

                    st.metric(
                        "Zdobyte punkty",
                        st.session_state["vocabulary_quiz_score"],
                    )

                    st.markdown("### Co oznacza to słowo?")
                    st.markdown(f"## {question['word']}")

                    feedback = st.session_state["vocabulary_quiz_feedback"]

                    if feedback is None:

                        selected_answer = st.radio(
                            "Wybierz prawidłowe tłumaczenie:",
                            question["options"],
                            key=f"quiz_answer_{index}",
                        )

                        if st.button(
                            "Sprawdź odpowiedź",
                            type="primary",
                            use_container_width=True,
                        ):

                            answer_quiz(selected_answer)
                            st.rerun()

                    else:

                        if feedback["status"] == "correct":
                            st.success(
                                "Świetnie! Poprawna odpowiedź! 🎉"
                            )
                        else:
                            st.error(
                                f"Niestety, poprawna odpowiedź to: "
                                f"{feedback['correct']}"
                            )

                        if st.button(
                            "Następne pytanie ➡️",
                            type="primary",
                            use_container_width=True,
                        ):

                            st.session_state["vocabulary_quiz_index"] += 1
                            st.session_state["vocabulary_quiz_current"] = None
                            st.session_state["vocabulary_quiz_feedback"] = None

                            if (
                                st.session_state["vocabulary_quiz_index"]
                                >= len(vocabulary_words)
                            ):
                                st.session_state["vocabulary_quiz_finished"] = True

                            st.rerun()

            if st.session_state["vocabulary_quiz_finished"]:

                if not st.session_state.get("vocabulary_history_saved", False):
                    from datetime import datetime, timezone

                    score = st.session_state["vocabulary_quiz_score"]
                    total = len(st.session_state["vocabulary_words"])
                    percentage = round(score / total * 100) if total else 0

                    completed_at = datetime.now(timezone.utc).isoformat()
                    started_at = st.session_state.get(
                        "vocabulary_started_at"
                    ) or completed_at

                    language = st.session_state.get("vocabulary_language")

                    wrong_words = st.session_state.get(
                        "vocabulary_quiz_wrong", []
                    )

                    save_learning_activity(
                        activity_type="vocabulary_quiz",
                        profile_id=active_profile_id,
                        language=language,
                        started_at=started_at,
                        completed_at=completed_at,
                        topic=st.session_state.get("vocabulary_topic"),
                        correct_count=score,
                        total_count=total,
                        score_percentage=percentage,
                        details={
                            "category": st.session_state.get("vocabulary_category"),
                            "source": st.session_state.get("vocabulary_source"),
                            "training_type": st.session_state.get("vocabulary_training_type"),
                            "wrong_words": wrong_words,
                        },
                    )

                    for item in wrong_words:
                        save_difficult_word(
                            active_profile_id,
                            language,
                            item["word"],
                        )

                    st.session_state["vocabulary_history_saved"] = True

                score = st.session_state["vocabulary_quiz_score"]
                total = len(vocabulary_words)
                percentage = round(score / total * 100)

                st.divider()
                st.subheader("🏆 Twój wynik")

                st.metric(
                    "Poprawne odpowiedzi",
                    f"{score} / {total}",
                )

                st.progress(percentage / 100)
                st.write(f"Twój wynik: **{percentage}%**")

                if percentage == 100:
                    st.success(
                        "Doskonale! Wszystkie odpowiedzi poprawne! 🥇"
                    )
                elif percentage >= 70:
                    st.success("Bardzo dobrze! Świetna robota! 👏")
                elif percentage >= 40:
                    st.info("Dobry początek. Warto jeszcze poćwiczyć.")
                else:
                    st.warning(
                        "Nie przejmuj się. Powtórz słówka i spróbuj ponownie."
                    )

                wrong_words = st.session_state["vocabulary_quiz_wrong"]

                if wrong_words:

                    st.subheader("📌 Słówka do powtórzenia")

                    for item in wrong_words:
                        st.write(
                            f"• {item['word']} — {item['translation']}"
                        )

                    if st.button(
                        "🔁 Powtórz błędne słówka",
                        use_container_width=True,
                    ):

                        reset_vocabulary_training(
                            wrong_words,
                            "Powtórka błędnych słówek",
                            None,
                            selected_language,
                        )

                        st.session_state["vocabulary_training_type"] = "Fiszki"
                        st.rerun()

                if st.button(
                    "🔄 Rozpocznij quiz ponownie",
                    type="primary",
                    use_container_width=True,
                ):

                    reset_vocabulary_training(
                        vocabulary_words,
                        st.session_state["vocabulary_source"],
                        st.session_state["vocabulary_category"],
                        selected_language,
                        st.session_state["vocabulary_topic"],
                    )

                    st.session_state["vocabulary_training_type"] = "Quiz"
                    st.rerun()


# ============================================================
# V1-V6 - POZOSTAŁE TRYBY
# ============================================================

elif mode in [
    "Tłumaczenie",
    "Korekta tekstu",
    "Naturalizacja tekstu",
    "Wyjaśnienie słownictwa i gramatyki",
    "Odsłuchiwanie wymowy",
]:


# =========================================
# WYBÓR JĘZYKA NAUKI V12
# =========================================

    st.markdown(
        """
        <div style="
            background: linear-gradient(120deg, #171d38, #25204f, #123344);
            border: 1px solid rgba(139, 92, 246, 0.3);
            border-radius: 16px;
            padding: 16px 22px 8px 22px;
            margin-bottom: 20px;
        ">
            <div style="
                color: #2dd4bf;
                font-size: 12px;
                font-weight: 700;
                letter-spacing: 1.5px;
                margin-bottom: 5px;
            ">
                🌍 TWÓJ JĘZYK NAUKI
            </div>
            <div style="color: #f1f5f9; font-size: 14px;">
                Wybierz język, którego chcesz się uczyć.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    selected_language = st.selectbox(
        "Język nauki",
        list(SUPPORTED_LANGUAGES.keys()),
        key="main_language_selector",
    )

    target_language = SUPPORTED_LANGUAGES[selected_language]

    selected_style = None
    selected_explanation_type = None


    if mode == "Naturalizacja tekstu":

        selected_style = st.radio(
            "Wybierz styl wypowiedzi:",
            SUPPORTED_STYLES,
            horizontal=True,
        )

    elif mode == "Wyjaśnienie słownictwa i gramatyki":

        selected_explanation_type = st.radio(
            "Co chcesz przeanalizować?",
            EXPLANATION_TYPES,
            horizontal=True,
        )

    if mode == "Odsłuchiwanie wymowy":

        text_limit = MAX_SPEECH_TEXT_LENGTH
        text_placeholder = (
            "Wpisz słowo lub zdanie, którego wymowę chcesz usłyszeć..."
        )

    else:
        text_limit = MAX_TEXT_LENGTH
        text_placeholder = (
            "Wpisz tutaj tekst, który chcesz przeanalizować..."
        )

    # Osobne pola tekstowe dla każdego modułu
    text_input_keys = {
        "Tłumaczenie": "text_translation",
        "Korekta tekstu": "text_correction",
        "Naturalizacja tekstu": "text_naturalization",
        "Wyjaśnienie słownictwa i gramatyki": "text_explanation",
        "Odsłuchiwanie wymowy": "text_speech",
    }

    user_text = st.text_area(
        "Wpisz tekst:",
        height=200,
        max_chars=text_limit,
        placeholder=text_placeholder,
        key=text_input_keys[mode],
    )

    st.caption(
        f"Liczba znaków: {len(user_text)} / {text_limit}"
    )


    def process_text():
        cleaned_text = user_text.strip()

        if not cleaned_text:
            st.warning("Najpierw wpisz tekst.")
            return

        try:

            with st.spinner("Lingua AI analizuje tekst..."):

                if mode == "Tłumaczenie":
                    result = translate_text(
                        cleaned_text,
                        profile_id=active_profile_id,
                        target_language=target_language,
                    )

                elif mode == "Korekta tekstu":
                    result = correct_text(
                        cleaned_text,
                        profile_id=active_profile_id,
                        target_language=target_language,
                    )

                elif mode == "Naturalizacja tekstu":
                    result = naturalize_text(
                        cleaned_text,
                        profile_id=active_profile_id,
                        target_language=target_language,
                        style=selected_style,
                    )

                elif mode == "Wyjaśnienie słownictwa i gramatyki":
                    result = explain_language(
                        cleaned_text,
                        profile_id=active_profile_id,
                        target_language=target_language,
                        explanation_type=selected_explanation_type,
                    )

                else:
                    st.error("Nieznany tryb pracy.")
                    return

            st.session_state["last_result"] = result
            st.session_state["last_mode"] = mode

            logger.info(
                "Operacja zakończona pomyślnie: %s",
                mode,
            )

        except ValueError as error:
            logger.warning(
                "Błąd walidacji danych: %s",
                error,
            )
            st.warning(str(error))

        except LinguaAIError as error:
            logger.error(
                "Błąd Lingua AI: %s",
                error,
            )
            st.error(str(error))

        except Exception:
            logger.exception("Nieoczekiwany błąd aplikacji.")
            st.error(
                "Wystąpił nieoczekiwany błąd. Spróbuj ponownie."
            )

    if mode == "Odsłuchiwanie wymowy":

        st.info(
            "Wpisz słowo lub zdanie w wybranym języku. "
            "Następnie przygotuj odtwarzacz."
        )

        if st.button(
            "🎧 Przygotuj wymowę",
            type="primary",
            use_container_width=True,
        ):

            cleaned_text = user_text.strip()

            if not cleaned_text:
                st.warning(
                    "Najpierw wpisz tekst, którego wymowę chcesz usłyszeć."
                )

            else:

                try:

                    speech_html = get_speech_player_html(
                        cleaned_text,
                        selected_language,
                    )

                    st.session_state["speech_html"] = speech_html
                    st.session_state["speech_text"] = cleaned_text
                    st.session_state["speech_language"] = selected_language

                    logger.info(
                        "Przygotowano odtwarzacz wymowy: %s",
                        selected_language,
                    )

                except ValueError as error:
                    logger.warning(
                        "Błąd przygotowania odtwarzacza: %s",
                        error,
                    )
                    st.warning(str(error))

                except Exception:
                    logger.exception(
                        "Nieoczekiwany błąd odtwarzacza audio."
                    )
                    st.error(
                        "Nie udało się przygotować odtwarzacza. "
                        "Spróbuj ponownie."
                    )

        if (
            st.session_state.get("speech_html")
            and st.session_state.get("speech_text") == user_text.strip()
            and st.session_state.get("speech_language") == selected_language
        ):

            st.divider()
            st.subheader("Odtwarzacz wymowy")

            components.html(
                st.session_state["speech_html"],
                height=260,
                scrolling=False,
            )
    else:

        button_label = (
            "🌍 Przetłumacz"
            if mode == "Tłumaczenie"
            else "✨ Wykonaj analizę"
        )

        if st.button(
            button_label,
            type="primary",
            use_container_width=True,
        ):
            process_text()

        if (
            st.session_state.get("last_result")
            and st.session_state.get("last_mode") == mode
        ):
            st.divider()
            st.subheader("Wynik")

            st.write(st.session_state["last_result"])
# ============================================================
# STOPKA
# ============================================================

st.divider()

st.caption(
    "Lingua AI V12.0 | Twoja przestrzeń do nauki języków obcych ✨"
)


