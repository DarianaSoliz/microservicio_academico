from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class PlanMateria(Base):
    __tablename__ = "plan_materia"
    
    codigo_plan = Column(String(8), ForeignKey('plan_estudio.codigo_plan'), primary_key=True)
    sigla_materia = Column(String(8), ForeignKey('materia.sigla'), primary_key=True)
    nivel = Column(Integer, ForeignKey('nivel.nivel'), nullable=False)
    
    # Relaciones
    plan_estudio = relationship("PlanEstudio", backref="plan_materias")
    materia = relationship("Materia", backref="plan_materias")
    nivel_rel = relationship("Nivel", backref="plan_materias")