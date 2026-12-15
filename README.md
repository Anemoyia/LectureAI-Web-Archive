# SmartStudy

Aplikacja webowa do organizacji nauki i zarządzania zadaniami. Projekt z przedmiotu „Programowanie aplikacji webowych w Pythonie” (temat 2). Backend: Django + Django REST Framework, baza SQLite, frontend: HTML, Bootstrap i JavaScript.

## Dokumentacja Etapu 1

- [Opis projektu](docs/etap1/opis_projektu.md): użytkownicy, funkcjonalności, technologie, podział obowiązków
- [Schemat bazy danych](docs/etap1/schemat_bazy.md): tabele, atrybuty, relacje, diagram ERD
- [Lista endpointów API](docs/etap1/endpointy.md)

## Uruchomienie (Windows, PowerShell)

Wymagany Python 3.12 lub nowszy. W katalogu repozytorium:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

Na Linuxie i macOS zamiast `.\.venv\Scripts\python.exe` użyj `.venv/bin/python`.

Następnie otwórz w przeglądarce:

- http://127.0.0.1:8000/ strona startowa (sprawdza połączenie z API)
- http://127.0.0.1:8000/api/docs/ dokumentacja API (Swagger UI)
- http://127.0.0.1:8000/admin/ panel administratora (login z `createsuperuser`)

## Testy

```powershell
.\.venv\Scripts\python.exe manage.py test
```

## Struktura

| Katalog | Zawartość |
|---|---|
| `config/` | ustawienia projektu (`settings.py`) i główne adresy URL (`urls.py`) |
| `accounts/` | rejestracja i logowanie |
| `study/` | modele przedmiotów, zadań, sesji nauki i celów, panel admina, API |
| `templates/`, `static/` | frontend |
| `docs/` | dokumentacja projektu |

## Plan etapów

1. ✅ Analiza wymagań, projekt bazy i API, szkielet aplikacji
2. Modele, podstawowe endpointy, walidacja, testy API
3. Pełny CRUD, filtrowanie, logika biznesowa, obsługa błędów
4. Frontend (Bootstrap + fetch)
5. Rozszerzenia, dashboard, Data Science
6. Poprawki, dokumentacja, prezentacja
