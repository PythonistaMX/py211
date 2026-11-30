"""Baja de un alumno (DELETE /api/{cuenta})."""


def test_eliminar_alumno_existente_devuelve_200(cliente, alumno_existente):
    # Preparar
    cuenta = alumno_existente["cuenta"]

    # Ejecutar
    respuesta = cliente.delete(f"/api/{cuenta}")

    # Verificar
    assert respuesta.status_code == 200
    assert respuesta.json() == {}
    consulta = cliente.get(f"/api/{cuenta}")
    assert consulta.status_code == 404


def test_eliminar_alumno_inexistente_devuelve_404(cliente):
    # Preparar
    cuenta = 1999999

    # Ejecutar
    respuesta = cliente.delete(f"/api/{cuenta}")

    # Verificar
    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == "Recurso no encontrado"
