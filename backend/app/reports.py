#!/usr/bin/env python3
"""
Módulo de reportes para el sistema de veterinaria
"""

from sqlalchemy.orm import Session
from sqlalchemy import func, and_, or_
from datetime import datetime, date, timedelta
from typing import List, Dict, Any
from . import models, crud

class ReportGenerator:
    """Generador de reportes para el sistema de veterinaria"""
    
    def __init__(self, db: Session):
        self.db = db
    
    # ========================================
    # REPORTES DE MASCOTAS
    # ========================================
    
    def reporte_mascotas_por_especie(self) -> Dict[str, Any]:
        """Genera reporte de mascotas por especie"""
        try:
            # Contar mascotas por especie
            especies_count = self.db.query(
                models.Mascota.especie,
                func.count(models.Mascota.id).label('total')
            ).group_by(models.Mascota.especie).all()
            
            # Contar mascotas adoptadas vs no adoptadas
            adoptadas_count = self.db.query(
                models.Mascota.adoptado,
                func.count(models.Mascota.id).label('total')
            ).group_by(models.Mascota.adoptado).all()
            
            # Contar mascotas por género
            genero_count = self.db.query(
                models.Mascota.genero,
                func.count(models.Mascota.id).label('total')
            ).group_by(models.Mascota.genero).all()
            
            # Estadísticas de vacunación y esterilización
            vacunadas = self.db.query(func.count(models.Mascota.id)).filter(models.Mascota.vacunado == True).scalar()
            esterilizadas = self.db.query(func.count(models.Mascota.id)).filter(models.Mascota.esterilizado == True).scalar()
            total_mascotas = self.db.query(func.count(models.Mascota.id)).scalar()
            
            return {
                "tipo": "reporte_mascotas_por_especie",
                "fecha_generacion": datetime.now().isoformat(),
                "total_mascotas": total_mascotas,
                "por_especie": [{"especie": e.especie, "total": e.total} for e in especies_count],
                "por_adopcion": [{"adoptado": a.adoptado, "total": a.total} for a in adoptadas_count],
                "por_genero": [{"genero": g.genero, "total": g.total} for g in genero_count],
                "estadisticas": {
                    "vacunadas": vacunadas,
                    "esterilizadas": esterilizadas,
                    "porcentaje_vacunadas": round((vacunadas / total_mascotas * 100), 2) if total_mascotas > 0 else 0,
                    "porcentaje_esterilizadas": round((esterilizadas / total_mascotas * 100), 2) if total_mascotas > 0 else 0
                }
            }
        except Exception as e:
            return {"error": f"Error generando reporte: {str(e)}"}
    
    def reporte_mascotas_disponibles(self) -> Dict[str, Any]:
        """Genera reporte de mascotas disponibles para adopción"""
        try:
            mascotas_disponibles = self.db.query(models.Mascota).filter(
                models.Mascota.adoptado == False
            ).all()
            
            return {
                "tipo": "reporte_mascotas_disponibles",
                "fecha_generacion": datetime.now().isoformat(),
                "total_disponibles": len(mascotas_disponibles),
                "mascotas": [
                    {
                        "id": m.id,
                        "nombre": m.nombre,
                        "especie": m.especie,
                        "raza": m.raza,
                        "edad": m.edad,
                        "genero": m.genero,
                        "estado_salud": m.estado_salud,
                        "vacunado": m.vacunado,
                        "esterilizado": m.esterilizado
                    } for m in mascotas_disponibles
                ]
            }
        except Exception as e:
            return {"error": f"Error generando reporte: {str(e)}"}
    
    # ========================================
    # REPORTES DE ADOPCIONES
    # ========================================
    
    def reporte_adopciones_por_estado(self) -> Dict[str, Any]:
        """Genera reporte de adopciones por estado"""
        try:
            # Contar adopciones por estado
            adopciones_por_estado = self.db.query(
                models.Adopcion.estado,
                func.count(models.Adopcion.id).label('total')
            ).group_by(models.Adopcion.estado).all()
            
            # Adopciones por mes (últimos 12 meses)
            fecha_limite = datetime.now() - timedelta(days=365)
            adopciones_por_mes = self.db.query(
                func.date_trunc('month', models.Adopcion.fecha_adopcion).label('mes'),
                func.count(models.Adopcion.id).label('total')
            ).filter(
                models.Adopcion.fecha_adopcion >= fecha_limite
            ).group_by(
                func.date_trunc('month', models.Adopcion.fecha_adopcion)
            ).order_by(
                func.date_trunc('month', models.Adopcion.fecha_adopcion)
            ).all()
            
            total_adopciones = self.db.query(func.count(models.Adopcion.id)).scalar()
            
            return {
                "tipo": "reporte_adopciones_por_estado",
                "fecha_generacion": datetime.now().isoformat(),
                "total_adopciones": total_adopciones,
                "por_estado": [{"estado": a.estado, "total": a.total} for a in adopciones_por_estado],
                "por_mes": [{"mes": str(a.mes), "total": a.total} for a in adopciones_por_mes]
            }
        except Exception as e:
            return {"error": f"Error generando reporte: {str(e)}"}
    
    # ========================================
    # REPORTES DE CONSULTAS
    # ========================================
    
    def reporte_consultas_por_estado(self) -> Dict[str, Any]:
        """Genera reporte de consultas por estado"""
        try:
            # Contar consultas por estado
            consultas_por_estado = self.db.query(
                models.Consulta.estado,
                func.count(models.Consulta.id).label('total')
            ).group_by(models.Consulta.estado).all()
            
            # Consultas por veterinario
            consultas_por_veterinario = self.db.query(
                models.Veterinario.nombre,
                func.count(models.Consulta.id).label('total')
            ).join(models.Consulta).group_by(models.Veterinario.nombre).all()
            
            # Consultas por mes (últimos 12 meses)
            fecha_limite = datetime.now() - timedelta(days=365)
            consultas_por_mes = self.db.query(
                func.date_trunc('month', models.Consulta.fecha).label('mes'),
                func.count(models.Consulta.id).label('total')
            ).filter(
                models.Consulta.fecha >= fecha_limite
            ).group_by(
                func.date_trunc('month', models.Consulta.fecha)
            ).order_by(
                func.date_trunc('month', models.Consulta.fecha)
            ).all()
            
            total_consultas = self.db.query(func.count(models.Consulta.id)).scalar()
            
            return {
                "tipo": "reporte_consultas_por_estado",
                "fecha_generacion": datetime.now().isoformat(),
                "total_consultas": total_consultas,
                "por_estado": [{"estado": c.estado, "total": c.total} for c in consultas_por_estado],
                "por_veterinario": [{"veterinario": c.nombre, "total": c.total} for c in consultas_por_veterinario],
                "por_mes": [{"mes": str(c.mes), "total": c.total} for c in consultas_por_mes]
            }
        except Exception as e:
            return {"error": f"Error generando reporte: {str(e)}"}
    
    # ========================================
    # REPORTES DE PRODUCTOS
    # ========================================
    
    def reporte_productos_por_categoria(self) -> Dict[str, Any]:
        """Genera reporte de productos por categoría"""
        try:
            # Contar productos por categoría
            productos_por_categoria = self.db.query(
                models.Producto.categoria,
                func.count(models.Producto.id).label('total'),
                func.avg(models.Producto.precio).label('precio_promedio'),
                func.sum(models.Producto.stock).label('stock_total')
            ).group_by(models.Producto.categoria).all()
            
            # Productos con bajo stock (menos de 10 unidades)
            productos_bajo_stock = self.db.query(models.Producto).filter(
                models.Producto.stock < 10
            ).all()
            
            # Productos más caros (top 5)
            productos_caros = self.db.query(models.Producto).order_by(
                models.Producto.precio.desc()
            ).limit(5).all()
            
            total_productos = self.db.query(func.count(models.Producto.id)).scalar()
            valor_total_inventario = self.db.query(
                func.sum(models.Producto.precio * models.Producto.stock)
            ).scalar() or 0
            
            return {
                "tipo": "reporte_productos_por_categoria",
                "fecha_generacion": datetime.now().isoformat(),
                "total_productos": total_productos,
                "valor_total_inventario": float(valor_total_inventario),
                "por_categoria": [
                    {
                        "categoria": p.categoria,
                        "total": p.total,
                        "precio_promedio": float(p.precio_promedio) if p.precio_promedio else 0,
                        "stock_total": p.stock_total
                    } for p in productos_por_categoria
                ],
                "productos_bajo_stock": [
                    {
                        "id": p.id,
                        "nombre": p.nombre,
                        "categoria": p.categoria,
                        "stock": p.stock,
                        "precio": float(p.precio)
                    } for p in productos_bajo_stock
                ],
                "productos_mas_caros": [
                    {
                        "id": p.id,
                        "nombre": p.nombre,
                        "categoria": p.categoria,
                        "precio": float(p.precio),
                        "stock": p.stock
                    } for p in productos_caros
                ]
            }
        except Exception as e:
            return {"error": f"Error generando reporte: {str(e)}"}
    
    # ========================================
    # REPORTES DE USUARIOS
    # ========================================
    
    def reporte_usuarios_activos(self) -> Dict[str, Any]:
        """Genera reporte de usuarios activos"""
        try:
            # Usuarios con más adopciones
            usuarios_adopciones = self.db.query(
                models.Usuario.nombre,
                models.Usuario.apellido,
                func.count(models.Adopcion.id).label('total_adopciones')
            ).join(models.Adopcion).group_by(
                models.Usuario.id, models.Usuario.nombre, models.Usuario.apellido
            ).order_by(
                func.count(models.Adopcion.id).desc()
            ).limit(10).all()
            
            # Usuarios con más consultas
            usuarios_consultas = self.db.query(
                models.Usuario.nombre,
                models.Usuario.apellido,
                func.count(models.Consulta.id).label('total_consultas')
            ).join(models.Consulta).group_by(
                models.Usuario.id, models.Usuario.nombre, models.Usuario.apellido
            ).order_by(
                func.count(models.Consulta.id).desc()
            ).limit(10).all()
            
            total_usuarios = self.db.query(func.count(models.Usuario.id)).scalar()
            
            return {
                "tipo": "reporte_usuarios_activos",
                "fecha_generacion": datetime.now().isoformat(),
                "total_usuarios": total_usuarios,
                "top_adopciones": [
                    {
                        "nombre": f"{u.nombre} {u.apellido}",
                        "total_adopciones": u.total_adopciones
                    } for u in usuarios_adopciones
                ],
                "top_consultas": [
                    {
                        "nombre": f"{u.nombre} {u.apellido}",
                        "total_consultas": u.total_consultas
                    } for u in usuarios_consultas
                ]
            }
        except Exception as e:
            return {"error": f"Error generando reporte: {str(e)}"}
    
    # ========================================
    # REPORTES DE VETERINARIOS
    # ========================================
    
    def reporte_veterinarios_actividad(self) -> Dict[str, Any]:
        """Genera reporte de actividad de veterinarios"""
        try:
            # Veterinarios con más consultas
            veterinarios_consultas = self.db.query(
                models.Veterinario.nombre,
                models.Veterinario.especialidad,
                func.count(models.Consulta.id).label('total_consultas')
            ).join(models.Consulta).group_by(
                models.Veterinario.id, models.Veterinario.nombre, models.Veterinario.especialidad
            ).order_by(
                func.count(models.Consulta.id).desc()
            ).all()
            
            # Consultas por especialidad
            consultas_por_especialidad = self.db.query(
                models.Veterinario.especialidad,
                func.count(models.Consulta.id).label('total')
            ).join(models.Consulta).group_by(models.Veterinario.especialidad).all()
            
            total_veterinarios = self.db.query(func.count(models.Veterinario.id)).scalar()
            
            return {
                "tipo": "reporte_veterinarios_actividad",
                "fecha_generacion": datetime.now().isoformat(),
                "total_veterinarios": total_veterinarios,
                "top_veterinarios": [
                    {
                        "nombre": v.nombre,
                        "especialidad": v.especialidad,
                        "total_consultas": v.total_consultas
                    } for v in veterinarios_consultas
                ],
                "por_especialidad": [
                    {
                        "especialidad": c.especialidad,
                        "total_consultas": c.total
                    } for c in consultas_por_especialidad
                ]
            }
        except Exception as e:
            return {"error": f"Error generando reporte: {str(e)}"}
    
    # ========================================
    # REPORTE GENERAL DEL SISTEMA
    # ========================================
    
    def reporte_general_sistema(self) -> Dict[str, Any]:
        """Genera reporte general del sistema"""
        try:
            # Contar totales de cada entidad
            totales = {
                "mascotas": self.db.query(func.count(models.Mascota.id)).scalar(),
                "usuarios": self.db.query(func.count(models.Usuario.id)).scalar(),
                "veterinarios": self.db.query(func.count(models.Veterinario.id)).scalar(),
                "veterinarias": self.db.query(func.count(models.Veterinaria.id)).scalar(),
                "productos": self.db.query(func.count(models.Producto.id)).scalar(),
                "adopciones": self.db.query(func.count(models.Adopcion.id)).scalar(),
                "consultas": self.db.query(func.count(models.Consulta.id)).scalar()
            }
            
            # Estadísticas de adopciones
            adopciones_completadas = self.db.query(func.count(models.Adopcion.id)).filter(
                models.Adopcion.estado == "completada"
            ).scalar()
            
            # Estadísticas de consultas
            consultas_completadas = self.db.query(func.count(models.Consulta.id)).filter(
                models.Consulta.estado == "completada"
            ).scalar()
            
            # Valor del inventario
            valor_inventario = self.db.query(
                func.sum(models.Producto.precio * models.Producto.stock)
            ).scalar() or 0
            
            return {
                "tipo": "reporte_general_sistema",
                "fecha_generacion": datetime.now().isoformat(),
                "totales_entidades": totales,
                "estadisticas": {
                    "adopciones_completadas": adopciones_completadas,
                    "consultas_completadas": consultas_completadas,
                    "valor_total_inventario": float(valor_inventario),
                    "porcentaje_adopciones": round((adopciones_completadas / totales["adopciones"] * 100), 2) if totales["adopciones"] > 0 else 0,
                    "porcentaje_consultas": round((consultas_completadas / totales["consultas"] * 100), 2) if totales["consultas"] > 0 else 0
                }
            }
        except Exception as e:
            return {"error": f"Error generando reporte: {str(e)}"}

def generar_reporte(tipo_reporte: str, db: Session) -> Dict[str, Any]:
    """Función principal para generar reportes"""
    try:
        report_generator = ReportGenerator(db)
        
        if tipo_reporte == "mascotas_especie":
            return report_generator.reporte_mascotas_por_especie()
        elif tipo_reporte == "mascotas_disponibles":
            return report_generator.reporte_mascotas_disponibles()
        elif tipo_reporte == "adopciones_estado":
            return report_generator.reporte_adopciones_por_estado()
        elif tipo_reporte == "consultas_estado":
            return report_generator.reporte_consultas_por_estado()
        elif tipo_reporte == "productos_categoria":
            return report_generator.reporte_productos_por_categoria()
        elif tipo_reporte == "usuarios_activos":
            return report_generator.reporte_usuarios_activos()
        elif tipo_reporte == "veterinarios_actividad":
            return report_generator.reporte_veterinarios_actividad()
        elif tipo_reporte == "general_sistema":
            return report_generator.reporte_general_sistema()
        else:
            return {"error": f"Tipo de reporte '{tipo_reporte}' no válido"}
            
    except Exception as e:
        return {"error": f"Error generando reporte: {str(e)}"}
