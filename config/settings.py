"""
Ustawienia projektu SmartStudy (Django).

Najważniejsze rzeczy w tym pliku:
- INSTALLED_APPS: lista "klocków", z których składa się projekt
  (wbudowane aplikacje Django, biblioteki i nasze aplikacje: accounts, study).
- DATABASES: na razie SQLite, czyli baza w jednym pliku db.sqlite3.
- REST_FRAMEWORK: konfiguracja Django REST Framework (API w formacie JSON).
"""

import os
from pathlib import Path

# Katalog główny repozytorium (tam, gdzie leży manage.py).
BASE_DIR = Path(__file__).resolve().parent.parent

# Klucz tajny i tryb DEBUG czytamy ze zmiennych środowiskowych.
# Wartości domyślne nadają się tylko do pracy lokalnej.
SECRET_KEY = os.environ.get(
    "DJANGO_SECRET_KEY", "dev-only-insecure-key-change-me"
)
DEBUG = os.environ.get("DJANGO_DEBUG", "1") == "1"
ALLOWED_HOSTS = os.environ.get("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")


INSTALLED_APPS = [
    # Wbudowane aplikacje Django
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Biblioteki zewnętrzne
    "rest_framework",  # budowanie API JSON
    "django_filters",  # filtrowanie list (?status=done&subject=3)
    "drf_spectacular",  # dokumentacja OpenAPI + Swagger UI
    # Nasze aplikacje
    "accounts",  # rejestracja, logowanie, wylogowanie
    "study",  # przedmioty, zadania, sesje nauki, cele
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        # Wspólne szablony HTML (frontend) trzymamy w katalogu templates/.
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"


# Baza danych: SQLite wystarcza do nauki i użytku prywatnego.
# Przejście na PostgreSQL to zmiana tylko tego słownika.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


LANGUAGE_CODE = "pl"
TIME_ZONE = "Europe/Warsaw"
USE_I18N = True
USE_TZ = True


STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# Django REST Framework
# - logowanie przez sesję (ciasteczko), bo frontend będzie serwowany przez to samo Django,
# - domyślnie każdy endpoint wymaga zalogowania (wyjątki oznaczamy w widokach),
# - schemat API generuje drf-spectacular.
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
    "DEFAULT_FILTER_BACKENDS": [
        "django_filters.rest_framework.DjangoFilterBackend",
        "rest_framework.filters.SearchFilter",
        "rest_framework.filters.OrderingFilter",
    ],
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}

SPECTACULAR_SETTINGS = {
    "TITLE": "SmartStudy API",
    "DESCRIPTION": "API aplikacji do organizacji nauki i zarządzania zadaniami.",
    "VERSION": "0.1.0",
}
