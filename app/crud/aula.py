from sqlalchemy.orm import Session
from app.models.aula import Aula
from app.models.grupo import Grupo
from app.schemas.aula import AulaCreate

def get_aula(db: Session, codigo_aula: str):
    return db.query(Aula).filter(Aula.codigo_aula == codigo_aula).first()

def get_aulas(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Aula).offset(skip).limit(limit).all()

def get_aulas_by_modulo(db: Session, modulo: str):
    return db.query(Aula).filter(Aula.modulo == modulo).all()

def create_aula(db: Session, aula: AulaCreate):
    db_aula = Aula(**aula.dict())
    db.add(db_aula)
    db.commit()
    db.refresh(db_aula)
    return db_aula

def delete_aula(db: Session, codigo_aula: str):
    db_aula = db.query(Aula).filter(Aula.codigo_aula == codigo_aula).first()
    if not db_aula:
        return None
    
    db.delete(db_aula)
    db.commit()
    return db_aula

def get_aulas_stats(db: Session):
    total_aulas = db.query(Aula).count()
    aulas_ocupadas = db.query(Grupo.codigo_aula).distinct().count()
    aulas_disponibles = total_aulas - aulas_ocupadas
    
    return {
        "total_aulas": total_aulas,
        "aulas_ocupadas": aulas_ocupadas,
        "aulas_disponibles": aulas_disponibles
    }