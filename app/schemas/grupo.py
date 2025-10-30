from pydantic import BaseModel
from typing import Optional

# Esquemas para Grupo
class GrupoBase(BaseModel):
    codigo_grupo: str
    sigla_materia: str
    codigo_docente: str
    codigo_aula: str
    codigo_horario: str
    descripcion: Optional[str] = None
    cupo: int
    inscritos_actuales: Optional[int] = 0

class GrupoCreate(GrupoBase):
    pass

class GrupoUpdate(BaseModel):
    sigla_materia: Optional[str] = None
    codigo_docente: Optional[str] = None
    codigo_aula: Optional[str] = None
    codigo_horario: Optional[str] = None
    descripcion: Optional[str] = None
    cupo: Optional[int] = None
    inscritos_actuales: Optional[int] = None

class GrupoResponse(GrupoBase):
    class Config:
        from_attributes = True