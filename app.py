
import streamlit as st
import logging

from pathlib import Path
from services.translator import (
    translate_text,
    SUPPORTED_LANGUAGES
)


# Konfiguracja logowania błędów
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

logger = logging.getLogger(__name__)


# Konfiguracja strony
st.set_page_config(
    page_title="Lingua AI",
    page_icon="🌍",
    layout="centered"
)


# Wygląd aplikacji
st.markdown("""
<style>
    .block-container {
        max-width: 850px;
        padding-top: 3rem;
    }

    .hero {
        background: linear-gradient(120deg, #172554, #2563eb);
        padding: 30px;
        border-radius: 18px;
        color: white;
        margin-bottom: 25px;
    }

    .hero h1 {
        color: white;
    }

    .hero p {
        color: #dbeafe;
    }

    .result {
        padding: 20px;
        border-radius: 12px;
        background: rgba(59, 130, 246, 0.08);
        border: 1px solid #93c5fd;
        font-size: 18px;
    }
</style>
""", unsafe_allow_html=True)


# Nagłówek
st.markdown("""
<div class="hero">
    <h1>🌍 Lingua AI</h1>
    <p>
        Twój osobisty asystent językowy AI.
        Tłumacz teksty z języka polskiego
        na wybrany język obcy.
    </p>
</div>
""", unsafe_allow_html=True)


# Formularz tłumaczenia
st.subheader("Co chcesz przetłumaczyć?")

with st.form("translation_form"):

    source_text = st.text_area(
        "Wpisz tekst po polsku",
        height=180,
        placeholder="Np. Cześć! Jak minął Ci dzień?"
    )

    selected_language = st.selectbox(
        "Wybierz język docelowy",
        options=list(SUPPORTED_LANGUAGES.keys()),
        index=0
    )

    submitted = st.form_submit_button(
        f"✨ Przetłumacz na język {selected_language.lower()}",
        type="primary",
        use_container_width=True
    )


# Tłumaczenie
if submitted:

    if not source_text.strip():

        st.warning("Najpierw wpisz tekst do tłumaczenia.")

    else:

        target_language = SUPPORTED_LANGUAGES[selected_language]

        try:

            with st.spinner("Tłumaczę tekst..."):

                translation = translate_text(
                    source_text,
                    target_language
                )

            st.success("Tłumaczenie gotowe!")

            st.subheader(
                f"🌍 Tłumaczenie – {selected_language}"
            )

            with st.container(border=True):
                st.write(translation)

            st.text_area(
                "Tekst do skopiowania",
                value=translation,
                height=120
            )

        except ValueError as error:

            logger.warning(
                "Błąd walidacji: %s",
                error
            )

            st.error(str(error))

        except Exception:

            logger.exception(
                "Nieoczekiwany błąd podczas tłumaczenia."
            )

            st.error(
                "Wystąpił błąd podczas tłumaczenia. "
                "Sprawdź konfigurację i połączenie z API."
            )

            st.info(
                "Szczegóły błędu zostały zapisane w logs/app.log."
            )


# Stopka
st.divider()

st.caption(
    "Lingua AI | Wersja 2.0 | Polski → Wybrany język"
)
