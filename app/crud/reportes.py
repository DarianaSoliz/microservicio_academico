from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.carrera import Carrera
from app.models.plan_estudio import PlanEstudio
from app.models.materia import Materia
from app.models.docente import Docente
from app.models.grupo import Grupo
from app.models.aula import Aula
from app.models.plan_materia import PlanMateria

def get_estadisticas_generales(db: Session):
    total_carreras = db.query(Carrera).count()
    total_planes = db.query(PlanEstudio).count()
    total_materias = db.query(Materia).count()
    total_docentes = db.query(Docente).count()
    total_grupos = db.query(Grupo).count()
    total_aulas = db.query(Aula).count()
    
    return {
        "total_carreras": total_carreras,
        "total_planes_estudio": total_planes,
        "total_materias": total_materias,
        "total_docentes": total_docentes,
        "total_grupos": total_grupos,
        "total_aulas": total_aulas
    }

def get_grupos_por_carrera(db: Session):
    carreras = db.query(Carrera).all()
    resultado = []
    
    for carrera in carreras:
        planes_carrera = db.query(PlanEstudio).filter(PlanEstudio.codigo_carrera == carrera.codigo_carrera).all()
        total_grupos = 0
        
        for plan in planes_carrera:
            materias_plan = db.query(PlanMateria).filter(PlanMateria.codigo_plan == plan.codigo_plan).all()
            for materia_plan in materias_plan:
                grupos_materia = db.query(Grupo).filter(Grupo.sigla_materia == materia_plan.sigla_materia).count()
                total_grupos += grupos_materia
        
        resultado.append({
            "carrera": carrera.nombre,
            "codigo_carrera": carrera.codigo_carrera,
            "total_grupos": total_grupos
        })
    
    return resultado

def get_aulas_disponibles_stats(db: Session):
    total_aulas = db.query(Aula).count()
    aulas_ocupadas = db.query(Grupo.codigo_aula).distinct().count()
    aulas_disponibles = total_aulas - aulas_ocupadas
    
    return {
        "total_aulas": total_aulas,
        "aulas_ocupadas": aulas_ocupadas,
        "aulas_disponibles": aulas_disponibles
    }

def get_docentes_carga_stats(db: Session):
    docentes_grupos = db.query(
        Docente.codigo_docente,
        Docente.nombre,
        Docente.apellido,
        func.count(Grupo.codigo_grupo).label('total_grupos')
    ).outerjoin(Grupo).group_by(
        Docente.codigo_docente, 
        Docente.nombre, 
        Docente.apellido
    ).all()
    
    resultado = []
    for docente in docentes_grupos:
        resultado.append({
            "codigo_docente": docente.codigo_docente,
            "nombre_completo": f"{docente.nombre} {docente.apellido}",
            "total_grupos": docente.total_grupos
        })
    
    return resultado