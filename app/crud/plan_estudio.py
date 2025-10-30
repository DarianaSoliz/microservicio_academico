from sqlalchemy.orm import Session
from app.models.plan_estudio import PlanEstudio
from app.models.carrera import Carrera
from app.schemas.plan_estudio import PlanEstudioCreate

def get_plan_estudio(db: Session, codigo_plan: str):
    return db.query(PlanEstudio).filter(PlanEstudio.codigo_plan == codigo_plan).first()

def get_planes_estudio(db: Session, skip: int = 0, limit: int = 100):
    return db.query(PlanEstudio).offset(skip).limit(limit).all()

def create_plan_estudio(db: Session, plan: PlanEstudioCreate):
    # Verificar que la carrera existe
    db_carrera = db.query(Carrera).filter(Carrera.codigo_carrera == plan.codigo_carrera).first()
    if not db_carrera:
        return None
    
    db_plan = PlanEstudio(**plan.dict())
    db.add(db_plan)
    db.commit()
    db.refresh(db_plan)
    return db_plan

def delete_plan_estudio(db: Session, codigo_plan: str):
    db_plan = db.query(PlanEstudio).filter(PlanEstudio.codigo_plan == codigo_plan).first()
    if not db_plan:
        return None
    
    db.delete(db_plan)
    db.commit()
    return db_plan