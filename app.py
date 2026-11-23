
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
    "oraz słownictwo."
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

user_text = st.text_area(
    "Wpisz tekst:",
    height=200,
    max_chars=MAX_TEXT_LENGTH,
    placeholder="Wpisz tutaj tekst, który chcesz przeanalizować...",
)

character_count = len(user_text)

st.caption(
    f"Liczba znaków: {character_count} / {MAX_TEXT_LENGTH}"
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
# PRZYCISK URUCHAMIAJĄCY
# ============================================================

if st.button(
    "🚀 Przetwórz tekst",
    type="primary",
    use_container_width=True,
):
    process_text()


# ============================================================
# WYŚWIETLANIE WYNIKU
# ============================================================

if st.session_state.get("last_result"):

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
    "Lingua AI V5.0 | Asystent nauki języków obcych"
)


