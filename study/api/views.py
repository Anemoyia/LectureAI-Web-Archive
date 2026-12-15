"""Widoki API aplikacji study.

Widok to funkcja lub klasa, która dostaje zapytanie HTTP i zwraca odpowiedź.
W Etapie 1 mamy tylko endpoint kontrolny. Widoki CRUD (ViewSet) dla przedmiotów,
zadań, sesji nauki i celów dodamy w Etapie 2, zgodnie z docs/etap1/endpointy.md.
"""

from drf_spectacular.utils import extend_schema
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response


@extend_schema(
    summary="Sprawdzenie, czy API działa",
    responses={200: {"type": "object", "properties": {"status": {"type": "string"}}}},
)
@api_view(["GET"])
@permission_classes([AllowAny])  # dostępny bez logowania
def health(request):
    # Response zamienia słownik Pythona na JSON: {"status": "ok"}
    return Response({"status": "ok"})
