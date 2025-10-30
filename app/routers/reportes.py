from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.crud import reportes

router = APIRouter(prefix="/reportes", tags=["Reportes y Estadísticas"])

@router.get("/estadisticas-generales")
def get_estadisticas_generales(db: Session = Depends(get_db)):
    return reportes.get_estadisticas_generales(db)
@router.get("/grupos-por-carrera")
def get_grupos_por_carrera(db: Session = Depends(get_db)):
    return reportes.get_grupos_por_carrera(db)

@router.get("/aulas-disponibles")
def get_aulas_disponibles(db: Session = Depends(get_db)):
    return reportes.get_aulas_disponibles_stats(db)

@router.get("/docentes-carga")
def get_docentes_carga(db: Session = Depends(get_db)):
    return reportes.get_docentes_carga_stats(db)