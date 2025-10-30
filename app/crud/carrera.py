from sqlalchemy.orm import Session
from app.models.carrera import Carrera
from app.models.plan_estudio import PlanEstudio
from app.schemas.carrera import CarreraCreate

def get_carrera(db: Session, codigo_carrera: str):
    return db.query(Carrera).filter(Carrera.codigo_carrera == codigo_carrera).first()

def get_carreras(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Carrera).offset(skip).limit(limit).all()

def create_carrera(db: Session, carrera: CarreraCreate):
    db_carrera = Carrera(**carrera.dict())
    db.add(db_carrera)
    db.commit()
    db.refresh(db_carrera)
    return db_carrera

def delete_carrera(db: Session, codigo_carrera: str):
    db_carrera = db.query(Carrera).filter(Carrera.codigo_carrera == codigo_carrera).first()
    if not db_carrera:
        return None
    
    db.delete(db_carrera)
    db.commit()
    return db_carrera

def get_planes_by_carrera(db: Session, codigo_carrera: str):
    return db.query(PlanEstudio).filter(PlanEstudio.codigo_carrera == codigo_carrera).all()