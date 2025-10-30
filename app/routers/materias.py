from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.materia import MateriaCreate, MateriaResponse
from app.schemas.prerequisito import PrerequisitoResponse
from app.auth import get_current_admin
from app.crud import materia, prerequisito

router = APIRouter(prefix="/materias", tags=["Materias"])

@router.post("/", response_model=MateriaResponse, status_code=status.HTTP_201_CREATED)
def create_materia(
    materia_data: MateriaCreate, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return materia.create_materia(db=db, materia=materia_data)

@router.get("/", response_model=List[MateriaResponse])
def read_materias(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return materia.get_materias(db, skip=skip, limit=limit)

@router.get("/buscar/{termino}", response_model=List[MateriaResponse])
def search_materias(termino: str, db: Session = Depends(get_db)):
    return materia.search_materias(db, termino=termino)

@router.get("/electivas", response_model=List[MateriaResponse])
def read_materias_electivas(db: Session = Depends(get_db)):
    return materia.get_materias_electivas(db)

@router.get("/{sigla}", response_model=MateriaResponse)
def read_materia(sigla: str, db: Session = Depends(get_db)):
    db_materia = materia.get_materia(db, sigla=sigla)
    if not db_materia:
        raise HTTPException(status_code=404, detail="Materia no encontrada")
    return db_materia

@router.get("/{sigla}/prerequisitos", response_model=List[PrerequisitoResponse])
def read_prerequisitos_materia(sigla: str, db: Session = Depends(get_db)):
    # Verificar que la materia existe
    db_materia = materia.get_materia(db, sigla=sigla)
    if not db_materia:
        raise HTTPException(status_code=404, detail="Materia no encontrada")
    
    return prerequisito.get_prerequisitos_by_materia(db, sigla_materia=sigla)

@router.delete("/{sigla}/prerequisitos/{sigla_requisito}")
def delete_prerequisito_materia(
    sigla: str, 
    sigla_requisito: str,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    success = prerequisito.delete_prerequisito(db, sigla_materia=sigla, sigla_requisito=sigla_requisito)
    if not success:
        raise HTTPException(status_code=404, detail="Prerequisito no encontrado")
    
    return {"message": "Prerequisito eliminado exitosamente"}

@router.delete("/{sigla}")
def delete_materia(
    sigla: str, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    success = materia.delete_materia(db, sigla=sigla)
    if not success:
        raise HTTPException(status_code=404, detail="Materia no encontrada")
    
    return {"message": "Materia eliminada exitosamente"}