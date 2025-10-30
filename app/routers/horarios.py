from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.horario import HorarioCreate, HorarioResponse
from app.auth import get_current_admin
from app.crud import horario

router = APIRouter(prefix="/horarios", tags=["Horarios"])

@router.post("/", response_model=HorarioResponse, status_code=status.HTTP_201_CREATED)
def create_horario(
    horario_data: HorarioCreate, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return horario.create_horario(db=db, horario=horario_data)

@router.get("/", response_model=List[HorarioResponse])
def read_horarios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return horario.get_horarios(db, skip=skip, limit=limit)

@router.get("/{codigo_horario}", response_model=HorarioResponse)
def read_horario(codigo_horario: str, db: Session = Depends(get_db)):
    db_horario = horario.get_horario(db, codigo_horario=codigo_horario)
    if not db_horario:
        raise HTTPException(status_code=404, detail="Horario no encontrado")
    return db_horario

@router.get("/dia/{dia_semana}", response_model=List[HorarioResponse])
def read_horarios_by_dia(dia_semana: str, db: Session = Depends(get_db)):
    return horario.get_horarios_by_dia(db, dia_semana=dia_semana)

@router.get("/disponibles/{dia_semana}")
def read_horarios_disponibles(dia_semana: str, db: Session = Depends(get_db)):
    return horario.get_horarios_disponibles(db, dia_semana=dia_semana)

@router.delete("/{codigo_horario}")
def delete_horario(
    codigo_horario: str, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    success = horario.delete_horario(db, codigo_horario=codigo_horario)
    if not success:
        raise HTTPException(status_code=404, detail="Horario no encontrado")
    
    return {"message": "Horario eliminado exitosamente"}