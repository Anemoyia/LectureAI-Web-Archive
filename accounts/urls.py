"""Adresy uwierzytelniania (dołączone pod /api/auth/).

Plan na Etap 2 (szczegóły w docs/etap1/endpointy.md):
    POST /api/auth/register/  rejestracja
    POST /api/auth/login/     logowanie (sesja w ciasteczku)
    POST /api/auth/logout/    wylogowanie
    GET  /api/auth/me/        dane zalogowanego użytkownika
Korzystamy z wbudowanego modelu User z django.contrib.auth.
"""

urlpatterns = []
