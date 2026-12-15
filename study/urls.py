"""Adresy API aplikacji study (dołączone pod /api/ w config/urls.py)."""

from django.urls import path
from rest_framework.routers import DefaultRouter

from .api import views

# Router DRF sam tworzy adresy listy i szczegółów dla ViewSetów, np.
#   router.register("tasks", TaskViewSet, basename="task")
# daje /api/tasks/ oraz /api/tasks/<id>/. Rejestracje dodamy w Etapie 2.
router = DefaultRouter()

urlpatterns = [
    path("health/", views.health, name="health"),
    *router.urls,
]
