
import logging
from pathlib import Path

import streamlit as st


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
# KONFIGURACJA STRONY
# ============================================================

st.set_page_config(
    page_title="Lingua AI",
    page_icon="🌍",
    layout="centered",
)

st.title("🌍 Lingua AI")
st.subheader("Twój osobisty asystent nauki języków obcych")

st.write(
    "Tłumacz teksty, poprawiaj błędy, "
    "udoskonalaj wypowiedzi i poznawaj gramatykę "
    "oraz słownictwo. Możesz również odsłuchiwać "
    "prawidłową wymowę słów i zdań."
)

st.divider()


# ============================================================
# WYBÓR TRYBU PRACY
# ============================================================

mode = st.radio(
    "Wybierz, co chcesz zrobić:",
    [
        "Tłumaczenie",
        "Korekta tekstu",
        "Naturalizacja tekstu",
        "Wyjaśnienie słownictwa i gramatyki",
        "Odsłuchiwanie wymowy",
    ],
    horizontal=False,
)


# ============================================================
# WYBÓR JĘZYKA
# ============================================================

selected_language = st.selectbox(
    "Wybierz język:",
    list(SUPPORTED_LANGUAGES.keys()),
)

target_language = SUPPORTED_LANGUAGES[selected_language]


# ============================================================
# DODATKOWE USTAWIENIA
# ============================================================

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


# ============================================================
# POLE TEKSTOWE
# ============================================================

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

user_text = st.text_area(
    "Wpisz tekst:",
    height=200,
    max_chars=text_limit,
    placeholder=text_placeholder,
)

character_count = len(user_text)

st.caption(
    f"Liczba znaków: {character_count} / {text_limit}"
)


# ============================================================
# OBSŁUGA PRZETWARZANIA TEKSTU
# ============================================================

def process_text():
    """
    Uruchamia wybraną funkcję Lingua AI
    i zapisuje wynik w sesji Streamlit.
    """

    cleaned_text = user_text.strip()

    if not cleaned_text:
        st.warning("Najpierw wpisz tekst.")
        return

    try:
        with st.spinner("Lingua AI analizuje tekst..."):

            if mode == "Tłumaczenie":
                result = translate_text(
                    cleaned_text,
                    target_language,
                )

            elif mode == "Korekta tekstu":
                result = correct_text(
                    cleaned_text,
                    target_language,
                )

            elif mode == "Naturalizacja tekstu":
                result = naturalize_text(
                    cleaned_text,
                    target_language,
                    selected_style,
                )

            elif mode == "Wyjaśnienie słownictwa i gramatyki":
                result = explain_language(
                    cleaned_text,
                    target_language,
                    selected_explanation_type,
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
        logger.exception(
            "Nieoczekiwany błąd aplikacji."
        )
        st.error(
            "Wystąpił nieoczekiwany błąd. "
            "Spróbuj ponownie."
        )


# ============================================================
# OBSŁUGA ODSŁUCHIWANIA AUDIO
# ============================================================

if mode == "Odsłuchiwanie wymowy":

    st.info(
        "Wpisz słowo lub zdanie w wybranym języku. "
        "Następnie przygotuj odtwarzacz, aby usłyszeć wymowę."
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

    # Wyświetlenie odtwarzacza tylko wtedy,
    # gdy tekst i język odpowiadają aktualnym ustawieniom.

    if (
        st.session_state.get("speech_html")
        and st.session_state.get("speech_text") == user_text.strip()
        and st.session_state.get("speech_language") == selected_language
    ):

        st.divider()
        st.subheader("Odtwarzacz wymowy")

        st.iframe(
            st.session_state["speech_html"],
            height=260,
)


# ============================================================
# PRZYCISK URUCHAMIAJĄCY PRZETWARZANIE
# ============================================================

else:

    if st.button(
        "🚀 Przetwórz tekst",
        type="primary",
        use_container_width=True,
    ):
        process_text()


# ============================================================
# WYŚWIETLANIE WYNIKU
# ============================================================

if (
    st.session_state.get("last_result")
    and st.session_state.get("last_mode") == mode
    and mode != "Odsłuchiwanie wymowy"
):

    st.divider()

    st.subheader("Wynik")

    last_mode = st.session_state.get("last_mode", "")

    st.caption(f"Tryb: {last_mode}")

    st.markdown(
        st.session_state["last_result"]
    )

    st.text_area(
        "Tekst do skopiowania:",
        value=st.session_state["last_result"],
        height=180,
    )


# ============================================================
# STOPKA
# ============================================================

st.divider()

st.caption(
    "Lingua AI V6.0 | Asystent nauki języków obcych"
)


