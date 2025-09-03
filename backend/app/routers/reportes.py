from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import reports, database
from typing import Dict, Any

router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/reportes/mascotas/especie", response_model=Dict[str, Any])
def reporte_mascotas_por_especie(db: Session = Depends(get_db)):
    """Genera reporte de mascotas por especie"""
    reporte = reports.generar_reporte("mascotas_especie", db)
    if "error" in reporte:
        raise HTTPException(status_code=500, detail=reporte["error"])
    return reporte

@router.get("/reportes/mascotas/disponibles", response_model=Dict[str, Any])
def reporte_mascotas_disponibles(db: Session = Depends(get_db)):
    """Genera reporte de mascotas disponibles para adopción"""
    reporte = reports.generar_reporte("mascotas_disponibles", db)
    if "error" in reporte:
        raise HTTPException(status_code=500, detail=reporte["error"])
    return reporte

@router.get("/reportes/adopciones/estado", response_model=Dict[str, Any])
def reporte_adopciones_por_estado(db: Session = Depends(get_db)):
    """Genera reporte de adopciones por estado"""
    reporte = reports.generar_reporte("adopciones_estado", db)
    if "error" in reporte:
        raise HTTPException(status_code=500, detail=reporte["error"])
    return reporte

@router.get("/reportes/consultas/estado", response_model=Dict[str, Any])
def reporte_consultas_por_estado(db: Session = Depends(get_db)):
    """Genera reporte de consultas por estado"""
    reporte = reports.generar_reporte("consultas_estado", db)
    if "error" in reporte:
        raise HTTPException(status_code=500, detail=reporte["error"])
    return reporte

@router.get("/reportes/productos/categoria", response_model=Dict[str, Any])
def reporte_productos_por_categoria(db: Session = Depends(get_db)):
    """Genera reporte de productos por categoría"""
    reporte = reports.generar_reporte("productos_categoria", db)
    if "error" in reporte:
        raise HTTPException(status_code=500, detail=reporte["error"])
    return reporte

@router.get("/reportes/usuarios/activos", response_model=Dict[str, Any])
def reporte_usuarios_activos(db: Session = Depends(get_db)):
    """Genera reporte de usuarios activos"""
    reporte = reports.generar_reporte("usuarios_activos", db)
    if "error" in reporte:
        raise HTTPException(status_code=500, detail=reporte["error"])
    return reporte

@router.get("/reportes/veterinarios/actividad", response_model=Dict[str, Any])
def reporte_veterinarios_actividad(db: Session = Depends(get_db)):
    """Genera reporte de actividad de veterinarios"""
    reporte = reports.generar_reporte("veterinarios_actividad", db)
    if "error" in reporte:
        raise HTTPException(status_code=500, detail=reporte["error"])
    return reporte

@router.get("/reportes/sistema/general", response_model=Dict[str, Any])
def reporte_general_sistema(db: Session = Depends(get_db)):
    """Genera reporte general del sistema"""
    reporte = reports.generar_reporte("general_sistema", db)
    if "error" in reporte:
        raise HTTPException(status_code=500, detail=reporte["error"])
    return reporte

@router.get("/reportes/tipos", response_model=Dict[str, Any])
def obtener_tipos_reportes():
    """Retorna los tipos de reportes disponibles"""
    return {
        "tipos_disponibles": [
            {
                "id": "mascotas_especie",
                "nombre": "Mascotas por Especie",
                "descripcion": "Estadísticas de mascotas por especie, género y estado de adopción",
                "endpoint": "/reportes/mascotas/especie"
            },
            {
                "id": "mascotas_disponibles",
                "nombre": "Mascotas Disponibles",
                "descripcion": "Lista de mascotas disponibles para adopción",
                "endpoint": "/reportes/mascotas/disponibles"
            },
            {
                "id": "adopciones_estado",
                "nombre": "Adopciones por Estado",
                "descripcion": "Estadísticas de adopciones por estado y por mes",
                "endpoint": "/reportes/adopciones/estado"
            },
            {
                "id": "consultas_estado",
                "nombre": "Consultas por Estado",
                "descripcion": "Estadísticas de consultas por estado, veterinario y mes",
                "endpoint": "/reportes/consultas/estado"
            },
            {
                "id": "productos_categoria",
                "nombre": "Productos por Categoría",
                "descripcion": "Estadísticas de productos por categoría, stock y valor",
                "endpoint": "/reportes/productos/categoria"
            },
            {
                "id": "usuarios_activos",
                "nombre": "Usuarios Activos",
                "descripcion": "Top usuarios por adopciones y consultas",
                "endpoint": "/reportes/usuarios/activos"
            },
            {
                "id": "veterinarios_actividad",
                "nombre": "Veterinarios por Actividad",
                "descripcion": "Top veterinarios por consultas y especialidades",
                "endpoint": "/reportes/veterinarios/actividad"
            },
            {
                "id": "general_sistema",
                "nombre": "Reporte General del Sistema",
                "descripcion": "Resumen general de todas las entidades del sistema",
                "endpoint": "/reportes/sistema/general"
            }
        ]
    }
