from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.plan_materia import PlanMateriaCreate, PlanMateriaResponse
from app.auth import get_current_admin
from app.crud import plan_materia

router = APIRouter(prefix="/plan-materias", tags=["Plan Materias"])

@router.post("/", response_model=PlanMateriaResponse, status_code=status.HTTP_201_CREATED)
def create_plan_materia(
    plan_materia_data: PlanMateriaCreate, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return plan_materia.create_plan_materia(db=db, plan_materia=plan_materia_data)

@router.get("/", response_model=List[PlanMateriaResponse])
def read_plan_materias(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return plan_materia.get_plan_materias(db, skip=skip, limit=limit)

@router.get("/plan/{codigo_plan}", response_model=List[PlanMateriaResponse])
def read_materias_by_plan(codigo_plan: str, db: Session = Depends(get_db)):
    return plan_materia.get_materias_by_plan(db, codigo_plan=codigo_plan)

@router.get("/nivel/{nivel_num}", response_model=List[PlanMateriaResponse])
def read_materias_by_nivel(nivel_num: int, db: Session = Depends(get_db)):
    return plan_materia.get_materias_by_nivel(db, nivel=nivel_num)

@router.delete("/{codigo_plan}/{sigla_materia}")
def delete_plan_materia(
    codigo_plan: str, 
    sigla_materia: str, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    success = plan_materia.delete_plan_materia(db, codigo_plan=codigo_plan, sigla_materia=sigla_materia)
    if not success:
        raise HTTPException(status_code=404, detail="Asociación plan-materia no encontrada")
    
    return {"message": "Asociación plan-materia eliminada exitosamente"}