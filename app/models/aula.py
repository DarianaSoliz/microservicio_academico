from sqlalchemy import Column, String, Integer
from app.database import Base

class Aula(Base):
    __tablename__ = "aula"
    
    codigo_aula = Column(String(8), primary_key=True)
    modulo = Column(String(10))
    aula = Column(String(10))
    capacidad = Column(Integer)
    ubicacion = Column(String(100))