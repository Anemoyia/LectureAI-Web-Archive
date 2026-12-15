# Lista endpointów API

Wszystkie endpointy przyjmują i zwracają JSON. Poza rejestracją, logowaniem i `/api/health/` wymagają zalogowania. Użytkownik ma dostęp wyłącznie do własnych danych: cudzy rekord daje odpowiedź `404`.

Pełna, automatycznie generowana dokumentacja: **`/api/docs/`** (Swagger UI) oraz **`/api/schema/`** (OpenAPI).

Status realizacji: ✅ działa w szkielecie, 🔜 plan na kolejne etapy.

## Kody odpowiedzi HTTP

| Kod | Kiedy |
|---|---|
| 200 OK | poprawny odczyt lub edycja |
| 201 Created | utworzono rekord |
| 204 No Content | usunięto rekord |
| 400 Bad Request | błędne dane, np. brak tytułu, zły status, koniec sesji przed początkiem |
| 401 / 403 | brak zalogowania lub brak uprawnień |
| 404 Not Found | rekord nie istnieje albo należy do innego użytkownika |

## Konta użytkowników (`accounts`)

| Metoda | Adres | Opis | Etap |
|---|---|---|---|
| POST | `/api/auth/register/` | rejestracja: `username`, `email`, `password` | 🔜 2 |
| POST | `/api/auth/login/` | logowanie: `username`, `password` | 🔜 2 |
| POST | `/api/auth/logout/` | wylogowanie | 🔜 2 |
| GET | `/api/auth/me/` | dane zalogowanego użytkownika | 🔜 2 |

## Przedmioty

| Metoda | Adres | Opis | Etap |
|---|---|---|---|
| GET | `/api/subjects/` | lista przedmiotów użytkownika, `?search=` po nazwie | 🔜 2 |
| POST | `/api/subjects/` | dodanie przedmiotu | 🔜 2 |
| GET | `/api/subjects/{id}/` | szczegóły przedmiotu | 🔜 2 |
| PUT / PATCH | `/api/subjects/{id}/` | edycja (całość / część pól) | 🔜 2 |
| DELETE | `/api/subjects/{id}/` | usunięcie (razem z zadaniami) | 🔜 2 |

## Zadania

| Metoda | Adres | Opis | Etap |
|---|---|---|---|
| GET | `/api/tasks/` | lista zadań z filtrami (poniżej) | 🔜 2–3 |
| POST | `/api/tasks/` | dodanie zadania | 🔜 2 |
| GET | `/api/tasks/{id}/` | szczegóły zadania | 🔜 2 |
| PUT / PATCH | `/api/tasks/{id}/` | edycja, np. zmiana statusu na `done` | 🔜 2 |
| DELETE | `/api/tasks/{id}/` | usunięcie | 🔜 2 |
| GET | `/api/tasks/summary/` | podsumowanie: wykonane, niewykonane, przeterminowane | 🔜 3 |

Parametry filtrowania listy zadań:

| Parametr | Przykład | Znaczenie |
|---|---|---|
| `subject` | `?subject=3` | zadania z przedmiotu o id 3 |
| `status` | `?status=todo` | `todo`, `in_progress`, `done` |
| `priority` | `?priority=high` | `low`, `medium`, `high` |
| `due_after`, `due_before` | `?due_before=2026-12-20` | termin w zadanym przedziale |
| `overdue` | `?overdue=true` | tylko przeterminowane |
| `search` | `?search=etap` | szukanie w tytule i opisie |
| `ordering` | `?ordering=-priority` | sortowanie, np. `due_date`, `-created_at` |

Przykład utworzenia zadania:

```http
POST /api/tasks/
Content-Type: application/json

{
  "subject": 1,
  "title": "Wysłać Etap 1 projektu",
  "due_date": "2026-12-17T23:59:00+01:00",
  "priority": "high",
  "status": "todo",
  "estimated_minutes": 120
}
```

Odpowiedź `201 Created`:

```json
{
  "id": 7,
  "subject": 1,
  "title": "Wysłać Etap 1 projektu",
  "description": "",
  "due_date": "2026-12-17T23:59:00+01:00",
  "priority": "high",
  "status": "todo",
  "estimated_minutes": 120,
  "completed_at": null,
  "is_overdue": false,
  "created_at": "2026-12-15T12:00:00+01:00",
  "updated_at": "2026-12-15T12:00:00+01:00"
}
```

Przykład podsumowania `GET /api/tasks/summary/`:

```json
{ "total": 12, "done": 5, "not_done": 7, "overdue": 2 }
```

## Sesje nauki (rozszerzenie)

| Metoda | Adres | Opis | Etap |
|---|---|---|---|
| GET | `/api/study-sessions/` | lista sesji, filtry `?subject=`, `?date_from=`, `?date_to=` | 🔜 5 |
| POST | `/api/study-sessions/` | zapis sesji: `started_at`, `ended_at`, `subject`, `task` | 🔜 5 |
| GET / PUT / PATCH / DELETE | `/api/study-sessions/{id}/` | szczegóły, edycja, usunięcie | 🔜 5 |

## Cele (rozszerzenie)

| Metoda | Adres | Opis | Etap |
|---|---|---|---|
| GET / POST | `/api/goals/` | lista i dodawanie celów | 🔜 5 |
| GET / PUT / PATCH / DELETE | `/api/goals/{id}/` | szczegóły, edycja, usunięcie | 🔜 5 |
| GET | `/api/goals/{id}/progress/` | postęp: wartość osiągnięta, docelowa, procent | 🔜 5 |

## Kalendarz, raporty i dashboard (rozszerzenie)

| Metoda | Adres | Opis | Etap |
|---|---|---|---|
| GET | `/api/calendar/?start=2026-12-01&end=2026-12-31` | zadania z terminem w przedziale, w formacie dla kalendarza | 🔜 5 |
| GET | `/api/reports/progress/?period=week` | raport postępów za tydzień lub miesiąc | 🔜 5 |
| GET | `/api/dashboard/` | dane do wykresów: minuty nauki dziennie, zadania wykonane w tygodniu | 🔜 5 |

## Data Science (ocena 5.0)

| Metoda | Adres | Opis | Etap |
|---|---|---|---|
| GET | `/api/analytics/productivity/` | zadania wykonane na godzinę nauki, w tygodniach i przedmiotach | 🔜 5 |
| GET | `/api/analytics/best-times/` | najlepsze dni tygodnia i pory dnia | 🔜 5 |
| POST | `/api/analytics/estimate/` | szacowany czas nowego zadania: `subject`, `priority`, `title` | 🔜 5 |

## Pomocnicze

| Metoda | Adres | Opis | Etap |
|---|---|---|---|
| GET | `/api/health/` | sprawdzenie, czy API działa: `{"status": "ok"}` | ✅ 1 |
| GET | `/api/schema/` | schemat OpenAPI | ✅ 1 |
| GET | `/api/docs/` | Swagger UI | ✅ 1 |
| GET | `/admin/` | panel administratora Django | ✅ 1 |
