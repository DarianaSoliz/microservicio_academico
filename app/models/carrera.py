from sqlalchemy import Column, String
from app.database import Base

class Carrera(Base):
    __tablename__ = "carrera"
    
    codigo_carrera = Column(String(8), primary_key=True)
    nombre = Column(String(100), nullable=False)