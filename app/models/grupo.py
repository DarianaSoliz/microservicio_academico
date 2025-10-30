from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Grupo(Base):
    __tablename__ = "grupo"
    
    codigo_grupo = Column(String(8), primary_key=True)
    sigla_materia = Column(String(8), ForeignKey('materia.sigla'))
    codigo_docente = Column(String(8), ForeignKey('docente.codigo_docente'))
    codigo_aula = Column(String(8), ForeignKey('aula.codigo_aula'))
    codigo_horario = Column(String(8), ForeignKey('horario.codigo_horario'))
    descripcion = Column(String(150))
    cupo = Column(Integer, default=40)
    inscritos_actuales = Column(Integer, default=0)
    
    # Relaciones
    materia = relationship("Materia", backref="grupos")
    docente = relationship("Docente", backref="grupos")
    aula = relationship("Aula", backref="grupos")
    horario = relationship("Horario", backref="grupos")