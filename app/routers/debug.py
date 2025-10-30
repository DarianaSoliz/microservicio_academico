from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.grupo import Grupo
from app.models.materia import Materia
from app.models.estudiante import Estudiante
from app.models.docente import Docente
from app.models.aula import Aula
from app.models.horario import Horario
from sqlalchemy import or_

router = APIRouter(prefix="/debug", tags=["Debug"])

@router.get("/stats")
def get_database_stats(db: Session = Depends(get_db)):
    """
    Obtiene estadísticas básicas de la base de datos para depuración
    """
    stats = {
        "total_grupos": db.query(Grupo).count(),
        "total_materias": db.query(Materia).count(),
        "total_estudiantes": db.query(Estudiante).count(),
    }
    
    # Obtener algunos grupos de ejemplo
    grupos_ejemplo = db.query(Grupo).limit(5).all()
    stats["grupos_ejemplo"] = [
        {
            "codigo_grupo": g.codigo_grupo,
            "sigla_materia": g.sigla_materia,
            "descripcion": g.descripcion,
            "cupo": g.cupo,
            "inscritos_actuales": g.inscritos_actuales
        }
        for g in grupos_ejemplo
    ]
    
    # Obtener algunas materias de ejemplo
    materias_ejemplo = db.query(Materia).limit(5).all()
    stats["materias_ejemplo"] = [
        {
            "sigla": m.sigla,
            "nombre": m.nombre,
            "creditos": m.creditos
        }
        for m in materias_ejemplo
    ]
    
    return stats

@router.get("/grupos")
def get_all_grupos(
    skip: int = Query(0, description="Resultados a omitir"),
    limit: int = Query(100, description="Límite de resultados"),
    db: Session = Depends(get_db)
):
    """
    Endpoint de depuración para obtener todos los grupos en la base de datos.
    """
    grupos = db.query(Grupo).offset(skip).limit(limit).all()
    
    resultado = []
    for grupo in grupos:
        # Obtener información relacionada
        materia = db.query(Materia).filter(Materia.sigla == grupo.sigla_materia).first()
        docente = db.query(Docente).filter(Docente.codigo == grupo.codigo_docente).first()
        aula = db.query(Aula).filter(Aula.codigo == grupo.codigo_aula).first()
        horario = db.query(Horario).filter(Horario.codigo == grupo.codigo_horario).first()
        
        resultado.append({
            "codigo_grupo": grupo.codigo_grupo,
            "sigla_materia": grupo.sigla_materia,
            "nombre_materia": materia.nombre if materia else "N/A",
            "descripcion": grupo.descripcion,
            "cupo": grupo.cupo,
            "inscritos_actuales": grupo.inscritos_actuales,
            "docente": f"{docente.nombre} {docente.apellido}" if docente else "N/A",
            "aula": f"{aula.modulo}-{aula.aula}" if aula else "N/A",
            "horario": {
                "dias": horario.dias_semana if horario else [],
                "hora_inicio": str(horario.hora_inicio) if horario else "N/A",
                "hora_fin": str(horario.hora_fin) if horario else "N/A",
            }
        })
    
    return {
        "total_grupos": len(resultado),
        "grupos": resultado
    }

@router.get("/grupos/disponibles")
def get_grupos_disponibles(
    db: Session = Depends(get_db)
):
    """
    Endpoint de depuración para obtener grupos con cupos disponibles.
    """
    grupos = db.query(Grupo).filter(
        or_(
            Grupo.cupo > Grupo.inscritos_actuales,  # Con cupo disponible
            Grupo.cupo == 0  # O cupo ilimitado
        )
    ).all()
    
    resultado = []
    for grupo in grupos:
        # Obtener información relacionada
        materia = db.query(Materia).filter(Materia.sigla == grupo.sigla_materia).first()
        
        cupos_disponibles = (
            grupo.cupo - grupo.inscritos_actuales 
            if grupo.cupo > 0 
            else "Ilimitado"
        )
        
        resultado.append({
            "codigo_grupo": grupo.codigo_grupo,
            "sigla_materia": grupo.sigla_materia,
            "nombre_materia": materia.nombre if materia else "N/A",
            "cupo": grupo.cupo,
            "inscritos_actuales": grupo.inscritos_actuales,
            "cupos_disponibles": cupos_disponibles
        })
    
    return {
        "total_grupos_disponibles": len(resultado),
        "grupos": resultado
    }