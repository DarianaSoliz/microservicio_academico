import httpx
from typing import List, Dict, Any
import os


class MicroserviceClient:
    def __init__(self):
        # Dentro de Docker, 'host.docker.internal' resuelve al host. Permite que el contenedor
        # alcance servicios que el desarrollador esté ejecutando en su máquina local.
        self.microservicio_inscripcion_url = os.getenv(
            "MICROSERVICIO_INSCRIPCION_URL", "http://host.docker.internal:8003"
        )
        self.microservicio_estudiantil_url = os.getenv(
            "MICROSERVICIO_ESTUDIANTIL_URL", "http://host.docker.internal:8002"
        )

    async def get_student_inscripciones(self, registro_academico: str) -> Any:
        """
        Obtener inscripciones del estudiante
        """
        try:
            async with httpx.AsyncClient() as client:
                url = f"{self.microservicio_inscripcion_url}/api/v1/inscripciones/estudiante/{registro_academico}"
                response = await client.get(url)
                response.raise_for_status()
                data = response.json()
                # Debug: print raw shape to logs for troubleshooting
                print(
                    f"DEBUG: raw inscripciones response for {registro_academico}: {type(data)}"
                )
                # Normalize possible shapes: if the microservice returns a dict with 'inscripciones', keep it;
                # if it returns a list, wrap it.
                if isinstance(data, dict) and "inscripciones" in data:
                    return data
                if isinstance(data, list):
                    return {"inscripciones": data}
                # Unknown shape -> return as-is inside 'inscripciones' if possible
                return {"inscripciones": data}
        except httpx.HTTPError:
            return {"inscripciones": []}

    async def get_student_inscriptions(
        self, registro_academico: str, codigo_periodo: str, token: str
    ) -> List[Dict[str, Any]]:
        """
        Obtener inscripciones de un estudiante para un período específico
        """
        try:
            async with httpx.AsyncClient() as client:
                headers = {}
                if token:  # Solo agregar Authorization header si hay token
                    headers["Authorization"] = f"Bearer {token}"

                response = await client.get(
                    f"{self.microservicio_inscripcion_url}/inscripciones/estudiante/{registro_academico}/periodo/{codigo_periodo}",
                    headers=headers,
                )
                response.raise_for_status()
                return response.json()
        except httpx.HTTPError:
            return []

    async def get_student_info(
        self, registro_academico: str, token: str
    ) -> Dict[str, Any]:
        """
        Obtener información básica de un estudiante
        """
        try:
            async with httpx.AsyncClient() as client:
                headers = {}
                if token:  # Solo agregar Authorization header si hay token
                    headers["Authorization"] = f"Bearer {token}"

                response = await client.get(
                    f"{self.microservicio_estudiantil_url}/estudiantes/{registro_academico}",
                    headers=headers,
                )
                response.raise_for_status()
                return response.json()
        except httpx.HTTPError:
            return {}

    async def check_student_blocks(
        self, registro_academico: str, token: str
    ) -> List[Dict[str, Any]]:
        """
        Verificar bloqueos de un estudiante
        """
        try:
            async with httpx.AsyncClient() as client:
                headers = {}
                if token:  # Solo agregar Authorization header si hay token
                    headers["Authorization"] = f"Bearer {token}"

                response = await client.get(
                    f"{self.microservicio_estudiantil_url}/estudiantes/{registro_academico}/bloqueos",
                    headers=headers,
                )
                response.raise_for_status()
                return response.json()
        except httpx.HTTPError:
            return []

    async def get_student_academic_history(
        self, registro_academico: str, token: str
    ) -> List[Dict[str, Any]]:
        """
        Obtener historial académico de un estudiante (materias aprobadas)
        """
        try:
            async with httpx.AsyncClient() as client:
                url = f"http://host.docker.internal:8003/api/v1/historial/estudiante/{registro_academico}"
                response = await client.get(url)
                response.raise_for_status()
                return response.json()
        except httpx.HTTPError:
            return []

    async def get_student_historial(
        self, registro_academico: str, codigo_periodo: str
    ) -> Any:
        """
        Obtener historial académico del estudiante para un periodo específico
        """
        try:
            async with httpx.AsyncClient() as client:
                url = f"http://localhost:8003/api/v1/historial/estudiante/{registro_academico}?codigo_periodo={codigo_periodo}"
                response = await client.get(url)
                response.raise_for_status()
                return response.json()
        except httpx.HTTPError:
            return {"detail": "No se pudo obtener el historial académico"}

    async def get_student_pagos(self, registro_academico: str) -> Any:
        """
        Obtener pagos del estudiante
        """
        try:
            async with httpx.AsyncClient() as client:
                url = f"http://localhost:8000/pagos/estudiante/{registro_academico}"
                response = await client.get(url)
                response.raise_for_status()
                return response.json()
        except httpx.HTTPError:
            return {"detail": "No se pudo obtener los pagos"}

    async def get_student_bloqueos(self, registro_academico: str) -> Any:
        """
        Obtener bloqueos del estudiante
        """
        try:
            async with httpx.AsyncClient() as client:
                url = f"http://localhost:8000/bloqueos/estudiante/{registro_academico}"
                response = await client.get(url)
                response.raise_for_status()
                return response.json()
        except httpx.HTTPError:
            return {"detail": "No se pudo obtener los bloqueos"}
