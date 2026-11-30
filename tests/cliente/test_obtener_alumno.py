"""Consulta de un alumno con un httpx.Client inyectado."""

import pytest

from cliente_alumnos import AlumnoNoEncontrado, obtener_alumno


def test_obtener_alumno_existente_devuelve_los_datos(cliente, alumno_existente):
    # Preparar
    cuenta = alumno_existente["cuenta"]

    # Ejecutar
    resultado = obtener_alumno(cuenta, cliente)

    # Verificar
    assert resultado["cuenta"] == cuenta
    assert resultado["nombre"] == alumno_existente["nombre"]


def test_obtener_alumno_inexistente_levanta_alumno_no_encontrado(cliente):
    # Preparar
    cuenta = 1999999

    # Ejecutar / Verificar
    with pytest.raises(AlumnoNoEncontrado):
        obtener_alumno(cuenta, cliente)
