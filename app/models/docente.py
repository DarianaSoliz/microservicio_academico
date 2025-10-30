from sqlalchemy import Column, String
from app.database import Base

class Docente(Base):
    __tablename__ = "docente"
    
    codigo_docente = Column(String(8), primary_key=True)
    nombre = Column(String(50))
    apellido = Column(String(50))
    ci = Column(String(20))
    correo = Column(String(100))
    telefono = Column(String(20))