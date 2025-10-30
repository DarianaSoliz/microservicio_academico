from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.docente import Docente
from app.models.grupo import Grupo
from app.schemas.docente import DocenteCreate, DocenteUpdate

def get_docente(db: Session, codigo_docente: str):
    return db.query(Docente).filter(Docente.codigo_docente == codigo_docente).first()

def get_docente_by_ci(db: Session, ci: str):
    return db.query(Docente).filter(Docente.ci == ci).first()

def get_docentes(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Docente).offset(skip).limit(limit).all()

def search_docentes(db: Session, termino: str):
    return db.query(Docente).filter(
        (Docente.nombre.contains(termino)) |
        (Docente.apellido.contains(termino)) |
        (Docente.codigo_docente.contains(termino))
    ).all()

def create_docente(db: Session, docente: DocenteCreate):
    db_docente = Docente(**docente.dict())
    db.add(db_docente)
    db.commit()
    db.refresh(db_docente)
    return db_docente

def update_docente(db: Session, codigo_docente: str, docente_update: DocenteUpdate):
    db_docente = db.query(Docente).filter(Docente.codigo_docente == codigo_docente).first()
    if not db_docente:
        return None
    
    update_data = docente_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_docente, field, value)
    
    db.commit()
    db.refresh(db_docente)
    return db_docente

def delete_docente(db: Session, codigo_docente: str):
    db_docente = db.query(Docente).filter(Docente.codigo_docente == codigo_docente).first()
    if not db_docente:
        return None
    
    db.delete(db_docente)
    db.commit()
    return db_docente

def get_docentes_carga(db: Session):
    return db.query(
        Docente.codigo_docente,
        Docente.nombre,
        Docente.apellido,
        func.count(Grupo.codigo_grupo).label('total_grupos')
    ).outerjoin(Grupo).group_by(
        Docente.codigo_docente, 
        Docente.nombre, 
        Docente.apellido
    ).all()