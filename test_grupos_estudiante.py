#!/usr/bin/env python3
"""
Script de ejemplo para probar el endpoint de grupos disponibles por estudiante.
"""

import asyncio
import httpx
import json
from typing import Dict, Any

# Configuración
MICROSERVICIO_ACADEMICO_URL = "http://localhost:8001"
REGISTRO_ACADEMICO = "2020123456"
CODIGO_PERIODO = "2024-2"

async def test_grupos_disponibles():
    """
    Prueba el endpoint de grupos disponibles para un estudiante.
    """
    url = f"{MICROSERVICIO_ACADEMICO_URL}/grupos/estudiante/{REGISTRO_ACADEMICO}/disponibles"
    params = {"codigo_periodo": CODIGO_PERIODO}
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, params=params)
            
            print(f"Status Code: {response.status_code}")
            print(f"URL: {response.url}")
            print("-" * 50)
            
            if response.status_code == 200:
                data = response.json()
                print_resultado(data)
            else:
                print(f"Error: {response.text}")
                
    except Exception as e:
        print(f"Error en la consulta: {str(e)}")

def print_resultado(data: Dict[str, Any]):
    """
    Imprime el resultado de manera legible.
    """
    estudiante = data.get("estudiante", {})
    print(f"🎓 ESTUDIANTE: {estudiante.get('nombre')} {estudiante.get('apellido')}")
    print(f"   Registro: {estudiante.get('registro_academico')}")
    print(f"   Carrera: {estudiante.get('codigo_carrera')}")
    print(f"   Estado: {estudiante.get('estado_academico')}")
    print()
    
    periodo = data.get("periodo")
    print(f"📅 PERÍODO: {periodo}")
    print()
    
    materias_inscritas = data.get("materias_inscritas_actual", [])
    print(f"📚 MATERIAS INSCRITAS ACTUALMENTE ({len(materias_inscritas)}):")
    for materia in materias_inscritas:
        print(f"   • {materia}")
    print()
    
    materias_aprobadas = data.get("materias_aprobadas", [])
    print(f"✅ MATERIAS APROBADAS ({len(materias_aprobadas)}):")
    for materia in materias_aprobadas:
        print(f"   • {materia}")
    print()
    
    total_grupos = data.get("total_grupos_disponibles", 0)
    grupos_disponibles = data.get("grupos_con_prerequisitos_cumplidos", 0)
    
    print(f"📋 RESUMEN DE GRUPOS:")
    print(f"   Total grupos: {total_grupos}")
    print(f"   Grupos disponibles (con prerequisitos): {grupos_disponibles}")
    print()
    
    grupos = data.get("grupos_disponibles", [])
    
    if not grupos:
        print("❌ No hay grupos disponibles para inscripción")
        return
    
    print("🏫 GRUPOS DISPONIBLES:")
    print("=" * 80)
    
    for i, grupo in enumerate(grupos, 1):
        puede_inscribir = grupo.get("puede_inscribir", False)
        icono = "✅" if puede_inscribir else "⚠️"
        
        print(f"{icono} {i}. {grupo.get('nombre_materia')} ({grupo.get('sigla_materia')})")
        print(f"     Código Grupo: {grupo.get('codigo_grupo')}")
        print(f"     Créditos: {grupo.get('creditos')}")
        print(f"     Electiva: {'Sí' if grupo.get('es_electiva') else 'No'}")
        print(f"     Cupos Disponibles: {grupo.get('cupos_disponibles')}")
        
        docente = grupo.get("docente", {})
        print(f"     Docente: {docente.get('nombre', 'N/A')}")
        
        aula = grupo.get("aula", {})
        print(f"     Aula: {aula.get('descripcion', 'N/A')} - {aula.get('ubicacion', 'N/A')}")
        print(f"     Capacidad: {aula.get('capacidad', 0)} estudiantes")
        
        horario = grupo.get("horario", {})
        dias = ", ".join(horario.get('dias', []))
        print(f"     Horario: {dias} {horario.get('hora_inicio', 'N/A')}-{horario.get('hora_fin', 'N/A')}")
        
        prerequisitos = grupo.get("prerequisitos_faltantes", [])
        if prerequisitos:
            print(f"     ⚠️  Prerequisitos faltantes:")
            for prereq in prerequisitos:
                print(f"        • {prereq.get('nombre')} ({prereq.get('sigla')})")
        
        print(f"     Estado: {'PUEDE INSCRIBIR' if puede_inscribir else 'NO PUEDE INSCRIBIR'}")
        print("-" * 80)

def test_con_curl():
    """
    Muestra el comando curl equivalente para probar la API.
    """
    print("🔧 COMANDO CURL EQUIVALENTE:")
    print(f"""
curl -X GET "{MICROSERVICIO_ACADEMICO_URL}/grupos/estudiante/{REGISTRO_ACADEMICO}/disponibles?codigo_periodo={CODIGO_PERIODO}" \\
     -H "Content-Type: application/json"
    """)

async def main():
    """
    Función principal.
    """
    print("🚀 PROBANDO ENDPOINT DE GRUPOS DISPONIBLES POR ESTUDIANTE")
    print("=" * 60)
    print("ℹ️  Este endpoint no requiere autenticación")
    print()
    test_con_curl()
    print()
    
    await test_grupos_disponibles()

if __name__ == "__main__":
    asyncio.run(main())