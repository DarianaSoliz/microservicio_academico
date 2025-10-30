from pydantic import BaseModel

# Esquemas para Carrera
class CarreraBase(BaseModel):
    codigo_carrera: str
    nombre: str

class CarreraCreate(CarreraBase):
    pass

class CarreraResponse(CarreraBase):
    class Config:
        from_attributes = True