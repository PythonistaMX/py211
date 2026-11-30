"""Pruebas del cliente HTTP mínimo (src/21/cliente_alumnos.py)."""

from __future__ import annotations

import sys
from pathlib import Path

import httpx
import pytest

DIR_CLIENTE = Path(__file__).resolve().parents[2] / "src" / "21"
if str(DIR_CLIENTE) not in sys.path:
    sys.path.insert(0, str(DIR_CLIENTE))

from cliente_alumnos import AlumnoNoEncontrado, obtener_alumno  # noqa: E402

ALUMNO_PEDRO = {
    "cuenta": 1231221,
    "nombre": "Pedro",
    "primer_apellido": "Solis",
    "segundo_apellido": "Cabanas",
    "carrera": "Arquitectura",
    "semestre": 3,
    "promedio": 7.8,
    "al_corriente": False,
}


def manejador(peticion: httpx.Request) -> httpx.Response:
    """Responde 200 solo para la cuenta de ejemplo; el resto, 404."""
    if peticion.method == "GET" and peticion.url.path == "/api/1231221":
        return httpx.Response(200, json=ALUMNO_PEDRO)
    if peticion.url.path.startswith("/api/"):
        return httpx.Response(404, json={"detail": "Recurso no encontrado"})
    return httpx.Response(404, json={"detail": "Ruta no encontrada"})


@pytest.fixture
def cliente():
    """Cliente httpx con MockTransport, sin salir a la red."""
    transporte = httpx.MockTransport(manejador)
    with httpx.Client(
        transport=transporte, base_url="http://local", timeout=5.0
    ) as cliente_http:
        yield cliente_http


@pytest.fixture
def alumno_existente():
    """Datos del alumno que el transporte simulado reconoce."""
    return dict(ALUMNO_PEDRO)
