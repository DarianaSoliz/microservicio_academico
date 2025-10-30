from sqlalchemy.orm import Session
from app.models.plan_materia import PlanMateria
from app.models.plan_estudio import PlanEstudio
from app.models.materia import Materia
from app.models.nivel import Nivel
from app.schemas.plan_materia import PlanMateriaCreate

def get_plan_materia(db: Session, codigo_plan: str, sigla_materia: str):
    return db.query(PlanMateria).filter(
        PlanMateria.codigo_plan == codigo_plan,
        PlanMateria.sigla_materia == sigla_materia
    ).first()

def get_plan_materias(db: Session, skip: int = 0, limit: int = 100):
    return db.query(PlanMateria).offset(skip).limit(limit).all()

def get_materias_by_plan(db: Session, codigo_plan: str):
    return db.query(PlanMateria).filter(PlanMateria.codigo_plan == codigo_plan).all()

def get_materias_by_nivel(db: Session, nivel: int):
    return db.query(PlanMateria).filter(PlanMateria.nivel == nivel).all()

def create_plan_materia(db: Session, plan_materia: PlanMateriaCreate):
    # Verificar que el plan existe
    db_plan = db.query(PlanEstudio).filter(PlanEstudio.codigo_plan == plan_materia.codigo_plan).first()
    if not db_plan:
        return None
    
    # Verificar que la materia existe
    db_materia = db.query(Materia).filter(Materia.sigla == plan_materia.sigla_materia).first()
    if not db_materia:
        return None
    
    # Verificar que el nivel existe
    db_nivel = db.query(Nivel).filter(Nivel.nivel == plan_materia.nivel).first()
    if not db_nivel:
        return None
    
    db_plan_materia = PlanMateria(**plan_materia.dict())
    db.add(db_plan_materia)
    db.commit()
    db.refresh(db_plan_materia)
    return db_plan_materia

def delete_plan_materia(db: Session, codigo_plan: str, sigla_materia: str):
    db_plan_materia = db.query(PlanMateria).filter(
        PlanMateria.codigo_plan == codigo_plan,
        PlanMateria.sigla_materia == sigla_materia
    ).first()
    if not db_plan_materia:
        return None
    
    db.delete(db_plan_materia)
    db.commit()
    return db_plan_materia