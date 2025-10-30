from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.nivel import NivelCreate, NivelResponse
from app.auth import get_current_admin
from app.crud import nivel

router = APIRouter(prefix="/niveles", tags=["Niveles"])

@router.post("/", response_model=NivelResponse, status_code=status.HTTP_201_CREATED)
def create_nivel(
    nivel_data: NivelCreate, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return nivel.create_nivel(db=db, nivel=nivel_data)

@router.get("/", response_model=List[NivelResponse])
def read_niveles(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return nivel.get_niveles(db, skip=skip, limit=limit)

@router.get("/{nivel_num}", response_model=NivelResponse)
def read_nivel(nivel_num: int, db: Session = Depends(get_db)):
    db_nivel = nivel.get_nivel(db, nivel=nivel_num)
    if not db_nivel:
        raise HTTPException(status_code=404, detail="Nivel no encontrado")
    return db_nivel

@router.delete("/{nivel_num}")
def delete_nivel(
    nivel_num: int, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    success = nivel.delete_nivel(db, nivel=nivel_num)
    if not success:
        raise HTTPException(status_code=404, detail="Nivel no encontrado")
    
    return {"message": "Nivel eliminado exitosamente"}