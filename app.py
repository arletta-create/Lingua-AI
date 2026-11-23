
import streamlit as st
import logging

from pathlib import Path

from services.translator import (
    translate_text,
    correct_text,
    naturalize_text,
    SUPPORTED_LANGUAGES,
    SUPPORTED_STYLES
)


# Konfiguracja logowania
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
</style>
""", unsafe_allow_html=True)


# Nagłówek
st.markdown("""
<div class="hero">
    <h1>🌍 Lingua AI</h1>
    <p>
        Twój osobisty asystent językowy AI.
        Tłumacz, poprawiaj i udoskonalaj teksty w językach obcych.
    </p>
</div>
""", unsafe_allow_html=True)


# Wybór funkcji
st.subheader("Wybierz funkcję")

mode = st.radio(
    "Co chcesz zrobić?",
    options=[
        "Tłumaczenie",
        "Korekta tekstu",
        "Naturalizacja tekstu"
    ],
    horizontal=True
)


# Wybór języka
selected_language = st.selectbox(
    "Wybierz język",
    options=list(SUPPORTED_LANGUAGES.keys())
)

target_language = SUPPORTED_LANGUAGES[selected_language]


# TŁUMACZENIE
if mode == "Tłumaczenie":

    st.subheader("🌍 Tłumaczenie tekstu")

    with st.form("translation_form"):

        source_text = st.text_area(
            "Wpisz tekst po polsku",
            height=180,
            placeholder="Np. Cześć! Jak minął Ci dzień?"
        )

        submitted = st.form_submit_button(
            "✨ Przetłumacz tekst",
            type="primary",
            use_container_width=True
        )

    if submitted:

        if not source_text.strip():
            st.warning("Najpierw wpisz tekst do tłumaczenia.")

        else:
            try:
                with st.spinner("Tłumaczę tekst..."):
                    translation = translate_text(
                        source_text,
                        target_language
                    )

                st.success("Tłumaczenie gotowe!")

                st.subheader(f"Tłumaczenie – {selected_language}")

                with st.container(border=True):
                    st.write(translation)

                st.text_area(
                    "Tekst do skopiowania",
                    value=translation,
                    height=120
                )

            except ValueError as error:
                logger.warning("Błąd walidacji: %s", error)
                st.error(str(error))

            except Exception:
                logger.exception("Błąd podczas tłumaczenia.")
                st.error(
                    "Wystąpił błąd podczas tłumaczenia. "
                    "Sprawdź konfigurację i połączenie z API."
                )


# KOREKTA TEKSTU
elif mode == "Korekta tekstu":

    st.subheader("✍️ Korekta tekstu obcojęzycznego")

    st.info(
        "Wpisz tekst w wybranym języku obcym. "
        "Lingua AI sprawdzi jego poprawność i wyjaśni błędy po polsku."
    )

    with st.form("correction_form"):

        source_text = st.text_area(
            f"Wpisz tekst w języku: {selected_language}",
            height=200,
            placeholder="Np. I has 25 years and I live in London since 2020."
        )

        submitted = st.form_submit_button(
            "✍️ Popraw mój tekst",
            type="primary",
            use_container_width=True
        )

    if submitted:

        if not source_text.strip():
            st.warning("Najpierw wpisz tekst do korekty.")

        else:
            try:
                with st.spinner("Sprawdzam tekst i analizuję błędy..."):
                    correction = correct_text(
                        source_text,
                        target_language
                    )

                st.success("Analiza tekstu gotowa!")

                st.subheader("Wynik korekty")

                with st.container(border=True):
                    st.markdown(correction)

                st.text_area(
                    "Wynik do skopiowania",
                    value=correction,
                    height=250
                )

            except ValueError as error:
                logger.warning("Błąd walidacji: %s", error)
                st.error(str(error))

            except Exception:
                logger.exception("Błąd podczas korekty tekstu.")
                st.error(
                    "Wystąpił błąd podczas korekty. "
                    "Sprawdź konfigurację i połączenie z API."
                )


# NATURALIZACJA TEKSTU
elif mode == "Naturalizacja tekstu":

    st.subheader("✨ Naturalizacja tekstu")

    st.info(
        "Przekształć tekst tak, aby brzmiał naturalnie "
        "dla rodzimego użytkownika wybranego języka."
    )

    with st.form("naturalization_form"):

        source_text = st.text_area(
            f"Wpisz tekst w języku: {selected_language}",
            height=200,
            placeholder="Np. I would like to ask you if you have time to meet with me tomorrow."
        )

        selected_style = st.selectbox(
            "Wybierz styl wypowiedzi",
            options=SUPPORTED_STYLES,
            index=1
        )

        submitted = st.form_submit_button(
            "✨ Ulepsz mój tekst",
            type="primary",
            use_container_width=True
        )

    if submitted:

        if not source_text.strip():
            st.warning("Najpierw wpisz tekst do naturalizacji.")

        else:
            try:
                with st.spinner("Ulepszam tekst..."):
                    naturalized = naturalize_text(
                        source_text,
                        target_language,
                        selected_style
                    )

                st.success("Naturalizacja tekstu gotowa!")

                st.subheader(
                    f"Naturalna wersja – {selected_language}"
                )

                st.caption(f"Wybrany styl: {selected_style}")

                with st.container(border=True):
                    st.write(naturalized)

                st.text_area(
                    "Tekst do skopiowania",
                    value=naturalized,
                    height=180
                )

            except ValueError as error:
                logger.warning("Błąd walidacji: %s", error)
                st.error(str(error))

            except Exception:
                logger.exception("Błąd podczas naturalizacji tekstu.")
                st.error(
                    "Wystąpił błąd podczas naturalizacji. "
                    "Sprawdź konfigurację i połączenie z API."
                )


# Stopka
st.divider()

st.caption(
    "Lingua AI | Wersja 4.0 | Tłumaczenie, korekta i naturalizacja"
)


