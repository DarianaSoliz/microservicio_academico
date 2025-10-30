from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.plan_estudio import PlanEstudioCreate, PlanEstudioResponse
from app.auth import get_current_admin
from app.crud import plan_estudio

router = APIRouter(prefix="/planes-estudio", tags=["Planes de Estudio"])

@router.post("/", response_model=PlanEstudioResponse, status_code=status.HTTP_201_CREATED)
def create_plan_estudio(
    plan_data: PlanEstudioCreate, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return plan_estudio.create_plan_estudio(db=db, plan=plan_data)

@router.get("/", response_model=List[PlanEstudioResponse])
def read_planes_estudio(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return plan_estudio.get_planes_estudio(db, skip=skip, limit=limit)

@router.get("/{codigo_plan}", response_model=PlanEstudioResponse)
def read_plan_estudio(codigo_plan: str, db: Session = Depends(get_db)):
    db_plan = plan_estudio.get_plan_estudio(db, codigo_plan=codigo_plan)
    if not db_plan:
        raise HTTPException(status_code=404, detail="Plan de estudio no encontrado")
    return db_plan

@router.delete("/{codigo_plan}")
def delete_plan_estudio(
    codigo_plan: str, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    success = plan_estudio.delete_plan_estudio(db, codigo_plan=codigo_plan)
    if not success:
        raise HTTPException(status_code=404, detail="Plan de estudio no encontrado")
    
    return {"message": "Plan de estudio eliminado exitosamente"}