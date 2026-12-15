"""
Główna mapa adresów URL projektu.

Każdy adres (np. /api/tasks/) prowadzi do widoku, który obsługuje zapytanie HTTP.
Adresy poszczególnych aplikacji są dołączane przez include().
"""

from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    # Strona startowa (frontend rozbudujemy w Etapie 4)
    path("", TemplateView.as_view(template_name="index.html"), name="home"),
    # Panel administracyjny Django
    path("admin/", admin.site.urls),
    # API
    path("api/", include("study.urls")),
    path("api/auth/", include("accounts.urls")),
    # Dokumentacja API: schemat OpenAPI i Swagger UI
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
]
