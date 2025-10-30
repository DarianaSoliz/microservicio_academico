from sqlalchemy.orm import Session
from app.models.materia import Materia
from app.models.prerequisito import Prerequisito
from app.schemas.materia import MateriaCreate

def get_materia(db: Session, sigla: str):
    return db.query(Materia).filter(Materia.sigla == sigla).first()

def get_materias(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Materia).offset(skip).limit(limit).all()

def search_materias(db: Session, termino: str):
    return db.query(Materia).filter(
        (Materia.nombre.contains(termino)) |
        (Materia.sigla.contains(termino))
    ).all()

def get_materias_electivas(db: Session):
    return db.query(Materia).filter(Materia.es_electiva == True).all()

def create_materia(db: Session, materia: MateriaCreate):
    db_materia = Materia(**materia.dict())
    db.add(db_materia)
    db.commit()
    db.refresh(db_materia)
    return db_materia

def delete_materia(db: Session, sigla: str):
    db_materia = db.query(Materia).filter(Materia.sigla == sigla).first()
    if not db_materia:
        return None
    
    db.delete(db_materia)
    db.commit()
    return db_materia

def get_prerequisitos_by_materia(db: Session, sigla: str):
    return db.query(Prerequisito).filter(Prerequisito.sigla_materia == sigla).all()

def delete_prerequisito_materia(db: Session, sigla_materia: str, sigla_prerequisito: str):
    db_prerequisito = db.query(Prerequisito).filter(
        Prerequisito.sigla_materia == sigla_materia,
        Prerequisito.sigla_prerequisito == sigla_prerequisito
    ).first()
    if not db_prerequisito:
        return None
    
    db.delete(db_prerequisito)
    db.commit()
    return db_prerequisito