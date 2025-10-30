from pydantic import BaseModel

# Esquemas para Nivel
class NivelBase(BaseModel):
    nivel: int

class NivelCreate(NivelBase):
    pass

class NivelResponse(NivelBase):
    class Config:
        from_attributes = True