from sqlalchemy import Column, String, Integer, ForeignKey, DateTime, Enum
from sqlalchemy.orm import relationship
from app.database import Base
import enum

class EstadoInscripcion(enum.Enum):
    INSCRITO = "INSCRITO"
    APROBADO = "APROBADO"
    REPROBADO = "REPROBADO"
    RETIRADO = "RETIRADO"

class Inscripcion(Base):
    __tablename__ = "inscripcion"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    registro_academico = Column(String(10), ForeignKey('estudiante.registro_academico'))
    codigo_grupo = Column(String(8), ForeignKey('grupo.codigo_grupo'))
    codigo_periodo = Column(String(10))
    estado = Column(Enum(EstadoInscripcion), default=EstadoInscripcion.INSCRITO)
    nota_final = Column(Integer, nullable=True)
    fecha_inscripcion = Column(DateTime)
    
    # Relaciones
    estudiante = relationship("Estudiante")
    grupo = relationship("Grupo")