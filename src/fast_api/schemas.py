from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, PositiveInt


class Carreras(str, Enum):
    sistemas = "Sistemas"
    derecho = "Derecho"
    actuaria = "Actuaría"
    arquitectura = "Arquitectura"
    administracion = "Administración"


class Alumno(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    cuenta: int = Field(ge=1000000, le=9999999)
    nombre: str
    primer_apellido: str
    segundo_apellido: Optional[str] = ""
    carrera: Carreras
    semestre: PositiveInt
    promedio: float = Field(ge=0, le=10)
    al_corriente: bool


class InAlumno(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    nombre: str
    primer_apellido: str
    segundo_apellido: Optional[str] = ""
    carrera: Carreras
    semestre: PositiveInt
    promedio: float = Field(ge=0, le=10)
    al_corriente: bool
