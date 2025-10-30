from pydantic import BaseModel
from datetime import time
from typing import List

# Esquemas para Horario
class HorarioBase(BaseModel):
    codigo_horario: str
    dias_semana: List[str]  # Array de días
    hora_inicio: time
    hora_fin: time

class HorarioCreate(HorarioBase):
    pass

class HorarioResponse(HorarioBase):
    class Config:
        from_attributes = True