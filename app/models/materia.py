from sqlalchemy import Column, String, Integer, Boolean
from app.database import Base

class Materia(Base):
    __tablename__ = "materia"
    
    sigla = Column(String(8), primary_key=True)
    nombre = Column(String(100), nullable=False)
    creditos = Column(Integer, nullable=False)
    es_electiva = Column(Boolean, default=False)