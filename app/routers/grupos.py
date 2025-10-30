from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from app.database import get_db
from app.schemas.grupo import GrupoCreate, GrupoResponse, GrupoUpdate
from app.auth import get_current_admin
from app.crud import grupo

router = APIRouter(prefix="/grupos", tags=["Grupos"])

@router.post("/", response_model=GrupoResponse, status_code=status.HTTP_201_CREATED)
def create_grupo(
    grupo_data: GrupoCreate, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return grupo.create_grupo(db=db, grupo=grupo_data)

@router.get("/", response_model=List[GrupoResponse])
def read_grupos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return grupo.get_grupos(db, skip=skip, limit=limit)

@router.get("/{codigo_grupo}", response_model=GrupoResponse)
def read_grupo(codigo_grupo: str, db: Session = Depends(get_db)):
    db_grupo = grupo.get_grupo(db, codigo_grupo=codigo_grupo)
    if not db_grupo:
        raise HTTPException(status_code=404, detail="Grupo no encontrado")
    return db_grupo

@router.get("/materia/{sigla_materia}", response_model=List[GrupoResponse])
def read_grupos_by_materia(sigla_materia: str, db: Session = Depends(get_db)):
    return grupo.get_grupos_by_materia(db, sigla_materia=sigla_materia)

@router.put("/{codigo_grupo}", response_model=GrupoResponse)
def update_grupo(
    codigo_grupo: str, 
    grupo_update: GrupoUpdate, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    db_grupo = grupo.update_grupo(db, codigo_grupo=codigo_grupo, grupo_update=grupo_update)
    if not db_grupo:
        raise HTTPException(status_code=404, detail="Grupo no encontrado")
    return db_grupo

@router.delete("/{codigo_grupo}")
def delete_grupo(
    codigo_grupo: str, 
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    success = grupo.delete_grupo(db, codigo_grupo=codigo_grupo)
    if not success:
        raise HTTPException(status_code=404, detail="Grupo no encontrado")
    
    return {"message": "Grupo eliminado exitosamente"}

@router.get("/estudiante/{registro_academico}/disponibles")
async def get_grupos_disponibles_estudiante(
    registro_academico: str,
    codigo_periodo: str,
    db: Session = Depends(get_db)
) -> Dict[str, Any]:
    """
    Obtiene los grupos que puede inscribir un estudiante específico.
    
    Args:
        registro_academico: Código único del estudiante
        codigo_periodo: Período académico (ej: "2024-1", "2024-2")
    
    Returns:
        Información del estudiante y grupos disponibles para inscripción
    """
    try:
        resultado = await grupo.get_grupos_disponibles_estudiante(
            db=db,
            registro_academico=registro_academico,
            codigo_periodo=codigo_periodo,
            token=""  # Token vacío ya que no se requiere autenticación
        )
        
        if "error" in resultado:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=resultado["error"]
            )
        
        return resultado
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener grupos disponibles: {str(e)}"
        )