# Este archivo hace que Python trate la carpeta como un paquete

from .carrera import Carrera
from .aula import Aula
from .docente import Docente
from .materia import Materia
from .nivel import Nivel
from .plan_estudio import PlanEstudio
from .plan_materia import PlanMateria
from .prerequisito import Prerequisito
from .grupo import Grupo
from .horario import Horario

__all__ = [
    "Carrera",
    "Aula", 
    "Docente",
    "Materia",
    "Nivel",
    "PlanEstudio",
    "PlanMateria",
    "Prerequisito",
    "Grupo",
    "Horario"
]