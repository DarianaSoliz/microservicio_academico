from pydantic import BaseModel
from typing import Optional

# Esquemas para PlanEstudio
class PlanEstudioBase(BaseModel):
    codigo_plan: str
    plan: Optional[str] = None
    cant_semestre: int
    codigo_carrera: Optional[str] = None

class PlanEstudioCreate(PlanEstudioBase):
    pass

class PlanEstudioResponse(PlanEstudioBase):
    class Config:
        from_attributes = True