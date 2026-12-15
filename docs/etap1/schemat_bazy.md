# Wstępny schemat bazy danych

Baza jest relacyjna (SQLite, później opcjonalnie PostgreSQL). Tabele tworzy Django ORM na podstawie modeli w `study/models.py`. Tabela użytkowników pochodzi z wbudowanego modułu `django.contrib.auth`.

## Diagram ERD

```mermaid
erDiagram
    USER ||--o{ SUBJECT : "ma"
    USER ||--o{ TASK : "ma"
    USER ||--o{ STUDY_SESSION : "ma"
    USER ||--o{ GOAL : "ma"
    SUBJECT ||--o{ TASK : "zawiera"
    SUBJECT |o--o{ STUDY_SESSION : "dotyczy"
    TASK |o--o{ STUDY_SESSION : "dotyczy"
    SUBJECT |o--o{ GOAL : "dotyczy"

    USER {
        int id PK
        string username UK
        string email
        string password "hash"
        datetime date_joined
    }
    SUBJECT {
        int id PK
        int owner_id FK
        string name "unikalna dla użytkownika"
        text description
        string color
        datetime created_at
    }
    TASK {
        int id PK
        int owner_id FK
        int subject_id FK
        string title
        text description
        datetime due_date "może być puste"
        string priority "low / medium / high"
        string status "todo / in_progress / done"
        int estimated_minutes "może być puste"
        datetime completed_at "może być puste"
        datetime created_at
        datetime updated_at
    }
    STUDY_SESSION {
        int id PK
        int owner_id FK
        int subject_id FK "może być puste"
        int task_id FK "może być puste"
        datetime started_at
        datetime ended_at "później niż started_at"
        text notes
        datetime created_at
    }
    GOAL {
        int id PK
        int owner_id FK
        int subject_id FK "puste = cel ogólny"
        string title
        string period "weekly / monthly"
        string goal_type "study_minutes / tasks_done"
        int target_value "co najmniej 1"
        date start_date
        datetime created_at
    }
```

GitHub rysuje ten diagram automatycznie. Lokalnie można go podejrzeć na https://mermaid.live.

## Tabele

### `auth_user` (wbudowana w Django)
Konta użytkowników. Hasła są przechowywane jako skrót (hash), nigdy jawnym tekstem.

### `study_subject`: przedmioty
| Atrybut | Typ | Ograniczenia |
|---|---|---|
| id | liczba całkowita | klucz główny |
| owner_id | liczba całkowita | klucz obcy → auth_user, wymagany |
| name | tekst (120) | wymagany, unikalny w obrębie użytkownika |
| description | tekst | opcjonalny |
| color | tekst (7) | domyślnie `#0d6efd`, kolor w kalendarzu |
| created_at | data i czas | ustawiane automatycznie |

### `study_task`: zadania
| Atrybut | Typ | Ograniczenia |
|---|---|---|
| id | liczba całkowita | klucz główny |
| owner_id | liczba całkowita | klucz obcy → auth_user, wymagany |
| subject_id | liczba całkowita | klucz obcy → study_subject, wymagany |
| title | tekst (200) | wymagany |
| description | tekst | opcjonalny |
| due_date | data i czas | opcjonalny termin |
| priority | tekst | `low`, `medium` (domyślnie), `high` |
| status | tekst | `todo` (domyślnie), `in_progress`, `done` |
| estimated_minutes | liczba ≥ 0 | opcjonalny szacowany czas |
| completed_at | data i czas | ustawiane przy zmianie statusu na `done` |
| created_at, updated_at | data i czas | ustawiane automatycznie |

**Zadanie przeterminowane** nie jest osobną kolumną. Liczymy je w locie: `due_date < teraz` i `status ≠ done`. Dzięki temu informacja nie zestarzeje się w bazie.

### `study_studysession`: sesje nauki
| Atrybut | Typ | Ograniczenia |
|---|---|---|
| id | liczba całkowita | klucz główny |
| owner_id | liczba całkowita | klucz obcy → auth_user, wymagany |
| subject_id | liczba całkowita | klucz obcy → study_subject, opcjonalny |
| task_id | liczba całkowita | klucz obcy → study_task, opcjonalny |
| started_at | data i czas | wymagany |
| ended_at | data i czas | wymagany, musi być późniejszy niż `started_at` |
| notes | tekst | opcjonalny |
| created_at | data i czas | ustawiane automatycznie |

Czas trwania sesji liczymy jako `ended_at − started_at`.

### `study_goal`: cele
| Atrybut | Typ | Ograniczenia |
|---|---|---|
| id | liczba całkowita | klucz główny |
| owner_id | liczba całkowita | klucz obcy → auth_user, wymagany |
| subject_id | liczba całkowita | klucz obcy → study_subject, opcjonalny |
| title | tekst (200) | wymagany |
| period | tekst | `weekly` lub `monthly` |
| goal_type | tekst | `study_minutes` lub `tasks_done` |
| target_value | liczba ≥ 1 | wymagany |
| start_date | data | początek okresu |
| created_at | data i czas | ustawiane automatycznie |

Postęp celu liczymy z innych tabel: suma minut z `study_studysession` albo liczba zadań z `completed_at` w danym okresie.

## Relacje i usuwanie

| Relacja | Typ | Co się dzieje po usunięciu rodzica |
|---|---|---|
| użytkownik → przedmioty, zadania, sesje, cele | 1 : N | usuwane razem z kontem (CASCADE) |
| przedmiot → zadania | 1 : N | zadania usuwane razem z przedmiotem (CASCADE) |
| przedmiot → sesje nauki | 1 : N (opcjonalna) | sesja zostaje, traci przedmiot (SET NULL) |
| zadanie → sesje nauki | 1 : N (opcjonalna) | sesja zostaje, traci zadanie (SET NULL) |
| przedmiot → cele | 1 : N (opcjonalna) | cele przedmiotu usuwane (CASCADE) |

Sesje nauki zostają po usunięciu zadania, bo stanowią historię potrzebną do statystyk i analizy produktywności.

## Tabele bez osobnych encji

- **Raporty postępów** generujemy na żądanie z danych zadań i sesji, więc nie mają tabeli.
- **Kalendarz** to widok zadań z polem `due_date`.
