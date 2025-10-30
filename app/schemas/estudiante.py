from pydantic import BaseModel
from typing import Optional

class EstudianteBase(BaseModel):
    codigo_carrera: Optional[str] = None
    registro_academico: str
    nombre: str
    apellido: str
    ci: Optional[str] = None
    correo: Optional[str] = None
    telefono: Optional[str] = None
    direccion: Optional[str] = None
    estado_academico: str = 'REGULAR'

class EstudianteCreate(EstudianteBase):
    contrasena: str

class EstudianteUpdate(BaseModel):
    codigo_carrera: Optional[str] = None
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    ci: Optional[str] = None
    correo: Optional[str] = None
    contrasena: Optional[str] = None
    telefono: Optional[str] = None
    direccion: Optional[str] = None
    estado_academico: Optional[str] = None

class EstudianteResponse(EstudianteBase):
    class Config:
        from_attributes = True