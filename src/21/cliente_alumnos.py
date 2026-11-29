"""Cliente HTTP mínimo del API de alumnos.

El código de producción recibe un httpx.Client ya configurado (URL base,
tiempo de espera, transporte). Así las pruebas pueden inyectar un cliente
con httpx.MockTransport y no sale tráfico a la red.
"""

from __future__ import annotations

import httpx


class AlumnoNoEncontrado(Exception):
    """El API respondió 404 al consultar un número de cuenta."""


def obtener_alumno(cuenta: int, cliente: httpx.Client) -> dict:
    """Consulta un alumno por número de cuenta usando el cliente inyectado."""
    respuesta = cliente.get(f"/api/{cuenta}")
    if respuesta.status_code == 404:
        raise AlumnoNoEncontrado(f"No existe el alumno {cuenta}")
    respuesta.raise_for_status()
    return respuesta.json()
