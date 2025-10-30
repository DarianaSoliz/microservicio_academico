from pydantic import BaseModel

# Esquemas para PlanMateria
class PlanMateriaBase(BaseModel):
    codigo_plan: str
    sigla_materia: str
    nivel: int

class PlanMateriaCreate(PlanMateriaBase):
    pass

class PlanMateriaResponse(PlanMateriaBase):
    class Config:
        from_attributes = True