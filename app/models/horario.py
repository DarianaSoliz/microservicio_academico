from sqlalchemy import Column, String, Time, ARRAY
from app.database import Base

class Horario(Base):
    __tablename__ = "horario"
    
    codigo_horario = Column(String(8), primary_key=True)
    dias_semana = Column(ARRAY(String), nullable=False)  # Array nativo de PostgreSQL
    hora_inicio = Column(Time, nullable=False)
    hora_fin = Column(Time, nullable=False)