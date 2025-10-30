from sqlalchemy.orm import Session
from app.models.nivel import Nivel
from app.schemas.nivel import NivelCreate

def get_nivel(db: Session, nivel: int):
    return db.query(Nivel).filter(Nivel.nivel == nivel).first()

def get_niveles(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Nivel).offset(skip).limit(limit).all()

def create_nivel(db: Session, nivel: NivelCreate):
    db_nivel = Nivel(**nivel.dict())
    db.add(db_nivel)
    db.commit()
    db.refresh(db_nivel)
    return db_nivel

def delete_nivel(db: Session, nivel: int):
    db_nivel = db.query(Nivel).filter(Nivel.nivel == nivel).first()
    if not db_nivel:
        return None
    
    db.delete(db_nivel)
    db.commit()
    return db_nivel