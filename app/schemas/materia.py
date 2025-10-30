from pydantic import BaseModel
from typing import Optional

# Esquemas para Materia
class MateriaBase(BaseModel):
    sigla: str
    nombre: str
    creditos: int
    es_electiva: Optional[bool] = False

class MateriaCreate(MateriaBase):
    pass

class MateriaResponse(MateriaBase):
    class Config:
        from_attributes = True