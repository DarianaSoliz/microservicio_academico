from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import (
    auth, carreras, materias, docentes, grupos, 
    niveles, aulas, horarios, planes_estudio, 
    plan_materias, prerequisitos, reportes, debug
)
from app.database import engine, Base

# Crear las tablas en la base de datos
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Microservicio Académico",
    description="API para gestión curricular y docente",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar dominios específicos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(auth.router)
app.include_router(carreras.router)
app.include_router(planes_estudio.router)
app.include_router(materias.router)
app.include_router(docentes.router)
app.include_router(grupos.router)
app.include_router(niveles.router)
app.include_router(aulas.router)
app.include_router(horarios.router)
app.include_router(plan_materias.router)
app.include_router(prerequisitos.router)
app.include_router(reportes.router)
app.include_router(debug.router)

@app.get("/")
def read_root():
    return {"message": "Microservicio Académico - API funcionando correctamente"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "microservicio_academico"}