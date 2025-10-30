from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.docente import DocenteCreate, DocenteResponse, DocenteUpdate
from app.auth import get_current_admin
from app.crud import docente

router = APIRouter(prefix="/docentes", tags=["Docentes"])

@router.post("/", response_model=DocenteResponse, status_code=status.HTTP_201_CREATED)
def create_docente(
    docente_data: DocenteCreate, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return docente.create_docente(db=db, docente=docente_data)

@router.get("/", response_model=List[DocenteResponse])
def read_docentes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return docente.get_docentes(db, skip=skip, limit=limit)

@router.get("/buscar/{termino}", response_model=List[DocenteResponse])
def search_docentes(termino: str, db: Session = Depends(get_db)):
    return docente.search_docentes(db, termino=termino)

@router.get("/{codigo_docente}", response_model=DocenteResponse)
def read_docente(codigo_docente: str, db: Session = Depends(get_db)):
    db_docente = docente.get_docente(db, codigo_docente=codigo_docente)
    if not db_docente:
        raise HTTPException(status_code=404, detail="Docente no encontrado")
    return db_docente

@router.put("/{codigo_docente}", response_model=DocenteResponse)
def update_docente(
    codigo_docente: str, 
    docente_update: DocenteUpdate, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    db_docente = docente.update_docente(db, codigo_docente=codigo_docente, docente_update=docente_update)
    if not db_docente:
        raise HTTPException(status_code=404, detail="Docente no encontrado")
    return db_docente

@router.delete("/{codigo_docente}")
def delete_docente(
    codigo_docente: str, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    success = docente.delete_docente(db, codigo_docente=codigo_docente)
    if not success:
        raise HTTPException(status_code=404, detail="Docente no encontrado")
    
    return {"message": "Docente eliminado exitosamente"}