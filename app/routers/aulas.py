from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.aula import AulaCreate, AulaResponse
from app.auth import get_current_admin
from app.crud import aula

router = APIRouter(prefix="/aulas", tags=["Aulas"])

@router.post("/", response_model=AulaResponse, status_code=status.HTTP_201_CREATED)
def create_aula(
    aula_data: AulaCreate, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return aula.create_aula(db=db, aula=aula_data)

@router.get("/", response_model=List[AulaResponse])
def read_aulas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return aula.get_aulas(db, skip=skip, limit=limit)

@router.get("/{codigo_aula}", response_model=AulaResponse)
def read_aula(codigo_aula: str, db: Session = Depends(get_db)):
    db_aula = aula.get_aula(db, codigo_aula=codigo_aula)
    if not db_aula:
        raise HTTPException(status_code=404, detail="Aula no encontrada")
    return db_aula

@router.get("/modulo/{modulo}", response_model=List[AulaResponse])
def read_aulas_by_modulo(modulo: str, db: Session = Depends(get_db)):
    return aula.get_aulas_by_modulo(db, modulo=modulo)

@router.delete("/{codigo_aula}")
def delete_aula(
    codigo_aula: str, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    success = aula.delete_aula(db, codigo_aula=codigo_aula)
    if not success:
        raise HTTPException(status_code=404, detail="Aula no encontrada")
    
    return {"message": "Aula eliminada exitosamente"}