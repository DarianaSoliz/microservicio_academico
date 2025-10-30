from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.inscripcion import EstadoInscripcion

class InscripcionBase(BaseModel):
    registro_academico: str
    codigo_grupo: str
    codigo_periodo: str
    estado: EstadoInscripcion = EstadoInscripcion.INSCRITO
    nota_final: Optional[int] = None

class InscripcionCreate(InscripcionBase):
    fecha_inscripcion: datetime

class InscripcionUpdate(BaseModel):
    estado: Optional[EstadoInscripcion] = None
    nota_final: Optional[int] = None

class InscripcionResponse(InscripcionBase):
    id: int
    fecha_inscripcion: datetime
    
    class Config:
        from_attributes = True