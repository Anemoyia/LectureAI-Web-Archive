"""
Modele danych aplikacji SmartStudy.

Model w Django = tabela w bazie danych. Każde pole klasy = kolumna tabeli.
Django ORM tłumaczy te klasy na SQL, więc nie piszemy CREATE TABLE ręcznie.
Po zmianie modeli uruchamiamy:
    python manage.py makemigrations   # zapisuje zmianę jako plik migracji
    python manage.py migrate          # wykonuje migracje na bazie

Wszystkie dane należą do konkretnego użytkownika (pole owner), dzięki czemu
każdy widzi wyłącznie swoje przedmioty, zadania i sesje nauki.
"""

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


class Subject(models.Model):
    """Przedmiot, np. "Aplikacje webowe w Pythonie"."""

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,  # usunięcie konta usuwa też jego przedmioty
        related_name="subjects",
    )
    name = models.CharField("nazwa", max_length=120)
    description = models.TextField("opis", blank=True)
    color = models.CharField(
        "kolor", max_length=7, default="#0d6efd", help_text="Kolor w kalendarzu, np. #0d6efd"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]
        constraints = [
            # Jeden użytkownik nie może mieć dwóch przedmiotów o tej samej nazwie.
            models.UniqueConstraint(fields=["owner", "name"], name="unique_subject_per_owner"),
        ]

    def __str__(self):
        return self.name


class Task(models.Model):
    """Zadanie przypisane do przedmiotu, np. "Wysłać Etap 1 projektu"."""

    # TextChoices = lista dozwolonych wartości. W bazie zapisuje się krótki kod
    # (np. "todo"), a w interfejsie można pokazać polską etykietę.
    class Status(models.TextChoices):
        TODO = "todo", "Do zrobienia"
        IN_PROGRESS = "in_progress", "W trakcie"
        DONE = "done", "Wykonane"

    class Priority(models.TextChoices):
        LOW = "low", "Niski"
        MEDIUM = "medium", "Średni"
        HIGH = "high", "Wysoki"

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="tasks"
    )
    subject = models.ForeignKey(
        Subject, on_delete=models.CASCADE, related_name="tasks", verbose_name="przedmiot"
    )
    title = models.CharField("tytuł", max_length=200)
    description = models.TextField("opis", blank=True)
    due_date = models.DateTimeField("termin", null=True, blank=True)
    priority = models.CharField(
        "priorytet", max_length=10, choices=Priority.choices, default=Priority.MEDIUM
    )
    status = models.CharField(
        "status", max_length=12, choices=Status.choices, default=Status.TODO
    )
    # Szacowany czas (podaje użytkownik) przyda się w Etapie 5 do porównania
    # z rzeczywistym czasem z sesji nauki i do automatycznego szacowania.
    estimated_minutes = models.PositiveIntegerField("szacowany czas [min]", null=True, blank=True)
    completed_at = models.DateTimeField("data wykonania", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["due_date", "created_at"]
        indexes = [
            # Indeksy przyspieszają najczęstsze filtrowanie list zadań.
            models.Index(fields=["owner", "status"]),
            models.Index(fields=["owner", "due_date"]),
        ]

    def __str__(self):
        return self.title

    @property
    def is_overdue(self):
        """Zadanie jest przeterminowane, gdy minął termin, a nie jest wykonane.

        Tego nie zapisujemy w bazie, bo zmienia się samo wraz z upływem czasu.
        """
        return (
            self.due_date is not None
            and self.status != self.Status.DONE
            and self.due_date < timezone.now()
        )


class StudySession(models.Model):
    """Pojedyncza sesja nauki (rozszerzona funkcjonalność: rejestrowanie czasu)."""

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="study_sessions"
    )
    # Sesja może dotyczyć przedmiotu i (opcjonalnie) konkretnego zadania.
    # SET_NULL: po usunięciu zadania historia nauki zostaje.
    subject = models.ForeignKey(
        Subject, on_delete=models.SET_NULL, null=True, blank=True, related_name="study_sessions"
    )
    task = models.ForeignKey(
        Task, on_delete=models.SET_NULL, null=True, blank=True, related_name="study_sessions"
    )
    started_at = models.DateTimeField("początek")
    ended_at = models.DateTimeField("koniec")
    notes = models.TextField("notatki", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-started_at"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(ended_at__gt=models.F("started_at")),
                name="session_end_after_start",
            ),
        ]

    def __str__(self):
        return f"{self.subject or 'Nauka'}: {self.started_at:%Y-%m-%d %H:%M}"

    @property
    def duration_minutes(self):
        return int((self.ended_at - self.started_at).total_seconds() // 60)


class Goal(models.Model):
    """Cel tygodniowy lub miesięczny, np. "10 godzin nauki w tym tygodniu"."""

    class Period(models.TextChoices):
        WEEKLY = "weekly", "Tygodniowy"
        MONTHLY = "monthly", "Miesięczny"

    class GoalType(models.TextChoices):
        STUDY_MINUTES = "study_minutes", "Minuty nauki"
        TASKS_DONE = "tasks_done", "Wykonane zadania"

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="goals"
    )
    # Brak przedmiotu = cel ogólny, dla całej nauki.
    subject = models.ForeignKey(
        Subject, on_delete=models.CASCADE, null=True, blank=True, related_name="goals"
    )
    title = models.CharField("nazwa", max_length=200)
    period = models.CharField("okres", max_length=10, choices=Period.choices)
    goal_type = models.CharField("rodzaj", max_length=20, choices=GoalType.choices)
    target_value = models.PositiveIntegerField("wartość docelowa", validators=[MinValueValidator(1)])
    start_date = models.DateField("od dnia")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-start_date"]

    def __str__(self):
        return self.title
