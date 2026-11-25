
"""Katalog gotowych ćwiczeń gramatycznych Lingua AI."""

GRAMMAR_CATALOG = {
    "Angielski": [
        # A1-A2 – CZASY GRAMATYCZNE
        {
            "id": "en_a1_001",
            "level": "A1-A2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Tom _____ football every Saturday.",
            "options": [],
            "answer": "plays",
            "explanation": "W Present Simple dla he, she, it dodajemy końcówkę -s.",
            "hint": "Pamiętaj o trzeciej osobie liczby pojedynczej.",
        },
        {
            "id": "en_a1_002",
            "level": "A1-A2",
            "topic": "Czasy gramatyczne",
            "type": "multiple_choice",
            "question": "Look! The children _____ in the garden.",
            "options": ["play", "plays", "are playing", "played"],
            "answer": "are playing",
            "explanation": "Present Continuous opisuje czynność trwającą w chwili mówienia.",
            "hint": "Zwróć uwagę na słowo Look!",
        },

        # A1-A2 – CZASOWNIKI
        {
            "id": "en_a1_003",
            "level": "A1-A2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "She _____ speak German. (can)",
            "options": [],
            "answer": "can",
            "explanation": "Po czasowniku modalnym can używamy bezokolicznika bez to.",
            "hint": "Can nie zmienia formy dla she.",
        },
        {
            "id": "en_a1_004",
            "level": "A1-A2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "Choose the correct sentence.",
            "options": [
                "He don't like coffee.",
                "He doesn't like coffee.",
                "He doesn't likes coffee.",
                "He not like coffee.",
            ],
            "answer": "He doesn't like coffee.",
            "explanation": "W przeczeniu Present Simple dla he używamy doesn't i podstawowej formy czasownika.",
            "hint": "Po doesn't nie dodajemy końcówki -s.",
        },

        # A1-A2 – PRZEDIMKI I RODZAJNIKI
        {
            "id": "en_a1_005",
            "level": "A1-A2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "There is _____ orange on the table.",
            "options": [],
            "answer": "an",
            "explanation": "Przedimek an stosujemy przed wyrazami rozpoczynającymi się od samogłoski w wymowie.",
            "hint": "Orange zaczyna się od samogłoski.",
        },
        {
            "id": "en_a1_006",
            "level": "A1-A2",
            "topic": "Przedimki i rodzajniki",
            "type": "multiple_choice",
            "question": "She is _____ teacher.",
            "options": ["a", "an", "the", "no article"],
            "answer": "a",
            "explanation": "Przedimek a stosujemy przed rzeczownikiem policzalnym w liczbie pojedynczej, gdy mówimy o nim ogólnie.",
            "hint": "Teacher zaczyna się od spółgłoski w wymowie.",
        },

        # A1-A2 – PRZYIMKI
        {
            "id": "en_a1_007",
            "level": "A1-A2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "My birthday is _____ May.",
            "options": [],
            "answer": "in",
            "explanation": "Przy miesiącach używamy przyimka in.",
            "hint": "Pomyśl o przyimku stosowanym przy miesiącach.",
        },
        {
            "id": "en_a1_008",
            "level": "A1-A2",
            "topic": "Przyimki",
            "type": "multiple_choice",
            "question": "The cat is _____ the table.",
            "options": ["under", "between", "during", "since"],
            "answer": "under",
            "explanation": "Under oznacza pod czymś.",
            "hint": "Kot znajduje się niżej niż stół.",
        },

        # A1-A2 – SZYK ZDANIA
        {
            "id": "en_a1_009",
            "level": "A1-A2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "_____ you like pizza?",
            "options": [],
            "answer": "Do",
            "explanation": "W pytaniach Present Simple z you używamy operatora do.",
            "hint": "Pytanie dotyczy preferencji.",
        },
        {
            "id": "en_a1_010",
            "level": "A1-A2",
            "topic": "Szyk zdania",
            "type": "multiple_choice",
            "question": "Choose the correct word order.",
            "options": [
                "Always I drink tea.",
                "I drink always tea.",
                "I always drink tea.",
                "I tea always drink.",
            ],
            "answer": "I always drink tea.",
            "explanation": "Przysłówek częstotliwości zwykle występuje przed głównym czasownikiem.",
            "hint": "Always umieszczamy przed drink.",
        },

        # A1-A2 – PRZYMIOTNIKI I PRZYSŁÓWKI
        {
            "id": "en_a1_011",
            "level": "A1-A2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "He is a _____ driver. (careful)",
            "options": [],
            "answer": "careful",
            "explanation": "Przed rzeczownikiem driver używamy przymiotnika careful.",
            "hint": "Opisujesz osobę, która prowadzi samochód.",
        },
        {
            "id": "en_a1_012",
            "level": "A1-A2",
            "topic": "Przymiotniki i przysłówki",
            "type": "multiple_choice",
            "question": "She sings _____.",
            "options": ["beautiful", "beautifully", "beauty", "more beautiful"],
            "answer": "beautifully",
            "explanation": "Przysłówek beautifully opisuje sposób wykonywania czynności.",
            "hint": "Opisujesz sposób śpiewania.",
        },

        # A1-A2 – TRYBY WARUNKOWE
        {
            "id": "en_a1_013",
            "level": "A1-A2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "If it rains, we _____ stay at home.",
            "options": [],
            "answer": "will",
            "explanation": "W pierwszym trybie warunkowym używamy will w zdaniu głównym.",
            "hint": "To możliwa sytuacja w przyszłości.",
        },
        {
            "id": "en_a1_014",
            "level": "A1-A2",
            "topic": "Tryby warunkowe",
            "type": "multiple_choice",
            "question": "If you heat ice above its melting point, it _____.",
            "options": ["melt", "melts", "will melted", "melting"],
            "answer": "melts",
            "explanation": "W zerowym trybie warunkowym używamy Present Simple w obu częściach zdania.",
            "hint": "To ogólna prawda dotycząca lodu.",
        },

        # A1-A2 – MOWA ZALEŻNA
        {
            "id": "en_a1_015",
            "level": "A1-A2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Anna says that she _____ tired.",
            "options": [],
            "answer": "is",
            "explanation": "Po says that możemy zachować czas teraźniejszy, gdy relacjonujemy aktualną wypowiedź.",
            "hint": "She wymaga formy is.",
        },
        {
            "id": "en_a1_016",
            "level": "A1-A2",
            "topic": "Mowa zależna",
            "type": "multiple_choice",
            "question": "John says: 'I am happy.' Choose the correct reported sentence.",
            "options": [
                "John says that he is happy.",
                "John says that I am happy.",
                "John say he happy.",
                "John says he are happy.",
            ],
            "answer": "John says that he is happy.",
            "explanation": "W mowie zależnej zaimek I zmienia się na he, ponieważ wypowiedź dotyczy Johna.",
            "hint": "Pamiętaj, kto wypowiedział zdanie.",
        },

        # A1-A2 – STRONA BIERNA
        {
            "id": "en_a1_017",
            "level": "A1-A2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "English _____ spoken in many countries.",
            "options": [],
            "answer": "is",
            "explanation": "W stronie biernej Present Simple używamy am/is/are oraz III formy czasownika.",
            "hint": "English jest rzeczownikiem w liczbie pojedynczej.",
        },
        {
            "id": "en_a1_018",
            "level": "A1-A2",
            "topic": "Strona bierna",
            "type": "multiple_choice",
            "question": "Choose the correct passive sentence.",
            "options": [
                "The room cleans every day.",
                "The room is cleaned every day.",
                "The room cleaned every day.",
                "The room are cleaned every day.",
            ],
            "answer": "The room is cleaned every day.",
            "explanation": "Strona bierna w Present Simple ma konstrukcję is/are + III forma czasownika.",
            "hint": "Room jest w liczbie pojedynczej.",
        },

        # A1-A2 – GRAMATYKA MIESZANA
        {
            "id": "en_a1_019",
            "level": "A1-A2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "There _____ two books on the desk.",
            "options": [],
            "answer": "are",
            "explanation": "There are stosujemy przed rzeczownikami w liczbie mnogiej.",
            "hint": "Two books oznacza liczbę mnogą.",
        },
        {
            "id": "en_a1_020",
            "level": "A1-A2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "My sister is _____ than me.",
            "options": ["tall", "taller", "tallest", "more tall"],
            "answer": "taller",
            "explanation": "Krótkie przymiotniki tworzą stopień wyższy przez dodanie końcówki -er.",
            "hint": "Porównujesz dwie osoby.",
        },

        # ============================================================
        # ANGIELSKI – POZIOM B1-B2
        # ============================================================

        {
            "id": "en_b1_001",
            "level": "B1-B2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "By the time we arrived, the film _____.",
            "options": [],
            "answer": "had started",
            "explanation": "Past Perfect opisuje czynność, która zakończyła się przed inną czynnością w przeszłości.",
            "hint": "Użyj czasu Past Perfect."
        },
        {
            "id": "en_b1_002",
            "level": "B1-B2",
            "topic": "Czasy gramatyczne",
            "type": "multiple_choice",
            "question": "Choose the correct sentence.",
            "options": [
                "I work here since 2022.",
                "I am working here since 2022.",
                "I have been working here since 2022.",
                "I worked here since 2022."
            ],
            "answer": "I have been working here since 2022.",
            "explanation": "Present Perfect Continuous opisuje czynność rozpoczętą w przeszłości, która nadal trwa.",
            "hint": "Pomyśl o czynności, która rozpoczęła się w przeszłości i trwa do teraz."
        },
        {
            "id": "en_b1_003",
            "level": "B1-B2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Despite the difficulties, she managed _____ the project on time.",
            "options": [],
            "answer": "to finish",
            "explanation": "Czasownik manage łączy się z bezokolicznikiem z to: manage to do something.",
            "hint": "Po manage używamy bezokolicznika z to."
        },
        {
            "id": "en_b1_004",
            "level": "B1-B2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "I look forward to _____ you again.",
            "options": [
                "see",
                "seeing",
                "to see",
                "seen"
            ],
            "answer": "seeing",
            "explanation": "W wyrażeniu look forward to słowo to jest przyimkiem, dlatego używamy formy gerund.",
            "hint": "Po look forward to używamy czasownika z końcówką -ing."
        },
        {
            "id": "en_b1_005",
            "level": "B1-B2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "She has always wanted to become _____ engineer.",
            "options": [],
            "answer": "an",
            "explanation": "Przedimek an stosujemy przed wyrazami rozpoczynającymi się od samogłoski w wymowie.",
            "hint": "Zwróć uwagę na pierwszą głoskę słowa engineer."
        },
        {
            "id": "en_b1_006",
            "level": "B1-B2",
            "topic": "Przedimki i rodzajniki",
            "type": "multiple_choice",
            "question": "Choose the correct sentence.",
            "options": [
                "The information I received was very useful.",
                "An information I received was very useful.",
                "A information I received was very useful.",
                "The informations I received were very useful."
            ],
            "answer": "The information I received was very useful.",
            "explanation": "Information jest rzeczownikiem niepoliczalnym. Nie używamy przed nim a/an ani liczby mnogiej informations.",
            "hint": "Information to rzeczownik niepoliczalny."
        },
        {
            "id": "en_b1_007",
            "level": "B1-B2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "She is responsible _____ organizing the annual conference.",
            "options": [],
            "answer": "for",
            "explanation": "Wyrażenie responsible for oznacza odpowiedzialny za coś.",
            "hint": "Zapamiętaj połączenie responsible + przyimek."
        },
        {
            "id": "en_b1_008",
            "level": "B1-B2",
            "topic": "Przyimki",
            "type": "multiple_choice",
            "question": "We arrived _____ the airport two hours before our flight.",
            "options": [
                "in",
                "on",
                "at",
                "to"
            ],
            "answer": "at",
            "explanation": "Czasownika arrive używamy z at w odniesieniu do konkretnych punktów i miejsc.",
            "hint": "Pomyśl o przyimku używanym z konkretnym punktem na mapie."
        },
        {
            "id": "en_b1_009",
            "level": "B1-B2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Rarely _____ such an impressive performance.",
            "options": [],
            "answer": "have I seen",
            "explanation": "Po Rarely na początku zdania stosujemy inwersję: operator występuje przed podmiotem.",
            "hint": "Po Rarely zastosuj inwersję."
        },
        {
            "id": "en_b1_010",
            "level": "B1-B2",
            "topic": "Szyk zdania",
            "type": "multiple_choice",
            "question": "Choose the sentence with the correct word order.",
            "options": [
                "She has finished already her homework.",
                "She already has her homework finished.",
                "She has already finished her homework.",
                "Already she has her homework finished."
            ],
            "answer": "She has already finished her homework.",
            "explanation": "Already zwykle umieszczamy między czasownikiem posiłkowym a głównym.",
            "hint": "Sprawdź pozycję already względem has i finished."
        },
        {
            "id": "en_b1_011",
            "level": "B1-B2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "The situation is becoming _____ difficult to manage.",
            "options": [],
            "answer": "increasingly",
            "explanation": "Increasingly to przysłówek oznaczający coraz bardziej. Modyfikuje przymiotnik difficult.",
            "hint": "Potrzebujesz przysłówka oznaczającego coraz bardziej."
        },
        {
            "id": "en_b1_012",
            "level": "B1-B2",
            "topic": "Przymiotniki i przysłówki",
            "type": "multiple_choice",
            "question": "He speaks English _____ than his brother.",
            "options": [
                "more fluent",
                "more fluently",
                "most fluently",
                "fluentlier"
            ],
            "answer": "more fluently",
            "explanation": "Porównujemy sposób wykonywania czynności, dlatego potrzebujemy przysłówka fluently. Stopień wyższy to more fluently.",
            "hint": "Opisz, jak mówi, a nie jaki jest."
        },
        {
            "id": "en_b1_013",
            "level": "B1-B2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "If I _____ about the meeting, I would have attended it.",
            "options": [],
            "answer": "had known",
            "explanation": "To trzeci tryb warunkowy. W części warunkowej używamy Past Perfect.",
            "hint": "Mówimy o niezrealizowanej sytuacji w przeszłości."
        },
        {
            "id": "en_b1_014",
            "level": "B1-B2",
            "topic": "Tryby warunkowe",
            "type": "multiple_choice",
            "question": "Unless you hurry, you _____ the last train.",
            "options": [
                "miss",
                "missed",
                "will miss",
                "would miss"
            ],
            "answer": "will miss",
            "explanation": "Unless oznacza if not. W pierwszym trybie warunkowym używamy Present Simple po unless i will w drugiej części.",
            "hint": "Unless oznacza if not. Rozważ pierwszy tryb warunkowy."
        },
        {
            "id": "en_b1_015",
            "level": "B1-B2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "He said that he _____ call me the following day.",
            "options": [],
            "answer": "would",
            "explanation": "W mowie zależnej will często zmienia się na would.",
            "hint": "Zamień will na odpowiednią formę czasu przeszłego."
        },
        {
            "id": "en_b1_016",
            "level": "B1-B2",
            "topic": "Mowa zależna",
            "type": "multiple_choice",
            "question": "She asked me, 'Where do you live?' Choose the correct reported speech sentence.",
            "options": [
                "She asked me where do I live.",
                "She asked me where I lived.",
                "She asked me where did I live.",
                "She asked me where I live do."
            ],
            "answer": "She asked me where I lived.",
            "explanation": "W pytaniach zależnych stosujemy szyk zdania oznajmującego. Present Simple zwykle cofa się do Past Simple.",
            "hint": "W pytaniu zależnym nie stosujemy szyku pytającego."
        },
        {
            "id": "en_b1_017",
            "level": "B1-B2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "The new bridge _____ next year.",
            "options": [],
            "answer": "will be opened",
            "explanation": "W stronie biernej Future Simple stosujemy will be + trzecią formę czasownika.",
            "hint": "Użyj konstrukcji will be + past participle."
        },
        {
            "id": "en_b1_018",
            "level": "B1-B2",
            "topic": "Strona bierna",
            "type": "multiple_choice",
            "question": "They are repairing the road. Choose the correct passive sentence.",
            "options": [
                "The road is repaired.",
                "The road has been repaired.",
                "The road is being repaired.",
                "The road was being repaired."
            ],
            "answer": "The road is being repaired.",
            "explanation": "Present Continuous w stronie biernej tworzymy za pomocą is/am/are + being + trzecia forma czasownika.",
            "hint": "Zachowaj czas Present Continuous w stronie biernej."
        },
        {
            "id": "en_b1_019",
            "level": "B1-B2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Despite _____ very tired, she continued working.",
            "options": [],
            "answer": "being",
            "explanation": "Po przyimku despite używamy rzeczownika lub formy gerund.",
            "hint": "Po despite nie używamy bezpośrednio bezokolicznika."
        },
        {
            "id": "en_b1_020",
            "level": "B1-B2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "Choose the grammatically correct sentence.",
            "options": [
                "Not only he was late, but he also forgot his homework.",
                "Not only was he late, but he also forgot his homework.",
                "Not only did he was late, but he also forgot his homework.",
                "Not only he did late, but he also forgot his homework."
            ],
            "answer": "Not only was he late, but he also forgot his homework.",
            "explanation": "Gdy Not only rozpoczyna zdanie, stosujemy inwersję.",
            "hint": "Po Not only na początku zdania zastosuj inwersję."
        },

        # ============================================================
        # ANGIELSKI – POZIOM C1-C2
        # ============================================================

        # ĆWICZENIE C1 – CZASY GRAMATYCZNE (01/20)
        {
            "id": "en_c1_001",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "By this time next year, she _____ working at the company for a decade.",
            "answer": "will have been",
            "explanation": "Future Perfect Continuous opisuje czynność, która będzie trwała przez określony czas do konkretnego momentu w przyszłości.",
            "hint": "Użyj czasu Future Perfect Continuous."
        },

        # ĆWICZENIE C1 – CZASY GRAMATYCZNE (02/20)
        {
            "id": "en_c1_002",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "She _____ the report for three hours before lunch.",
            "answer": "had been writing",
            "explanation": "Past Perfect Continuous podkreśla czas trwania czynności przed innym momentem w przeszłości.",
            "hint": "Czynność trwała przez pewien czas przed lunchem."
        },

        # ĆWICZENIE C1 – CZASOWNIKI (03/20)
        {
            "id": "en_c1_003",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "The committee appears _____ the proposal before making its decision.",
            "answer": "to have considered",
            "explanation": "Konstrukcja appear to have + past participle wskazuje, że dana czynność została wykonana wcześniej.",
            "hint": "Użyj bezokolicznika perfect."
        },

        # ĆWICZENIE C1 – CZASOWNIKI (04/20)
        {
            "id": "en_c1_004",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "Choose the correct verb form: I regret _____ you that your application has been rejected.",
            "options": [
                "to inform",
                "informing",
                "to have informed",
                "inform"
            ],
            "answer": "to inform",
            "explanation": "Regret to do something oznacza, że z przykrością przekazujemy jakąś informację. Regret doing something odnosi się do żalu z powodu wcześniejszego działania.",
            "hint": "Chodzi o przykrość związaną z przekazywaniem wiadomości."
        },

        # ĆWICZENIE C1 – PRZEDIMKI I RODZAJNIKI (05/20)
        {
            "id": "en_c1_005",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "It was _____ most comprehensive review published that year.",
            "answer": "the",
            "explanation": "Przed rzeczownikiem z przymiotnikiem w stopniu najwyższym zazwyczaj używamy przedimka określonego the.",
            "hint": "Zwróć uwagę na stopień najwyższy przymiotnika most comprehensive."
        },

        # ĆWICZENIE C1 – PRZEDIMKI I RODZAJNIKI (06/20)
        {
            "id": "en_c1_006",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Przedimki i rodzajniki",
            "type": "multiple_choice",
            "question": "Choose the correct article: She gave us _____ honest assessment of the situation.",
            "options": [
                "a",
                "an",
                "the",
                "no article"
            ],
            "answer": "an",
            "explanation": "Przed słowem rozpoczynającym się od samogłoski w wymowie używamy an. W słowie honest litera h jest niema.",
            "hint": "Liczy się wymowa pierwszego dźwięku, a nie pierwsza litera."
        },

        # ĆWICZENIE C1 – PRZYIMKI (07/20)
        {
            "id": "en_c1_007",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "The success of the project depends _____ several external factors.",
            "answer": "on",
            "explanation": "Poprawna konstrukcja to depend on something, czyli zależeć od czegoś.",
            "hint": "Zapamiętaj połączenie depend + przyimek."
        },

        # ĆWICZENIE C1 – PRZYIMKI (08/20)
        {
            "id": "en_c1_008",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Przyimki",
            "type": "multiple_choice",
            "question": "Choose the correct preposition: Her argument is based _____ reliable evidence.",
            "options": [
                "at",
                "in",
                "on",
                "for"
            ],
            "answer": "on",
            "explanation": "Poprawna konstrukcja to be based on something, czyli opierać się na czymś.",
            "hint": "Pomyśl o stałym połączeniu be based..."
        },

        # ĆWICZENIE C1 – SZYK ZDANIA (09/20)
        {
            "id": "en_c1_009",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Not until the final chapter _____ the significance of the discovery.",
            "answer": "did I understand",
            "explanation": "Po wyrażeniu Not until na początku zdania stosujemy inwersję, czyli operator did przed podmiotem.",
            "hint": "Zastosuj inwersję z użyciem did."
        },

        # ĆWICZENIE C1 – SZYK ZDANIA (10/20)
        {
            "id": "en_c1_010",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Szyk zdania",
            "type": "multiple_choice",
            "question": "Choose the correct sentence.",
            "options": [
                "Rarely I have seen such dedication.",
                "Rarely have I seen such dedication.",
                "Rarely I seen have such dedication.",
                "Rarely did I have seen such dedication."
            ],
            "answer": "Rarely have I seen such dedication.",
            "explanation": "Po przysłówkach ograniczających, takich jak rarely, na początku zdania stosujemy inwersję.",
            "hint": "Po Rarely czasownik posiłkowy występuje przed podmiotem."
        },

        # ĆWICZENIE C1 – PRZYMIOTNIKI I PRZYSŁÓWKI (11/20)
        {
            "id": "en_c1_011",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "The proposal was _____ criticised by several independent experts.",
            "answer": "widely",
            "explanation": "Widely to przysłówek opisujący zakres lub powszechność krytyki. Modyfikuje czasownik criticised.",
            "hint": "Potrzebujesz przysłówka określającego skalę krytyki."
        },

        # ĆWICZENIE C1 – PRZYMIOTNIKI I PRZYSŁÓWKI (12/20)
        {
            "id": "en_c1_012",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Przymiotniki i przysłówki",
            "type": "multiple_choice",
            "question": "Choose the correct word: The results were _____ surprising, given the circumstances.",
            "options": [
                "remark",
                "remarkable",
                "remarkably",
                "remarking"
            ],
            "answer": "remarkably",
            "explanation": "Remarkably jest przysłówkiem, który wzmacnia przymiotnik surprising.",
            "hint": "Szukasz przysłówka opisującego przymiotnik surprising."
        },

        # ĆWICZENIE C1 – TRYBY WARUNKOWE (13/20)
        {
            "id": "en_c1_013",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "_____ I known about the consequences, I would have acted differently.",
            "answer": "Had",
            "explanation": "W trzecim trybie warunkowym można zastosować inwersję: Had I known zamiast If I had known.",
            "hint": "Użyj inwersji z Past Perfect."
        },

        # ĆWICZENIE C1 – TRYBY WARUNKOWE (14/20)
        {
            "id": "en_c1_014",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Tryby warunkowe",
            "type": "multiple_choice",
            "question": "Choose the correct mixed conditional sentence.",
            "options": [
                "If I had studied medicine, I would be a doctor now.",
                "If I studied medicine, I would have been a doctor now.",
                "If I have studied medicine, I would be a doctor now.",
                "If I would have studied medicine, I am a doctor now."
            ],
            "answer": "If I had studied medicine, I would be a doctor now.",
            "explanation": "Mixed Conditional łączy przeszły warunek (Past Perfect) z obecnym skutkiem (would + bezokolicznik).",
            "hint": "Warunek dotyczy przeszłości, a rezultat teraźniejszości."
        },

        # ĆWICZENIE C1 – MOWA ZALEŻNA (15/20)
        {
            "id": "en_c1_015",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "She denied _____ any confidential information to the press.",
            "answer": "having leaked",
            "explanation": "Po czasowniku deny używamy formy gerund. Having leaked podkreśla, że czynność miała miejsce wcześniej.",
            "hint": "Po deny zastosuj konstrukcję z czasownikiem w formie -ing."
        },

        # ĆWICZENIE C1 – MOWA ZALEŻNA (16/20)
        {
            "id": "en_c1_016",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Mowa zależna",
            "type": "multiple_choice",
            "question": "Choose the correct reported speech: He said, 'I wish I had taken the opportunity.'",
            "options": [
                "He said that he wishes he had taken the opportunity.",
                "He said that he wished he had taken the opportunity.",
                "He said that he wished he would take the opportunity.",
                "He said that he has wished he took the opportunity."
            ],
            "answer": "He said that he wished he had taken the opportunity.",
            "explanation": "W mowie zależnej po czasowniku w czasie przeszłym zwykle cofamy czas wish do wished. Konstrukcja had taken pozostaje w Past Perfect.",
            "hint": "Zwróć uwagę na cofnięcie czasu w zdaniu podrzędnym."
        },

        # ĆWICZENIE C1 – STRONA BIERNA (17/20)
        {
            "id": "en_c1_017",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "The suspect is believed _____ the country before the investigation began.",
            "answer": "to have left",
            "explanation": "Konstrukcja is believed to have + past participle opisuje czynność, która prawdopodobnie wydarzyła się wcześniej.",
            "hint": "Użyj bezokolicznika perfect w stronie biernej."
        },

        # ĆWICZENIE C1 – STRONA BIERNA (18/20)
        {
            "id": "en_c1_018",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Strona bierna",
            "type": "multiple_choice",
            "question": "Choose the correct passive construction.",
            "options": [
                "The documents are thought to destroy.",
                "The documents are thought to have been destroyed.",
                "The documents thought to have destroyed.",
                "The documents are thinking to be destroyed."
            ],
            "answer": "The documents are thought to have been destroyed.",
            "explanation": "Konstrukcja are thought to have been destroyed łączy stronę bierną z bezokolicznikiem perfect w stronie biernej.",
            "hint": "Dokumenty zostały zniszczone wcześniej, więc potrzebujesz have been + III forma."
        },

        # ĆWICZENIE C1 – GRAMATYKA MIESZANA (19/20)
        {
            "id": "en_c1_019",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Much _____ I admire his achievements, I cannot support his methods.",
            "answer": "as",
            "explanation": "Konstrukcja Much as oznacza chociaż bardzo i wprowadza zdanie przyzwalające.",
            "hint": "To formalna konstrukcja oznaczająca although."
        },

        # ĆWICZENIE C1 – GRAMATYKA MIESZANA (20/20)
        {
            "id": "en_c1_020",
            "language": "Angielski",
            "level": "C1-C2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "Choose the correct formal conditional sentence.",
            "options": [
                "Were the company to expand, it would need additional staff.",
                "Was the company to expand, it will need additional staff.",
                "If the company would expand, it needed additional staff.",
                "Were the company expand, it would need additional staff."
            ],
            "answer": "Were the company to expand, it would need additional staff.",
            "explanation": "Formalny drugi tryb warunkowy może wykorzystywać inwersję Were + podmiot + to + czasownik.",
            "hint": "Zwróć uwagę na formalną inwersję zamiast konstrukcji If."
        },
            # Angielski | C1-C2 | Czasy gramatyczne | Ćwiczenie 21
        {
            "id": "en_c1_021",
            "level": "C1-C2",
            "topic": "Czasy gramatyczne",
            "type": "multiple_choice",
            "question": "By the time the committee reaches its final decision, the researchers _____ the data for nearly three years.",
            "options": [
                "will have been analysing",
                "will be analysed",
                "would have analysed",
                "have been analysing"
            ],
            "answer": "will have been analysing",
            "explanation": "Future Perfect Continuous podkreśla czas trwania czynności, która będzie kontynuowana aż do określonego momentu w przyszłości. Konstrukcja: will have been + czasownik z końcówką -ing.",
            "hint": "Zwróć uwagę na określenie czasu trwania czynności oraz punkt odniesienia w przyszłości.",
        },
    ],

    "Niemiecki": [
        # ============================================================
        # NIEMIECKI – POZIOM A1-A2
        # ============================================================

        # ĆWICZENIE A1 – CZASY GRAMATYCZNE (01/20)
        {
            "id": "de_a1_001",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Jeden Morgen _____ ich um sieben Uhr auf.",
            "answer": "stehe",
            "explanation": "Czasownik aufstehen jest rozdzielnie złożony. W zdaniu oznajmującym jego odmieniona część steht na drugim miejscu, a przedrostek auf na końcu.",
            "hint": "Czasownik to aufstehen. Odmień go dla ich."
        },

        # ĆWICZENIE A1 – CZASY GRAMATYCZNE (02/20)
        {
            "id": "de_a1_002",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Czasy gramatyczne",
            "type": "multiple_choice",
            "question": "Wähle die richtige Perfekt-Form: Ich _____ gestern einen Film gesehen.",
            "options": [
                "habe",
                "bin",
                "hat",
                "seid"
            ],
            "answer": "habe",
            "explanation": "Czasownik sehen tworzy Perfekt z czasownikiem posiłkowym haben. Poprawna konstrukcja to ich habe gesehen.",
            "hint": "Czasownik sehen tworzy Perfekt z haben."
        },

        # ĆWICZENIE A1 – CZASOWNIKI (03/20)
        {
            "id": "de_a1_003",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Meine Schwester _____ sehr gut Deutsch.",
            "answer": "spricht",
            "explanation": "Czasownik sprechen w trzeciej osobie liczby pojedynczej przyjmuje formę spricht.",
            "hint": "Odmień sprechen dla er, sie, es."
        },

        # ĆWICZENIE A1 – CZASOWNIKI (04/20)
        {
            "id": "de_a1_004",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "Wähle die richtige Form: Wir _____ heute nicht arbeiten.",
            "options": [
                "muss",
                "müssen",
                "musst",
                "müsst"
            ],
            "answer": "müssen",
            "explanation": "Czasownik modalny müssen dla wir przyjmuje formę müssen. Drugi czasownik występuje na końcu zdania w bezokoliczniku.",
            "hint": "Odmień müssen dla wir."
        },

        # ĆWICZENIE A1 – PRZEDIMKI I RODZAJNIKI (05/20)
        {
            "id": "de_a1_005",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "Das ist _____ Apfel.",
            "answer": "ein",
            "explanation": "Apfel jest rodzaju męskiego: der Apfel. W mianowniku z rodzajnikiem nieokreślonym używamy ein.",
            "hint": "Sprawdź rodzaj rzeczownika Apfel."
        },

        # ĆWICZENIE A1 – PRZEDIMKI I RODZAJNIKI (06/20)
        {
            "id": "de_a1_006",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Przedimki i rodzajniki",
            "type": "multiple_choice",
            "question": "Welcher Artikel ist richtig? _____ Mädchen spielt im Garten.",
            "options": [
                "Der",
                "Die",
                "Das",
                "Den"
            ],
            "answer": "Das",
            "explanation": "Rzeczownik Mädchen jest rodzaju nijakiego, dlatego używamy rodzajnika das.",
            "hint": "Rzeczowniki zakończone na -chen są rodzaju nijakiego."
        },

        # ĆWICZENIE A1 – PRZYIMKI (07/20)
        {
            "id": "de_a1_007",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Ich fahre _____ Berlin.",
            "answer": "nach",
            "explanation": "Przy nazwach miast bez rodzajnika używamy najczęściej przyimka nach, gdy mówimy o kierunku podróży.",
            "hint": "Chodzi o podróż do miasta."
        },

        # ĆWICZENIE A1 – PRZYIMKI (08/20)
        {
            "id": "de_a1_008",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Przyimki",
            "type": "multiple_choice",
            "question": "Wähle die richtige Präposition: Das Buch liegt _____ dem Tisch.",
            "options": [
                "auf",
                "nach",
                "mit",
                "von"
            ],
            "answer": "auf",
            "explanation": "Auf dem Tisch oznacza na stole. Przyimek auf w tym zdaniu opisuje miejsce, dlatego występuje z celownikiem (Dativ).",
            "hint": "Książka znajduje się na powierzchni stołu."
        },

        # ĆWICZENIE A1 – SZYK ZDANIA (09/20)
        {
            "id": "de_a1_009",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Heute _____ ich meine Großmutter.",
            "answer": "besuche",
            "explanation": "W niemieckim zdaniu oznajmującym odmieniony czasownik zajmuje zwykle drugą pozycję. Ponieważ Heute jest na początku, czasownik besuche występuje przed ich.",
            "hint": "Po Heute umieść odmieniony czasownik."
        },

        # ĆWICZENIE A1 – SZYK ZDANIA (10/20)
        {
            "id": "de_a1_010",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Szyk zdania",
            "type": "multiple_choice",
            "question": "Welcher Satz hat die richtige Wortstellung?",
            "options": [
                "Ich jeden Tag lerne Deutsch.",
                "Ich lerne jeden Tag Deutsch.",
                "Ich Deutsch lerne jeden Tag.",
                "Lerne ich jeden Tag Deutsch."
            ],
            "answer": "Ich lerne jeden Tag Deutsch.",
            "explanation": "W zwykłym zdaniu oznajmującym odmieniony czasownik znajduje się na drugim miejscu.",
            "hint": "Podmiot Ich powinien być przed czasownikiem lerne."
        },

        # ĆWICZENIE A1 – PRZYMIOTNIKI I PRZYSŁÓWKI (11/20)
        {
            "id": "de_a1_011",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Der Kaffee ist sehr _____.",
            "answer": "heiß",
            "explanation": "Po czasowniku sein przymiotnik występuje w formie nieodmienionej. Heiß oznacza gorący.",
            "hint": "Uzupełnij zdanie przymiotnikiem oznaczającym gorący."
        },

        # ĆWICZENIE A1 – PRZYMIOTNIKI I PRZYSŁÓWKI (12/20)
        {
            "id": "de_a1_012",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Przymiotniki i przysłówki",
            "type": "multiple_choice",
            "question": "Wähle die richtige Form: Das ist ein _____ Haus.",
            "options": [
                "schöne",
                "schönes",
                "schöner",
                "schönen"
            ],
            "answer": "schönes",
            "explanation": "Przymiotnik przed rzeczownikiem rodzaju nijakiego z rodzajnikiem nieokreślonym ein w mianowniku otrzymuje końcówkę -es.",
            "hint": "Haus jest rodzaju nijakiego. Zwróć uwagę na rodzajnik ein."
        },

        # ĆWICZENIE A1 – TRYBY WARUNKOWE (13/20)
        {
            "id": "de_a1_013",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Wenn ich Zeit habe, _____ ich dich.",
            "answer": "besuche",
            "explanation": "W prostym zdaniu warunkowym z wenn możemy użyć czasu teraźniejszego w obu częściach zdania. Besuche to forma dla ich.",
            "hint": "Użyj czasu teraźniejszego czasownika besuchen."
        },

        # ĆWICZENIE A1 – TRYBY WARUNKOWE (14/20)
        {
            "id": "de_a1_014",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Tryby warunkowe",
            "type": "multiple_choice",
            "question": "Wähle den richtigen Satz: Wenn es regnet, _____.",
            "options": [
                "bleibe ich zu Hause",
                "ich bleibe zu Hause",
                "zu Hause ich bleibe",
                "bleiben ich zu Hause"
            ],
            "answer": "bleibe ich zu Hause",
            "explanation": "Gdy zdanie podrzędne z wenn występuje na początku, w zdaniu głównym odmieniony czasownik pojawia się bezpośrednio po przecinku.",
            "hint": "Po przecinku czasownik bleibe powinien znaleźć się przed ich."
        },

        # ĆWICZENIE A1 – MOWA ZALEŻNA (15/20)
        {
            "id": "de_a1_015",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Anna sagt, dass sie müde _____.",
            "answer": "ist",
            "explanation": "W zdaniu podrzędnym wprowadzonym przez dass odmieniony czasownik znajduje się na końcu zdania.",
            "hint": "Odmień sein dla sie i umieść go na końcu."
        },

        # ĆWICZENIE A1 – MOWA ZALEŻNA (16/20)
        {
            "id": "de_a1_016",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Mowa zależna",
            "type": "multiple_choice",
            "question": "Wie lautet der Satz mit dass? Peter sagt: „Ich bin krank.“",
            "options": [
                "Peter sagt, dass ich krank bin.",
                "Peter sagt, dass er krank ist.",
                "Peter sagt, dass er ist krank.",
                "Peter sagt, dass ihn krank ist."
            ],
            "answer": "Peter sagt, dass er krank ist.",
            "explanation": "W mowie zależnej zaimek ich zmienia się na er, a czasownik ist przechodzi na koniec zdania podrzędnego.",
            "hint": "Peter mówi o sobie, więc użyj zaimka er."
        },

        # ĆWICZENIE A1 – STRONA BIERNA (17/20)
        {
            "id": "de_a1_017",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "Das Auto _____ jeden Tag gewaschen.",
            "answer": "wird",
            "explanation": "Stronę bierną w czasie teraźniejszym tworzymy za pomocą odmienionego werden oraz Partizip II. Dla das Auto używamy wird.",
            "hint": "Użyj formy werden dla trzeciej osoby liczby pojedynczej."
        },

        # ĆWICZENIE A1 – STRONA BIERNA (18/20)
        {
            "id": "de_a1_018",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Strona bierna",
            "type": "multiple_choice",
            "question": "Welcher Satz steht im Passiv?",
            "options": [
                "Der Koch kocht die Suppe.",
                "Die Suppe wird gekocht.",
                "Der Koch hat die Suppe gekocht.",
                "Der Koch kocht gerade."
            ],
            "answer": "Die Suppe wird gekocht.",
            "explanation": "Strona bierna skupia się na czynności wykonywanej na obiekcie. Konstrukcja wird gekocht to Präsens Passiv.",
            "hint": "Poszukaj zdania z konstrukcją werden + Partizip II."
        },

        # ĆWICZENIE A1 – GRAMATYKA MIESZANA (19/20)
        {
            "id": "de_a1_019",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Ich habe _____ Bruder und _____ Schwester.",
            "answer": "einen; eine",
            "explanation": "Bruder jest rodzaju męskiego i w bierniku (Akkusativ) przyjmuje formę einen. Schwester jest rodzaju żeńskiego i ma formę eine.",
            "hint": "Zwróć uwagę na rodzaj obu rzeczowników i przypadek Akkusativ."
        },

        # ĆWICZENIE A1 – GRAMATYKA MIESZANA (20/20)
        {
            "id": "de_a1_020",
            "language": "Niemiecki",
            "level": "A1-A2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "Wähle den grammatisch richtigen Satz.",
            "options": [
                "Ich gehe mit mein Freund ins Kino.",
                "Ich gehe mit meinem Freund ins Kino.",
                "Ich gehe mit meinen Freund ins Kino.",
                "Ich gehe mit meinem Freunde ins Kino."
            ],
            "answer": "Ich gehe mit meinem Freund ins Kino.",
            "explanation": "Przyimek mit zawsze łączy się z celownikiem (Dativ). Dla rodzaju męskiego rodzajnik mein zmienia się na meinem.",
            "hint": "Po przyimku mit używamy Dativ."
        },

        # ============================================================
        # NIEMIECKI – POZIOM B1-B2
        # ============================================================

        # ĆWICZENIE B1 – CZASY GRAMATYCZNE (01/20)
        {
            "id": "de_b1_001",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Als ich nach Hause kam, _____ meine Kinder schon eingeschlafen.",
            "answer": "waren",
            "explanation": "Plusquamperfekt opisuje czynność zakończoną przed innym wydarzeniem w przeszłości. Konstrukcja dla czasownika einschlafen to waren eingeschlafen.",
            "hint": "Uzupełnij czasownik posiłkowy sein w formie dla meine Kinder."
        },

        # ĆWICZENIE B1 – CZASY GRAMATYCZNE (02/20)
        {
            "id": "de_b1_002",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Czasy gramatyczne",
            "type": "multiple_choice",
            "question": "Wähle die richtige Futur-I-Form: Morgen _____ wir unsere Prüfung schreiben.",
            "options": [
                "werden",
                "wurden",
                "sind",
                "haben"
            ],
            "answer": "werden",
            "explanation": "Futur I tworzymy za pomocą odmienionego werden oraz bezokolicznika na końcu zdania. Dla wir używamy werden.",
            "hint": "Futur I: werden + Infinitiv."
        },

        # ĆWICZENIE B1 – CZASOWNIKI (03/20)
        {
            "id": "de_b1_003",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Ich freue mich darauf, dich bald _____ zu sehen.",
            "answer": "wieder",
            "explanation": "Czasownik wiedersehen jest rozdzielnie złożony. W konstrukcji z zu przedrostek wieder pozostaje na początku, a zu występuje przed sehen. Poprawna forma to wiederzusehen.",
            "hint": "Uzupełnij zdanie słowem oznaczającym ponownie."
        },

        # ĆWICZENIE B1 – CZASOWNIKI (04/20)
        {
            "id": "de_b1_004",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "Wähle die richtige Konstruktion: Er hat vergessen, _____.",
            "options": [
                "den Brief abzuschicken",
                "den Brief abschickt",
                "den Brief abgeschickt zu",
                "den Brief abschicken"
            ],
            "answer": "den Brief abzuschicken",
            "explanation": "Po vergessen stosujemy konstrukcję zu + Infinitiv. W czasowniku rozdzielnie złożonym ab|schicken przedrostek pozostaje na początku, a zu pojawia się przed częścią czasownikową.",
            "hint": "Pamiętaj o konstrukcji vergessen, etwas zu tun."
        },

        # ĆWICZENIE B1 – PRZEDIMKI I RODZAJNIKI (05/20)
        {
            "id": "de_b1_005",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "Wegen _____ schlechten Wetters blieb das Spiel aus.",
            "answer": "des",
            "explanation": "W standardowym języku niemieckim wegen łączy się z dopełniaczem (Genitiv). Dla rodzaju nijakiego rodzajnik określony przyjmuje formę des.",
            "hint": "Wegen wymaga tutaj przypadku Genitiv. Wetter jest rodzaju nijakiego."
        },

        # ĆWICZENIE B1 – PRZEDIMKI I RODZAJNIKI (06/20)
        {
            "id": "de_b1_006",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Przedimki i rodzajniki",
            "type": "multiple_choice",
            "question": "Wähle den richtigen Artikel: Trotz _____ Regens gingen wir spazieren.",
            "options": [
                "dem",
                "des",
                "den",
                "der"
            ],
            "answer": "des",
            "explanation": "Przyimek trotz w standardowym języku niemieckim wymaga Genitiv. Rzeczownik Regen jest rodzaju męskiego, dlatego używamy des Regens.",
            "hint": "Trotz łączy się w tym zdaniu z Genitiv."
        },

        # ĆWICZENIE B1 – PRZYIMKI (07/20)
        {
            "id": "de_b1_007",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Ich interessiere mich _____ moderne Architektur.",
            "answer": "für",
            "explanation": "Czasownik sich interessieren wymaga przyimka für. Poprawna konstrukcja to sich für etwas interessieren.",
            "hint": "Zapamiętaj połączenie sich interessieren für."
        },

        # ĆWICZENIE B1 – PRZYIMKI (08/20)
        {
            "id": "de_b1_008",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Przyimki",
            "type": "multiple_choice",
            "question": "Wähle die richtige Präposition: Er hat sich _____ seinen Fehler entschuldigt.",
            "options": [
                "über",
                "für",
                "an",
                "mit"
            ],
            "answer": "für",
            "explanation": "Czasownik sich entschuldigen łączy się z przyimkiem für, gdy wskazujemy powód przeprosin.",
            "hint": "Sich entschuldigen für etwas."
        },

        # ĆWICZENIE B1 – SZYK ZDANIA (09/20)
        {
            "id": "de_b1_009",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Ich bleibe zu Hause, weil ich morgen früh _____ muss.",
            "answer": "aufstehen",
            "explanation": "W zdaniu podrzędnym z weil czasownik odmieniony występuje na końcu. Przy czasowniku modalnym bezokolicznik stoi przed nim.",
            "hint": "Czasownik modalny muss znajduje się na końcu. Bezokolicznik stoi przed nim."
        },

        # ĆWICZENIE B1 – SZYK ZDANIA (10/20)
        {
            "id": "de_b1_010",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Szyk zdania",
            "type": "multiple_choice",
            "question": "Welcher Satz hat die richtige Wortstellung?",
            "options": [
                "Obwohl er müde war, ging er zur Arbeit.",
                "Obwohl war er müde, ging er zur Arbeit.",
                "Obwohl er war müde, ging er zur Arbeit.",
                "Obwohl er müde, war ging er zur Arbeit."
            ],
            "answer": "Obwohl er müde war, ging er zur Arbeit.",
            "explanation": "W zdaniu podrzędnym wprowadzonym przez obwohl odmieniony czasownik znajduje się na końcu.",
            "hint": "Obwohl wprowadza zdanie podrzędne."
        },

        # ĆWICZENIE B1 – PRZYMIOTNIKI I PRZYSŁÓWKI (11/20)
        {
            "id": "de_b1_011",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Das ist die _____ Lösung für dieses Problem.",
            "answer": "beste",
            "explanation": "Przymiotnik gut ma nieregularny stopień najwyższy: gut – besser – am besten. Przed rzeczownikiem używamy formy beste z odpowiednią końcówką.",
            "hint": "Stopniowanie gut: gut – besser – am besten."
        },

        # ĆWICZENIE B1 – PRZYMIOTNIKI I PRZYSŁÓWKI (12/20)
        {
            "id": "de_b1_012",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Przymiotniki i przysłówki",
            "type": "multiple_choice",
            "question": "Wähle die richtige Form: Sie spricht _____ als ihr Bruder.",
            "options": [
                "deutlich",
                "deutlicher",
                "am deutlichsten",
                "deutliche"
            ],
            "answer": "deutlicher",
            "explanation": "W porównaniu dwóch osób lub rzeczy stosujemy stopień wyższy przysłówka: deutlicher als.",
            "hint": "W zdaniu pojawia się als, więc potrzebujesz stopnia wyższego."
        },

        # ĆWICZENIE B1 – TRYBY WARUNKOWE (13/20)
        {
            "id": "de_b1_013",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Wenn ich mehr Geld hätte, _____ ich eine Weltreise machen.",
            "answer": "würde",
            "explanation": "Konjunktiv II wyraża sytuację hipotetyczną. Konstrukcja würde + bezokolicznik jest często używana do tworzenia trybu przypuszczającego.",
            "hint": "Użyj würde dla ich."
        },

        # ĆWICZENIE B1 – TRYBY WARUNKOWE (14/20)
        {
            "id": "de_b1_014",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Tryby warunkowe",
            "type": "multiple_choice",
            "question": "Wähle den richtigen Satz im Konjunktiv II.",
            "options": [
                "Wenn ich reich bin, kaufte ich ein Haus.",
                "Wenn ich reich wäre, würde ich ein Haus kaufen.",
                "Wenn ich reich wäre, ich würde ein Haus kaufen.",
                "Wenn ich reich würde, kaufe ich ein Haus."
            ],
            "answer": "Wenn ich reich wäre, würde ich ein Haus kaufen.",
            "explanation": "W zdaniu warunkowym z wenn czasownik odmieniony występuje na końcu części podrzędnej. W zdaniu głównym po przecinku czasownik würde znajduje się przed podmiotem.",
            "hint": "Zwróć uwagę na szyk zdania podrzędnego i głównego."
        },

        # ĆWICZENIE B1 – MOWA ZALEŻNA (15/20)
        {
            "id": "de_b1_015",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Er sagte, er _____ keine Zeit.",
            "answer": "habe",
            "explanation": "Konjunktiv I jest używany w formalnej mowie zależnej. Dla czasownika haben w trzeciej osobie liczby pojedynczej forma Konjunktiv I to habe.",
            "hint": "Użyj formy Konjunktiv I czasownika haben."
        },

        # ĆWICZENIE B1 – MOWA ZALEŻNA (16/20)
        {
            "id": "de_b1_016",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Mowa zależna",
            "type": "multiple_choice",
            "question": "Wähle die richtige indirekte Rede: Sie sagt: „Ich bin krank.“",
            "options": [
                "Sie sagt, dass sie krank ist.",
                "Sie sagt, dass sie ist krank.",
                "Sie sagt, dass ich krank bin.",
                "Sie sagt, dass sie krank sein."
            ],
            "answer": "Sie sagt, dass sie krank ist.",
            "explanation": "W zdaniu podrzędnym wprowadzonym przez dass czasownik odmieniony znajduje się na końcu. W codziennym języku często używamy tutaj Indikativ.",
            "hint": "Po dass czasownik ist przechodzi na koniec zdania."
        },

        # ĆWICZENIE B1 – STRONA BIERNA (17/20)
        {
            "id": "de_b1_017",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "Der Brief _____ gestern geschrieben.",
            "answer": "wurde",
            "explanation": "Passiv w czasie Präteritum tworzymy za pomocą formy wurde oraz Partizip II. Dla rzeczownika der Brief używamy wurde.",
            "hint": "Użyj czasu przeszłego czasownika werden."
        },

        # ĆWICZENIE B1 – STRONA BIERNA (18/20)
        {
            "id": "de_b1_018",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Strona bierna",
            "type": "multiple_choice",
            "question": "Wähle die richtige Passivform im Perfekt.",
            "options": [
                "Das Haus ist renoviert worden.",
                "Das Haus hat renoviert worden.",
                "Das Haus wurde renovieren.",
                "Das Haus ist renovieren worden."
            ],
            "answer": "Das Haus ist renoviert worden.",
            "explanation": "Passiv w Perfekt tworzymy za pomocą sein + Partizip II + worden.",
            "hint": "Zapamiętaj konstrukcję ist renoviert worden."
        },

        # ĆWICZENIE B1 – GRAMATYKA MIESZANA (19/20)
        {
            "id": "de_b1_019",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Obwohl es stark regnete, _____ wir spazieren.",
            "answer": "gingen",
            "explanation": "Po zdaniu podrzędnym z obwohl zdanie główne zachowuje szyk: czasownik na drugim miejscu. Gingen to forma Präteritum czasownika gehen dla wir.",
            "hint": "Użyj Präteritum czasownika gehen."
        },

        # ĆWICZENIE B1 – GRAMATYKA MIESZANA (20/20)
        {
            "id": "de_b1_020",
            "language": "Niemiecki",
            "level": "B1-B2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "Wähle den grammatisch richtigen Satz.",
            "options": [
                "Ich habe keine Zeit, deshalb ich kann nicht kommen.",
                "Ich habe keine Zeit, deshalb kann ich nicht kommen.",
                "Ich habe keine Zeit, deshalb nicht kann ich kommen.",
                "Ich habe keine Zeit, deshalb ich nicht kommen kann."
            ],
            "answer": "Ich habe keine Zeit, deshalb kann ich nicht kommen.",
            "explanation": "Deshalb wprowadza zdanie główne, w którym czasownik odmieniony zajmuje drugą pozycję. Dlatego po deshalb występuje czasownik kann przed podmiotem ich.",
            "hint": "Po deshalb zastosuj szyk zdania głównego."
        },

        # ============================================================
        # NIEMIECKI – POZIOM C1-C2
        # ============================================================

        # ĆWICZENIE C1 – CZASY GRAMATYCZNE (01/20)
        {
            "id": "de_c1_001",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Nachdem sie den Bericht _____, schickte sie ihn an die Geschäftsleitung.",
            "answer": "verfasst hatte",
            "explanation": "Plusquamperfekt opisuje czynność zakończoną przed inną czynnością w przeszłości. W zdaniu podrzędnym czasownik posiłkowy stoi na końcu.",
            "hint": "Użyj czasu zaprzeszłego Plusquamperfekt od czasownika verfassen."
        },

        # ĆWICZENIE C1 – CZASY GRAMATYCZNE (02/20)
        {
            "id": "de_c1_002",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Czasy gramatyczne",
            "type": "multiple_choice",
            "question": "Seit mehreren Jahren _____ sie an einer umfassenden Studie.",
            "options": [
                "arbeitet",
                "arbeitete",
                "hat gearbeitet",
                "wird arbeiten"
            ],
            "answer": "arbeitet",
            "explanation": "Z seit i czynnością nadal trwającą używamy Präsens, nawet jeśli po polsku często stosujemy czas przeszły.",
            "hint": "Pomyśl o czasie używanym dla czynności rozpoczętej w przeszłości i trwającej nadal."
        },

        # ĆWICZENIE C1 – CZASOWNIKI (03/20)
        {
            "id": "de_c1_003",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Er besteht darauf, dass die Vereinbarung schriftlich _____ wird.",
            "answer": "festgehalten",
            "explanation": "Czasownik festhalten oznacza utrwalić lub zapisać. W stronie biernej używamy konstrukcji wird festgehalten.",
            "hint": "Uzupełnij zdanie imiesłowem Partizip II czasownika festhalten."
        },

        # ĆWICZENIE C1 – CZASOWNIKI (04/20)
        {
            "id": "de_c1_004",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "Sie konnte nicht umhin, ihre Enttäuschung deutlich _____.",
            "options": [
                "zum Ausdruck zu bringen",
                "zum Ausdruck bringen",
                "zum Ausdruck gebracht",
                "zum Ausdruck bringt"
            ],
            "answer": "zum Ausdruck zu bringen",
            "explanation": "Konstrukcja nicht umhinkönnen wymaga bezokolicznika z zu. W wyrażeniu zum Ausdruck bringen zu występuje przed bringen.",
            "hint": "Zwróć uwagę na konstrukcję nicht umhin können."
        },

        # ĆWICZENIE C1 – PRZEDIMKI I RODZAJNIKI (05/20)
        {
            "id": "de_c1_005",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "Trotz _____ intensiven Diskussion konnte keine Einigung erzielt werden.",
            "answer": "der",
            "explanation": "Przyimek trotz łączy się standardowo z dopełniaczem (Genitiv). Diskussion jest rodzaju żeńskiego, dlatego używamy der.",
            "hint": "Po trotz zastosuj Genitiv."
        },

        # ĆWICZENIE C1 – PRZEDIMKI I RODZAJNIKI (06/20)
        {
            "id": "de_c1_006",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Przedimki i rodzajniki",
            "type": "multiple_choice",
            "question": "Er verfügt über _____ außergewöhnlich breites Fachwissen.",
            "options": [
                "ein",
                "einen",
                "einem",
                "eines"
            ],
            "answer": "ein",
            "explanation": "Przyimek über w znaczeniu dysponować czymś łączy się z Akkusativ. Fachwissen jest rodzaju nijakiego, dlatego poprawna forma to ein.",
            "hint": "Sprawdź przypadek wymagany przez verfügen über."
        },

        # ĆWICZENIE C1 – PRZYIMKI (07/20)
        {
            "id": "de_c1_007",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Die Entscheidung wurde _____ Berücksichtigung aller relevanten Faktoren getroffen.",
            "answer": "unter",
            "explanation": "Wyrażenie unter Berücksichtigung oznacza z uwzględnieniem. Jest to stała konstrukcja przyimkowa.",
            "hint": "Uzupełnij stałe wyrażenie oznaczające z uwzględnieniem."
        },

        # ĆWICZENIE C1 – PRZYIMKI (08/20)
        {
            "id": "de_c1_008",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Przyimki",
            "type": "multiple_choice",
            "question": "Im Gegensatz _____ früheren Untersuchungen liefert diese Studie eindeutige Ergebnisse.",
            "options": [
                "zu",
                "mit",
                "von",
                "für"
            ],
            "answer": "zu",
            "explanation": "Stałe wyrażenie im Gegensatz zu wymaga przyimka zu z celownikiem (Dativ).",
            "hint": "Przypomnij sobie konstrukcję im Gegensatz ..."
        },

        # ĆWICZENIE C1 – SZYK ZDANIA (09/20)
        {
            "id": "de_c1_009",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Nicht nur die Methode, sondern auch die Vorgehensweise _____ überzeugend.",
            "answer": "war",
            "explanation": "Oba człony podmiotu są rodzaju żeńskiego w liczbie pojedynczej. W tej konstrukcji czasownik może uzgadniać się z najbliższym podmiotem, dlatego używamy war.",
            "hint": "Zwróć uwagę na liczbę i osobę podmiotu."
        },

        # ĆWICZENIE C1 – SZYK ZDANIA (10/20)
        {
            "id": "de_c1_010",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Szyk zdania",
            "type": "multiple_choice",
            "question": "Erst nachdem alle Unterlagen geprüft worden waren, _____ die Entscheidung getroffen.",
            "options": [
                "wurde",
                "wird",
                "hat",
                "war"
            ],
            "answer": "wurde",
            "explanation": "Po okoliczniku na początku zdania czasownik odmieniony zajmuje drugą pozycję. Występuje tu strona bierna w czasie Präteritum: wurde getroffen.",
            "hint": "Wybierz formę strony biernej w czasie przeszłym."
        },

        # ĆWICZENIE C1 – PRZYMIOTNIKI I PRZYSŁÓWKI (11/20)
        {
            "id": "de_c1_011",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Die Ergebnisse waren _____ als zunächst angenommen.",
            "answer": "weitaus aussagekräftiger",
            "explanation": "Weitaus wzmacnia stopień wyższy przymiotnika i oznacza znacznie lub o wiele. Poprawna konstrukcja to weitaus aussagekräftiger als.",
            "hint": "Użyj wyrażenia oznaczającego znacznie bardziej wymowne lub przekonujące."
        },

        # ĆWICZENIE C1 – PRZYMIOTNIKI I PRZYSŁÓWKI (12/20)
        {
            "id": "de_c1_012",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Przymiotniki i przysłówki",
            "type": "multiple_choice",
            "question": "Seine Argumentation war nicht nur präzise, sondern auch außerordentlich _____.",
            "options": [
                "überzeugend",
                "überzeugen",
                "überzeugte",
                "überzeugt"
            ],
            "answer": "überzeugend",
            "explanation": "Po czasowniku sein używamy tutaj przymiotnika lub imiesłowu w funkcji orzecznika. Überzeugend opisuje argumentację jako przekonującą.",
            "hint": "Wybierz formę opisującą cechę argumentacji."
        },

        # ĆWICZENIE C1 – TRYBY WARUNKOWE (13/20)
        {
            "id": "de_c1_013",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Hätte er die Warnungen ernst genommen, _____ es nicht zu diesem Zwischenfall gekommen.",
            "answer": "wäre",
            "explanation": "Konjunktiv II w odniesieniu do przeszłości tworzymy za pomocą hätte lub wäre oraz Partizip II. Czasownik kommen łączy się z sein.",
            "hint": "Użyj Konjunktiv II od czasownika sein."
        },

        # ĆWICZENIE C1 – TRYBY WARUNKOWE (14/20)
        {
            "id": "de_c1_014",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Tryby warunkowe",
            "type": "multiple_choice",
            "question": "Wenn die Finanzierung gesichert wäre, _____ das Projekt sofort beginnen.",
            "options": [
                "könnte",
                "kann",
                "konnte",
                "gekonnt"
            ],
            "answer": "könnte",
            "explanation": "W nierealnym warunku dotyczącym teraźniejszości używamy Konjunktiv II. Forma könnte wyraża możliwość rozpoczęcia projektu.",
            "hint": "Wybierz Konjunktiv II od können."
        },

        # ĆWICZENIE C1 – MOWA ZALEŻNA (15/20)
        {
            "id": "de_c1_015",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Der Minister erklärte, die Regierung _____ keine weiteren Steuererhöhungen.",
            "answer": "plane",
            "explanation": "W formalnej mowie zależnej często stosujemy Konjunktiv I. Forma trzeciej osoby liczby pojedynczej czasownika planen to plane.",
            "hint": "Użyj Konjunktiv I od czasownika planen."
        },

        # ĆWICZENIE C1 – MOWA ZALEŻNA (16/20)
        {
            "id": "de_c1_016",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Mowa zależna",
            "type": "multiple_choice",
            "question": "Sie behauptete, sie _____ von dem Vorfall nichts gewusst.",
            "options": [
                "habe",
                "hat",
                "hatte",
                "haben"
            ],
            "answer": "habe",
            "explanation": "W mowie zależnej używamy Konjunktiv I. Konstrukcja habe gewusst jest poprawną formą czasu przeszłego w mowie zależnej.",
            "hint": "Wybierz formę Konjunktiv I czasownika haben."
        },

        # ĆWICZENIE C1 – STRONA BIERNA (17/20)
        {
            "id": "de_c1_017",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "Die Unterlagen müssen bis morgen vollständig _____ werden.",
            "answer": "überprüft",
            "explanation": "W stronie biernej z czasownikiem modalnym używamy konstrukcji modalverb + Partizip II + werden. Überprüfen tworzy formę überprüft.",
            "hint": "Uzupełnij zdanie imiesłowem Partizip II czasownika überprüfen."
        },

        # ĆWICZENIE C1 – STRONA BIERNA (18/20)
        {
            "id": "de_c1_018",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Strona bierna",
            "type": "multiple_choice",
            "question": "Es _____ davon ausgegangen, dass die Verhandlungen erfolgreich verlaufen werden.",
            "options": [
                "wird",
                "werden",
                "wurde",
                "hat"
            ],
            "answer": "wird",
            "explanation": "W konstrukcji es wird davon ausgegangen używamy bezosobowej strony biernej w czasie Präsens.",
            "hint": "Rozpoznaj bezosobową konstrukcję strony biernej."
        },

        # ĆWICZENIE C1 – GRAMATYKA MIESZANA (19/20)
        {
            "id": "de_c1_019",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Je länger man sich mit dem Thema beschäftigt, _____ komplexer erscheint es.",
            "answer": "desto",
            "explanation": "Konstrukcja je ..., desto ... wyraża zależność proporcjonalną: im dłużej, tym bardziej.",
            "hint": "Uzupełnij drugą część konstrukcji porównawczej je ..., desto ..."
        },

        # ĆWICZENIE C1 – GRAMATYKA MIESZANA (20/20)
        {
            "id": "de_c1_020",
            "language": "Niemiecki",
            "level": "C1-C2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "Kaum _____ er das Gebäude betreten, als das Telefon klingelte.",
            "options": [
                "hatte",
                "hat",
                "war",
                "wurde"
            ],
            "answer": "hatte",
            "explanation": "Konstrukcja kaum ..., als ... opisuje dwie następujące po sobie czynności. W pierwszej części stosujemy Plusquamperfekt: Kaum hatte er das Gebäude betreten, als ...",
            "hint": "Wybierz czas zaprzeszły Plusquamperfekt."
        },
    ],
    "Hiszpański": [
        
        # ============================================================
        # HISZPAŃSKI – POZIOM A1-A2
        # ============================================================

        # ĆWICZENIE A1 – CZASY GRAMATYCZNE (01/20)
        {
            "id": "es_a1_001",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Todos los días yo _____ café por la mañana.",
            "answer": "bebo",
            "explanation": "Czasownik beber (pić) w czasie Presente, w pierwszej osobie liczby pojedynczej, przyjmuje formę bebo.",
            "hint": "Użyj formy czasownika beber dla yo."
        },

        # ĆWICZENIE A1 – CZASY GRAMATYCZNE (02/20)
        {
            "id": "es_a1_002",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Czasy gramatyczne",
            "type": "multiple_choice",
            "question": "Ayer nosotros _____ al cine.",
            "options": [
                "vamos",
                "fuimos",
                "iremos",
                "vamos a ir"
            ],
            "answer": "fuimos",
            "explanation": "Ayer (wczoraj) wskazuje na przeszłość. Czasownik ir w pierwszej osobie liczby mnogiej w Pretérito indefinido to fuimos.",
            "hint": "Wybierz formę przeszłą czasownika ir."
        },

        # ĆWICZENIE A1 – CZASOWNIKI (03/20)
        {
            "id": "es_a1_003",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "María _____ en Madrid y trabaja en un hospital.",
            "answer": "vive",
            "explanation": "Czasownik vivir (mieszkać) w trzeciej osobie liczby pojedynczej czasu Presente przyjmuje formę vive.",
            "hint": "Użyj formy czasownika vivir dla María."
        },

        # ĆWICZENIE A1 – CZASOWNIKI (04/20)
        {
            "id": "es_a1_004",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "Nosotros _____ estudiantes.",
            "options": [
                "soy",
                "eres",
                "somos",
                "son"
            ],
            "answer": "somos",
            "explanation": "Ser oznacza być. Dla nosotros (my) poprawna forma to somos.",
            "hint": "Wybierz formę czasownika ser dla nosotros."
        },

        # ĆWICZENIE A1 – PRZEDIMKI I RODZAJNIKI (05/20)
        {
            "id": "es_a1_005",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "Tengo _____ libro interesante.",
            "answer": "un",
            "explanation": "Libro jest rzeczownikiem rodzaju męskiego w liczbie pojedynczej. Nieokreślony rodzajnik ma formę un.",
            "hint": "Uzupełnij zdanie rodzajnikiem nieokreślonym rodzaju męskiego."
        },

        # ĆWICZENIE A1 – PRZEDIMKI I RODZAJNIKI (06/20)
        {
            "id": "es_a1_006",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Przedimki i rodzajniki",
            "type": "multiple_choice",
            "question": "_____ casa es muy grande.",
            "options": [
                "El",
                "La",
                "Los",
                "Un"
            ],
            "answer": "La",
            "explanation": "Casa jest rzeczownikiem rodzaju żeńskiego w liczbie pojedynczej. Określony rodzajnik to la.",
            "hint": "Zwróć uwagę na rodzaj rzeczownika casa."
        },

        # ĆWICZENIE A1 – PRZYIMKI (07/20)
        {
            "id": "es_a1_007",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Voy _____ la escuela todos los días.",
            "answer": "a",
            "explanation": "Czasownik ir w znaczeniu iść lub jechać łączy się z przyimkiem a, gdy wskazujemy kierunek.",
            "hint": "Uzupełnij przyimek wskazujący kierunek."
        },

        # ĆWICZENIE A1 – PRZYIMKI (08/20)
        {
            "id": "es_a1_008",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Przyimki",
            "type": "multiple_choice",
            "question": "El libro está _____ la mesa.",
            "options": [
                "en",
                "de",
                "por",
                "para"
            ],
            "answer": "en",
            "explanation": "Przyimek en określa miejsce i oznacza między innymi na lub w.",
            "hint": "Wybierz przyimek określający położenie."
        },

        # ĆWICZENIE A1 – SZYK ZDANIA (09/20)
        {
            "id": "es_a1_009",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Mi hermano _____ español muy bien.",
            "answer": "habla",
            "explanation": "Hablar dla mi hermano przyjmuje formę habla, czyli trzecią osobę liczby pojedynczej.",
            "hint": "Użyj trzeciej osoby liczby pojedynczej czasownika hablar."
        },

        # ĆWICZENIE A1 – SZYK ZDANIA (10/20)
        {
            "id": "es_a1_010",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Szyk zdania",
            "type": "multiple_choice",
            "question": "¿_____ te llamas?",
            "options": [
                "Cómo",
                "Qué",
                "Dónde",
                "Cuándo"
            ],
            "answer": "Cómo",
            "explanation": "¿Cómo te llamas? oznacza Jak się nazywasz? Cómo ma akcent, ponieważ jest słowem pytającym.",
            "hint": "Wybierz słowo używane w pytaniu o imię."
        },

        # ĆWICZENIE A1 – PRZYMIOTNIKI I PRZYSŁÓWKI (11/20)
        {
            "id": "es_a1_011",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Mi hermana es muy _____.",
            "answer": "simpática",
            "explanation": "Przymiotnik simpático dopasowujemy rodzajem do rzeczownika hermana. Forma żeńska to simpática.",
            "hint": "Użyj żeńskiej formy przymiotnika simpático."
        },

        # ĆWICZENIE A1 – PRZYMIOTNIKI I PRZYSŁÓWKI (12/20)
        {
            "id": "es_a1_012",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Przymiotniki i przysłówki",
            "type": "multiple_choice",
            "question": "Juan es _____ alto que Pedro.",
            "options": [
                "más",
                "muy",
                "mucho",
                "mejor"
            ],
            "answer": "más",
            "explanation": "Konstrukcja más ... que służy do porównywania cech i oznacza bardziej ... niż.",
            "hint": "Wybierz słowo tworzące stopień wyższy."
        },

        # ĆWICZENIE A1 – TRYBY WARUNKOWE (13/20)
        {
            "id": "es_a1_013",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Si mañana hace buen tiempo, _____ al parque.",
            "answer": "iremos",
            "explanation": "W realnym warunku dotyczącym przyszłości po si używamy czasu teraźniejszego, a w zdaniu głównym Futuro simple: iremos.",
            "hint": "Użyj czasu przyszłego od czasownika ir."
        },

        # ĆWICZENIE A1 – TRYBY WARUNKOWE (14/20)
        {
            "id": "es_a1_014",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Tryby warunkowe",
            "type": "multiple_choice",
            "question": "Si tengo tiempo, _____ contigo.",
            "options": [
                "saldré",
                "salía",
                "saldría",
                "salí"
            ],
            "answer": "saldré",
            "explanation": "W realnym warunku dotyczącym przyszłości po si stosujemy Presente, a w zdaniu głównym Futuro simple.",
            "hint": "Wybierz formę czasu przyszłego od salir."
        },

        # ĆWICZENIE A1 – GRAMATYKA MIESZANA (15/20)
        {
            "id": "es_a1_015",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "No tengo _____ dinero para comprar ese coche.",
            "answer": "suficiente",
            "explanation": "Suficiente oznacza wystarczający. W tym zdaniu określa ilość pieniędzy.",
            "hint": "Wpisz słowo oznaczające wystarczającą ilość."
        },

        # ĆWICZENIE A1 – GRAMATYKA MIESZANA (16/20)
        {
            "id": "es_a1_016",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "A María _____ gusta mucho bailar.",
            "options": [
                "le",
                "la",
                "lo",
                "les"
            ],
            "answer": "le",
            "explanation": "Czasownik gustar wymaga zaimka dopełnienia dalszego. Dla jednej osoby, María, używamy le.",
            "hint": "Wybierz zaimek odpowiadający jednej osobie."
        },

        # ĆWICZENIE A1 – CZASY GRAMATYCZNE (17/20)
        {
            "id": "es_a1_017",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Esta semana _____ mucho trabajo.",
            "answer": "hemos tenido",
            "explanation": "W wielu odmianach hiszpańskiego określenie esta semana łączy się z Pretérito perfecto compuesto, gdy tydzień nadal trwa. Forma od tener to hemos tenido. Zaimek nosotros jest tutaj zbędny, ponieważ forma czasownika wskazuje osobę.",
            "hint": "Użyj Pretérito perfecto compuesto od czasownika tener."
        },

        # ĆWICZENIE A1 – CZASOWNIKI (18/20)
        {
            "id": "es_a1_018",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "¿Cuántos años _____ tú?",
            "options": [
                "tienes",
                "eres",
                "estás",
                "haces"
            ],
            "answer": "tienes",
            "explanation": "W języku hiszpańskim wiek wyrażamy czasownikiem tener. Dla tú używamy tienes.",
            "hint": "Pamiętaj, że po hiszpańsku wiek się ma, a nie jest."
        },

        # ĆWICZENIE A1 – PRZYIMKI (19/20)
        {
            "id": "es_a1_019",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Este regalo es _____ mi madre.",
            "answer": "para",
            "explanation": "Przyimek para wskazuje odbiorcę lub przeznaczenie. Regalo para mi madre oznacza prezent dla mojej mamy.",
            "hint": "Wybierz przyimek wskazujący odbiorcę prezentu."
        },

        # ĆWICZENIE A1 – GRAMATYKA MIESZANA (20/20)
        {
            "id": "es_a1_020",
            "language": "Hiszpański",
            "level": "A1-A2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "No voy a salir porque _____ cansado.",
            "options": [
                "estoy",
                "soy",
                "tengo",
                "hago"
            ],
            "answer": "estoy",
            "explanation": "Estar opisuje stan, w tym przypadku zmęczenie. Estoy cansado oznacza jestem zmęczony.",
            "hint": "Wybierz czasownik używany do opisywania stanu."
        },
            # Hiszpański | A1-A2 | Mowa zależna | Ćwiczenie 1
        {
            "id": "es_a1_021",
            "level": "A1-A2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "María dice que _____ (estar) cansada.",
            "answer": "está",
            "explanation": "W mowie zależnej po czasowniku dice używamy czasu teraźniejszego, jeśli przekazywana informacja pozostaje aktualna.",
            "hint": "Podmiotem jest María, a czasownik estar należy odmienić w 3. osobie liczby pojedynczej.",
        },
        # Hiszpański | A1-A2 | Mowa zależna | Ćwiczenie 2
        {
            "id": "es_a1_022",
            "level": "A1-A2",
            "topic": "Mowa zależna",
            "type": "multiple_choice",
            "question": "Pedro dice: «Tengo hambre». ¿Cómo se transmite correctamente esta información?",
            "options": [
                "Pedro dice que tiene hambre.",
                "Pedro dice que tengo hambre.",
                "Pedro dice que tienes hambre.",
                "Pedro dice que tienen hambre."
            ],
            "answer": "Pedro dice que tiene hambre.",
            "explanation": "W mowie zależnej zaimek i forma czasownika dostosowują się do osoby, o której mówimy. Pedro odpowiada 3. osobie liczby pojedynczej: tiene.",
            "hint": "Zastanów się, jakiej formy czasownika tener używamy dla Pedro.",
        },
        # Hiszpański | A1-A2 | Strona bierna | Ćwiczenie 1
        {
            "id": "es_a1_023",
            "level": "A1-A2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "La puerta _____ abierta por el profesor.",
            "answer": "es",
            "explanation": "Podstawowa konstrukcja strony biernej w języku hiszpańskim to ser + participio. La puerta jest rodzaju żeńskiego, ale tutaj participio abierta już uwzględnia zgodność rodzaju.",
            "hint": "Uzupełnij zdanie odpowiednią formą czasownika ser w czasie teraźniejszym.",
        },
        # Hiszpański | A1-A2 | Strona bierna | Ćwiczenie 2
        {
            "id": "es_a1_024",
            "level": "A1-A2",
            "topic": "Strona bierna",
            "type": "multiple_choice",
            "question": "¿Cuál de estas frases está en voz pasiva?",
            "options": [
                "El libro fue escrito por Ana.",
                "Ana escribe un libro.",
                "Ana está leyendo un libro.",
                "Ana tiene un libro."
            ],
            "answer": "El libro fue escrito por Ana.",
            "explanation": "Strona bierna została utworzona za pomocą czasownika ser w czasie przeszłym (fue) oraz participio escrito. Wykonawca czynności występuje po przyimku por.",
            "hint": "Poszukaj konstrukcji ser + participio oraz wykonawcy czynności po por.",
        },
        
        # ============================================================
        # HISZPAŃSKI – POZIOM B1-B2
        # ============================================================

        # ĆWICZENIE B1 – CZASY GRAMATYCZNE (01/20)
        {
            "id": "es_b1_001",
            "level": "B1-B2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Cuando llegué a la estación, el tren ya _____.",
            "answer": "había salido",
            "explanation": "Pretérito pluscuamperfecto opisuje czynność, która zakończyła się przed innym wydarzeniem w przeszłości.",
            "hint": "Użyj czasu zaprzeszłego od czasownika salir."
        },

        # ĆWICZENIE B1 – CZASY GRAMATYCZNE (02/20)
        {
            "id": "es_b1_002",
            "level": "B1-B2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Llevo tres años _____ español.",
            "answer": "estudiando",
            "explanation": "Konstrukcja llevar + okres czasu + gerundio opisuje czynność trwającą od określonego czasu.",
            "hint": "Użyj gerundio od czasownika estudiar."
        },

        # ĆWICZENIE B1 – CZASOWNIKI (03/20)
        {
            "id": "es_b1_003",
            "level": "B1-B2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Espero que tú _____ pronto a casa.",
            "answer": "vuelvas",
            "explanation": "Po espero que używamy subjuntivo, ponieważ wyrażamy nadzieję lub życzenie.",
            "hint": "Użyj presente de subjuntivo od volver."
        },

        # ĆWICZENIE B1 – CZASOWNIKI (04/20)
        {
            "id": "es_b1_004",
            "level": "B1-B2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Si tuviera más tiempo, _____ otro idioma.",
            "answer": "aprendería",
            "explanation": "W drugim trybie warunkowym po si + imperfecto de subjuntivo stosujemy condicional simple.",
            "hint": "Użyj condicional simple od aprender."
        },

        # ĆWICZENIE B1 – PRZEDIMKI I RODZAJNIKI (05/20)
        {
            "id": "es_b1_005",
            "level": "B1-B2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "_____ paciencia es importante cuando aprendemos un idioma.",
            "answer": "La",
            "explanation": "Rzeczownik paciencia jest rodzaju żeńskiego. W tym zdaniu używamy rodzajnika określonego la.",
            "hint": "Wybierz rodzajnik określony dla rzeczownika rodzaju żeńskiego."
        },

        # ĆWICZENIE B1 – PRZEDIMKI I RODZAJNIKI (06/20)
        {
            "id": "es_b1_006",
            "level": "B1-B2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "Es la persona _____ mejor conoce esta ciudad.",
            "answer": "que",
            "explanation": "Que jest zaimkiem względnym odnoszącym się do osoby i wprowadza zdanie podrzędne.",
            "hint": "Użyj zaimka względnego que."
        },

        # ĆWICZENIE B1 – PRZYIMKI (07/20)
        {
            "id": "es_b1_007",
            "level": "B1-B2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Estoy acostumbrado _____ levantarme temprano.",
            "answer": "a",
            "explanation": "Po konstrukcji estar acostumbrado używamy przyimka a przed bezokolicznikiem.",
            "hint": "Uzupełnij konstrukcję estar acostumbrado..."
        },

        # ĆWICZENIE B1 – PRZYIMKI (08/20)
        {
            "id": "es_b1_008",
            "level": "B1-B2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "No puedo vivir _____ mi teléfono móvil.",
            "answer": "sin",
            "explanation": "Przyimek sin oznacza brak czegoś lub wykonywanie czegoś bez danej rzeczy.",
            "hint": "Wybierz przyimek oznaczający bez."
        },

        # ĆWICZENIE B1 – SZYK ZDANIA (09/20)
        {
            "id": "es_b1_009",
            "level": "B1-B2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Aunque _____ cansado, terminó todo el trabajo.",
            "answer": "estaba",
            "explanation": "Aunque może łączyć się z indicativo, gdy przedstawiamy fakt. Estaba opisuje stan w przeszłości.",
            "hint": "Użyj imperfecto de indicativo od estar."
        },

        # ĆWICZENIE B1 – SZYK ZDANIA (10/20)
        {
            "id": "es_b1_010",
            "level": "B1-B2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "No solo estudia español, _____ también habla francés.",
            "answer": "sino que",
            "explanation": "Konstrukcja no solo..., sino que también... służy do łączenia dwóch zdań i podkreślania dodatkowej informacji.",
            "hint": "Użyj konstrukcji rozpoczynającej drugą część wyrażenia no solo..."
        },

        # ĆWICZENIE B1 – PRZYMIOTNIKI I PRZYSŁÓWKI (11/20)
        {
            "id": "es_b1_011",
            "level": "B1-B2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "María habla español _____ que su hermano.",
            "answer": "mejor",
            "explanation": "Mejor jest nieregularną formą stopnia wyższego przysłówka bien.",
            "hint": "Użyj nieregularnego stopnia wyższego od bien."
        },

        # ĆWICZENIE B1 – PRZYMIOTNIKI I PRZYSŁÓWKI (12/20)
        {
            "id": "es_b1_012",
            "level": "B1-B2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Es una película _____ interesante que la anterior.",
            "answer": "mucho más",
            "explanation": "Mucho más wzmacnia stopień wyższy przymiotnika i oznacza znacznie bardziej.",
            "hint": "Użyj wyrażenia oznaczającego znacznie bardziej."
        },

        # ĆWICZENIE B1 – TRYBY WARUNKOWE (13/20)
        {
            "id": "es_b1_013",
            "level": "B1-B2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Si mañana hace buen tiempo, _____ a la playa.",
            "answer": "iremos",
            "explanation": "W pierwszym trybie warunkowym po si + presente de indicativo stosujemy futuro simple.",
            "hint": "Użyj futuro simple od ir."
        },

        # ĆWICZENIE B1 – TRYBY WARUNKOWE (14/20)
        {
            "id": "es_b1_014",
            "level": "B1-B2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Si hubiera estudiado más, _____ el examen.",
            "answer": "habría aprobado",
            "explanation": "W trzecim trybie warunkowym używamy si + pluscuamperfecto de subjuntivo oraz condicional compuesto.",
            "hint": "Użyj condicional compuesto od aprobar."
        },

        # ĆWICZENIE B1 – MOWA ZALEŻNA (15/20)
        {
            "id": "es_b1_015",
            "level": "B1-B2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Ana dijo que _____ mucho trabajo aquel día.",
            "answer": "tenía",
            "explanation": "W mowie zależnej, gdy czasownik wprowadzający jest w przeszłości, presente często zmienia się na imperfecto.",
            "hint": "Użyj imperfecto od tener."
        },

        # ĆWICZENIE B1 – MOWA ZALEŻNA (16/20)
        {
            "id": "es_b1_016",
            "level": "B1-B2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "El profesor nos preguntó si _____ terminado el ejercicio.",
            "answer": "habíamos",
            "explanation": "W mowie zależnej pytanie bezpośrednie z czasem pretérito perfecto może przejść w pluscuamperfecto.",
            "hint": "Użyj imperfecto od haber."
        },

        # ĆWICZENIE B1 – STRONA BIERNA (17/20)
        {
            "id": "es_b1_017",
            "level": "B1-B2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "La casa _____ construida en 1990.",
            "answer": "fue",
            "explanation": "Strona bierna z ser składa się z ser w odpowiednim czasie oraz participio. Fue wskazuje na zakończone wydarzenie w przeszłości.",
            "hint": "Użyj pretérito indefinido od ser."
        },

        # ĆWICZENIE B1 – STRONA BIERNA (18/20)
        {
            "id": "es_b1_018",
            "level": "B1-B2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "Las cartas serán _____ mañana.",
            "answer": "enviadas",
            "explanation": "W stronie biernej participio uzgadnia się rodzajem i liczbą z podmiotem. Las cartas jest rodzaju żeńskiego i liczby mnogiej.",
            "hint": "Użyj participio od enviar w rodzaju żeńskim i liczbie mnogiej."
        },

        # ĆWICZENIE B1 – GRAMATYKA MIESZANA (19/20)
        {
            "id": "es_b1_019",
            "level": "B1-B2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "No creo que ellos _____ razón.",
            "answer": "tengan",
            "explanation": "Po no creo que stosujemy subjuntivo, ponieważ wyrażamy wątpliwość lub brak przekonania.",
            "hint": "Użyj presente de subjuntivo od tener."
        },

        # ĆWICZENIE B1 – GRAMATYKA MIESZANA (20/20)
        {
            "id": "es_b1_020",
            "level": "B1-B2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "A pesar de _____ mucho, no consiguió aprobar el examen.",
            "answer": "estudiar",
            "explanation": "Po a pesar de używamy bezokolicznika, gdy podmiot zdania głównego i podrzędnego jest ten sam.",
            "hint": "Po przyimku a pesar de użyj bezokolicznika."
        },
            # Hiszpański | B1-B2 | Czasy gramatyczne | Ćwiczenie 1
        {
            "id": "es_b1_021",
            "level": "B1-B2",
            "topic": "Czasy gramatyczne",
            "type": "multiple_choice",
            "question": "Cuando llegué a la estación, el tren ya _____.",
            "options": ["había salido", "ha salido", "saldrá", "salía"],
            "answer": "había salido",
            "explanation": "Pretérito pluscuamperfecto opisuje czynność, która zakończyła się przed innym wydarzeniem w przeszłości.",
            "hint": "Pociąg odjechał przed moim przybyciem na stację.",
        },
        # Hiszpański | B1-B2 | Czasowniki | Ćwiczenie 1
        {
            "id": "es_b1_022",
            "level": "B1-B2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "Espero que vosotros _____ a tiempo para la reunión.",
            "options": ["lleguéis", "llegáis", "llegaréis", "llegasteis"],
            "answer": "lleguéis",
            "explanation": "Po wyrażeniu espero que używamy subjuntivo, ponieważ wyrażamy nadzieję dotyczącą przyszłego wydarzenia.",
            "hint": "Zwróć uwagę na tryb wymagany po espero que.",
        },
        # Hiszpański | B1-B2 | Przedimki i rodzajniki | Ćwiczenie 1
        {
            "id": "es_b1_023",
            "level": "B1-B2",
            "topic": "Przedimki i rodzajniki",
            "type": "multiple_choice",
            "question": "_____ agua de esta botella está muy fría.",
            "options": ["El", "La", "Un", "Una"],
            "answer": "El",
            "explanation": "Rzeczownik agua jest rodzaju żeńskiego, ale w liczbie pojedynczej przyjmuje rodzajnik el, gdy bezpośrednio poprzedza go przymiotnik lub nie ma między nimi żadnego wyrazu. Forma ta zapobiega powtórzeniu dwóch akcentowanych sylab a.",
            "hint": "Pamiętaj o szczególnej zasadzie dotyczącej rodzaju żeńskiego rzeczowników zaczynających się od akcentowanego a.",
        },
        # Hiszpański | B1-B2 | Przyimki | Ćwiczenie 1
        {
            "id": "es_b1_024",
            "level": "B1-B2",
            "topic": "Przyimki",
            "type": "multiple_choice",
            "question": "No estoy acostumbrado _____ trabajar tantas horas seguidas.",
            "options": ["a", "de", "por", "con"],
            "answer": "a",
            "explanation": "Wyrażenie acostumbrarse a wymaga przyimka a przed bezokolicznikiem.",
            "hint": "Zapamiętaj połączenie acostumbrarse a.",
        },
        # Hiszpański | B1-B2 | Szyk zdania | Ćwiczenie 1
        {
            "id": "es_b1_025",
            "level": "B1-B2",
            "topic": "Szyk zdania",
            "type": "multiple_choice",
            "question": "¿Cuál es la forma más natural de expresar que apenas había terminado cuando sonó el teléfono?",
            "options": [
                "Apenas había terminado cuando sonó el teléfono.",
                "Había apenas terminado el teléfono cuando sonó.",
                "Cuando apenas el teléfono sonó había terminado.",
                "El teléfono apenas había terminado cuando sonó."
            ],
            "answer": "Apenas había terminado cuando sonó el teléfono.",
            "explanation": "Apenas może rozpoczynać zdanie i podkreślać, że druga czynność nastąpiła niemal natychmiast po pierwszej.",
            "hint": "Wybierz zdanie z naturalnym położeniem apenas i poprawną kolejnością wydarzeń.",
        },
        # Hiszpański | B1-B2 | Przymiotniki i przysłówki | Ćwiczenie 1
        {
            "id": "es_b1_026",
            "level": "B1-B2",
            "topic": "Przymiotniki i przysłówki",
            "type": "multiple_choice",
            "question": "La profesora explicó el tema tan _____ que todos lo entendieron.",
            "options": ["claramente", "clara", "claridad", "claro"],
            "answer": "claramente",
            "explanation": "Do opisywania sposobu wykonania czynności używamy przysłówka. Od przymiotnika claro tworzymy claramente.",
            "hint": "Pytamy: w jaki sposób nauczycielka wyjaśniła temat?",
        },
        # Hiszpański | B1-B2 | Tryby warunkowe | Ćwiczenie 1
        {
            "id": "es_b1_027",
            "level": "B1-B2",
            "topic": "Tryby warunkowe",
            "type": "multiple_choice",
            "question": "Si tuviera más tiempo, _____ otro idioma.",
            "options": ["aprendería", "aprendo", "aprenderé", "habré aprendido"],
            "answer": "aprendería",
            "explanation": "W drugim trybie warunkowym (hipoteza dotycząca teraźniejszości lub przyszłości) po si + imperfecto de subjuntivo stosujemy condicional simple.",
            "hint": "Po tuviera użyj odpowiedniej formy trybu warunkowego.",
        },
        # Hiszpański | B1-B2 | Mowa zależna | Ćwiczenie 1
        {
            "id": "es_b1_028",
            "level": "B1-B2",
            "topic": "Mowa zależna",
            "type": "multiple_choice",
            "question": "María dijo: «Estoy enferma». ¿Cuál es la forma correcta en estilo indirecto?",
            "options": [
                "María dijo que estaba enferma.",
                "María dijo que estoy enferma.",
                "María dijo que estará enferma.",
                "María dijo que está enferma."
            ],
            "answer": "María dijo que estaba enferma.",
            "explanation": "Gdy czasownik wprowadzający está w czasie przeszłym, czas teraźniejszy w wypowiedzi często przesuwa się do imperfecto w mowie zależnej.",
            "hint": "Zwróć uwagę na zmianę czasu po dijo.",
        },
        # Hiszpański | B1-B2 | Strona bierna | Ćwiczenie 1
        {
            "id": "es_b1_029",
            "level": "B1-B2",
            "topic": "Strona bierna",
            "type": "multiple_choice",
            "question": "Las cartas _____ enviadas ayer por la secretaria.",
            "options": ["fueron", "fue", "eran", "ha sido"],
            "answer": "fueron",
            "explanation": "Strona bierna w pretérito indefinido powstaje z odpowiedniej formy ser i participio. Las cartas to liczba mnoga, dlatego używamy fueron.",
            "hint": "Dopasuj liczbę czasownika ser do podmiotu las cartas.",
        },
        # Hiszpański | B1-B2 | Gramatyka mieszana | Ćwiczenie 1
        {
            "id": "es_b1_030",
            "level": "B1-B2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "Aunque _____ mucho, no consiguió terminar el proyecto a tiempo.",
            "options": ["trabajó", "trabajaba", "trabajará", "trabaje"],
            "answer": "trabajó",
            "explanation": "Pretérito indefinido opisuje zakończoną czynność w przeszłości. W tym kontekście podkreślamy konkretne działanie zakończone bez osiągnięcia celu.",
            "hint": "Wybierz czas opisujący zakończone działanie w przeszłości.",
        },

        # ============================================================
        # HISZPAŃSKI – POZIOM C1-C2
        # ============================================================

        # ĆWICZENIE C1 – CZASY GRAMATYCZNE (01/20)
        {
            "id": "es_c1_001",
            "level": "C1-C2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Para cuando llegues, ya _____ terminado el informe.",
            "answer": "habré",
            "explanation": "Futuro perfecto opisuje czynność, która zostanie zakończona przed określonym momentem w przyszłości. Konstrukcja: haber w futuro + participio.",
            "hint": "Użyj futuro simple od haber."
        },

        # ĆWICZENIE C1 – CZASY GRAMATYCZNE (02/20)
        {
            "id": "es_c1_002",
            "level": "C1-C2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "De haberlo sabido antes, te lo _____ dicho.",
            "answer": "habría",
            "explanation": "Condicional compuesto wyraża hipotetyczny rezultat niezrealizowanej sytuacji w przeszłości. Konstrukcja: habría + participio.",
            "hint": "Użyj condicional simple od haber."
        },

        # ĆWICZENIE C1 – CZASOWNIKI (03/20)
        {
            "id": "es_c1_003",
            "level": "C1-C2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "No es que no _____ ayudarte, sino que no tengo tiempo.",
            "answer": "quiera",
            "explanation": "Konstrukcja no es que wyraża wyjaśnienie lub zastrzeżenie i wymaga subjuntivo.",
            "hint": "Użyj presente de subjuntivo od querer."
        },

        # ĆWICZENIE C1 – CZASOWNIKI (04/20)
        {
            "id": "es_c1_004",
            "level": "C1-C2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Me habría gustado que me lo _____ antes.",
            "answer": "hubieras dicho",
            "explanation": "Po wyrażeniu życzenia dotyczącego niezrealizowanej przeszłości stosujemy pluscuamperfecto de subjuntivo.",
            "hint": "Użyj pluscuamperfecto de subjuntivo od decir."
        },

        # ĆWICZENIE C1 – PRZEDIMKI I RODZAJNIKI (05/20)
        {
            "id": "es_c1_005",
            "level": "C1-C2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "_____ que más me sorprendió fue su extraordinaria capacidad de análisis.",
            "answer": "Lo",
            "explanation": "Rodzajnik nijaki lo pozwala przekształcić wyrażenie względne w konstrukcję rzeczownikową odnoszącą się do abstrakcyjnej cechy lub faktu.",
            "hint": "Użyj rodzajnika nijakiego, który odnosi się do tego, co najbardziej zaskoczyło mówiącego."
        },

        # ĆWICZENIE C1 – PRZEDIMKI I RODZAJNIKI (06/20)
        {
            "id": "es_c1_006",
            "level": "C1-C2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "Es _____ única solución que podemos considerar viable.",
            "answer": "la",
            "explanation": "Przed rzeczownikiem única używamy rodzajnika określonego la, ponieważ rzeczownik solución jest rodzaju żeńskiego.",
            "hint": "Użyj rodzajnika określonego rodzaju żeńskiego."
        },

        # ĆWICZENIE C1 – PRZYIMKI (07/20)
        {
            "id": "es_c1_007",
            "level": "C1-C2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "El éxito del proyecto depende _____ la colaboración de todos.",
            "answer": "de",
            "explanation": "Czasownik depender łączy się z przyimkiem de: depender de algo.",
            "hint": "Uzupełnij konstrukcję depender..."
        },

        # ĆWICZENIE C1 – PRZYIMKI (08/20)
        {
            "id": "es_c1_008",
            "level": "C1-C2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "A diferencia _____ lo que muchos creen, el problema tiene solución.",
            "answer": "de",
            "explanation": "Wyrażenie a diferencia de oznacza w przeciwieństwie do i zawsze wymaga przyimka de.",
            "hint": "Uzupełnij stałe wyrażenie a diferencia..."
        },

        # ĆWICZENIE C1 – SZYK ZDANIA (09/20)
        {
            "id": "es_c1_009",
            "level": "C1-C2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Solo después de analizar los datos _____ comprender la gravedad de la situación.",
            "answer": "logré",
            "explanation": "Konstrukcja solo después de + infinitivo podkreśla, że zrozumienie nastąpiło dopiero po przeanalizowaniu danych. Logré to pretérito indefinido w pierwszej osobie liczby pojedynczej, a podmiot yo jest domyślny.",
            "hint": "Użyj pretérito indefinido od lograr."
        },

        # ĆWICZENIE C1 – SZYK ZDANIA (10/20)
        {
            "id": "es_c1_010",
            "level": "C1-C2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Por mucho que _____, no conseguirás convencerlo.",
            "answer": "insistas",
            "explanation": "Konstrukcja por mucho que wymaga subjuntivo, gdy wyraża ustępstwo dotyczące sytuacji hipotetycznej lub niepewnej.",
            "hint": "Użyj presente de subjuntivo od insistir."
        },

        # ĆWICZENIE C1 – PRZYMIOTNIKI I PRZYSŁÓWKI (11/20)
        {
            "id": "es_c1_011",
            "level": "C1-C2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Su argumento estaba _____ fundamentado en pruebas científicas.",
            "answer": "sólidamente",
            "explanation": "Sólidamente jest przysłówkiem utworzonym od przymiotnika sólido i określa sposób uzasadnienia argumentu.",
            "hint": "Utwórz przysłówek od przymiotnika sólido."
        },

        # ĆWICZENIE C1 – PRZYMIOTNIKI I PRZYSŁÓWKI (12/20)
        {
            "id": "es_c1_012",
            "level": "C1-C2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Cuanto más _____ sea el análisis, mejores serán los resultados.",
            "answer": "exhaustivo",
            "explanation": "W konstrukcji cuanto más..., más... przymiotnik exhaustivo określa rzeczownik análisis. Jest rodzaju męskiego i liczby pojedynczej.",
            "hint": "Użyj przymiotnika oznaczającego dokładny i wszechstronny."
        },

        # ĆWICZENIE C1 – TRYBY WARUNKOWE (13/20)
        {
            "id": "es_c1_013",
            "level": "C1-C2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "De haber recibido la información a tiempo, _____ tomado otra decisión.",
            "answer": "habríamos",
            "explanation": "Konstrukcja de haber + participio zastępuje si + pluscuamperfecto de subjuntivo. W zdaniu wynikowym stosujemy condicional compuesto.",
            "hint": "Użyj condicional simple od haber w pierwszej osobie liczby mnogiej."
        },

        # ĆWICZENIE C1 – TRYBY WARUNKOWE (14/20)
        {
            "id": "es_c1_014",
            "level": "C1-C2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Si no _____ por tu ayuda, no habría terminado el trabajo.",
            "answer": "fuera",
            "explanation": "Konstrukcja si no fuera por oznacza gdyby nie i opisuje hipotetyczny warunek ogólny lub trwający. W odniesieniu do konkretnej sytuacji zakończonej w przeszłości można użyć si no hubiera sido por.",
            "hint": "Użyj imperfecto de subjuntivo od ser."
        },

        # ĆWICZENIE C1 – MOWA ZALEŻNA (15/20)
        {
            "id": "es_c1_015",
            "level": "C1-C2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "El director afirmó que los resultados _____ sido revisados cuidadosamente.",
            "answer": "habían",
            "explanation": "W mowie zależnej po czasowniku w przeszłości używamy pluscuamperfecto, aby wskazać czynność wcześniejszą. Konstrukcja strony biernej: habían sido revisados.",
            "hint": "Użyj imperfecto od haber."
        },

        # ĆWICZENIE C1 – MOWA ZALEŻNA (16/20)
        {
            "id": "es_c1_016",
            "level": "C1-C2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Me pidió que _____ el documento antes de la reunión.",
            "answer": "revisara",
            "explanation": "Po pedir que stosujemy subjuntivo. Gdy czasownik główny jest w przeszłości, używamy imperfecto de subjuntivo.",
            "hint": "Użyj imperfecto de subjuntivo od revisar."
        },

        # ĆWICZENIE C1 – STRONA BIERNA (17/20)
        {
            "id": "es_c1_017",
            "level": "C1-C2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "Cuando llegamos, el edificio ya _____ sido evacuado.",
            "answer": "había",
            "explanation": "Pluscuamperfecto de la voz pasiva tworzymy za pomocą haber w imperfecto, seguido de sido i participio.",
            "hint": "Użyj imperfecto od haber."
        },

        # ĆWICZENIE C1 – STRONA BIERNA (18/20)
        {
            "id": "es_c1_018",
            "level": "C1-C2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "Las nuevas medidas _____ aprobadas por unanimidad el mes pasado.",
            "answer": "fueron",
            "explanation": "Stronę bierną w pretérito indefinido tworzymy za pomocą ser w odpowiedniej formie oraz participio. Fueron uzgadnia się z podmiotem w liczbie mnogiej.",
            "hint": "Użyj pretérito indefinido od ser w trzeciej osobie liczby mnogiej."
        },

        # ĆWICZENIE C1 – GRAMATYKA MIESZANA (19/20)
        {
            "id": "es_c1_019",
            "level": "C1-C2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "No fue hasta que terminó la reunión cuando _____ la verdadera magnitud del problema.",
            "answer": "comprendí",
            "explanation": "Konstrukcja no fue hasta que... cuando... służy do podkreślenia momentu, w którym coś nastąpiło. Comprendí to pretérito indefinido od comprender.",
            "hint": "Użyj pretérito indefinido od comprender w pierwszej osobie liczby pojedynczej."
        },

        # ĆWICZENIE C1 – GRAMATYKA MIESZANA (20/20)
        {
            "id": "es_c1_020",
            "level": "C1-C2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Por más que se lo _____, sigue sin entenderlo.",
            "answer": "expliques",
            "explanation": "Por más que z subjuntivo wyraża ustępstwo: niezależnie od tego, jak bardzo mu to wyjaśniasz. Używamy presente de subjuntivo od explicar.",
            "hint": "Użyj presente de subjuntivo od explicar."
        },
            # Hiszpański | C1-C2 | Czasy gramatyczne | Ćwiczenie 1
        {
            "id": "es_c1_021",
            "level": "C1-C2",
            "topic": "Czasy gramatyczne",
            "type": "multiple_choice",
            "question": "Para cuando termine el congreso, los investigadores _____ los resultados definitivos.",
            "options": ["habrán presentado", "presentarían", "presentaban", "hayan presentado"],
            "answer": "habrán presentado",
            "explanation": "El futuro perfecto expresa una acción que estará completada antes de un momento futuro.",
            "hint": "Busca el tiempo que expresa una acción completada antes de otra referencia futura.",
        },
        # Hiszpański | C1-C2 | Czasowniki | Ćwiczenie 1
        {
            "id": "es_c1_022",
            "level": "C1-C2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "No creo que el comité _____ una decisión definitiva sin consultar a los expertos.",
            "options": ["adopte", "adopta", "adoptará", "adoptó"],
            "answer": "adopte",
            "explanation": "La expresión de duda o negación no creo que exige normalmente el subjuntivo.",
            "hint": "Fíjate en el modo verbal que sigue a no creo que.",
        },
        # Hiszpański | C1-C2 | Przedimki i rodzajniki | Ćwiczenie 1
        {
            "id": "es_c1_023",
            "level": "C1-C2",
            "topic": "Przedimki i rodzajniki",
            "type": "multiple_choice",
            "question": "_____ águila real es una especie protegida en esta región.",
            "options": ["El", "La", "Un", "Una"],
            "answer": "El",
            "explanation": "Aunque águila es un sustantivo femenino, en singular lleva el artículo el cuando empieza por a tónica. El adjetivo real no cambia el género femenino del sustantivo.",
            "hint": "Recuerda la regla especial de los sustantivos femeninos que comienzan por a tónica.",
        },
        # Hiszpański | C1-C2 | Przyimki | Ćwiczenie 1
        {
            "id": "es_c1_024",
            "level": "C1-C2",
            "topic": "Przyimki",
            "type": "multiple_choice",
            "question": "El informe insiste _____ la necesidad de revisar los procedimientos actuales.",
            "options": ["en", "de", "por", "con"],
            "answer": "en",
            "explanation": "El verbo insistir rige la preposición en cuando introduce el asunto sobre el que se insiste.",
            "hint": "Recuerda la construcción insistir en algo.",
        },
        # Hiszpański | C1-C2 | Szyk zdania | Ćwiczenie 1
        {
            "id": "es_c1_025",
            "level": "C1-C2",
            "topic": "Szyk zdania",
            "type": "multiple_choice",
            "question": "¿Cuál de las siguientes oraciones presenta una estructura sintáctica correcta y natural?",
            "options": [
                "Fue precisamente ayer cuando recibimos la notificación.",
                "Precisamente fue cuando ayer recibimos la notificación.",
                "Ayer cuando fue precisamente recibimos la notificación.",
                "Cuando precisamente recibimos fue ayer la notificación."
            ],
            "answer": "Fue precisamente ayer cuando recibimos la notificación.",
            "explanation": "La construcción enfática fue ... cuando permite destacar el momento exacto en que ocurrió una acción.",
            "hint": "Busca la estructura enfática correcta con fue ... cuando.",
        },
        # Hiszpański | C1-C2 | Przymiotniki i przysłówki | Ćwiczenie 1
        {
            "id": "es_c1_026",
            "level": "C1-C2",
            "topic": "Przymiotniki i przysłówki",
            "type": "multiple_choice",
            "question": "La investigadora defendió su hipótesis _____, aportando pruebas concluyentes.",
            "options": ["sólidamente", "sólida", "solidez", "sólido"],
            "answer": "sólidamente",
            "explanation": "Se necesita un adverbio para modificar el verbo defendió. Sólidamente expresa la manera en que se defendió la hipótesis.",
            "hint": "Elige un adverbio que indique cómo defendió la hipótesis.",
        },
        # Hiszpański | C1-C2 | Tryby warunkowe | Ćwiczenie 1
        {
            "id": "es_c1_027",
            "level": "C1-C2",
            "topic": "Tryby warunkowe",
            "type": "multiple_choice",
            "question": "De haber conocido las consecuencias, jamás _____ semejante decisión.",
            "options": ["habría tomado", "tomaría", "hubiera tomado", "tomé"],
            "answer": "habría tomado",
            "explanation": "La construcción de haber conocido equivale a si hubiera conocido y expresa una condición irreal en el pasado. La consecuencia se formula normalmente con el condicional compuesto.",
            "hint": "Es una hipótesis irreal sobre el pasado: identifica la forma verbal de la consecuencia.",
        },
        # Hiszpański | C1-C2 | Mowa zależna | Ćwiczenie 1
        {
            "id": "es_c1_028",
            "level": "C1-C2",
            "topic": "Mowa zależna",
            "type": "multiple_choice",
            "question": "El portavoz afirmó: «No revelaremos los detalles hasta mañana». ¿Cuál es la transformación correcta?",
            "options": [
                "El portavoz afirmó que no revelarían los detalles hasta el día siguiente.",
                "El portavoz afirmó que no revelaremos los detalles hasta mañana.",
                "El portavoz afirmó que no revelaban los detalles hasta mañana.",
                "El portavoz afirmó que no habrían revelado los detalles hasta ayer."
            ],
            "answer": "El portavoz afirmó que no revelarían los detalles hasta el día siguiente.",
            "explanation": "Al trasladar al pasado una declaración en futuro, normalmente se utiliza el condicional simple. Mañana cambia a el día siguiente para mantener la referencia temporal.",
            "hint": "Observa el cambio de futuro a condicional y la adaptación de la expresión temporal.",
        },
        # Hiszpański | C1-C2 | Strona bierna | Ćwiczenie 1
        {
            "id": "es_c1_029",
            "level": "C1-C2",
            "topic": "Strona bierna",
            "type": "multiple_choice",
            "question": "Las nuevas disposiciones _____ aprobadas por unanimidad antes de que comenzara la sesión.",
            "options": ["habían sido", "había sido", "fueron", "han sido"],
            "answer": "habían sido",
            "explanation": "El pluscuamperfecto de pasiva se forma con haber en imperfecto, seguido de sido y el participio. El auxiliar concuerda con el sujeto en número mediante habían.",
            "hint": "La aprobación ocurrió antes de otro acontecimiento pasado; busca el pluscuamperfecto de pasiva.",
        },
        # Hiszpański | C1-C2 | Gramatyka mieszana | Ćwiczenie 1
        {
            "id": "es_c1_030",
            "level": "C1-C2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "Por más que _____ los argumentos, no logró convencer al tribunal.",
            "options": ["expusiera", "expone", "expondrá", "ha expuesto"],
            "answer": "expusiera",
            "explanation": "Por más que puede introducir una concesión con subjuntivo cuando presenta una circunstancia que no cambia el resultado. El imperfecto de subjuntivo concuerda con el contexto pasado.",
            "hint": "La frase expresa una concesión en un contexto pasado.",
        },
    ],

    "Francuski":[
        
        # ============================================================
        # FRANCUSKI – POZIOM A1-A2
        # ============================================================

        # ĆWICZENIE A1 – CZASY GRAMATYCZNE (01/20)
        {
            "id": "fr_a1_001",
            "level": "A1-A2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Je _____ étudiant.",
            "answer": "suis",
            "explanation": "Czasownik être w pierwszej osobie liczby pojedynczej ma formę suis.",
            "hint": "Uzupełnij zdanie odpowiednią formą czasownika être."
        },

        # ĆWICZENIE A1 – CZASY GRAMATYCZNE (02/20)
        {
            "id": "fr_a1_002",
            "level": "A1-A2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Hier, nous _____ au cinéma.",
            "answer": "sommes allés",
            "explanation": "Passé composé czasownika aller tworzymy za pomocą être i participe passé. Forma allés uzgadnia się z podmiotem nous w rodzaju męskim lub mieszanym.",
            "hint": "Użyj passé composé od aller dla nous."
        },

        # ĆWICZENIE A1 – CZASOWNIKI (03/20)
        {
            "id": "fr_a1_003",
            "level": "A1-A2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Tu _____ français très bien.",
            "answer": "parles",
            "explanation": "Czasownik parler w drugiej osobie liczby pojedynczej w présent ma formę parles.",
            "hint": "Użyj présent od parler dla tu."
        },

        # ĆWICZENIE A1 – CZASOWNIKI (04/20)
        {
            "id": "fr_a1_004",
            "level": "A1-A2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Nous _____ une grande maison.",
            "answer": "avons",
            "explanation": "Czasownik avoir w pierwszej osobie liczby mnogiej ma formę avons.",
            "hint": "Użyj présent od avoir dla nous."
        },

        # ĆWICZENIE A1 – PRZEDIMKI I RODZAJNIKI (05/20)
        {
            "id": "fr_a1_005",
            "level": "A1-A2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "C'est _____ école.",
            "answer": "une",
            "explanation": "Rzeczownik école jest rodzaju żeńskiego. W liczbie pojedynczej przedimek nieokreślony ma formę une.",
            "hint": "Wybierz przedimek nieokreślony dla rzeczownika rodzaju żeńskiego."
        },

        # ĆWICZENIE A1 – PRZEDIMKI I RODZAJNIKI (06/20)
        {
            "id": "fr_a1_006",
            "level": "A1-A2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "J'aime _____ chocolat.",
            "answer": "le",
            "explanation": "W języku francuskim przy wyrażaniu ogólnej preferencji używamy rodzajnika określonego. Chocolat jest rodzaju męskiego.",
            "hint": "Wybierz rodzajnik określony dla rzeczownika rodzaju męskiego."
        },

        # ĆWICZENIE A1 – PRZYIMKI (07/20)
        {
            "id": "fr_a1_007",
            "level": "A1-A2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Je vais _____ Paris demain.",
            "answer": "à",
            "explanation": "Przed nazwą miasta Paris używamy przyimka à, który wskazuje kierunek lub miejsce.",
            "hint": "Użyj przyimka stosowanego przed nazwami miast."
        },

        # ĆWICZENIE A1 – PRZYIMKI (08/20)
        {
            "id": "fr_a1_008",
            "level": "A1-A2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Le livre est _____ la table.",
            "answer": "sur",
            "explanation": "Przyimek sur oznacza na i wskazuje, że książka znajduje się na powierzchni stołu.",
            "hint": "Użyj przyimka oznaczającego na."
        },

        # ĆWICZENIE A1 – SZYK ZDANIA (09/20)
        {
            "id": "fr_a1_009",
            "level": "A1-A2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Je _____ pas de café.",
            "answer": "ne bois",
            "explanation": "W przeczeniu francuskim używamy konstrukcji ne...pas. Czasownik boire w pierwszej osobie liczby pojedynczej ma formę bois.",
            "hint": "Uzupełnij przeczenie ne...pas oraz formę czasownika boire."
        },

        # ĆWICZENIE A1 – SZYK ZDANIA (10/20)
        {
            "id": "fr_a1_010",
            "level": "A1-A2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Marie _____ une pomme.",
            "answer": "mange",
            "explanation": "W zwykłym zdaniu twierdzącym języka francuskiego podstawowy szyk to podmiot + czasownik + dopełnienie.",
            "hint": "Użyj présent od manger dla Marie."
        },

        # ĆWICZENIE A1 – PRZYMIOTNIKI I PRZYSŁÓWKI (11/20)
        {
            "id": "fr_a1_011",
            "level": "A1-A2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "C'est une _____ maison.",
            "answer": "grande",
            "explanation": "Przymiotnik grand uzgadnia się z rzeczownikiem rodzaju żeńskiego. Forma żeńska to grande.",
            "hint": "Użyj żeńskiej formy przymiotnika grand."
        },

        # ĆWICZENIE A1 – PRZYMIOTNIKI I PRZYSŁÓWKI (12/20)
        {
            "id": "fr_a1_012",
            "level": "A1-A2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Il parle très _____.",
            "answer": "lentement",
            "explanation": "Przysłówek lentement oznacza powoli i opisuje sposób wykonywania czynności mówienia.",
            "hint": "Utwórz przysłówek od przymiotnika lent."
        },

        # ĆWICZENIE A1 – TRYBY WARUNKOWE (13/20)
        {
            "id": "fr_a1_013",
            "level": "A1-A2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Si tu as faim, _____ un sandwich.",
            "answer": "mange",
            "explanation": "W zdaniu warunkowym z si + présent można użyć trybu rozkazującego, aby wyrazić radę lub polecenie.",
            "hint": "Użyj trybu rozkazującego od manger dla tu."
        },

        # ĆWICZENIE A1 – TRYBY WARUNKOWE (14/20)
        {
            "id": "fr_a1_014",
            "level": "A1-A2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Si j'ai le temps, je _____ avec toi.",
            "answer": "viens",
            "explanation": "W prostym zdaniu warunkowym po si + présent stosujemy présent również w zdaniu głównym, gdy mówimy o realnej możliwości.",
            "hint": "Użyj présent od venir dla je."
        },

        # ĆWICZENIE A1 – MOWA ZALEŻNA (15/20)
        {
            "id": "fr_a1_015",
            "level": "A1-A2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Paul dit qu'il _____ malade.",
            "answer": "est",
            "explanation": "W mowie zależnej po czasowniku dit używamy présent, jeśli przekazywana informacja jest aktualna.",
            "hint": "Użyj présent od être dla il."
        },

        # ĆWICZENIE A1 – MOWA ZALEŻNA (16/20)
        {
            "id": "fr_a1_016",
            "level": "A1-A2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Elle dit qu'elle _____ à la maison.",
            "answer": "reste",
            "explanation": "W mowie zależnej po dit que zachowujemy présent, jeśli opisujemy aktualną sytuację. Czasownik rester dla elle ma formę reste.",
            "hint": "Użyj présent od rester dla elle."
        },

        # ĆWICZENIE A1 – STRONA BIERNA (17/20)
        {
            "id": "fr_a1_017",
            "level": "A1-A2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "La porte est _____ par le gardien.",
            "answer": "fermée",
            "explanation": "Stronę bierną w présent tworzymy za pomocą être + participe passé. Imiesłów fermée uzgadnia się z rzeczownikiem żeńskim la porte.",
            "hint": "Użyj participe passé od fermer w rodzaju żeńskim."
        },

        # ĆWICZENIE A1 – STRONA BIERNA (18/20)
        {
            "id": "fr_a1_018",
            "level": "A1-A2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "Les lettres sont _____ par Marie.",
            "answer": "écrites",
            "explanation": "W stronie biernej participe passé uzgadnia się z podmiotem. Les lettres jest rodzaju żeńskiego i liczby mnogiej, dlatego używamy écrites.",
            "hint": "Użyj participe passé od écrire w rodzaju żeńskim i liczbie mnogiej."
        },

        # ĆWICZENIE A1 – GRAMATYKA MIESZANA (19/20)
        {
            "id": "fr_a1_019",
            "level": "A1-A2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Nous _____ au travail tous les jours.",
            "answer": "allons",
            "explanation": "Czasownik aller w pierwszej osobie liczby mnogiej w présent ma formę allons.",
            "hint": "Użyj présent od aller dla nous."
        },

        # ĆWICZENIE A1 – GRAMATYKA MIESZANA (20/20)
        {
            "id": "fr_a1_020",
            "level": "A1-A2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Il faut que tu _____ tes devoirs.",
            "answer": "fasses",
            "explanation": "Konstrukcja il faut que wymaga subjuntivo. Czasownik faire w présent du subjonctif dla tu ma formę fasses.",
            "hint": "Użyj présent du subjonctif od faire dla tu."
        },
                # Francuski | A1-A2 | Czasy gramatyczne | Ćwiczenie 1
        {
            "id": "fr_a1_021",
            "level": "A1-A2",
            "topic": "Czasy gramatyczne",
            "type": "multiple_choice",
            "question": "Hier, nous _____ au cinéma.",
            "options": ["sommes allés", "allons", "irons", "allions"],
            "answer": "sommes allés",
            "explanation": "Le passé composé exprime une action terminée dans le passé. Aller se conjugue avec être et le participe passé s'accorde avec le sujet.",
            "hint": "Hier indique une action passée et terminée.",
        },
        # Francuski | A1-A2 | Czasowniki | Ćwiczenie 1
        {
            "id": "fr_a1_022",
            "level": "A1-A2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "Tu _____ français très bien.",
            "options": ["parles", "parle", "parlons", "parlez"],
            "answer": "parles",
            "explanation": "Le verbe parler au présent avec tu prend la terminaison -es.",
            "hint": "Choisis la forme du verbe parler avec tu.",
        },
        # Francuski | A1-A2 | Przedimki i rodzajniki | Ćwiczenie 1
        {
            "id": "fr_a1_023",
            "level": "A1-A2",
            "topic": "Przedimki i rodzajniki",
            "type": "multiple_choice",
            "question": "J'ai acheté _____ pommes au marché.",
            "options": ["des", "du", "de la", "un"],
            "answer": "des",
            "explanation": "Des est l'article indéfini pluriel utilisé devant un nom comptable au pluriel.",
            "hint": "Pommes est un nom féminin pluriel.",
        },
        # Francuski | A1-A2 | Przyimki | Ćwiczenie 1
        {
            "id": "fr_a1_024",
            "level": "A1-A2",
            "topic": "Przyimki",
            "type": "multiple_choice",
            "question": "Nous habitons _____ Paris.",
            "options": ["à", "en", "au", "de"],
            "answer": "à",
            "explanation": "On utilise la préposition à devant les noms de villes pour indiquer le lieu où l'on habite.",
            "hint": "Devant un nom de ville, on utilise généralement à.",
        },
        # Francuski | A1-A2 | Szyk zdania | Ćwiczenie 1
        {
            "id": "fr_a1_025",
            "level": "A1-A2",
            "topic": "Szyk zdania",
            "type": "multiple_choice",
            "question": "Quelle phrase est correctement construite ?",
            "options": [
                "Je vais à l'école tous les jours.",
                "À l'école je tous les jours vais.",
                "Tous les jours vais je à l'école.",
                "Je à l'école vais tous les jours."
            ],
            "answer": "Je vais à l'école tous les jours.",
            "explanation": "L'ordre habituel est sujet, verbe, complément. Le complément de temps peut être placé à la fin.",
            "hint": "Cherche l'ordre sujet + verbe + complément.",
        },
        # Francuski | A1-A2 | Przymiotniki i przysłówki | Ćwiczenie 1
        {
            "id": "fr_a1_026",
            "level": "A1-A2",
            "topic": "Przymiotniki i przysłówki",
            "type": "multiple_choice",
            "question": "Elle chante très _____.",
            "options": ["bien", "bonne", "beau", "belle"],
            "answer": "bien",
            "explanation": "Bien est un adverbe qui décrit la manière de chanter. Bon et belle sont des adjectifs.",
            "hint": "Il faut un adverbe pour décrire comment elle chante.",
        },
        # Francuski | A1-A2 | Tryby warunkowe | Ćwiczenie 1
        {
            "id": "fr_a1_027",
            "level": "A1-A2",
            "topic": "Tryby warunkowe",
            "type": "multiple_choice",
            "question": "Si j'ai le temps, je _____ au parc.",
            "options": ["irai", "irais", "allais", "sois"],
            "answer": "irai",
            "explanation": "Dans une condition réelle concernant l'avenir, on utilise si + présent, puis le futur simple.",
            "hint": "Après si + présent, pense au futur simple dans la proposition principale.",
        },
        # Francuski | A1-A2 | Mowa zależna | Ćwiczenie 1
        {
            "id": "fr_a1_028",
            "level": "A1-A2",
            "topic": "Mowa zależna",
            "type": "multiple_choice",
            "question": "Paul dit : « Je suis fatigué. » Paul dit qu'il _____ fatigué.",
            "options": ["est", "suis", "sera", "était"],
            "answer": "est",
            "explanation": "Lorsque le verbe introducteur est au présent, le temps du discours rapporté reste généralement au présent.",
            "hint": "Le sujet devient il et le verbe être se conjugue avec il.",
        },
        # Francuski | A1-A2 | Strona bierna | Ćwiczenie 1
        {
            "id": "fr_a1_029",
            "level": "A1-A2",
            "topic": "Strona bierna",
            "type": "multiple_choice",
            "question": "Le gâteau _____ préparé par Marie.",
            "options": ["est", "a", "fait", "va"],
            "answer": "est",
            "explanation": "La voix passive au présent se forme avec être au présent suivi du participe passé. Le sujet gâteau est masculin singulier, donc préparé ne prend pas de terminaison supplémentaire.",
            "hint": "La structure passive est être + participe passé.",
        },
        # Francuski | A1-A2 | Gramatyka mieszana | Ćwiczenie 1
        {
            "id": "fr_a1_030",
            "level": "A1-A2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "Nous _____ une nouvelle voiture cette année.",
            "options": ["avons acheté", "achetons", "acheter", "achetait"],
            "answer": "avons acheté",
            "explanation": "Le passé composé se forme avec l'auxiliaire avoir au présent et le participe passé du verbe principal.",
            "hint": "Cette année peut désigner une période qui n'est pas encore terminée ; ici, on décrit un achat déjà réalisé.",
        },
        
        # ============================================================
        # FRANCUSKI – POZIOM B1-B2
        # ============================================================

        # ĆWICZENIE B1 – CZASY GRAMATYCZNE (01/20)
        {
            "id": "fr_b1_001",
            "level": "B1-B2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Quand je suis arrivé, ils _____ déjà parti.",
            "correct_answer": "étaient",
            "explanation": "Plus-que-parfait opisuje czynność, która wydarzyła się przed inną czynnością w przeszłości. Konstrukcja: imparfait czasownika être + participe passé. W tym zdaniu: ils étaient partis.",
            "hint": "Użyj imparfait czasownika être."
        },

        # ĆWICZENIE B1 – CZASY GRAMATYCZNE (02/20)
        {
            "id": "fr_b1_002",
            "level": "B1-B2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Pendant que nous _____, le téléphone a sonné.",
            "correct_answer": "dînions",
            "explanation": "Imparfait opisuje czynność trwającą w przeszłości, którą przerwało inne wydarzenie wyrażone passé composé.",
            "hint": "Użyj imparfait czasownika dîner."
        },

        # ĆWICZENIE B1 – CZASOWNIKI (03/20)
        {
            "id": "fr_b1_003",
            "level": "B1-B2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Je me suis rendu compte que j'_____ oublié mes clés.",
            "correct_answer": "avais",
            "explanation": "Plus-que-parfait wskazuje, że zapomnienie kluczy nastąpiło przed uświadomieniem sobie tego faktu. Konstrukcja: avais + participe passé.",
            "hint": "Użyj imparfait czasownika avoir."
        },

        # ĆWICZENIE B1 – CZASOWNIKI (04/20)
        {
            "id": "fr_b1_004",
            "level": "B1-B2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Elle a réussi à _____ la situation malgré les difficultés.",
            "correct_answer": "gérer",
            "explanation": "Po konstrukcji réussir à używamy bezokolicznika. Gérer oznacza zarządzać lub radzić sobie z czymś.",
            "hint": "Uzupełnij zdanie bezokolicznikiem oznaczającym zarządzanie sytuacją."
        },

        # ĆWICZENIE B1 – PRZEDIMKI I RODZAJNIKI (05/20)
        {
            "id": "fr_b1_005",
            "level": "B1-B2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "Il est devenu _____ médecin après dix ans d'études.",
            "correct_answer": "médecin",
            "explanation": "Po czasowniku devenir, gdy określamy zawód, zwykle nie używamy rodzajnika nieokreślonego. Poprawna forma: devenir médecin.",
            "hint": "Zastanów się, czy przed nazwą zawodu po devenir potrzebny jest rodzajnik."
        },

        # ĆWICZENIE B1 – PRZEDIMKI I RODZAJNIKI (06/20)
        {
            "id": "fr_b1_006",
            "level": "B1-B2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "Elle adore _____ musique classique.",
            "correct_answer": "la",
            "explanation": "Przy czasowniku adorer używamy rodzajnika określonego, gdy mówimy ogólnie o kategorii lub zjawisku: adorer la musique.",
            "hint": "Wstaw rodzajnik określony rodzaju żeńskiego."
        },

        # ĆWICZENIE B1 – PRZYIMKI (07/20)
        {
            "id": "fr_b1_007",
            "level": "B1-B2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Il s'intéresse beaucoup _____ la littérature française.",
            "correct_answer": "à",
            "explanation": "Czasownik s'intéresser łączy się z przyimkiem à: s'intéresser à quelque chose.",
            "hint": "Zapamiętaj konstrukcję s'intéresser à."
        },

        # ĆWICZENIE B1 – PRZYIMKI (08/20)
        {
            "id": "fr_b1_008",
            "level": "B1-B2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Elle est partie _____ Italie pour ses vacances.",
            "correct_answer": "en",
            "explanation": "Przed nazwami większości państw rodzaju żeńskiego używamy przyimka en. Italie jest nazwą rodzaju żeńskiego.",
            "hint": "Użyj przyimka stosowanego przed nazwą państwa rodzaju żeńskiego."
        },

        # ĆWICZENIE B1 – SZYK ZDANIA (09/20)
        {
            "id": "fr_b1_009",
            "level": "B1-B2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Je ne sais pas _____ il viendra demain.",
            "correct_answer": "s'il",
            "explanation": "W zdaniu podrzędnym pytającym używamy si, gdy pytamy, czy dana czynność nastąpi. Przed il powstaje forma s'il.",
            "hint": "Użyj połączenia si z il."
        },

        # ĆWICZENIE B1 – SZYK ZDANIA (10/20)
        {
            "id": "fr_b1_010",
            "level": "B1-B2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "C'est le livre _____ je t'ai parlé hier.",
            "correct_answer": "dont",
            "explanation": "Dont zastępuje wyrażenie z przyimkiem de. Czasownik parler w konstrukcji parler de quelque chose wymaga de.",
            "hint": "Wybierz zaimek względny zastępujący wyrażenie de quelque chose."
        },
                # ĆWICZENIE B1 – PRZYMIOTNIKI I PRZYSŁÓWKI (11/20)
        {
            "id": "fr_b1_011",
            "level": "B1-B2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Elle parle français très _____.",
            "correct_answer": "couramment",
            "explanation": "Couramment jest przysłówkiem utworzonym od courant. Określa sposób wykonywania czynności i odpowiada na pytanie jak mówi.",
            "hint": "Użyj przysłówka oznaczającego płynne mówienie."
        },

        # ĆWICZENIE B1 – PRZYMIOTNIKI I PRZYSŁÓWKI (12/20)
        {
            "id": "fr_b1_012",
            "level": "B1-B2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Ces exercices sont _____ difficiles que les précédents.",
            "correct_answer": "moins",
            "explanation": "Konstrukcja moins ... que służy do porównywania i oznacza mniej ... niż.",
            "hint": "Uzupełnij konstrukcję porównawczą oznaczającą mniej niż."
        },

        # ĆWICZENIE B1 – TRYBY WARUNKOWE (13/20)
        {
            "id": "fr_b1_013",
            "level": "B1-B2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Si j'avais plus de temps, je _____ davantage.",
            "correct_answer": "voyagerais",
            "explanation": "W drugim trybie warunkowym po si + imparfait stosujemy conditionnel présent w zdaniu głównym. Konstrukcja wyraża hipotetyczną sytuację.",
            "hint": "Użyj conditionnel présent czasownika voyager."
        },

        # ĆWICZENIE B1 – TRYBY WARUNKOWE (14/20)
        {
            "id": "fr_b1_014",
            "level": "B1-B2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Si tu avais étudié, tu _____ réussi ton examen.",
            "correct_answer": "aurais",
            "explanation": "W trzecim trybie warunkowym używamy si + plus-que-parfait oraz conditionnel passé. Forma aurais tworzy conditionnel passé z participe passé réussi.",
            "hint": "Użyj conditionnel présent czasownika avoir jako czasownika posiłkowego."
        },

        # ĆWICZENIE B1 – MOWA ZALEŻNA (15/20)
        {
            "id": "fr_b1_015",
            "level": "B1-B2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Il m'a dit qu'il _____ malade.",
            "correct_answer": "était",
            "explanation": "W mowie zależnej, gdy czasownik wprowadzający jest w czasie przeszłym, présent często zmienia się na imparfait.",
            "hint": "Zmień présent czasownika être na imparfait."
        },

        # ĆWICZENIE B1 – MOWA ZALEŻNA (16/20)
        {
            "id": "fr_b1_016",
            "level": "B1-B2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Elle m'a demandé si je _____ venir le lendemain.",
            "correct_answer": "pouvais",
            "explanation": "W mowie zależnej pytanie zamknięte wprowadzamy przez si. Czasownik pouvoir w présent może zmienić się na imparfait, gdy czasownik wprowadzający jest w przeszłości.",
            "hint": "Użyj imparfait czasownika pouvoir."
        },

        # ĆWICZENIE B1 – STRONA BIERNA (17/20)
        {
            "id": "fr_b1_017",
            "level": "B1-B2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "Les résultats _____ publiés demain.",
            "correct_answer": "seront",
            "explanation": "Stronę bierną w czasie futur simple tworzymy za pomocą czasownika être w futur simple i participe passé. Les résultats sont rodzaju męskiego w liczbie mnogiej.",
            "hint": "Użyj futur simple czasownika être."
        },

        # ĆWICZENIE B1 – STRONA BIERNA (18/20)
        {
            "id": "fr_b1_018",
            "level": "B1-B2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "Cette décision a _____ prise par le directeur.",
            "correct_answer": "été",
            "explanation": "Passé composé w stronie biernej tworzymy za pomocą avoir + été + participe passé. W zdaniu: a été prise.",
            "hint": "Uzupełnij stronę bierną w passé composé."
        },

        # ĆWICZENIE B1 – GRAMATYKA MIESZANA (19/20)
        {
            "id": "fr_b1_019",
            "level": "B1-B2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Bien qu'il _____ fatigué, il a continué à travailler.",
            "correct_answer": "soit",
            "explanation": "Po bien que używamy subjonctif. Czasownik être w subjonctif présent w trzeciej osobie liczby pojedynczej ma formę soit.",
            "hint": "Po bien que zastosuj subjonctif présent czasownika être."
        },

        # ĆWICZENIE B1 – GRAMATYKA MIESZANA (20/20)
        {
            "id": "fr_b1_020",
            "level": "B1-B2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Il faut que nous _____ plus attention.",
            "correct_answer": "fassions",
            "explanation": "Po konstrukcji il faut que stosujemy subjonctif. Czasownik faire w pierwszej osobie liczby mnogiej w subjonctif présent ma formę fassions.",
            "hint": "Użyj subjonctif présent czasownika faire."
        },
                # Francuski | B1-B2 | Czasy gramatyczne | Ćwiczenie 1
        {
            "id": "fr_b1_021",
            "level": "B1-B2",
            "topic": "Czasy gramatyczne",
            "type": "multiple_choice",
            "question": "Quand je suis arrivé, ils _____ déjà le dîner.",
            "options": ["avaient terminé", "ont terminé", "termineront", "terminaient"],
            "answer": "avaient terminé",
            "explanation": "Le plus-que-parfait exprime une action accomplie avant une autre action passée.",
            "hint": "Le dîner était terminé avant mon arrivée.",
        },
        # Francuski | B1-B2 | Czasowniki | Ćwiczenie 1
        {
            "id": "fr_b1_022",
            "level": "B1-B2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "Il faut que vous _____ ce document avant vendredi.",
            "options": ["remplissiez", "remplissez", "remplirez", "remplir"],
            "answer": "remplissiez",
            "explanation": "L'expression impersonnelle il faut que est suivie du subjonctif. La forme de remplir avec vous est remplissiez.",
            "hint": "Après il faut que, utilise le subjonctif présent.",
        },
        # Francuski | B1-B2 | Przedimki i rodzajniki | Ćwiczenie 1
        {
            "id": "fr_b1_023",
            "level": "B1-B2",
            "topic": "Przedimki i rodzajniki",
            "type": "multiple_choice",
            "question": "Elle ne boit pas _____ café le soir.",
            "options": ["de", "du", "le", "un"],
            "answer": "de",
            "explanation": "Dans une phrase négative, l'article partitif du devient généralement de après ne... pas.",
            "hint": "Observe la négation ne... pas.",
        },
        # Francuski | B1-B2 | Przyimki | Ćwiczenie 1
        {
            "id": "fr_b1_024",
            "level": "B1-B2",
            "topic": "Przyimki",
            "type": "multiple_choice",
            "question": "Elle s'intéresse _____ la littérature contemporaine.",
            "options": ["à", "de", "pour", "avec"],
            "answer": "à",
            "explanation": "Le verbe s'intéresser se construit avec la préposition à.",
            "hint": "Retenir la construction s'intéresser à quelque chose.",
        },
        # Francuski | B1-B2 | Szyk zdania | Ćwiczenie 1
        {
            "id": "fr_b1_025",
            "level": "B1-B2",
            "topic": "Szyk zdania",
            "type": "multiple_choice",
            "question": "Quelle phrase utilise correctement les pronoms compléments ?",
            "options": [
                "Je lui ai donné le livre.",
                "J'ai donné lui le livre.",
                "Je ai lui donné le livre.",
                "Je le lui ai donné à lui le livre."
            ],
            "answer": "Je lui ai donné le livre.",
            "explanation": "Le pronom complément indirect lui se place avant l'auxiliaire dans un temps composé.",
            "hint": "Dans un temps composé, le pronom complément se place avant l'auxiliaire.",
        },
        # Francuski | B1-B2 | Przymiotniki i przysłówki | Ćwiczenie 1
        {
            "id": "fr_b1_026",
            "level": "B1-B2",
            "topic": "Przymiotniki i przysłówki",
            "type": "multiple_choice",
            "question": "Elle a répondu _____ à toutes les questions.",
            "options": ["poliment", "polie", "politesse", "poli"],
            "answer": "poliment",
            "explanation": "Pour modifier le verbe répondre, on utilise l'adverbe poliment, formé à partir de l'adjectif poli.",
            "hint": "Il faut décrire la manière dont elle a répondu.",
        },
        # Francuski | B1-B2 | Tryby warunkowe | Ćwiczenie 1
        {
            "id": "fr_b1_027",
            "level": "B1-B2",
            "topic": "Tryby warunkowe",
            "type": "multiple_choice",
            "question": "Si j'avais plus de temps, je _____ davantage.",
            "options": ["voyagerais", "voyagerai", "voyage", "voyageais"],
            "answer": "voyagerais",
            "explanation": "Dans une hypothèse irréelle ou peu probable au présent, on utilise si + imparfait, puis le conditionnel présent.",
            "hint": "Après si + imparfait, utilise le conditionnel présent.",
        },
        # Francuski | B1-B2 | Mowa zależna | Ćwiczenie 1
        {
            "id": "fr_b1_028",
            "level": "B1-B2",
            "topic": "Mowa zależna",
            "type": "multiple_choice",
            "question": "Paul a dit : « Je viendrai demain. » Paul a dit qu'il _____ le lendemain.",
            "options": ["viendrait", "viendra", "venait", "est venu"],
            "answer": "viendrait",
            "explanation": "Dans le discours indirect, le futur devient généralement le conditionnel présent après un verbe introducteur au passé. Demain devient le lendemain.",
            "hint": "Le futur simple se transforme en conditionnel présent dans ce contexte.",
        },
        # Francuski | B1-B2 | Strona bierna | Ćwiczenie 1
        {
            "id": "fr_b1_029",
            "level": "B1-B2",
            "topic": "Strona bierna",
            "type": "multiple_choice",
            "question": "Les résultats _____ publiés hier par le ministère.",
            "options": ["ont été", "a été", "sont", "étaient"],
            "answer": "ont été",
            "explanation": "Le passé composé passif se forme avec avoir + été + participe passé. Le participe publié s'accorde avec le sujet masculin pluriel : publiés.",
            "hint": "La construction est avoir + été + participe passé.",
        },
        # Francuski | B1-B2 | Gramatyka mieszana | Ćwiczenie 1
        {
            "id": "fr_b1_030",
            "level": "B1-B2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "Bien qu'il _____ très occupé, il a accepté de nous aider.",
            "options": ["soit", "est", "sera", "était"],
            "answer": "soit",
            "explanation": "Bien que est suivi du subjonctif. La forme du verbe être avec il au subjonctif présent est soit.",
            "hint": "Après bien que, utilise le subjonctif.",
        },
            
        # ============================================================
        # FRANCUSKI – POZIOM C1-C2
        # ============================================================

        # ĆWICZENIE C1 – CZASY GRAMATYCZNE (01/20)
        {
            "id": "fr_c1_001",
            "level": "C1-C2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "À peine _____-il terminé son discours que les journalistes ont commencé à poser des questions.",
            "correct_answer": "avait",
            "explanation": "Po wyrażeniu à peine na początku zdania często stosujemy inwersję podmiotu i czasownika. Plus-que-parfait podkreśla, że przemówienie zakończyło się przed rozpoczęciem pytań.",
            "hint": "Użyj plus-que-parfait czasownika avoir i zwróć uwagę na inwersję."
        },

        # ĆWICZENIE C1 – CZASY GRAMATYCZNE (02/20)
        {
            "id": "fr_c1_002",
            "level": "C1-C2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Il aurait préféré que vous _____ plus tôt.",
            "correct_answer": "veniez",
            "explanation": "Po préférer que stosujemy subjonctif. Forma veniez to subjonctif présent czasownika venir w drugiej osobie liczby mnogiej. Współczesny francuski dopuszcza taką konstrukcję również po czasowniku w conditionnel passé.",
            "hint": "Użyj subjonctif présent czasownika venir."
        },

        # ĆWICZENIE C1 – CZASOWNIKI (03/20)
        {
            "id": "fr_c1_003",
            "level": "C1-C2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Il est essentiel que chacun _____ ses responsabilités.",
            "correct_answer": "assume",
            "explanation": "Po wyrażeniu il est essentiel que stosujemy subjonctif. Czasownik assumer w subjonctif présent w trzeciej osobie liczby pojedynczej ma formę assume.",
            "hint": "Zastosuj subjonctif présent czasownika assumer."
        },

        # ĆWICZENIE C1 – CZASOWNIKI (04/20)
        {
            "id": "fr_c1_004",
            "level": "C1-C2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Elle regrette de ne pas _____ davantage avant de prendre sa décision.",
            "correct_answer": "s'être renseignée",
            "explanation": "Po regretter de używamy bezokolicznika. Gdy czynność poprzedza moment żalu, stosujemy infinitif passé: être + participe passé. Czasownik zwrotny wymaga zaimka se, a participe passé uzgadnia się z podmiotem.",
            "hint": "Użyj infinitif passé czasownika zwrotnego se renseigner."
        },

        # ĆWICZENIE C1 – PRZEDIMKI I RODZAJNIKI (05/20)
        {
            "id": "fr_c1_005",
            "level": "C1-C2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "Il a fait preuve _____ une remarquable lucidité face à cette crise.",
            "correct_answer": "d'",
            "explanation": "Konstrukcja faire preuve de oznacza wykazywać się czymś. Przed rodzajnikiem une następuje elizja: de + une = d'une. Całe wyrażenie brzmi faire preuve d'une remarquable lucidité.",
            "hint": "Uzupełnij stałą konstrukcję faire preuve de, pamiętając o elizji."
        },

        # ĆWICZENIE C1 – PRZEDIMKI I RODZAJNIKI (06/20)
        {
            "id": "fr_c1_006",
            "level": "C1-C2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "Il ne boit jamais _____ café après le dîner.",
            "correct_answer": "de",
            "explanation": "Po przeczeniu ne... jamais rodzajnik nieokreślony lub cząstkowy zwykle zmienia się na de. W tym zdaniu: ne boit jamais de café.",
            "hint": "Zwróć uwagę na zmianę rodzajnika po przeczeniu."
        },

        # ĆWICZENIE C1 – PRZYIMKI (07/20)
        {
            "id": "fr_c1_007",
            "level": "C1-C2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Nonobstant _____ objections formulées, le projet a été adopté.",
            "correct_answer": "les",
            "explanation": "Nonobstant oznacza pomimo i łączy się bezpośrednio z rzeczownikiem lub grupą nominalną. W tym zdaniu używamy rodzajnika określonego les.",
            "hint": "Wstaw rodzajnik określony w liczbie mnogiej."
        },

        # ĆWICZENIE C1 – PRZYIMKI (08/20)
        {
            "id": "fr_c1_008",
            "level": "C1-C2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Il a agi _____ l'insu de ses collègues.",
            "correct_answer": "à",
            "explanation": "Wyrażenie à l'insu de quelqu'un oznacza bez czyjejś wiedzy. Jest to stała konstrukcja przyimkowa.",
            "hint": "Uzupełnij stałe wyrażenie à l'insu de."
        },

        # ĆWICZENIE C1 – SZYK ZDANIA (09/20)
        {
            "id": "fr_c1_009",
            "level": "C1-C2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Ce n'est qu'après plusieurs heures de discussion que nous _____ compris l'enjeu réel.",
            "correct_answer": "avons",
            "explanation": "Konstrukcja ce n'est que... que służy do podkreślenia okoliczności. Czasownik pozostaje w zwykłym szyku zdania, a passé composé tworzymy za pomocą avons compris.",
            "hint": "Uzupełnij passé composé czasownika comprendre."
        },

        # ĆWICZENIE C1 – SZYK ZDANIA (10/20)
        {
            "id": "fr_c1_010",
            "level": "C1-C2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Encore faut-il _____ les conséquences d'une telle décision.",
            "correct_answer": "mesurer",
            "explanation": "Konstrukcja encore faut-il + infinitif oznacza, że trzeba jeszcze coś zrobić lub uwzględnić. Po faut-il używamy bezokolicznika.",
            "hint": "Wstaw bezokolicznik oznaczający ocenę lub oszacowanie konsekwencji."
        },
                # ĆWICZENIE C1 – PRZYMIOTNIKI I PRZYSŁÓWKI (11/20)
        {
            "id": "fr_c1_011",
            "level": "C1-C2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Il a répondu avec une _____ remarquable aux critiques formulées.",
            "correct_answer": "pertinence",
            "explanation": "Po rodzajniku une i przymiotniku remarquable potrzebny jest rzeczownik rodzaju żeńskiego. Pertinence oznacza trafność lub zasadność.",
            "hint": "Uzupełnij zdanie rzeczownikiem oznaczającym trafność wypowiedzi."
        },

        # ĆWICZENIE C1 – PRZYMIOTNIKI I PRZYSŁÓWKI (12/20)
        {
            "id": "fr_c1_012",
            "level": "C1-C2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Cette solution s'est révélée _____ plus efficace que prévu.",
            "correct_answer": "nettement",
            "explanation": "Nettement jest przysłówkiem wzmacniającym stopień porównania. Wyrażenie nettement plus efficace oznacza zdecydowanie skuteczniejszy.",
            "hint": "Użyj przysłówka wzmacniającego stopień wyższy."
        },

        # ĆWICZENIE C1 – TRYBY WARUNKOWE (13/20)
        {
            "id": "fr_c1_013",
            "level": "C1-C2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Si elle _____ davantage de prudence, elle n'aurait pas commis cette erreur.",
            "correct_answer": "avait fait preuve de",
            "explanation": "W trzecim trybie warunkowym stosujemy si + plus-que-parfait oraz conditionnel passé. Konstrukcja faire preuve de oznacza wykazywać się czymś. Tutaj: avait fait preuve de prudence.",
            "hint": "Użyj plus-que-parfait konstrukcji faire preuve de."
        },

        # ĆWICZENIE C1 – TRYBY WARUNKOWE (14/20)
        {
            "id": "fr_c1_014",
            "level": "C1-C2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "À supposer que cette hypothèse _____ exacte, quelles en seraient les conséquences ?",
            "correct_answer": "soit",
            "explanation": "Po wyrażeniu à supposer que stosujemy subjonctif, ponieważ wprowadzamy hipotezę. Czasownik être w subjonctif présent, trzecia osoba liczby pojedynczej, ma formę soit.",
            "hint": "Po à supposer que zastosuj subjonctif présent czasownika être."
        },

        # ĆWICZENIE C1 – MOWA ZALEŻNA (15/20)
        {
            "id": "fr_c1_015",
            "level": "C1-C2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Il a affirmé qu'il _____ toutes les précautions nécessaires.",
            "correct_answer": "avait pris",
            "explanation": "W mowie zależnej plus-que-parfait opisuje czynność wcześniejszą względem momentu wypowiedzi. Participe passé pris nie uzgadnia się tutaj z dopełnieniem, ponieważ toutes les précautions znajduje się po czasowniku.",
            "hint": "Użyj plus-que-parfait czasownika prendre."
        },

        # ĆWICZENIE C1 – MOWA ZALEŻNA (16/20)
        {
            "id": "fr_c1_016",
            "level": "C1-C2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Elle m'a demandé pourquoi je _____ refusé son invitation.",
            "correct_answer": "avais",
            "explanation": "W mowie zależnej pytanie wprowadzone przez pourquoi zachowuje szyk zdania oznajmującego. Czynność wcześniejsza względem pytania jest wyrażona przez plus-que-parfait: avais refusé.",
            "hint": "Użyj imparfait czasownika avoir jako czasownika posiłkowego."
        },

        # ĆWICZENIE C1 – STRONA BIERNA (17/20)
        {
            "id": "fr_c1_017",
            "level": "C1-C2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "Les mesures qui auraient dû _____ plus tôt n'ont finalement été adoptées qu'hier.",
            "correct_answer": "être prises",
            "explanation": "Po czasowniku modalnym devoir w conditionnel passé? W tej konstrukcji używamy conditionnel passé: auraient dû, po którym występuje infinitif passé strony biernej: être prises. Participe passé prises uzgadnia się z les mesures.",
            "hint": "Uzupełnij bezokolicznik strony biernej po auraient dû."
        },

        # ĆWICZENIE C1 – STRONA BIERNA (18/20)
        {
            "id": "fr_c1_018",
            "level": "C1-C2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "Le rapport aurait _____ confidentiel si aucune fuite n'avait eu lieu.",
            "correct_answer": "été",
            "explanation": "Conditionnel passé strony biernej tworzymy za pomocą avoir w conditionnel présent + été + participe passé. Konstrukcja: aurait été confidentiel.",
            "hint": "Użyj participe passé czasownika être."
        },

        # ĆWICZENIE C1 – GRAMATYKA MIESZANA (19/20)
        {
            "id": "fr_c1_019",
            "level": "C1-C2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Quoiqu'il _____ des arguments convaincants, sa proposition a été rejetée.",
            "correct_answer": "ait avancé",
            "explanation": "Po quoique stosujemy subjonctif. Ponieważ przedstawienie argumentów poprzedza odrzucenie propozycji, używamy subjonctif passé: ait avancé.",
            "hint": "Zastosuj subjonctif passé czasownika avancer."
        },

        # ĆWICZENIE C1 – GRAMATYKA MIESZANA (20/20)
        {
            "id": "fr_c1_020",
            "level": "C1-C2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Aussi surprenant que cela _____, les résultats ont confirmé notre hypothèse.",
            "correct_answer": "puisse paraître",
            "explanation": "Konstrukcja aussi + przymiotnik + que w znaczeniu choćby coś wydawało się... może wymagać subjonctif. Puisse paraître to subjonctif présent czasownika pouvoir połączonego z bezokolicznikiem paraître.",
            "hint": "Użyj subjonctif présent czasownika pouvoir i bezokolicznika paraître."
        },
            # Francuski | C1-C2 | Czasy gramatyczne | Ćwiczenie 1
        {
            "id": "fr_c1_021",
            "level": "C1-C2",
            "topic": "Czasy gramatyczne",
            "type": "multiple_choice",
            "question": "D'ici la fin de l'année, elle _____ son troisième roman.",
            "options": ["aura publié", "publierait", "publiait", "ait publié"],
            "answer": "aura publié",
            "explanation": "Le futur antérieur exprime une action qui sera achevée avant un moment futur.",
            "hint": "Cherche le temps qui exprime une action terminée avant une échéance future.",
        },
        # Francuski | C1-C2 | Czasowniki | Ćwiczenie 1
        {
            "id": "fr_c1_022",
            "level": "C1-C2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "Encore aurait-il fallu que les responsables _____ les conséquences de leur décision.",
            "options": ["mesurent", "mesurentaient", "mesureront", "ont mesuré"],
            "answer": "mesurent",
            "explanation": "L'expression il aurait fallu que exige le subjonctif. La forme mesurent correspond au subjonctif présent du verbe mesurer.",
            "hint": "Après il aurait fallu que, on emploie le subjonctif.",
        },
        # Francuski | C1-C2 | Przedimki i rodzajniki | Ćwiczenie 1
        {
            "id": "fr_c1_023",
            "level": "C1-C2",
            "topic": "Przedimki i rodzajniki",
            "type": "multiple_choice",
            "question": "Elle possède une connaissance approfondie _____ droit européen.",
            "options": ["du", "de", "des", "au"],
            "answer": "du",
            "explanation": "La construction connaissance de quelque chose demande la préposition de. De + le devient du devant droit.",
            "hint": "Pense à la contraction de + le.",
        },
        # Francuski | C1-C2 | Przyimki | Ćwiczenie 1
        {
            "id": "fr_c1_024",
            "level": "C1-C2",
            "topic": "Przyimki",
            "type": "multiple_choice",
            "question": "Cette mesure est susceptible _____ provoquer des réactions inattendues.",
            "options": ["de", "à", "pour", "avec"],
            "answer": "de",
            "explanation": "L'expression être susceptible de est suivie d'un infinitif.",
            "hint": "Retenir l'expression susceptible de faire quelque chose.",
        },
        # Francuski | C1-C2 | Szyk zdania | Ćwiczenie 1
        {
            "id": "fr_c1_025",
            "level": "C1-C2",
            "topic": "Szyk zdania",
            "type": "multiple_choice",
            "question": "Quelle phrase utilise correctement l'inversion du sujet dans une proposition incise ?",
            "options": [
                "Cette solution, me semble-t-il, mérite d'être examinée.",
                "Cette solution, semble-t-il me, mérite d'être examinée.",
                "Cette solution, il me semble-t-il, mérite d'être examinée.",
                "Cette solution, me il semble, mérite d'être examinée."
            ],
            "answer": "Cette solution, me semble-t-il, mérite d'être examinée.",
            "explanation": "L'incise me semble-t-il utilise l'inversion du sujet il après le verbe semble, avec des virgules pour isoler l'incise.",
            "hint": "Observe la structure figée me semble-t-il.",
        },
        # Francuski | C1-C2 | Przymiotniki i przysłówki | Ćwiczenie 1
        {
            "id": "fr_c1_026",
            "level": "C1-C2",
            "topic": "Przymiotniki i przysłówki",
            "type": "multiple_choice",
            "question": "Les négociations ont progressé _____ malgré les divergences persistantes.",
            "options": ["sensiblement", "sensible", "sensibilité", "sensibles"],
            "answer": "sensiblement",
            "explanation": "Sensiblement est un adverbe qui modifie le verbe progresser et signifie de manière notable.",
            "hint": "Il faut un adverbe pour préciser la manière dont les négociations ont progressé.",
        },
        # Francuski | C1-C2 | Tryby warunkowe | Ćwiczenie 1
        {
            "id": "fr_c1_027",
            "level": "C1-C2",
            "topic": "Tryby warunkowe",
            "type": "multiple_choice",
            "question": "Si les autorités avaient agi plus tôt, la situation _____ différente aujourd'hui.",
            "options": ["serait", "sera", "aurait été", "soit"],
            "answer": "serait",
            "explanation": "Il s'agit d'une condition passée ayant une conséquence dans le présent. On utilise le plus-que-parfait dans la proposition avec si et le conditionnel présent pour la conséquence.",
            "hint": "La conséquence concerne aujourd'hui, même si la condition appartient au passé.",
        },
        # Francuski | C1-C2 | Mowa zależna | Ćwiczenie 1
        {
            "id": "fr_c1_028",
            "level": "C1-C2",
            "topic": "Mowa zależna",
            "type": "multiple_choice",
            "question": "Elle a déclaré : « J'aurais préféré que vous m'en informiez plus tôt. » Quelle est la transformation correcte ?",
            "options": [
                "Elle a déclaré qu'elle aurait préféré qu'on l'en informât plus tôt.",
                "Elle a déclaré qu'elle préférerait qu'on l'informe plus tôt.",
                "Elle a déclaré qu'elle avait préféré qu'on l'informe plus tôt.",
                "Elle a déclaré qu'elle aurait préféré que vous m'en informiez plus tôt."
            ],
            "answer": "Elle a déclaré qu'elle aurait préféré qu'on l'en informât plus tôt.",
            "explanation": "Dans une transformation soutenue au discours indirect, le conditionnel passé est conservé et le subjonctif présent peut être transposé au subjonctif imparfait. Informât est une forme littéraire du subjonctif imparfait.",
            "hint": "Cherche une transformation soutenue qui conserve le conditionnel passé et transpose le subjonctif.",
        },
        # Francuski | C1-C2 | Strona bierna | Ćwiczenie 1
        {
            "id": "fr_c1_029",
            "level": "C1-C2",
            "topic": "Strona bierna",
            "type": "multiple_choice",
            "question": "Les conclusions de l'enquête _____ rendues publiques avant la conférence de presse.",
            "options": ["auront été", "aura été", "seraient", "ont"],
            "answer": "auront été",
            "explanation": "Le futur antérieur passif se forme avec avoir au futur, suivi de été et du participe passé. Le participe rendues s'accorde avec le sujet féminin pluriel.",
            "hint": "La publication sera achevée avant un moment futur : utilise le futur antérieur passif.",
        },
        # Francuski | C1-C2 | Gramatyka mieszana | Ćwiczenie 1
        {
            "id": "fr_c1_030",
            "level": "C1-C2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "Quoiqu'il _____ des réserves, il a finalement approuvé la proposition.",
            "options": ["eût", "avait", "aura", "ait eu"],
            "answer": "eût",
            "explanation": "Quoiqu'il peut être suivi du subjonctif. Eût est l'imparfait du subjonctif du verbe avoir, employé ici dans un registre littéraire soutenu pour exprimer une concession passée.",
            "hint": "Il s'agit d'une forme littéraire du subjonctif imparfait.",
        },
    ],

    "Włoski":[

        # ============================================================
        # WŁOSKI – POZIOM A1-A2
        # ============================================================

        # ĆWICZENIE A1 – CZASY GRAMATYCZNE (01/20)
        {
            "id": "it_a1_001",
            "level": "A1-A2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Ogni mattina Maria _____ un caffè.",
            "correct_answer": "beve",
            "explanation": "Czasu presente używamy do opisywania codziennych czynności i przyzwyczajeń. Czasownik bere w trzeciej osobie liczby pojedynczej ma formę beve.",
            "hint": "Użyj presente czasownika bere."
        },

        # ĆWICZENIE A1 – CZASY GRAMATYCZNE (02/20)
        {
            "id": "it_a1_002",
            "level": "A1-A2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Ieri Marco e Luca _____ al cinema.",
            "correct_answer": "sono andati",
            "explanation": "Passato prossimo czasownika andare tworzymy z czasownikiem posiłkowym essere i participio passato andati. Podmiot Marco e Luca oznacza grupę męską lub mieszaną, dlatego używamy formy andati.",
            "hint": "Użyj passato prossimo czasownika andare dla Marco e Luca."
        },

        # ĆWICZENIE A1 – CZASOWNIKI (03/20)
        {
            "id": "it_a1_003",
            "level": "A1-A2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Tu _____ italiano molto bene.",
            "correct_answer": "parli",
            "explanation": "Czasownik parlare w presente dla drugiej osoby liczby pojedynczej przyjmuje formę parli.",
            "hint": "Odmień parlare dla tu."
        },

        # ĆWICZENIE A1 – CZASOWNIKI (04/20)
        {
            "id": "it_a1_004",
            "level": "A1-A2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Noi _____ a Roma da due anni.",
            "correct_answer": "viviamo",
            "explanation": "Czasownik vivere w presente dla pierwszej osoby liczby mnogiej przyjmuje formę viviamo.",
            "hint": "Odmień vivere dla noi."
        },

        # ĆWICZENIE A1 – PRZEDIMKI I RODZAJNIKI (05/20)
        {
            "id": "it_a1_005",
            "level": "A1-A2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "Ho _____ amico italiano.",
            "correct_answer": "un",
            "explanation": "Przed rzeczownikiem rodzaju męskiego zaczynającym się od samogłoski używamy rodzajnika nieokreślonego un. Nie dodajemy apostrofu.",
            "hint": "Wybierz rodzajnik nieokreślony rodzaju męskiego."
        },

        # ĆWICZENIE A1 – PRZEDIMKI I RODZAJNIKI (06/20)
        {
            "id": "it_a1_006",
            "level": "A1-A2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "_____ ragazza si chiama Giulia.",
            "correct_answer": "La",
            "explanation": "La to rodzajnik określony rodzaju żeńskiego w liczbie pojedynczej. Używamy go przed rzeczownikiem ragazza.",
            "hint": "Wstaw rodzajnik określony rodzaju żeńskiego."
        },

        # ĆWICZENIE A1 – PRZYIMKI (07/20)
        {
            "id": "it_a1_007",
            "level": "A1-A2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Vado _____ scuola ogni giorno.",
            "correct_answer": "a",
            "explanation": "W języku włoskim używamy konstrukcji andare a scuola, czyli chodzić do szkoły.",
            "hint": "Uzupełnij stałe wyrażenie andare a scuola."
        },

        # ĆWICZENIE A1 – PRZYIMKI (08/20)
        {
            "id": "it_a1_008",
            "level": "A1-A2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Abito _____ Italia.",
            "correct_answer": "in",
            "explanation": "Przed nazwami państw używamy zwykle przyimka in. Poprawna konstrukcja to abitare in Italia.",
            "hint": "Wstaw przyimek używany przed nazwami państw."
        },

        # ĆWICZENIE A1 – SZYK ZDANIA (09/20)
        {
            "id": "it_a1_009",
            "level": "A1-A2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Domani _____ al mare con i miei amici.",
            "correct_answer": "andiamo",
            "explanation": "W języku włoskim presente może wyrażać zaplanowaną przyszłość, szczególnie gdy występuje określenie czasu, takie jak domani.",
            "hint": "Użyj presente czasownika andare dla noi."
        },

        # ĆWICZENIE A1 – SZYK ZDANIA (10/20)
        {
            "id": "it_a1_010",
            "level": "A1-A2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Non _____ il caffè senza zucchero.",
            "correct_answer": "bevo",
            "explanation": "W języku włoskim przeczenie tworzymy przez dodanie non przed czasownikiem. Bevo to pierwsza osoba liczby pojedynczej czasownika bere.",
            "hint": "Użyj presente czasownika bere dla io."
        },
                # ĆWICZENIE A1 – PRZYMIOTNIKI I PRZYSŁÓWKI (11/20)
        {
            "id": "it_a1_011",
            "level": "A1-A2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Maria è una ragazza molto _____.",
            "correct_answer": "gentile",
            "explanation": "Gentile to przymiotnik oznaczający miły lub uprzejmy. Ma taką samą formę dla rodzaju męskiego i żeńskiego w liczbie pojedynczej.",
            "hint": "Uzupełnij zdanie przymiotnikiem oznaczającym miłą i uprzejmą osobę."
        },

        # ĆWICZENIE A1 – PRZYMIOTNIKI I PRZYSŁÓWKI (12/20)
        {
            "id": "it_a1_012",
            "level": "A1-A2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "I bambini corrono _____.",
            "correct_answer": "velocemente",
            "explanation": "Velocemente to przysłówek oznaczający szybko. Określa sposób wykonywania czynności i nie zmienia formy zależnie od rodzaju ani liczby.",
            "hint": "Użyj przysłówka oznaczającego szybko."
        },

        # ĆWICZENIE A1 – TRYBY WARUNKOWE (13/20)
        {
            "id": "it_a1_013",
            "level": "A1-A2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Se piove, noi _____ a casa.",
            "correct_answer": "restiamo",
            "explanation": "W prostym zdaniu warunkowym opisującym realną sytuację używamy presente zarówno po se, jak i w zdaniu głównym. Restiamo to forma czasownika restare dla noi.",
            "hint": "Użyj presente czasownika restare dla noi."
        },

        # ĆWICZENIE A1 – TRYBY WARUNKOWE (14/20)
        {
            "id": "it_a1_014",
            "level": "A1-A2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Se hai fame, _____ qualcosa.",
            "correct_answer": "mangia",
            "explanation": "Mangia to tryb rozkazujący czasownika mangiare dla drugiej osoby liczby pojedynczej. W tym zdaniu jest użyty jako zachęta: jeśli jesteś głodny, zjedz coś.",
            "hint": "Użyj trybu rozkazującego czasownika mangiare dla tu."
        },

        # ĆWICZENIE A1 – MOWA ZALEŻNA (15/20)
        {
            "id": "it_a1_015",
            "level": "A1-A2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Anna dice che _____ stanca.",
            "correct_answer": "è",
            "explanation": "W mowie zależnej, gdy czasownik wprowadzający dice jest w czasie teraźniejszym, zachowujemy presente. È to forma czasownika essere dla trzeciej osoby liczby pojedynczej.",
            "hint": "Użyj presente czasownika essere dla lei."
        },

        # ĆWICZENIE A1 – MOWA ZALEŻNA (16/20)
        {
            "id": "it_a1_016",
            "level": "A1-A2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Luca dice che _____ a Milano.",
            "correct_answer": "abita",
            "explanation": "Czasownik abitare w presente dla trzeciej osoby liczby pojedynczej ma formę abita. W mowie zależnej po dice zachowujemy czas teraźniejszy, jeśli informacja jest aktualna.",
            "hint": "Odmień abitare dla lui."
        },

        # ĆWICZENIE A1 – STRONA BIERNA (17/20)
        {
            "id": "it_a1_017",
            "level": "A1-A2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "La porta _____ chiusa ogni sera.",
            "correct_answer": "viene",
            "explanation": "Stronę bierną w czasie teraźniejszym można tworzyć za pomocą venire + participio passato. La porta viene chiusa oznacza, że drzwi są zamykane. Forma chiusa uzgadnia się z rzeczownikiem rodzaju żeńskiego.",
            "hint": "Użyj presente czasownika venire dla la porta."
        },

        # ĆWICZENIE A1 – STRONA BIERNA (18/20)
        {
            "id": "it_a1_018",
            "level": "A1-A2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "I documenti _____ firmati dal direttore.",
            "correct_answer": "sono",
            "explanation": "Stronę bierną tworzymy za pomocą essere + participio passato. Sono to forma essere dla liczby mnogiej, a firmati uzgadnia się z męskim rzeczownikiem i documenti.",
            "hint": "Użyj presente czasownika essere dla liczby mnogiej."
        },

        # ĆWICZENIE A1 – GRAMATYKA MIESZANA (19/20)
        {
            "id": "it_a1_019",
            "level": "A1-A2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Vorrei _____ un gelato, per favore.",
            "correct_answer": "prendere",
            "explanation": "Po czasowniku vorrei używamy bezokolicznika. Prendere oznacza brać lub w tym kontekście zamówić.",
            "hint": "Użyj bezokolicznika czasownika oznaczającego brać lub zamawiać."
        },

        # ĆWICZENIE A1 – GRAMATYKA MIESZANA (20/20)
        {
            "id": "it_a1_020",
            "level": "A1-A2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Non ho _____ tempo oggi.",
            "correct_answer": "molto",
            "explanation": "Molto oznacza dużo lub wiele. W tym zdaniu pełni funkcję określenia ilości rzeczownika tempo.",
            "hint": "Użyj określenia ilości oznaczającego dużo."
        },
            # Włoski | A1-A2 | Czasy gramatyczne | Ćwiczenie 1
        {
            "id": "it_a1_021",
            "level": "A1-A2",
            "topic": "Czasy gramatyczne",
            "type": "multiple_choice",
            "question": "Ieri Maria _____ al supermercato.",
            "options": ["è andata", "va", "andrà", "andava"],
            "answer": "è andata",
            "explanation": "Il passato prossimo esprime un'azione conclusa nel passato. Il verbo andare si coniuga con essere e il participio passato concorda con il soggetto femminile.",
            "hint": "Ieri indica un'azione passata e conclusa.",
        },
        # Włoski | A1-A2 | Czasowniki | Ćwiczenie 1
        {
            "id": "it_a1_022",
            "level": "A1-A2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "Noi _____ italiano ogni giorno.",
            "options": ["studiamo", "studiate", "studia", "studio"],
            "answer": "studiamo",
            "explanation": "Il verbo studiare al presente con noi ha la desinenza -iamo.",
            "hint": "Scegli la forma del verbo studiare con noi.",
        },
        # Włoski | A1-A2 | Przedimki i rodzajniki | Ćwiczenie 1
        {
            "id": "it_a1_023",
            "level": "A1-A2",
            "topic": "Przedimki i rodzajniki",
            "type": "multiple_choice",
            "question": "Ho comprato _____ libri interessanti.",
            "options": ["dei", "del", "della", "uno"],
            "answer": "dei",
            "explanation": "Dei è l'articolo partitivo maschile plurale usato davanti a nomi maschili plurali.",
            "hint": "Libri è un sostantivo maschile plurale.",
        },
        # Włoski | A1-A2 | Przyimki | Ćwiczenie 1
        {
            "id": "it_a1_024",
            "level": "A1-A2",
            "topic": "Przyimki",
            "type": "multiple_choice",
            "question": "Abito _____ Roma.",
            "options": ["a", "in", "da", "su"],
            "answer": "a",
            "explanation": "In italiano si usa la preposizione a davanti ai nomi delle città per indicare dove si abita.",
            "hint": "Davanti al nome di una città si usa generalmente a.",
        },
        # Włoski | A1-A2 | Szyk zdania | Ćwiczenie 1
        {
            "id": "it_a1_025",
            "level": "A1-A2",
            "topic": "Szyk zdania",
            "type": "multiple_choice",
            "question": "Quale frase ha l'ordine corretto delle parole?",
            "options": [
                "Domani vado al lavoro in autobus.",
                "Vado domani autobus al lavoro in.",
                "Al lavoro in domani vado autobus.",
                "In autobus domani al vado lavoro."
            ],
            "answer": "Domani vado al lavoro in autobus.",
            "explanation": "La frase segue un ordine naturale: indicazione temporale, verbo e complementi.",
            "hint": "Cerca la frase con una struttura naturale e grammaticalmente corretta.",
        },
        # Włoski | A1-A2 | Przymiotniki i przysłówki | Ćwiczenie 1
        {
            "id": "it_a1_026",
            "level": "A1-A2",
            "topic": "Przymiotniki i przysłówki",
            "type": "multiple_choice",
            "question": "Marco parla italiano molto _____.",
            "options": ["bene", "buono", "bella", "bravo"],
            "answer": "bene",
            "explanation": "Bene è un avverbio che descrive come Marco parla. Buono e bravo sono aggettivi.",
            "hint": "Serve un avverbio per descrivere il modo in cui Marco parla.",
        },
        # Włoski | A1-A2 | Tryby warunkowe | Ćwiczenie 1
        {
            "id": "it_a1_027",
            "level": "A1-A2",
            "topic": "Tryby warunkowe",
            "type": "multiple_choice",
            "question": "Se domani ho tempo, _____ a trovarti.",
            "options": ["verrò", "verrei", "venivo", "venga"],
            "answer": "verrò",
            "explanation": "Nel periodo ipotetico della realtà si usa il presente dopo se e il futuro semplice nella frase principale.",
            "hint": "Dopo se + presente, scegli il futuro semplice nella conseguenza.",
        },
        # Włoski | A1-A2 | Mowa zależna | Ćwiczenie 1
        {
            "id": "it_a1_028",
            "level": "A1-A2",
            "topic": "Mowa zależna",
            "type": "multiple_choice",
            "question": "Luca dice: «Sono stanco». Luca dice che _____ stanco.",
            "options": ["è", "sono", "sei", "era"],
            "answer": "è",
            "explanation": "Quando il verbo introduttivo è al presente, il tempo del discorso riportato generalmente rimane al presente. Il soggetto diventa lui, quindi si usa è.",
            "hint": "Luca corrisponde alla terza persona singolare.",
        },
        # Włoski | A1-A2 | Strona bierna | Ćwiczenie 1
        {
            "id": "it_a1_029",
            "level": "A1-A2",
            "topic": "Strona bierna",
            "type": "multiple_choice",
            "question": "La lettera _____ scritta da Maria.",
            "options": ["è", "ha", "fa", "va"],
            "answer": "è",
            "explanation": "La forma passiva al presente si costruisce con essere al presente e il participio passato. Scritta concorda con il soggetto femminile singolare.",
            "hint": "La struttura della forma passiva è essere + participio passato.",
        },
        # Włoski | A1-A2 | Gramatyka mieszana | Ćwiczenie 1
        {
            "id": "it_a1_030",
            "level": "A1-A2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "Ogni mattina _____ un caffè prima di uscire.",
            "options": ["bevo", "bevuto", "berrò", "beveva"],
            "answer": "bevo",
            "explanation": "Il presente indicativo descrive un'abitudine. Ogni mattina indica una situazione abituale.",
            "hint": "Pensa al tempo usato per descrivere le abitudini.",
        },
        
        # ============================================================
        # WŁOSKI – POZIOM B1-B2
        # ============================================================

        # ĆWICZENIE B1 – CZASY GRAMATYCZNE (01/20)
        {
            "id": "it_b1_001",
            "level": "B1-B2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Quando sono arrivato, loro _____ già cenato.",
            "correct_answer": "avevano",
            "explanation": "Trapassato prossimo opisuje czynność, która wydarzyła się przed inną czynnością w przeszłości. Tworzymy go z imperfetto czasownika posiłkowego avere lub essere oraz participio passato. Tutaj: avevano cenato.",
            "hint": "Użyj imperfetto czasownika avere."
        },

        # ĆWICZENIE B1 – CZASY GRAMATYCZNE (02/20)
        {
            "id": "it_b1_002",
            "level": "B1-B2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Mentre _____, è squillato il telefono.",
            "correct_answer": "studiavo",
            "explanation": "Imperfetto opisuje czynność trwającą w przeszłości, którą przerwało inne wydarzenie wyrażone passato prossimo. Studiavo to pierwsza osoba liczby pojedynczej czasownika studiare.",
            "hint": "Użyj imperfetto czasownika studiare dla io."
        },

        # ĆWICZENIE B1 – CZASOWNIKI (03/20)
        {
            "id": "it_b1_003",
            "level": "B1-B2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Nonostante le difficoltà, siamo riusciti a _____ il problema.",
            "correct_answer": "risolvere",
            "explanation": "Po konstrukcji riuscire a używamy bezokolicznika. Risolvere oznacza rozwiązywać.",
            "hint": "Uzupełnij zdanie bezokolicznikiem oznaczającym rozwiązać."
        },

        # ĆWICZENIE B1 – CZASOWNIKI (04/20)
        {
            "id": "it_b1_004",
            "level": "B1-B2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Mi sono dimenticato di _____ la porta prima di uscire.",
            "correct_answer": "chiudere",
            "explanation": "Po konstrukcji dimenticarsi di używamy bezokolicznika. Chiudere oznacza zamykać.",
            "hint": "Użyj bezokolicznika czasownika oznaczającego zamykać."
        },

        # ĆWICZENIE B1 – PRZEDIMKI I RODZAJNIKI (05/20)
        {
            "id": "it_b1_005",
            "level": "B1-B2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "Vorrei comprare _____ zucchero e _____ farina.",
            "correct_answer": "lo; la",
            "explanation": "W tym zdaniu rodzajniki określone odnoszą się do konkretnych produktów. Przed zucchero używamy lo, a przed farina – la.",
            "hint": "Wybierz rodzajnik określony dla każdego rzeczownika. Wpisz odpowiedzi w kolejności, oddzielając je średnikiem."
        },

        # ĆWICZENIE B1 – PRZEDIMKI I RODZAJNIKI (06/20)
        {
            "id": "it_b1_006",
            "level": "B1-B2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "Ho visitato _____ Stati Uniti durante il mio viaggio.",
            "correct_answer": "gli",
            "explanation": "Przed nazwami państw występującymi w liczbie mnogiej używamy rodzajnika określonego. Stati Uniti wymaga formy gli.",
            "hint": "Wstaw rodzajnik określony liczby mnogiej przed Stati Uniti."
        },

        # ĆWICZENIE B1 – PRZYIMKI (07/20)
        {
            "id": "it_b1_007",
            "level": "B1-B2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Dipende _____ quanto tempo abbiamo a disposizione.",
            "correct_answer": "da",
            "explanation": "Czasownik dipendere łączy się z przyimkiem da. Konstrukcja dipendere da oznacza zależeć od.",
            "hint": "Uzupełnij konstrukcję dipendere da."
        },

        # ĆWICZENIE B1 – PRZYIMKI (08/20)
        {
            "id": "it_b1_008",
            "level": "B1-B2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "Sono interessato _____ imparare nuove lingue.",
            "correct_answer": "a",
            "explanation": "Przymiotnik interessato łączy się z przyimkiem a, gdy wskazujemy zainteresowanie wykonaniem czynności. Konstrukcja: essere interessato a + bezokolicznik.",
            "hint": "Użyj przyimka występującego w konstrukcji essere interessato a."
        },

        # ĆWICZENIE B1 – SZYK ZDANIA (09/20)
        {
            "id": "it_b1_009",
            "level": "B1-B2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Non so _____ abbia ragione in questa situazione.",
            "correct_answer": "chi",
            "explanation": "Chi wprowadza pytanie zależne i oznacza kto. Po non so chi... tworzymy zdanie podrzędne bez inwersji.",
            "hint": "Użyj zaimka pytajnego oznaczającego kto."
        },

        # ĆWICZENIE B1 – SZYK ZDANIA (10/20)
        {
            "id": "it_b1_010",
            "level": "B1-B2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "È una persona _____ mi fido molto.",
            "correct_answer": "di cui",
            "explanation": "Czasownik fidarsi łączy się z przyimkiem di. W zdaniu względnym używamy di cui, aby odnieść się do osoby lub rzeczy, której ufamy.",
            "hint": "Użyj zaimka względnego cui z przyimkiem wymaganym przez fidarsi."
        },
                # ĆWICZENIE B1 – PRZYMIOTNIKI I PRZYSŁÓWKI (11/20)
        {
            "id": "it_b1_011",
            "level": "B1-B2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Parla italiano _____, anche se lo studia da poco.",
            "correct_answer": "fluentemente",
            "explanation": "Fluentemente to przysłówek utworzony od przymiotnika fluente. Opisuje sposób wykonywania czynności i odpowiada na pytanie jak mówi.",
            "hint": "Użyj przysłówka oznaczającego płynnie."
        },

        # ĆWICZENIE B1 – PRZYMIOTNIKI I PRZYSŁÓWKI (12/20)
        {
            "id": "it_b1_012",
            "level": "B1-B2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Questo esercizio è _____ difficile di quello precedente.",
            "correct_answer": "meno",
            "explanation": "Konstrukcja meno ... di służy do porównania i oznacza mniej ... niż.",
            "hint": "Uzupełnij konstrukcję porównawczą oznaczającą mniej."
        },

        # ĆWICZENIE B1 – TRYBY WARUNKOWE (13/20)
        {
            "id": "it_b1_013",
            "level": "B1-B2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Se avessi più tempo, _____ a studiare il francese.",
            "correct_answer": "continuerei",
            "explanation": "W okresie warunkowym drugiego typu po se + congiuntivo imperfetto stosujemy condizionale presente w zdaniu głównym. Continuerei to pierwsza osoba liczby pojedynczej czasownika continuare.",
            "hint": "Użyj condizionale presente czasownika continuare dla io."
        },

        # ĆWICZENIE B1 – TRYBY WARUNKOWE (14/20)
        {
            "id": "it_b1_014",
            "level": "B1-B2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Se fossi in te, _____ con il direttore prima di decidere.",
            "correct_answer": "parlerei",
            "explanation": "Konstrukcja se fossi in te wymaga zwykle condizionale presente w zdaniu głównym. Parlerei oznacza porozmawiałbym lub porozmawiałabym.",
            "hint": "Użyj condizionale presente czasownika parlare dla io."
        },

        # ĆWICZENIE B1 – MOWA ZALEŻNA (15/20)
        {
            "id": "it_b1_015",
            "level": "B1-B2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Maria ha detto che _____ molto stanca.",
            "correct_answer": "era",
            "explanation": "W mowie zależnej po czasowniku w czasie przeszłym często stosujemy concordanza dei tempi. Stan trwający w chwili wypowiedzi może być wyrażony przez imperfetto era.",
            "hint": "Użyj imperfetto czasownika essere dla trzeciej osoby liczby pojedynczej."
        },

        # ĆWICZENIE B1 – MOWA ZALEŻNA (16/20)
        {
            "id": "it_b1_016",
            "level": "B1-B2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Luca mi ha chiesto se _____ venire alla festa.",
            "correct_answer": "potevo",
            "explanation": "W mowie zależnej pytanie o możliwość w przeszłości wyraża się często przez imperfetto. Potevo to pierwsza osoba liczby pojedynczej czasownika potere.",
            "hint": "Użyj imperfetto czasownika potere dla io."
        },

        # ĆWICZENIE B1 – STRONA BIERNA (17/20)
        {
            "id": "it_b1_017",
            "level": "B1-B2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "Il progetto _____ approvato dal consiglio ieri.",
            "correct_answer": "è stato",
            "explanation": "Stronę bierną w passato prossimo tworzymy za pomocą essere w czasie teraźniejszym oraz participio passato czasownika głównego. Il progetto jest rodzaju męskiego i liczby pojedynczej, dlatego używamy è stato approvato.",
            "hint": "Uzupełnij formę passato prossimo strony biernej."
        },

        # ĆWICZENIE B1 – STRONA BIERNA (18/20)
        {
            "id": "it_b1_018",
            "level": "B1-B2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "Le lettere _____ spedite questa mattina.",
            "correct_answer": "sono state",
            "explanation": "W stronie biernej passato prossimo czasownik essere uzgadnia się z podmiotem. Le lettere to rodzaj żeński, liczba mnoga, dlatego używamy sono state spedite.",
            "hint": "Użyj formy essere odpowiedniej dla rodzaju żeńskiego i liczby mnogiej."
        },

        # ĆWICZENIE B1 – GRAMATYKA MIESZANA (19/20)
        {
            "id": "it_b1_019",
            "level": "B1-B2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Benché _____ tardi, abbiamo deciso di continuare.",
            "correct_answer": "fosse",
            "explanation": "Po benché stosujemy congiuntivo. W tym zdaniu fosse to congiuntivo imperfetto czasownika essere, zgodne z kontekstem przeszłym.",
            "hint": "Użyj congiuntivo imperfetto czasownika essere dla trzeciej osoby liczby pojedynczej."
        },

        # ĆWICZENIE B1 – GRAMATYKA MIESZANA (20/20)
        {
            "id": "it_b1_020",
            "level": "B1-B2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "È importante che tutti _____ le istruzioni prima di iniziare.",
            "correct_answer": "leggano",
            "explanation": "Po konstrukcji è importante che stosujemy congiuntivo presente. Leggano to trzecia osoba liczby mnogiej czasownika leggere.",
            "hint": "Użyj congiuntivo presente czasownika leggere dla loro."
        },
            # Włoski | B1-B2 | Czasy gramatyczne | Ćwiczenie 1
        {
            "id": "it_b1_021",
            "level": "B1-B2",
            "topic": "Czasy gramatyczne",
            "type": "multiple_choice",
            "question": "Quando siamo arrivati, il film _____ già.",
            "options": ["era cominciato", "è cominciato", "comincerà", "cominciava"],
            "answer": "era cominciato",
            "explanation": "Il trapassato prossimo indica un'azione conclusa prima di un altro evento passato.",
            "hint": "Il film era iniziato prima del nostro arrivo.",
        },
        # Włoski | B1-B2 | Czasowniki | Ćwiczenie 1
        {
            "id": "it_b1_022",
            "level": "B1-B2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "Credo che loro _____ già la risposta.",
            "options": ["sappiano", "sanno", "sapessero", "sapranno"],
            "answer": "sappiano",
            "explanation": "Dopo credo che si usa normalmente il congiuntivo quando si esprime un'opinione o una supposizione.",
            "hint": "Il verbo credere introduce una valutazione soggettiva.",
        },
        # Włoski | B1-B2 | Przedimki i rodzajniki | Ćwiczenie 1
        {
            "id": "it_b1_023",
            "level": "B1-B2",
            "topic": "Przedimki i rodzajniki",
            "type": "multiple_choice",
            "question": "Non ho _____ tempo per finire il lavoro oggi.",
            "options": ["abbastanza", "il", "un", "dei"],
            "answer": "abbastanza",
            "explanation": "Abbastanza tempo significa una quantità sufficiente di tempo. In questa costruzione il nome tempo non richiede un articolo.",
            "hint": "Scegli l'espressione che indica una quantità sufficiente.",
        },
        # Włoski | B1-B2 | Przyimki | Ćwiczenie 1
        {
            "id": "it_b1_024",
            "level": "B1-B2",
            "topic": "Przyimki",
            "type": "multiple_choice",
            "question": "Mi sono dimenticato _____ comprare il pane.",
            "options": ["di", "a", "per", "con"],
            "answer": "di",
            "explanation": "Il verbo dimenticarsi è seguito dalla preposizione di quando introduce un verbo all'infinito.",
            "hint": "Ricorda la costruzione dimenticarsi di fare qualcosa.",
        },
        # Włoski | B1-B2 | Szyk zdania | Ćwiczenie 1
        {
            "id": "it_b1_025",
            "level": "B1-B2",
            "topic": "Szyk zdania",
            "type": "multiple_choice",
            "question": "Quale frase presenta una costruzione corretta con il pronome diretto?",
            "options": [
                "L'ho incontrata ieri.",
                "Ho incontrata la ieri.",
                "La ho ieri incontrata.",
                "Ieri incontrata l'ho."
            ],
            "answer": "L'ho incontrata ieri.",
            "explanation": "Il pronome diretto precede l'ausiliare. Con il passato prossimo, il participio passato può concordare con il pronome diretto femminile singolare.",
            "hint": "Il pronome la si elide davanti a ho e precede l'ausiliare.",
        },
        # Włoski | B1-B2 | Przymiotniki i przysłówki | Ćwiczenie 1
        {
            "id": "it_b1_026",
            "level": "B1-B2",
            "topic": "Przymiotniki i przysłówki",
            "type": "multiple_choice",
            "question": "La conferenza è stata organizzata molto _____.",
            "options": ["accuratamente", "accurata", "accuratezza", "accurato"],
            "answer": "accuratamente",
            "explanation": "Accuratamente è un avverbio che modifica il verbo organizzare e indica il modo in cui è stata organizzata la conferenza.",
            "hint": "Serve un avverbio per descrivere il modo in cui è stata organizzata.",
        },
        # Włoski | B1-B2 | Tryby warunkowe | Ćwiczenie 1
        {
            "id": "it_b1_027",
            "level": "B1-B2",
            "topic": "Tryby warunkowe",
            "type": "multiple_choice",
            "question": "Se avessi più tempo, _____ un corso di fotografia.",
            "options": ["frequenterei", "frequento", "frequenterò", "avessi frequentato"],
            "answer": "frequenterei",
            "explanation": "Nel periodo ipotetico dell'irrealtà nel presente si usa il congiuntivo imperfetto nella frase introdotta da se e il condizionale presente nella conseguenza.",
            "hint": "Dopo se avessi, scegli il condizionale presente.",
        },
        # Włoski | B1-B2 | Mowa zależna | Ćwiczenie 1
        {
            "id": "it_b1_028",
            "level": "B1-B2",
            "topic": "Mowa zależna",
            "type": "multiple_choice",
            "question": "Anna ha detto: «Sono stanca». Anna ha detto che _____ stanca.",
            "options": ["era", "sono", "sarà", "sia"],
            "answer": "era",
            "explanation": "Quando il verbo introduttivo è al passato, il presente del discorso diretto normalmente diventa imperfetto nel discorso indiretto.",
            "hint": "Il verbo introduttivo ha detto richiede normalmente un adeguamento del tempo verbale.",
        },
        # Włoski | B1-B2 | Strona bierna | Ćwiczenie 1
        {
            "id": "it_b1_029",
            "level": "B1-B2",
            "topic": "Strona bierna",
            "type": "multiple_choice",
            "question": "Le nuove regole _____ approvate dal direttore ieri.",
            "options": ["sono state", "è stato", "hanno", "saranno"],
            "answer": "sono state",
            "explanation": "Il passato prossimo passivo si forma con essere al passato prossimo e il participio passato. Il soggetto femminile plurale richiede state approvate.",
            "hint": "Il soggetto è femminile plurale: le nuove regole.",
        },
        # Włoski | B1-B2 | Gramatyka mieszana | Ćwiczenie 1
        {
            "id": "it_b1_030",
            "level": "B1-B2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "Nonostante _____ molto, non è riuscito a superare l'esame.",
            "options": ["abbia studiato", "ha studiato", "studierà", "studiava"],
            "answer": "abbia studiato",
            "explanation": "Nonostante introduce una proposizione concessiva e richiede normalmente il congiuntivo. Abbia studiato è il congiuntivo passato.",
            "hint": "Dopo nonostante, in questo contesto, si usa il congiuntivo.",
        },
        
        # ============================================================
        # WŁOSKI – POZIOM C1-C2
        # ============================================================

        # ĆWICZENIE C1 – CZASY GRAMATYCZNE (01/20)
        {
            "id": "it_c1_001",
            "level": "C1-C2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Se avessi saputo della riunione, _____ sicuramente partecipato.",
            "correct_answer": "avrei",
            "explanation": "W trzecim okresie warunkowym po se + congiuntivo trapassato stosujemy condizionale passato. Forma avrei jest czasownikiem posiłkowym avere w condizionale presente, a wraz z participio passato partecipato tworzy avrei partecipato.",
            "hint": "Uzupełnij formę condizionale passato czasownika partecipare."
        },

        # ĆWICZENIE C1 – CZASY GRAMATYCZNE (02/20)
        {
            "id": "it_c1_002",
            "level": "C1-C2",
            "topic": "Czasy gramatyczne",
            "type": "fill_blank",
            "question": "Era evidente che, prima di partire, Marco _____ già preparato tutto.",
            "correct_answer": "aveva",
            "explanation": "Trapassato prossimo wskazuje czynność zakończoną przed innym momentem w przeszłości. Tutaj przygotowanie nastąpiło przed wyjazdem.",
            "hint": "Użyj imperfetto czasownika avere, tworząc trapassato prossimo."
        },

        # ĆWICZENIE C1 – CZASOWNIKI (03/20)
        {
            "id": "it_c1_003",
            "level": "C1-C2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Non appena _____ conto dell'errore, cercò di rimediare.",
            "correct_answer": "si rese",
            "explanation": "Wyrażenie rendersi conto di oznacza zdać sobie sprawę z czegoś. W narracji w passato remoto forma dla lui/lei to si rese.",
            "hint": "Użyj passato remoto czasownika pronominalnego rendersi conto."
        },

        # ĆWICZENIE C1 – CZASOWNIKI (04/20)
        {
            "id": "it_c1_004",
            "level": "C1-C2",
            "topic": "Czasowniki",
            "type": "fill_blank",
            "question": "Avrei preferito che tu mi _____ prima della decisione.",
            "correct_answer": "consultassi",
            "explanation": "Po avrei preferito che stosujemy congiuntivo imperfetto, gdy mówimy o preferencji dotyczącej sytuacji hipotetycznej lub zależnej od przeszłej preferencji. Consultassi to forma dla tu.",
            "hint": "Użyj congiuntivo imperfetto czasownika consultare dla tu."
        },

        # ĆWICZENIE C1 – PRZEDIMKI I RODZAJNIKI (05/20)
        {
            "id": "it_c1_005",
            "level": "C1-C2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "È stata _____ decisione che ha cambiato il corso degli eventi.",
            "correct_answer": "una",
            "explanation": "Przed rzeczownikiem rodzaju żeńskiego decisione używamy rodzajnika nieokreślonego una. Rodzajnik odnosi się do nieokreślonej decyzji.",
            "hint": "Wybierz rodzajnik nieokreślony rodzaju żeńskiego."
        },

        # ĆWICZENIE C1 – PRZEDIMKI I RODZAJNIKI (06/20)
        {
            "id": "it_c1_006",
            "level": "C1-C2",
            "topic": "Przedimki i rodzajniki",
            "type": "fill_blank",
            "question": "_____ maggior parte dei partecipanti era favorevole alla proposta.",
            "correct_answer": "La",
            "explanation": "Wyrażenie la maggior parte wymaga rodzajnika określonego rodzaju żeńskiego. Czasownik w tym zdaniu może występować w liczbie pojedynczej, ponieważ podmiotem gramatycznym jest maggior parte.",
            "hint": "Uzupełnij stałe wyrażenie oznaczające większość."
        },

        # ĆWICZENIE C1 – PRZYIMKI (07/20)
        {
            "id": "it_c1_007",
            "level": "C1-C2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "La riuscita del progetto dipende _____ capacità di collaborare.",
            "correct_answer": "dalla",
            "explanation": "Czasownik dipendere wymaga przyimka da. Przed rzeczownikiem żeńskim liczby pojedynczej capacità łączymy da z rodzajnikiem la, otrzymując dalla.",
            "hint": "Połącz przyimek wymagany przez dipendere z rodzajnikiem la."
        },

        # ĆWICZENIE C1 – PRZYIMKI (08/20)
        {
            "id": "it_c1_008",
            "level": "C1-C2",
            "topic": "Przyimki",
            "type": "fill_blank",
            "question": "A prescindere _____ opinioni personali, occorre valutare i fatti.",
            "correct_answer": "dalle",
            "explanation": "Wyrażenie a prescindere da oznacza niezależnie od. Przed rzeczownikiem żeńskim liczby mnogiej opinioni przyimek da łączy się z rodzajnikiem le, tworząc dalle.",
            "hint": "Uzupełnij wyrażenie a prescindere da, uwzględniając rodzajnik le."
        },

        # ĆWICZENIE C1 – SZYK ZDANIA (09/20)
        {
            "id": "it_c1_009",
            "level": "C1-C2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Solo dopo aver esaminato attentamente i documenti, io _____ la gravità della situazione.",
            "correct_answer": "compresi",
            "explanation": "Po wyrażeniu solo dopo można zastosować szyk z czasownikiem w passato remoto. Compresi jest formą pierwszej osoby liczby pojedynczej czasownika comprendere, zgodną z podmiotem io.",
            "hint": "Użyj passato remoto czasownika comprendere dla io."
        },

        # ĆWICZENIE C1 – SZYK ZDANIA (10/20)
        {
            "id": "it_c1_010",
            "level": "C1-C2",
            "topic": "Szyk zdania",
            "type": "fill_blank",
            "question": "Per quanto _____ difficile, la proposta merita di essere presa in considerazione.",
            "correct_answer": "sia",
            "explanation": "Wyrażenie per quanto wprowadza zdanie przyzwalające i często wymaga congiuntivo. Sia to congiuntivo presente czasownika essere.",
            "hint": "Użyj congiuntivo presente czasownika essere."
        },
                # ĆWICZENIE C1 – PRZYMIOTNIKI I PRZYSŁÓWKI (11/20)
        {
            "id": "it_c1_011",
            "level": "C1-C2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "La sua argomentazione era _____ convincente da mettere a tacere ogni obiezione.",
            "correct_answer": "talmente",
            "explanation": "Konstrukcja talmente ... da wyraża wysoki stopień cechy i jej konsekwencję. Talmente convincente oznacza tak przekonujący, że...",
            "hint": "Uzupełnij konstrukcję oznaczającą tak bardzo, że."
        },

        # ĆWICZENIE C1 – PRZYMIOTNIKI I PRZYSŁÓWKI (12/20)
        {
            "id": "it_c1_012",
            "level": "C1-C2",
            "topic": "Przymiotniki i przysłówki",
            "type": "fill_blank",
            "question": "Il risultato è stato _____ superiore alle nostre aspettative.",
            "correct_answer": "decisamente",
            "explanation": "Decisamente to przysłówek wzmacniający przymiotnik superiore. W tym kontekście oznacza zdecydowanie lub wyraźnie.",
            "hint": "Użyj przysłówka wzmacniającego znaczenie przymiotnika superiore."
        },

        # ĆWICZENIE C1 – TRYBY WARUNKOWE (13/20)
        {
            "id": "it_c1_013",
            "level": "C1-C2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Qualora _____ ulteriori informazioni, non esitare a contattarmi.",
            "correct_answer": "avessi",
            "explanation": "Qualora wprowadza warunek i często łączy się z congiuntivo. W tym zdaniu avessi to congiuntivo imperfetto czasownika avere dla tu, użyte w uprzejmej konstrukcji warunkowej.",
            "hint": "Użyj congiuntivo imperfetto czasownika avere dla tu."
        },

        # ĆWICZENIE C1 – TRYBY WARUNKOWE (14/20)
        {
            "id": "it_c1_014",
            "level": "C1-C2",
            "topic": "Tryby warunkowe",
            "type": "fill_blank",
            "question": "Se non _____ intervenuto tempestivamente, le conseguenze sarebbero state gravi.",
            "correct_answer": "fossi",
            "explanation": "W trzecim okresie warunkowym stosujemy se + congiuntivo trapassato oraz condizionale passato w zdaniu głównym. Fossi intervenuto to congiuntivo trapassato czasownika intervenire dla io.",
            "hint": "Uzupełnij congiuntivo trapassato czasownika intervenire."
        },

        # ĆWICZENIE C1 – MOWA ZALEŻNA (15/20)
        {
            "id": "it_c1_015",
            "level": "C1-C2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Il direttore ha dichiarato che la decisione _____ stata presa dopo un'attenta valutazione.",
            "correct_answer": "era",
            "explanation": "W mowie zależnej po czasowniku w passato prossimo często stosujemy concordanza dei tempi. Era stata presa to trapassato prossimo w stronie biernej, wskazujące na decyzję podjętą wcześniej.",
            "hint": "Użyj imperfetto czasownika essere, aby utworzyć trapassato prossimo strony biernej."
        },

        # ĆWICZENIE C1 – MOWA ZALEŻNA (16/20)
        {
            "id": "it_c1_016",
            "level": "C1-C2",
            "topic": "Mowa zależna",
            "type": "fill_blank",
            "question": "Mi ha chiesto se _____ già terminato il lavoro.",
            "correct_answer": "avessi",
            "explanation": "W pytaniu zależnym wprowadzonym przez se, po czasowniku w passato prossimo, congiuntivo trapassato może wyrażać czynność wcześniejszą. Avessi terminato jest formą dla io.",
            "hint": "Użyj congiuntivo trapassato czasownika terminare dla io."
        },

        # ĆWICZENIE C1 – STRONA BIERNA (17/20)
        {
            "id": "it_c1_017",
            "level": "C1-C2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "Si ritiene che il documento _____ stato modificato prima della pubblicazione.",
            "correct_answer": "sia",
            "explanation": "Po bezosobowej konstrukcji si ritiene che stosujemy congiuntivo. Sia stato modificato to congiuntivo passato strony biernej.",
            "hint": "Użyj congiuntivo presente czasownika essere."
        },

        # ĆWICZENIE C1 – STRONA BIERNA (18/20)
        {
            "id": "it_c1_018",
            "level": "C1-C2",
            "topic": "Strona bierna",
            "type": "fill_blank",
            "question": "Le nuove disposizioni _____ approvate dal Parlamento la settimana scorsa.",
            "correct_answer": "furono",
            "explanation": "Passato remoto czasownika essere tworzy formę furono dla liczby mnogiej. W połączeniu z participio passato approvate powstaje strona bierna w passato remoto.",
            "hint": "Użyj passato remoto czasownika essere dla liczby mnogiej."
        },

        # ĆWICZENIE C1 – GRAMATYKA MIESZANA (19/20)
        {
            "id": "it_c1_019",
            "level": "C1-C2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "Benché _____ consapevole dei rischi, decise di procedere.",
            "correct_answer": "fosse",
            "explanation": "Po benché stosujemy congiuntivo. Fosse to congiuntivo imperfetto czasownika essere dla lui/lei, zgodne z podmiotem domyślnym.",
            "hint": "Użyj congiuntivo imperfetto czasownika essere."
        },

        # ĆWICZENIE C1 – GRAMATYKA MIESZANA (20/20)
        {
            "id": "it_c1_020",
            "level": "C1-C2",
            "topic": "Gramatyka mieszana",
            "type": "fill_blank",
            "question": "È fondamentale che ciascuno _____ le proprie responsabilità.",
            "correct_answer": "assuma",
            "explanation": "Po konstrukcji è fondamentale che stosujemy congiuntivo presente. Assuma to forma trzeciej osoby liczby pojedynczej czasownika assumere, zgodna z zaimkiem ciascuno.",
            "hint": "Użyj congiuntivo presente czasownika assumere."
        },
            # Włoski | C1-C2 | Czasy gramatyczne | Ćwiczenie 1
        {
            "id": "it_c1_021",
            "level": "C1-C2",
            "topic": "Czasy gramatyczne",
            "type": "multiple_choice",
            "question": "Entro la fine del prossimo anno, l'azienda _____ una nuova sede in tre paesi europei.",
            "options": ["avrà aperto", "aprirebbe", "avesse aperto", "ha aperto"],
            "answer": "avrà aperto",
            "explanation": "Il futuro anteriore indica un'azione che sarà completata prima di un momento futuro.",
            "hint": "L'espressione entro la fine del prossimo anno indica una scadenza futura.",
        },
        # Włoski | C1-C2 | Czasowniki | Ćwiczenie 1
        {
            "id": "it_c1_022",
            "level": "C1-C2",
            "topic": "Czasowniki",
            "type": "multiple_choice",
            "question": "Benché il direttore _____ pienamente consapevole dei rischi, ha deciso di procedere.",
            "options": ["fosse", "era", "sarà", "sia stato"],
            "answer": "fosse",
            "explanation": "Benché introduce una proposizione concessiva e richiede il congiuntivo. In un contesto passato si usa qui il congiuntivo imperfetto.",
            "hint": "Dopo benché si usa il congiuntivo; considera il contesto passato.",
        },
        # Włoski | C1-C2 | Przedimki i rodzajniki | Ćwiczenie 1
        {
            "id": "it_c1_023",
            "level": "C1-C2",
            "topic": "Przedimki i rodzajniki",
            "type": "multiple_choice",
            "question": "_____ maggior parte dei partecipanti ha espresso parere favorevole.",
            "options": ["La", "Il", "Un", "Una"],
            "answer": "La",
            "explanation": "L'espressione corretta è la maggior parte di. Il nome maggior parte è femminile singolare e richiede l'articolo la.",
            "hint": "Ricorda l'espressione fissa la maggior parte di.",
        },
        # Włoski | C1-C2 | Przyimki | Ćwiczenie 1
        {
            "id": "it_c1_024",
            "level": "C1-C2",
            "topic": "Przyimki",
            "type": "multiple_choice",
            "question": "La decisione è stata presa _____ prescindere dalle pressioni esterne.",
            "options": ["a", "di", "da", "per"],
            "answer": "a",
            "explanation": "La locuzione a prescindere da significa indipendentemente da e richiede la preposizione a.",
            "hint": "La locuzione è a prescindere da qualcosa.",
        },
        # Włoski | C1-C2 | Szyk zdania | Ćwiczenie 1
        {
            "id": "it_c1_025",
            "level": "C1-C2",
            "topic": "Szyk zdania",
            "type": "multiple_choice",
            "question": "Quale frase presenta una costruzione enfatica corretta?",
            "options": [
                "È proprio a questa questione che occorre prestare attenzione.",
                "È proprio che a questa questione occorre prestare attenzione.",
                "A questa questione è che proprio occorre prestare attenzione.",
                "Che è proprio a questa questione occorre prestare attenzione."
            ],
            "answer": "È proprio a questa questione che occorre prestare attenzione.",
            "explanation": "La costruzione scissa è proprio ... che mette in rilievo l'elemento introdotto da proprio. La frase mantiene l'ordine sintattico corretto.",
            "hint": "Cerca la struttura scissa che mette in evidenza il complemento.",
        },
        # Włoski | C1-C2 | Przymiotniki i przysłówki | Ćwiczenie 1
        {
            "id": "it_c1_026",
            "level": "C1-C2",
            "topic": "Przymiotniki i przysłówki",
            "type": "multiple_choice",
            "question": "La proposta è stata accolta _____, nonostante le iniziali perplessità.",
            "options": ["favorevolmente", "favorevole", "favorevolezza", "favorire"],
            "answer": "favorevolmente",
            "explanation": "Favorevolmente è un avverbio che modifica il verbo accolta e descrive il modo in cui la proposta è stata ricevuta.",
            "hint": "Serve un avverbio che descriva la modalità dell'accoglienza.",
        },
        # Włoski | C1-C2 | Tryby warunkowe | Ćwiczenie 1
        {
            "id": "it_c1_027",
            "level": "C1-C2",
            "topic": "Tryby warunkowe",
            "type": "multiple_choice",
            "question": "Se avessimo previsto le difficoltà, _____ misure preventive più efficaci.",
            "options": ["avremmo adottato", "adotteremmo", "adottammo", "avessimo adottato"],
            "answer": "avremmo adottato",
            "explanation": "Nel periodo ipotetico dell'irrealtà nel passato, la protasi usa il congiuntivo trapassato e l'apodosi il condizionale passato.",
            "hint": "La frase descrive una condizione irreale nel passato e la sua conseguenza.",
        },
        # Włoski | C1-C2 | Mowa zależna | Ćwiczenie 1
        {
            "id": "it_c1_028",
            "level": "C1-C2",
            "topic": "Mowa zależna",
            "type": "multiple_choice",
            "question": "Il portavoce dichiarò: «Non riveleremo i dettagli fino a domani». Qual è la trasformazione corretta?",
            "options": [
                "Il portavoce dichiarò che non avrebbero rivelato i dettagli fino al giorno successivo.",
                "Il portavoce dichiarò che non riveleremo i dettagli fino a domani.",
                "Il portavoce dichiarò che non rivelavano i dettagli fino a domani.",
                "Il portavoce dichiarò che non avevano rivelato i dettagli fino al giorno precedente."
            ],
            "answer": "Il portavoce dichiarò che non avrebbero rivelato i dettagli fino al giorno successivo.",
            "explanation": "Nel discorso indiretto, il futuro semplice diventa condizionale passato quando il verbo introduttivo è al passato. Domani diventa il giorno successivo.",
            "hint": "Osserva il passaggio dal futuro al condizionale passato e l'adattamento dell'espressione temporale.",
        },
        # Włoski | C1-C2 | Strona bierna | Ćwiczenie 1
        {
            "id": "it_c1_029",
            "level": "C1-C2",
            "topic": "Strona bierna",
            "type": "multiple_choice",
            "question": "Le disposizioni _____ comunicate ai dipendenti prima dell'entrata in vigore della nuova normativa.",
            "options": ["erano state", "era stato", "sono", "sarà"],
            "answer": "erano state",
            "explanation": "Il trapassato prossimo passivo si forma con essere all'imperfetto, seguito da stato e dal participio passato. Con il soggetto femminile plurale si usa erano state comunicate.",
            "hint": "L'azione è avvenuta prima di un altro momento passato; individua il trapassato prossimo passivo.",
        },
        # Włoski | C1-C2 | Gramatyka mieszana | Ćwiczenie 1
        {
            "id": "it_c1_030",
            "level": "C1-C2",
            "topic": "Gramatyka mieszana",
            "type": "multiple_choice",
            "question": "Per quanto _____ attentamente, il documento conteneva ancora alcune imprecisioni.",
            "options": ["fosse stato revisionato", "era stato revisionato", "sarà revisionato", "viene revisionato"],
            "answer": "fosse stato revisionato",
            "explanation": "Per quanto introduce qui una concessiva con il congiuntivo. Il congiuntivo trapassato esprime un'azione anteriore rispetto al momento passato descritto.",
            "hint": "La revisione è avvenuta prima del momento in cui sono state individuate le imprecisioni.",
        },
    ],
}
# Ujednolicenie nazwy pola z poprawną odpowiedzią
for exercises in GRAMMAR_CATALOG.values():
    for exercise in exercises:
        if "correct_answer" in exercise:
            exercise["answer"] = exercise.pop("correct_answer")