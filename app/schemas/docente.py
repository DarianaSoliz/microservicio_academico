from pydantic import BaseModel
from typing import Optional

# Esquemas para Docente
class DocenteBase(BaseModel):
    codigo_docente: str
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    ci: Optional[str] = None
    correo: Optional[str] = None
    telefono: Optional[str] = None

class DocenteCreate(DocenteBase):
    pass

class DocenteUpdate(BaseModel):
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    ci: Optional[str] = None
    correo: Optional[str] = None
    telefono: Optional[str] = None

class DocenteResponse(DocenteBase):
    class Config:
        from_attributes = True