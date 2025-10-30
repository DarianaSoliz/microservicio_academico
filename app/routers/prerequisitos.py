from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.prerequisito import PrerequisitoCreate, PrerequisitoResponse
from app.auth import get_current_admin
from app.crud import prerequisito

router = APIRouter(prefix="/prerequisitos", tags=["Prerequisites"])

@router.post("/", response_model=PrerequisitoResponse, status_code=status.HTTP_201_CREATED)
def create_prerequisito(
    prerequisito_data: PrerequisitoCreate, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return prerequisito.create_prerequisito(db=db, prerequisito=prerequisito_data)

@router.get("/", response_model=List[PrerequisitoResponse])
def read_prerequisitos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return prerequisito.get_prerequisitos(db, skip=skip, limit=limit)

@router.get("/materia/{sigla_materia}", response_model=List[PrerequisitoResponse])
def read_prerequisitos_by_materia(sigla_materia: str, db: Session = Depends(get_db)):
    return prerequisito.get_prerequisitos_by_materia(db, sigla_materia=sigla_materia)

@router.delete("/{sigla_prerequisito}/{sigla_materia}")
def delete_prerequisito(
    sigla_prerequisito: str, 
    sigla_materia: str, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    success = prerequisito.delete_prerequisito(db, sigla_prerequisito=sigla_prerequisito, sigla_materia=sigla_materia)
    if not success:
        raise HTTPException(status_code=404, detail="Prerequisito no encontrado")
    
    return {"message": "Prerequisito eliminado exitosamente"}