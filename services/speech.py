
import json


MAX_SPEECH_TEXT_LENGTH = 500

SUPPORTED_SPEECH_LANGUAGES = {
    "Angielski": "en-US",
    "Niemiecki": "de-DE",
    "Hiszpański": "es-ES",
    "Francuski": "fr-FR",
    "Włoski": "it-IT",
}


def validate_speech_text(text: str) -> str:
    """Sprawdza tekst przeznaczony do odtworzenia."""

    if not isinstance(text, str):
        raise ValueError("Tekst musi być ciągiem znaków.")

    text = text.strip()

    if not text:
        raise ValueError(
            "Wpisz tekst, którego wymowę chcesz usłyszeć."
        )

    if len(text) > MAX_SPEECH_TEXT_LENGTH:
        raise ValueError(
            f"Tekst może mieć maksymalnie "
            f"{MAX_SPEECH_TEXT_LENGTH} znaków."
        )

    return text


def get_speech_player_html(text: str, language: str) -> str:
    """Tworzy odtwarzacz wymowy działający w przeglądarce."""

    text = validate_speech_text(text)

    if language not in SUPPORTED_SPEECH_LANGUAGES:
        raise ValueError("Wybrany język nie jest obsługiwany.")

    language_code = SUPPORTED_SPEECH_LANGUAGES[language]

    js_text = json.dumps(text, ensure_ascii=True)

    js_text = (
        js_text.replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )

    js_language = json.dumps(language_code)

    return f"""
    <!DOCTYPE html>
    <html lang="pl">
    <head>
        <meta charset="UTF-8">

        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 0;
                padding: 12px;
                color: #333;
            }}

            .player {{
                background: #f7f8fa;
                border-radius: 12px;
                padding: 18px;
            }}

            .controls {{
                display: flex;
                gap: 10px;
                flex-wrap: wrap;
                margin-bottom: 16px;
            }}

            button {{
                border: none;
                border-radius: 8px;
                padding: 11px 18px;
                font-size: 14px;
                cursor: pointer;
            }}

            button:disabled {{
                opacity: 0.5;
                cursor: not-allowed;
            }}

            .play {{
                background: #2463eb;
                color: white;
            }}

            .stop {{
                background: #e5e7eb;
                color: #333;
            }}

            .settings {{
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 15px;
            }}

            label {{
                display: block;
                font-size: 13px;
                font-weight: bold;
                margin-bottom: 7px;
            }}

            select, input {{
                width: 100%;
                box-sizing: border-box;
            }}

            select {{
                padding: 9px;
                border-radius: 7px;
                border: 1px solid #ccc;
                background: white;
            }}

            .status {{
                font-size: 12px;
                color: #666;
                margin-top: 14px;
            }}

            @media (max-width: 450px) {{
                .settings {{
                    grid-template-columns: 1fr;
                }}
            }}
        </style>
    </head>

    <body>
        <div class="player">

            <div class="controls">
                <button class="play" id="playButton">
                    ▶ Odsłuchaj wymowę
                </button>

                <button class="stop" id="stopButton">
                    ■ Zatrzymaj
                </button>
            </div>

            <div class="settings">

                <div>
                    <label for="voiceSelect">Wybierz głos</label>
                    <select id="voiceSelect">
                        <option value="">Głos domyślny</option>
                    </select>
                </div>

                <div>
                    <label for="rateInput">
                        Szybkość wymowy:
                        <span id="rateValue">0.8</span>
                    </label>

                    <input
                        type="range"
                        id="rateInput"
                        min="0.6"
                        max="1.2"
                        step="0.1"
                        value="0.8"
                    >
                </div>

            </div>

            <div class="status" id="status">
                Przygotowywanie odtwarzacza...
            </div>

        </div>

        <script>
            const textToSpeak = {js_text};
            const languageCode = {js_language};

            const playButton =
                document.getElementById("playButton");

            const stopButton =
                document.getElementById("stopButton");

            const voiceSelect =
                document.getElementById("voiceSelect");

            const rateInput =
                document.getElementById("rateInput");

            const rateValue =
                document.getElementById("rateValue");

            const status =
                document.getElementById("status");

            let availableVoices = [];

            const speechSupported =
                "speechSynthesis" in window &&
                "SpeechSynthesisUtterance" in window;

            function loadVoices() {{
                if (!speechSupported) {{
                    status.textContent =
                        "Twoja przeglądarka nie obsługuje syntezy mowy.";

                    playButton.disabled = true;
                    stopButton.disabled = true;
                    return;
                }}

                const allVoices =
                    window.speechSynthesis.getVoices();

                const languagePrefix =
                    languageCode.split("-")[0].toLowerCase();

                availableVoices = allVoices.filter(voice =>
                    voice.lang.toLowerCase().startsWith(languagePrefix)
                );

                voiceSelect.innerHTML =
                    '<option value="">Głos domyślny</option>';

                availableVoices.forEach((voice, index) => {{
                    const option =
                        document.createElement("option");

                    option.value = String(index);

                    option.textContent =
                        voice.name + " (" + voice.lang + ")";

                    voiceSelect.appendChild(option);
                }});

                if (availableVoices.length > 0) {{
                    status.textContent =
                        "Dostępne głosy: " +
                        availableVoices.length;
                }} else {{
                    status.textContent =
                        "Nie znaleziono głosów dla tego języka. "
                        + "Możesz spróbować głosu domyślnego.";
                }}
            }}

            rateInput.addEventListener("input", () => {{
                rateValue.textContent = rateInput.value;
            }});

            playButton.addEventListener("click", () => {{
                if (!speechSupported) {{
                    status.textContent =
                        "Synteza mowy nie jest dostępna.";
                    return;
                }}

                window.speechSynthesis.cancel();

                const utterance =
                    new SpeechSynthesisUtterance(textToSpeak);

                utterance.lang = languageCode;
                utterance.rate = Number(rateInput.value);

                const selectedIndex = voiceSelect.value;

                if (selectedIndex !== "") {{
                    utterance.voice =
                        availableVoices[Number(selectedIndex)];
                }}

                utterance.onstart = () => {{
                    status.textContent =
                        "Odtwarzanie wymowy...";
                }};

                utterance.onend = () => {{
                    status.textContent =
                        "Odtwarzanie zakończone.";
                }};

                utterance.onerror = (event) => {{
                    status.textContent =
                        "Nie udało się odtworzyć dźwięku: "
                        + event.error;
                }};

                window.speechSynthesis.speak(utterance);
            }});

            stopButton.addEventListener("click", () => {{
                if (speechSupported) {{
                    window.speechSynthesis.cancel();

                    status.textContent =
                        "Odtwarzanie zatrzymane.";
                }} else {{
                    status.textContent =
                        "Synteza mowy nie jest dostępna.";
                }}
            }});

            if (speechSupported) {{
                loadVoices();

                window.speechSynthesis.onvoiceschanged =
                    loadVoices;
            }} else {{
                loadVoices();
            }}
        </script>
    </body>
    </html>
    """

