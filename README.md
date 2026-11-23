# Lingua AI 🌍
### Inteligentny asystent językowy wykorzystujący sztuczną inteligencję

## 1. Opis projektu

**Lingua AI** to aplikacja internetowa wspomagająca naukę języków obcych, opracowana z wykorzystaniem języka Python oraz modeli sztucznej inteligencji OpenAI.

Głównym celem projektu jest stworzenie inteligentnego asystenta językowego, który ułatwia tłumaczenie tekstów, poprawianie błędów językowych, rozwijanie słownictwa oraz doskonalenie umiejętności komunikacyjnych.

Aplikacja jest rozwijana etapowo. Każda kolejna wersja będzie rozszerzać jej funkcjonalność o nowe narzędzia wspomagające naukę języków obcych.

## 2. Cel projektu

Celem projektu jest stworzenie praktycznego i intuicyjnego narzędzia, które wykorzystuje możliwości sztucznej inteligencji do wspierania użytkowników w nauce języków obcych.

Lingua AI ma umożliwiać:
- tłumaczenie tekstów z zachowaniem naturalnego brzmienia wypowiedzi,
- poprawianie błędów gramatycznych i językowych,
- doskonalenie stylu wypowiedzi,
- wyjaśnianie zagadnień gramatycznych,
- rozwijanie słownictwa,
- naukę poprawnej wymowy.

## 3. Wykorzystane technologie

Projekt wykorzystuje następujące technologie i biblioteki:

| Technologia | Zastosowanie |
|---|---|
| Python | Główny język programowania |
| Streamlit | Budowa interfejsu użytkownika |
| OpenAI API | Integracja z modelami sztucznej inteligencji |
| GPT-4o | Generowanie tłumaczeń |
| python-dotenv | Zarządzanie zmiennymi środowiskowymi |
| SQLite | Planowane przechowywanie historii |
| OpenAI Text-to-Speech | Planowane generowanie wymowy |

## 4. Aktualny stan projektu – wersja 1.0

**Status: Zaimplementowana i działająca wersja podstawowa.**

Aktualna wersja aplikacji umożliwia tłumaczenie tekstów z języka polskiego na język angielski z wykorzystaniem modelu GPT-4o.

Dostępne funkcjonalności:
- wprowadzanie tekstu w języku polskim,
- automatyczne generowanie tłumaczenia na język angielski,
- prezentowanie wyniku w interfejsie aplikacji,
- możliwość skopiowania wygenerowanego tłumaczenia,
- podstawowa walidacja danych wejściowych,
- obsługa błędów komunikacji z API,
- zapisywanie informacji o błędach w pliku logów.

## 5. Plan rozwoju aplikacji

Projekt będzie rozwijany w kolejnych etapach.

### Wersja 2.0 – Tłumaczenie wielojęzyczne
- możliwość wyboru języka docelowego,
- rozszerzenie tłumaczenia o kolejne języki obce,
- dostosowanie instrukcji modelu do wybranego języka.

### Wersja 3.0 – Korekta tekstów
- analiza tekstów w językach obcych,
- wykrywanie błędów gramatycznych i ortograficznych,
- proponowanie poprawnych wersji wypowiedzi.

### Wersja 4.0 – Naturalizacja wypowiedzi
- poprawianie stylu tekstów,
- tworzenie bardziej naturalnych i płynnych wypowiedzi,
- dostosowywanie tonu do kontekstu i sytuacji komunikacyjnej.

### Wersja 5.0 – Nauka słownictwa i gramatyki
- wyjaśnianie znaczenia słów i wyrażeń,
- analiza konstrukcji gramatycznych,
- prezentowanie przykładów użycia,
- wspomaganie rozumienia zasad językowych.

### Wersja 6.0 – Generowanie wymowy
- generowanie nagrań audio,
- odtwarzanie poprawnej wymowy,
- możliwość odsłuchiwania przetłumaczonych tekstów.

### Wersja 7.0 – Historia i baza danych
- zapisywanie historii tłumaczeń,
- przechowywanie korekt i wyników pracy,
- możliwość przeglądania wcześniejszych wpisów,
- wykorzystanie bazy danych SQLite.

## 6. Struktura projektu

Aktualna struktura katalogów:

```text
Aplikacja_do_nauki_jezyka/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
└── services/
    ├── __init__.py
    └── translator.py
```

Opis najważniejszych plików:

- `app.py` – główny plik aplikacji, odpowiedzialny za interfejs użytkownika i obsługę procesu tłumaczenia.
- `config.py` – konfiguracja aplikacji oraz pobieranie klucza API ze zmiennych środowiskowych.
- `requirements.txt` – lista bibliotek wymaganych do uruchomienia projektu.
- `services/translator.py` – moduł odpowiedzialny za komunikację z OpenAI API i generowanie tłumaczeń.
- `.env` – lokalny plik przechowujący klucz API.
- `.gitignore` – określa pliki i katalogi wykluczone z repozytorium Git.

## 7. Instalacja i uruchomienie

### Wymagania

Do uruchomienia aplikacji wymagane są:
- Python,
- pip,
- klucz API OpenAI,
- dostęp do Internetu.

### Krok 1. Pobranie projektu

Sklonuj repozytorium:

```bash
git clone ADRES_REPOZYTORIUM
```

Przejdź do katalogu projektu:

```bash
cd Aplikacja_do_nauki_jezyka
```

### Krok 2. Utworzenie środowiska

Przykładowo przy użyciu Conda:

```bash
conda create -n od_zera_do_ai python=3.11
conda activate od_zera_do_ai
```

### Krok 3. Instalacja bibliotek

```bash
python -m pip install -r requirements.txt
```

### Krok 4. Konfiguracja klucza API

W głównym katalogu projektu utwórz plik `.env` i umieść w nim:

```env
OPENAI_API_KEY=twoj_klucz_api
```

Należy zastąpić przykładową wartość własnym kluczem API OpenAI.

**Uwaga:** Plik `.env` zawiera poufne dane i nie powinien być publikowany w repozytorium GitHub.

### Krok 5. Uruchomienie aplikacji

W terminalu wpisz:

```bash
python -m streamlit run app.py
```

Aplikacja zostanie uruchomiona lokalnie i będzie dostępna w przeglądarce internetowej.

## 8. Bezpieczeństwo

W projekcie zastosowano podstawowe rozwiązania związane z ochroną danych konfiguracyjnych:
- klucz API przechowywany jest w pliku `.env`,
- plik `.env` jest wykluczony z repozytorium za pomocą `.gitignore`,
- katalog logów jest wykluczony z repozytorium,
- pliki tymczasowe Pythona nie są przechowywane w repozytorium.

## 9. Możliwości dalszego rozwoju

W przyszłości aplikacja może zostać rozszerzona o:
- system ćwiczeń językowych,
- interaktywne quizy,
- zestawy słówek do nauki,
- analizę postępów użytkownika,
- personalizację poziomu trudności,
- konwersację z asystentem AI w wybranym języku.

## 10. Podsumowanie

Lingua AI jest projektem rozwijanym etapowo, którego głównym założeniem jest wykorzystanie sztucznej inteligencji do ułatwienia nauki języków obcych.

Pierwsza wersja aplikacji realizuje podstawową funkcję tłumaczenia tekstów z języka polskiego na angielski. Kolejne etapy rozwoju zakładają stopniowe rozszerzanie możliwości systemu o korektę tekstów, analizę gramatyczną, generowanie wymowy oraz przechowywanie historii działań użytkownika.

Projekt stanowi praktyczne zastosowanie języka Python, integracji z API oraz technologii sztucznej inteligencji.

---

**Nazwa projektu:** Lingua AI  
**Wersja:** 1.0  
**Status:** Wersja podstawowa – działająca  
**Technologie:** Python, Streamlit, OpenAI API  

## Informacje o projekcie

Lingua AI jest aplikacją rozwijaną w ramach projektu edukacyjnego.
Jej celem jest wykorzystanie sztucznej inteligencji
do wspomagania nauki języków obcych.

Projekt jest rozwijany etapowo, a kolejne wersje
będą rozszerzać jego funkcjonalności.

## Aktualny status projektu

Aplikacja znajduje się na etapie pierwszej działającej wersji (V1.0).

Obecnie użytkownik może wprowadzić tekst w języku polskim
i otrzymać jego tłumaczenie na język angielski.

Tłumaczenie jest generowane z wykorzystaniem modelu GPT-4o
za pośrednictwem OpenAI API.

Kolejne etapy rozwoju projektu będą obejmować rozszerzenie
obsługi języków oraz dodanie funkcji wspomagających naukę.