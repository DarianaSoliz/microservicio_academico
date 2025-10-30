from pydantic import BaseModel

# Esquemas para Prerequisito
class PrerequisitoBase(BaseModel):
    sigla_prerequisito: str
    sigla_materia: str

class PrerequisitoCreate(PrerequisitoBase):
    pass

class PrerequisitoResponse(PrerequisitoBase):
    class Config:
        from_attributes = True