# SmartStudy: opis projektu (Etap 1)

## Temat

**Temat 2: SmartStudy, aplikacja do organizacji nauki i zarządzania zadaniami.**

SmartStudy pomaga studentowi zaplanować naukę, pilnować terminów i sprawdzać postępy. Użytkownik zakłada konto, dodaje swoje przedmioty, a do nich zadania z terminem, priorytetem i statusem. Aplikacja pokazuje, co jest wykonane, co jeszcze czeka, a co jest już po terminie. W wersji rozszerzonej rejestruje czas nauki, pokazuje kalendarz, pozwala ustawiać cele i rysuje wykresy aktywności.

Projekt powstaje z myślą o dalszym, prywatnym użyciu. W przyszłości ma stać się modułem większej aplikacji do nauki z wykładów (LectureAI), dlatego od początku jest pisany w Django z podziałem na niezależne aplikacje.

## Użytkownicy i ich potrzeby

| Użytkownik | Potrzeby |
|---|---|
| **Student** (główny użytkownik) | Mieć w jednym miejscu wszystkie przedmioty i zadania. Widzieć najbliższe terminy i zadania przeterminowane. Szybko filtrować zadania po przedmiocie, terminie i statusie. Wiedzieć, ile czasu poświęca na naukę i czy realizuje swoje cele. |
| **Administrator** | Zarządzać kontami użytkowników i przeglądać dane w razie problemów. Korzysta z wbudowanego panelu administracyjnego Django (`/admin/`). |

Każdy student widzi wyłącznie własne dane. Wszystkie tabele z danymi mają pole `owner`, a API zwraca tylko rekordy zalogowanego użytkownika.

## Funkcjonalności

### Podstawowe (ocena 3.0)

1. Rejestracja, logowanie i wylogowanie użytkownika.
2. Zarządzanie przedmiotami (dodawanie, edycja, usuwanie, lista).
3. Zarządzanie zadaniami przypisanymi do przedmiotów (CRUD).
4. Określanie terminu, priorytetu (niski, średni, wysoki) i statusu (do zrobienia, w trakcie, wykonane) zadania.
5. Przeglądanie zadań z filtrowaniem po przedmiocie, terminie i statusie oraz wyszukiwaniem po tytule.
6. Podsumowanie zadań: liczba wykonanych, niewykonanych i przeterminowanych.

### Rozszerzone (ocena 4.0)

1. Rejestrowanie czasu nauki (sesje nauki powiązane z przedmiotem lub zadaniem).
2. Kalendarz z zadaniami i ich terminami.
3. Cele tygodniowe i miesięczne (np. 600 minut nauki w tygodniu, 10 wykonanych zadań w miesiącu) z wyliczaniem postępu.
4. Automatycznie generowany raport postępów za wybrany tydzień lub miesiąc.
5. Dashboard z wykresami aktywności i efektywności nauki (Chart.js).

### Element Data Science (ocena 5.0)

1. **Analiza produktywności:** liczba wykonanych zadań na godzinę nauki, w podziale na tygodnie i przedmioty (pandas).
2. **Najlepsze dni i pory dnia:** w które dni tygodnia i godziny użytkownik uczy się najdłużej i kończy najwięcej zadań.
3. **Szacowanie czasu nowego zadania:** na podstawie historii podobnych zadań (ten sam przedmiot, priorytet, długość opisu) model regresji z scikit-learn podaje przewidywany czas. Przy małej liczbie danych wynikiem jest mediana czasu zadań z tego przedmiotu.

Wyniki analiz będą udostępnione przez API (`/api/analytics/...`) i pokazane na dashboardzie.

## Wybór technologii

| Warstwa | Wybór | Uzasadnienie |
|---|---|---|
| Backend | **Django 5.2 LTS + Django REST Framework** | Django ma wbudowane konta użytkowników, sesje, ORM, migracje i panel admina, więc mniej kodu piszemy sami. DRF dodaje wygodne tworzenie API JSON, walidację danych (serializery) i obsługę kodów HTTP. Wersja 5.2 ma wsparcie długoterminowe (LTS). Ten sam framework posłuży później do przeniesienia LectureAI ze Streamlit. |
| Baza danych | **SQLite** (rozwój), opcjonalnie PostgreSQL | Relacyjna baza w jednym pliku, bez instalowania serwera. Dzięki Django ORM zmiana na PostgreSQL to zmiana jednego wpisu w ustawieniach. |
| Dokumentacja API | **drf-spectacular** (OpenAPI + Swagger UI) | Generuje dokumentację automatycznie z kodu. Dostępna pod `/api/docs/`. |
| Filtrowanie | **django-filter** | Filtrowanie list przez parametry adresu, np. `/api/tasks/?status=done`. |
| Frontend | **HTML, CSS, Bootstrap 5, JavaScript (fetch)** | Zgodne z wymaganiami przedmiotu. Strony serwuje Django, dane pobiera JavaScript z API. |
| Wykresy | **Chart.js** | Proste wykresy w przeglądarce. |
| Analiza danych | **pandas, scikit-learn** | Element Data Science w Etapie 5. |
| Kontrola wersji | **Git + GitHub** | Repozytorium `lectureai-web`. |

Logowanie działa przez sesję Django (ciasteczko). Frontend i API działają pod tym samym adresem, więc nie potrzebujemy tokenów JWT.

## Podział obowiązków

Projekt realizuję samodzielnie, więc odpowiadam za wszystkie obszary. Podział na obszary służy jako plan pracy:

| Obszar | Zakres | Etap |
|---|---|---|
| Analiza i dokumentacja | opis projektu, schemat bazy, lista endpointów, README | 1, 6 |
| Backend i baza danych | modele, migracje, serializery, widoki API, walidacja | 2, 3 |
| Frontend | strony HTML, Bootstrap, komunikacja przez fetch | 4 |
| Dashboard i Data Science | wykresy, raporty, analizy produktywności | 5 |
| Testy i prezentacja | testy API, poprawki, demo | 2–6 |

> Jeśli projekt jest realizowany w zespole, w tej tabeli należy wpisać osoby odpowiedzialne za każdy obszar.

## Struktura aplikacji

```
lectureai-web/
├── config/          ustawienia projektu i główne adresy URL
├── accounts/        rejestracja, logowanie, wylogowanie
├── study/           przedmioty, zadania, sesje nauki, cele (modele i API)
│   └── api/         widoki API
├── templates/       strony HTML
├── static/          CSS i JavaScript
└── docs/etap1/      dokumentacja Etapu 1
```

W Etapie 5 dojdzie aplikacja `analytics` (raporty i Data Science). W przyszłości, poza zakresem przedmiotu, aplikacja `lectures` z funkcjami LectureAI (transkrypcja i wyszukiwanie w wykładach), powiązana z przedmiotami SmartStudy.

## Dokumenty Etapu 1

- [Schemat bazy danych](schemat_bazy.md)
- [Lista endpointów API](endpointy.md)
