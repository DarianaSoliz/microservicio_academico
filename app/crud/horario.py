from sqlalchemy.orm import Session
from app.models.horario import Horario
from app.models.grupo import Grupo
from app.schemas.horario import HorarioCreate

def get_horario(db: Session, codigo_horario: str):
    return db.query(Horario).filter(Horario.codigo_horario == codigo_horario).first()

def get_horarios(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Horario).offset(skip).limit(limit).all()

def get_horarios_by_dia(db: Session, dia_semana: str):
    # Para PostgreSQL con arrays, usar ANY para buscar en el array
    return db.query(Horario).filter(Horario.dias_semana.any(dia_semana)).all()

def get_horarios_disponibles_by_dia(db: Session, dia_semana: str):
    # Obtener todos los horarios que incluyen el día especificado
    horarios = db.query(Horario).filter(Horario.dias_semana.any(dia_semana)).all()
    
    # Obtener horarios ocupados para este día
    horarios_ocupados = db.query(Grupo.codigo_horario).join(Horario).filter(
        Horario.dias_semana.any(dia_semana)
    ).distinct().all()
    
    horarios_ocupados_set = {h[0] for h in horarios_ocupados}
    
    # Filtrar horarios disponibles
    horarios_disponibles = [h for h in horarios if h.codigo_horario not in horarios_ocupados_set]
    
    return horarios_disponibles

def create_horario(db: Session, horario: HorarioCreate):
    db_horario = Horario(**horario.dict())
    db.add(db_horario)
    db.commit()
    db.refresh(db_horario)
    return db_horario

def delete_horario(db: Session, codigo_horario: str):
    db_horario = db.query(Horario).filter(Horario.codigo_horario == codigo_horario).first()
    if not db_horario:
        return None
    
    db.delete(db_horario)
    db.commit()
    return db_horario