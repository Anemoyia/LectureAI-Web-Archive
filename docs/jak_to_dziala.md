# Jak działa ten projekt: krótki przewodnik

Ten plik tłumaczy podstawy, które warto rozumieć przed oddaniem Etapu 1 i przy kolejnych etapach.

## Klient i serwer

Przeglądarka (klient) wysyła **zapytanie HTTP** do serwera, np. `GET /api/tasks/`. Serwer Django znajduje pasujący adres w `urls.py`, uruchamia **widok**, który pobiera dane z bazy, i odsyła **odpowiedź**, zwykle JSON:

```
przeglądarka --GET /api/tasks/--> Django --SQL--> baza danych
przeglądarka <---- JSON [...] ---- Django <------ wiersze tabeli
```

Metody HTTP odpowiadają operacjom CRUD:

| Operacja | Metoda | Przykład |
|---|---|---|
| Create (utwórz) | POST | `POST /api/tasks/` |
| Read (odczytaj) | GET | `GET /api/tasks/7/` |
| Update (zmień) | PUT / PATCH | `PATCH /api/tasks/7/` |
| Delete (usuń) | DELETE | `DELETE /api/tasks/7/` |

## Najważniejsze pojęcia w Django

- **Projekt** (`config/`): ustawienia i główna mapa adresów.
- **Aplikacja** (`study/`, `accounts/`): samodzielny moduł z własnymi modelami i widokami. Dzięki temu później można dołożyć np. aplikację `lectures` z LectureAI bez przepisywania reszty.
- **Model** (`study/models.py`): klasa Pythona opisująca tabelę. `models.ForeignKey` to klucz obcy, czyli relacja między tabelami.
- **Migracja** (`study/migrations/`): zapis zmian w modelach, który Django wykonuje na bazie (`makemigrations`, `migrate`).
- **Widok** (`study/api/views.py`): kod obsługujący zapytanie.
- **Serializer** (od Etapu 2): zamienia obiekt z bazy na JSON i odwrotnie, a przy okazji sprawdza poprawność danych (walidacja).
- **Panel admina** (`/admin/`): gotowy interfejs do przeglądania danych, rejestrowany w `admin.py`.

## Przydatne polecenia

```powershell
python manage.py runserver        # uruchom serwer pod http://127.0.0.1:8000
python manage.py makemigrations   # po zmianie modeli: przygotuj migrację
python manage.py migrate          # wykonaj migracje na bazie
python manage.py createsuperuser  # utwórz konto administratora
python manage.py test             # uruchom testy
python manage.py shell            # konsola Pythona z dostępem do modeli
```

Przykład w `python manage.py shell`:

```python
from django.contrib.auth.models import User
from study.models import Subject, Task

user = User.objects.first()
web = Subject.objects.create(owner=user, name="Aplikacje webowe")
Task.objects.create(owner=user, subject=web, title="Etap 1", priority="high")
Task.objects.filter(owner=user, status="todo")   # to samo co SELECT ... WHERE status='todo'
```

## Co sprawdzić samodzielnie

1. Uruchom serwer i wejdź na stronę główną. Plakietka „ok” oznacza, że JavaScript pobrał JSON z `/api/health/`.
2. Wejdź na `/api/docs/` i wywołaj `GET /api/health/` przyciskiem „Try it out”.
3. W panelu admina dodaj przedmiot i dwa zadania. Spróbuj dodać drugi przedmiot o tej samej nazwie i zobacz błąd unikalności.
