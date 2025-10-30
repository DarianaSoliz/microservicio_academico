from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class PlanEstudio(Base):
    __tablename__ = "plan_estudio"
    
    codigo_plan = Column(String(8), primary_key=True)
    plan = Column(String(10))
    cant_semestre = Column(Integer, nullable=False)
    codigo_carrera = Column(String(8), ForeignKey('carrera.codigo_carrera'))
    
    # Relación con carrera
    carrera = relationship("Carrera", backref="planes_estudio")