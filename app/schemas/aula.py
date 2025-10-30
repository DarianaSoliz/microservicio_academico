from pydantic import BaseModel
from typing import Optional

# Esquemas para Aula
class AulaBase(BaseModel):
    codigo_aula: str
    modulo: Optional[str] = None
    aula: Optional[str] = None
    capacidad: Optional[int] = None
    ubicacion: Optional[str] = None

class AulaCreate(AulaBase):
    pass

class AulaResponse(AulaBase):
    class Config:
        from_attributes = True