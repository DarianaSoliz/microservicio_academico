from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.carrera import CarreraCreate, CarreraResponse
from app.schemas.plan_estudio import PlanEstudioResponse
from app.auth import get_current_admin
from app.crud import carrera as crud_carrera

router = APIRouter(prefix="/carreras", tags=["Carreras"])

@router.post("/", response_model=CarreraResponse, status_code=status.HTTP_201_CREATED)
def create_carrera(
    carrera: CarreraCreate, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    # Verificar si ya existe una carrera con ese código
    db_carrera = crud_carrera.get_carrera(db, carrera.codigo_carrera)
    if db_carrera:
        raise HTTPException(status_code=400, detail="Código de carrera ya existe")
    
    return crud_carrera.create_carrera(db, carrera)

@router.get("/", response_model=List[CarreraResponse])
def read_carreras(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_carrera.get_carreras(db, skip, limit)

@router.get("/{codigo_carrera}", response_model=CarreraResponse)
def read_carrera(codigo_carrera: str, db: Session = Depends(get_db)):
    db_carrera = crud_carrera.get_carrera(db, codigo_carrera)
    if not db_carrera:
        raise HTTPException(status_code=404, detail="Carrera no encontrada")
    return db_carrera

@router.get("/{codigo_carrera}/planes", response_model=List[PlanEstudioResponse])
def read_planes_carrera(codigo_carrera: str, db: Session = Depends(get_db)):
    # Verificar que la carrera existe
    db_carrera = crud_carrera.get_carrera(db, codigo_carrera)
    if not db_carrera:
        raise HTTPException(status_code=404, detail="Carrera no encontrada")
    
    return crud_carrera.get_planes_by_carrera(db, codigo_carrera)

@router.delete("/{codigo_carrera}")
def delete_carrera(
    codigo_carrera: str, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    db_carrera = crud_carrera.delete_carrera(db, codigo_carrera)
    if not db_carrera:
        raise HTTPException(status_code=404, detail="Carrera no encontrada")
    
    return {"message": "Carrera eliminada exitosamente"}