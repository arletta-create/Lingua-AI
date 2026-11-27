
from datetime import date

from services.history import (
    get_daily_challenge,
    save_daily_challenge,
)


CHALLENGES = {
    "Angielski": [
        "Napisz 5 zdań o swoim typowym dniu po angielsku.",
        "Opisz swoje ulubione miejsce i wyjaśnij, dlaczego je lubisz.",
        "Napisz krótką wiadomość do znajomego, proponując wspólne spotkanie.",
        "Wymień 5 rzeczy, które zrobiłeś wczoraj, używając czasu Past Simple.",
        "Opisz swoje plany na najbliższy weekend.",
        "Napisz krótką opinię o filmie lub książce, którą lubisz.",
        "Przedstaw się w 6 zdaniach, uwzględniając swoje zainteresowania.",
    ],
    "Niemiecki": [
        "Napisz 5 zdań o swoim typowym dniu po niemiecku.",
        "Opisz swoje ulubione miejsce i wyjaśnij, dlaczego je lubisz.",
        "Napisz krótką wiadomość do znajomego, proponując wspólne spotkanie.",
        "Wymień 5 rzeczy, które zrobiłeś wczoraj, używając czasu Perfekt.",
        "Opisz swoje plany na najbliższy weekend.",
        "Napisz krótką opinię o filmie lub książce, którą lubisz.",
        "Przedstaw się w 6 zdaniach, uwzględniając swoje zainteresowania.",
    ],
    "Hiszpański": [
        "Napisz 5 zdań o swoim typowym dniu po hiszpańsku.",
        "Opisz swoje ulubione miejsce i wyjaśnij, dlaczego je lubisz.",
        "Napisz krótką wiadomość do znajomego, proponując wspólne spotkanie.",
        "Opowiedz w 5 zdaniach, co robiłeś wczoraj.",
        "Opisz swoje plany na najbliższy weekend.",
        "Napisz krótką opinię o filmie lub książce, którą lubisz.",
        "Przedstaw się w 6 zdaniach, uwzględniając swoje zainteresowania.",
    ],
    "Francuski": [
        "Napisz 5 zdań o swoim typowym dniu po francusku.",
        "Opisz swoje ulubione miejsce i wyjaśnij, dlaczego je lubisz.",
        "Napisz krótką wiadomość do znajomego, proponując wspólne spotkanie.",
        "Opowiedz w 5 zdaniach, co robiłeś wczoraj.",
        "Opisz swoje plany na najbliższy weekend.",
        "Napisz krótką opinię o filmie lub książce, którą lubisz.",
        "Przedstaw się w 6 zdaniach, uwzględniając swoje zainteresowania.",
    ],
    "Włoski": [
        "Napisz 5 zdań o swoim typowym dniu po włosku.",
        "Opisz swoje ulubione miejsce i wyjaśnij, dlaczego je lubisz.",
        "Napisz krótką wiadomość do znajomego, proponując wspólne spotkanie.",
        "Opowiedz w 5 zdaniach, co robiłeś wczoraj.",
        "Opisz swoje plany na najbliższy weekend.",
        "Napisz krótką opinię o filmie lub książce, którą lubisz.",
        "Przedstaw się w 6 zdaniach, uwzględniając swoje zainteresowania.",
    ],
}


def get_or_create_daily_challenge(profile_id, language, challenge_date=None):
    """Pobiera wyzwanie na dany dzień lub tworzy nowe."""

    if language not in CHALLENGES:
        raise ValueError("Wybrany język nie jest obsługiwany.")

    if challenge_date is None:
        challenge_date = date.today().isoformat()

    existing_challenge = get_daily_challenge(
        profile_id,
        challenge_date,
    )

    if existing_challenge:
        return existing_challenge

    tasks = CHALLENGES[language]

    day_number = date.fromisoformat(challenge_date).toordinal()
    challenge_index = day_number % len(tasks)

    challenge_text = tasks[challenge_index]

    return save_daily_challenge(
        profile_id=profile_id,
        challenge_date=challenge_date,
        language=language,
        challenge_text=challenge_text,
    )
