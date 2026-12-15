"""Rejestracja modeli w panelu administracyjnym (/admin/).

Panel admina pozwala ręcznie przeglądać i edytować dane bez pisania frontendu.
Przydaje się do sprawdzenia, czy modele i relacje działają.
"""

from django.contrib import admin

from .models import Goal, StudySession, Subject, Task


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ["name", "owner", "created_at"]
    search_fields = ["name"]


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ["title", "subject", "status", "priority", "due_date", "owner"]
    list_filter = ["status", "priority", "subject"]
    search_fields = ["title", "description"]


@admin.register(StudySession)
class StudySessionAdmin(admin.ModelAdmin):
    list_display = ["started_at", "ended_at", "subject", "task", "owner"]
    list_filter = ["subject"]


@admin.register(Goal)
class GoalAdmin(admin.ModelAdmin):
    list_display = ["title", "period", "goal_type", "target_value", "start_date", "owner"]
    list_filter = ["period", "goal_type"]
