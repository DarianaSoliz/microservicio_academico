from sqlalchemy.orm import Session
from app.models.prerequisito import Prerequisito
from app.models.materia import Materia
from app.schemas.prerequisito import PrerequisitoCreate

def get_prerequisito(db: Session, sigla_prerequisito: str, sigla_materia: str):
    return db.query(Prerequisito).filter(
        Prerequisito.sigla_prerequisito == sigla_prerequisito,
        Prerequisito.sigla_materia == sigla_materia
    ).first()

def get_prerequisitos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Prerequisito).offset(skip).limit(limit).all()

def get_prerequisitos_by_materia(db: Session, sigla_materia: str):
    return db.query(Prerequisito).filter(Prerequisito.sigla_materia == sigla_materia).all()

def create_prerequisito(db: Session, prerequisito: PrerequisitoCreate):
    # Verificar que la materia principal existe
    db_materia = db.query(Materia).filter(Materia.sigla == prerequisito.sigla_materia).first()
    if not db_materia:
        return None
    
    # Verificar que la materia prerequisito existe
    db_prerequisito_materia = db.query(Materia).filter(Materia.sigla == prerequisito.sigla_prerequisito).first()
    if not db_prerequisito_materia:
        return None
    
    # Evitar prerequisito circular
    if prerequisito.sigla_materia == prerequisito.sigla_prerequisito:
        return None
    
    db_prerequisito = Prerequisito(**prerequisito.dict())
    db.add(db_prerequisito)
    db.commit()
    db.refresh(db_prerequisito)
    return db_prerequisito

def delete_prerequisito(db: Session, sigla_prerequisito: str, sigla_materia: str):
    db_prerequisito = db.query(Prerequisito).filter(
        Prerequisito.sigla_prerequisito == sigla_prerequisito,
        Prerequisito.sigla_materia == sigla_materia
    ).first()
    if not db_prerequisito:
        return None
    
    db.delete(db_prerequisito)
    db.commit()
    return db_prerequisito