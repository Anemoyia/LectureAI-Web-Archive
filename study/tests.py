"""Testy modeli i endpointu kontrolnego.

Uruchomienie: python manage.py test
Django tworzy na czas testów osobną, pustą bazę, więc testy nie ruszają naszych danych.
"""

from datetime import timedelta

from django.contrib.auth.models import User
from django.db import IntegrityError
from django.test import TestCase
from django.utils import timezone

from .models import StudySession, Subject, Task


class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("ania", password="tajne-haslo-123")
        self.subject = Subject.objects.create(owner=self.user, name="Aplikacje webowe")

    def test_task_overdue_when_deadline_passed_and_not_done(self):
        task = Task.objects.create(
            owner=self.user,
            subject=self.subject,
            title="Etap 1",
            due_date=timezone.now() - timedelta(days=1),
        )
        self.assertTrue(task.is_overdue)

        task.status = Task.Status.DONE
        self.assertFalse(task.is_overdue)

    def test_subject_name_unique_per_owner(self):
        with self.assertRaises(IntegrityError):
            Subject.objects.create(owner=self.user, name="Aplikacje webowe")

    def test_session_duration_and_end_after_start(self):
        start = timezone.now()
        session = StudySession.objects.create(
            owner=self.user, subject=self.subject, started_at=start, ended_at=start + timedelta(minutes=90)
        )
        self.assertEqual(session.duration_minutes, 90)

        with self.assertRaises(IntegrityError):
            StudySession.objects.create(owner=self.user, started_at=start, ended_at=start)


class ApiTests(TestCase):
    def test_health_returns_json(self):
        response = self.client.get("/api/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_swagger_docs_available(self):
        self.assertEqual(self.client.get("/api/docs/").status_code, 200)
        self.assertEqual(self.client.get("/api/schema/").status_code, 200)
