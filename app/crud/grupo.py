from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from typing import List, Dict, Any
from app.models.grupo import Grupo
from app.models.materia import Materia
from app.models.docente import Docente
from app.models.aula import Aula
from app.models.horario import Horario
from app.models.plan_estudio import PlanEstudio
from app.models.plan_materia import PlanMateria
from app.models.prerequisito import Prerequisito
from app.models.estudiante import Estudiante
from app.models.inscripcion import Inscripcion, EstadoInscripcion
from app.schemas.grupo import GrupoCreate, GrupoUpdate
from app.utils.microservice_client import MicroserviceClient


def get_grupo(db: Session, codigo_grupo: str):
    return db.query(Grupo).filter(Grupo.codigo_grupo == codigo_grupo).first()


def get_grupos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Grupo).offset(skip).limit(limit).all()


def get_grupos_by_materia(db: Session, sigla_materia: str):
    return db.query(Grupo).filter(Grupo.sigla_materia == sigla_materia).all()


def create_grupo(db: Session, grupo: GrupoCreate):
    # Verificar que la materia existe
    db_materia = db.query(Materia).filter(Materia.sigla == grupo.sigla_materia).first()
    if not db_materia:
        return None

    # Verificar que el docente existe
    db_docente = (
        db.query(Docente).filter(Docente.codigo_docente == grupo.codigo_docente).first()
    )
    if not db_docente:
        return None

    # Verificar que el aula existe
    db_aula = db.query(Aula).filter(Aula.codigo_aula == grupo.codigo_aula).first()
    if not db_aula:
        return None

    # Verificar que el horario existe
    db_horario = (
        db.query(Horario).filter(Horario.codigo_horario == grupo.codigo_horario).first()
    )
    if not db_horario:
        return None

    db_grupo = Grupo(**grupo.dict())
    db.add(db_grupo)
    db.commit()
    db.refresh(db_grupo)
    return db_grupo


def update_grupo(db: Session, codigo_grupo: str, grupo_update: GrupoUpdate):
    db_grupo = db.query(Grupo).filter(Grupo.codigo_grupo == codigo_grupo).first()
    if not db_grupo:
        return None

    update_data = grupo_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_grupo, field, value)

    db.commit()
    db.refresh(db_grupo)
    return db_grupo


def delete_grupo(db: Session, codigo_grupo: str):
    db_grupo = db.query(Grupo).filter(Grupo.codigo_grupo == codigo_grupo).first()
    if not db_grupo:
        return None

    db.delete(db_grupo)
    db.commit()
    return db_grupo


async def get_grupos_disponibles_estudiante(
    db: Session, registro_academico: str, codigo_periodo: str, token: str
) -> Dict[str, Any]:
    """
    Obtiene los grupos que puede inscribir un estudiante específico.
    """
    # 1. Obtener información del estudiante desde la base de datos local
    estudiante = (
        db.query(Estudiante)
        .filter(Estudiante.registro_academico == registro_academico)
        .first()
    )
    if not estudiante:
        return {"error": "Estudiante no encontrado", "grupos_disponibles": []}
    estudiante_info = {
        "registro_academico": estudiante.registro_academico,
        "nombre": estudiante.nombre,
        "apellido": estudiante.apellido,
        "codigo_carrera": estudiante.codigo_carrera,
        "estado_academico": estudiante.estado_academico,
    }
    client = MicroserviceClient()

    # 2. Obtener inscripciones actuales del estudiante
    try:
        inscripciones_actuales_response = await client.get_student_inscripciones(
            registro_academico
        )
        print(f"DEBUG RAW INSCRIPCIONES RESPONSE: {inscripciones_actuales_response}")
        materias_inscritas = []
        if (
            inscripciones_actuales_response
            and "inscripciones" in inscripciones_actuales_response
        ):
            for inscripcion in inscripciones_actuales_response["inscripciones"]:
                detalles = inscripcion.get("detalles", [])
                for detalle in detalles:
                    grupo_det = detalle.get("grupo", {})
                    if grupo_det and grupo_det.get("sigla_materia"):
                        materias_inscritas.append(str(grupo_det.get("sigla_materia")))
    except Exception:
        materias_inscritas = []

    # Normalize to a set for fast, case-insensitive comparisons
    materias_inscritas_set = set(
        sig.strip().upper() for sig in materias_inscritas if sig
    )
    print(
        f"DEBUG: materias_inscritas ({len(materias_inscritas_set)}): {list(materias_inscritas_set)[:10]}"
    )

    # 3. Obtener historial académico del estudiante (materias aprobadas)
    try:
        historial_response = await client.get_student_academic_history(
            registro_academico, ""
        )
        print(f"DEBUG RAW HISTORIAL RESPONSE: {historial_response}")
        materias_aprobadas = []
        if historial_response is None:
            historial_response = []
        if historial_response:
            for registro in historial_response:
                estado = str(registro.get("estado", "")).strip().upper()
                if registro and estado == "APROBADA":
                    sig = registro.get("sigla_materia")
                    if sig:
                        materias_aprobadas.append(str(sig))
            print(f"DEBUG: materias_aprobadas llenado: {materias_aprobadas}")
    except Exception:
        materias_aprobadas = []

    materias_aprobadas_set = set(
        sig.strip().upper() for sig in materias_aprobadas if sig
    )
    print(
        f"DEBUG: materias_aprobadas ({len(materias_aprobadas_set)}): {list(materias_aprobadas_set)[:10]}"
    )

    # 4. Obtener el plan de estudios de la carrera del estudiante
    codigo_carrera = estudiante.codigo_carrera
    if not codigo_carrera:
        return {
            "error": "Estudiante no tiene carrera asignada",
            "grupos_disponibles": [],
        }

    plan_estudio = (
        db.query(PlanEstudio)
        .filter(PlanEstudio.codigo_carrera == codigo_carrera)
        .first()
    )

    # 5. Obtener grupos disponibles
    if not plan_estudio:
        grupos_disponibles = db.query(Grupo).all()
    else:
        materias_plan = (
            db.query(PlanMateria)
            .filter(PlanMateria.codigo_plan == plan_estudio.codigo_plan)
            .all()
        )
        siglas_materias_plan = [mp.sigla_materia for mp in materias_plan]
        grupos_disponibles = (
            db.query(Grupo).filter(Grupo.sigla_materia.in_(siglas_materias_plan)).all()
        )

    grupos_finales = []
    for grupo in grupos_disponibles:
        # Normalizar sigla de grupo
        grupo_sigla = (grupo.sigla_materia or "").strip().upper()
        # Filtrar materias ya inscritas
        if grupo_sigla and grupo_sigla in materias_inscritas_set:
            # skip groups for materias already inscritas
            continue
        ya_aprobada = grupo_sigla in materias_aprobadas_set
        cupos_disponibles = (
            grupo.cupo - grupo.inscritos_actuales if grupo.cupo > 0 else "Ilimitado"
        )
        prerequisitos = (
            db.query(Prerequisito)
            .filter(Prerequisito.sigla_materia == grupo.sigla_materia)
            .all()
        )
        puede_inscribir = not ya_aprobada
        prerequisitos_faltantes = []
        for prereq in prerequisitos:
            prereq_sig = (prereq.sigla_prerequisito or "").strip().upper()
            if prereq_sig not in materias_aprobadas_set:
                puede_inscribir = False
                materia_prereq = (
                    db.query(Materia)
                    .filter(Materia.sigla == prereq.sigla_prerequisito)
                    .first()
                )
                nombre_prereq = (
                    materia_prereq.nombre
                    if materia_prereq
                    else prereq.sigla_prerequisito
                )
                prerequisitos_faltantes.append(
                    {"sigla": prereq.sigla_prerequisito, "nombre": nombre_prereq}
                )
        grupo_info = {
            "codigo_grupo": grupo.codigo_grupo,
            "sigla_materia": grupo.sigla_materia,
            "nombre_materia": grupo.materia.nombre if grupo.materia else "N/A",
            "creditos": grupo.materia.creditos if grupo.materia else 0,
            "es_electiva": grupo.materia.es_electiva if grupo.materia else False,
            "descripcion": grupo.descripcion,
            "cupos_disponibles": cupos_disponibles,
            "docente": {
                "codigo": grupo.codigo_docente,
                "nombre": (
                    f"{grupo.docente.nombre} {grupo.docente.apellido}"
                    if grupo.docente
                    else "N/A"
                ),
            },
            "aula": {
                "codigo": grupo.codigo_aula,
                "descripcion": (
                    f"{grupo.aula.modulo}-{grupo.aula.aula}" if grupo.aula else "N/A"
                ),
                "ubicacion": grupo.aula.ubicacion if grupo.aula else "N/A",
                "capacidad": grupo.aula.capacidad if grupo.aula else 0,
            },
            "horario": {
                "codigo": grupo.codigo_horario,
                "dias": grupo.horario.dias_semana if grupo.horario else [],
                "hora_inicio": (
                    str(grupo.horario.hora_inicio) if grupo.horario else "N/A"
                ),
                "hora_fin": str(grupo.horario.hora_fin) if grupo.horario else "N/A",
            },
            "prerequisitos_faltantes": prerequisitos_faltantes,
            "puede_inscribir": puede_inscribir,
        }
        grupos_finales.append(grupo_info)

    grupos_filtrados = [
        g
        for g in grupos_finales
        if g["puede_inscribir"] and len(g["prerequisitos_faltantes"]) == 0
    ]
    return {
        "estudiante": estudiante_info,
        "periodo": codigo_periodo,
        "materias_inscritas_actual": materias_inscritas,
        "materias_aprobadas": materias_aprobadas,
        "grupos_disponibles": grupos_filtrados,
        "total_grupos_disponibles": len(grupos_filtrados),
    }
