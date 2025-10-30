from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Prerequisito(Base):
    __tablename__ = "prerequisito"
    
    sigla_prerequisito = Column(String(8), ForeignKey('materia.sigla'), primary_key=True)
    sigla_materia = Column(String(8), ForeignKey('materia.sigla'), primary_key=True)
    
    # Relaciones
    prerequisito = relationship("Materia", foreign_keys=[sigla_prerequisito])
    materia = relationship("Materia", foreign_keys=[sigla_materia], backref="prerequisitos")