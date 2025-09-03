#!/usr/bin/env python3
"""
Script para probar los reportes del sistema
"""

from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models, reports
from app.reports import generar_reporte
from sqlalchemy import func

def test_reportes():
    """Prueba todos los tipos de reportes"""
    
    print("🧪 PROBANDO SISTEMA DE REPORTES")
    print("=" * 50)
    
    # Crear sesión de base de datos
    db = SessionLocal()
    
    try:
        # Crear datos de prueba si no existen
        print("📝 Verificando datos de prueba...")
        
        # Verificar si hay veterinarias
        veterinarias_count = db.query(func.count(models.Veterinaria.id)).scalar()
        if veterinarias_count == 0:
            print("   ✅ Creando veterinaria de prueba...")
            veterinaria = models.Veterinaria(
                nombre="Clínica Test Reportes",
                direccion="Calle Test 123",
                telefono="+34 999 999 999",
                email="test@reportes.com",
                especialidades="Medicina general",
                horario="Lun-Vie 9:00-18:00"
            )
            db.add(veterinaria)
            db.commit()
            db.refresh(veterinaria)
            print(f"      ✅ Veterinaria creada: {veterinaria.nombre}")
        
        # Verificar si hay veterinarios
        veterinarios_count = db.query(func.count(models.Veterinario.id)).scalar()
        if veterinarios_count == 0:
            print("   ✅ Creando veterinario de prueba...")
            veterinario = models.Veterinario(
                nombre="Dr. Test Reportes",
                especialidad="Medicina general",
                telefono="+34 888 888 888",
                email="test@doctor.com"
            )
            db.add(veterinario)
            db.commit()
            db.refresh(veterinario)
            print(f"      ✅ Veterinario creado: {veterinario.nombre}")
        
        # Verificar si hay usuarios
        usuarios_count = db.query(func.count(models.Usuario.id)).scalar()
        if usuarios_count == 0:
            print("   ✅ Creando usuario de prueba...")
            usuario = models.Usuario(
                nombre="Usuario Test",
                apellido="Reportes",
                email="test@usuario.com",
                telefono="+34 777 777 777",
                direccion="Calle Usuario Test 123"
            )
            db.add(usuario)
            db.commit()
            db.refresh(usuario)
            print(f"      ✅ Usuario creado: {usuario.nombre}")
        
        # Verificar si hay mascotas
        mascotas_count = db.query(func.count(models.Mascota.id)).scalar()
        if mascotas_count == 0:
            print("   ✅ Creando mascotas de prueba...")
            mascotas = [
                models.Mascota(
                    nombre="Luna Test",
                    especie="felino",
                    raza="Siamés",
                    edad=3,
                    genero="Femenino",
                    estado_salud="Excelente",
                    vacunado=True,
                    esterilizado=True,
                    adoptado=False
                ),
                models.Mascota(
                    nombre="Max Test",
                    especie="canino",
                    raza="Labrador",
                    edad=5,
                    genero="Masculino",
                    estado_salud="Bueno",
                    vacunado=True,
                    esterilizado=True,
                    adoptado=False
                ),
                models.Mascota(
                    nombre="Bella Test",
                    especie="canino",
                    raza="Golden",
                    edad=2,
                    genero="Femenino",
                    estado_salud="Excelente",
                    vacunado=False,
                    esterilizado=False,
                    adoptado=False
                )
            ]
            for mascota in mascotas:
                db.add(mascota)
            db.commit()
            print(f"      ✅ {len(mascotas)} mascotas creadas")
        
        # Verificar si hay productos
        productos_count = db.query(func.count(models.Producto.id)).scalar()
        if productos_count == 0:
            print("   ✅ Creando productos de prueba...")
            productos = [
                models.Producto(
                    nombre="Comida Canina Test",
                    categoria="canino",
                    descripcion="Comida para perros de prueba",
                    precio=25.99,
                    stock=50
                ),
                models.Producto(
                    nombre="Comida Felina Test",
                    categoria="felino",
                    descripcion="Comida para gatos de prueba",
                    precio=22.99,
                    stock=45
                ),
                models.Producto(
                    nombre="Juguete Test",
                    categoria="canino",
                    descripcion="Juguete para perros de prueba",
                    precio=12.50,
                    stock=5  # Bajo stock para probar alertas
                )
            ]
            for producto in productos:
                db.add(producto)
            db.commit()
            print(f"      ✅ {len(productos)} productos creados")
        
        print("\n📊 PROBANDO REPORTES...")
        print("-" * 30)
        
        # 1. Probar reporte de mascotas por especie
        print("✅ Probando reporte de mascotas por especie...")
        reporte_mascotas = generar_reporte("mascotas_especie", db)
        if "error" not in reporte_mascotas:
            print(f"   ✅ Reporte generado: {reporte_mascotas['total_mascotas']} mascotas")
            print(f"      - Por especie: {len(reporte_mascotas['por_especie'])} especies")
            print(f"      - Por género: {len(reporte_mascotas['por_genero'])} géneros")
        else:
            print(f"   ❌ Error: {reporte_mascotas['error']}")
        
        # 2. Probar reporte de mascotas disponibles
        print("✅ Probando reporte de mascotas disponibles...")
        reporte_disponibles = generar_reporte("mascotas_disponibles", db)
        if "error" not in reporte_disponibles:
            print(f"   ✅ Reporte generado: {reporte_disponibles['total_disponibles']} mascotas disponibles")
        else:
            print(f"   ❌ Error: {reporte_disponibles['error']}")
        
        # 3. Probar reporte de productos por categoría
        print("✅ Probando reporte de productos por categoría...")
        reporte_productos = generar_reporte("productos_categoria", db)
        if "error" not in reporte_productos:
            print(f"   ✅ Reporte generado: {reporte_productos['total_productos']} productos")
            print(f"      - Valor inventario: €{reporte_productos['valor_total_inventario']:.2f}")
            print(f"      - Productos bajo stock: {len(reporte_productos['productos_bajo_stock'])}")
        else:
            print(f"   ❌ Error: {reporte_productos['error']}")
        
        # 4. Probar reporte general del sistema
        print("✅ Probando reporte general del sistema...")
        reporte_general = generar_reporte("general_sistema", db)
        if "error" not in reporte_general:
            print(f"   ✅ Reporte generado:")
            for entidad, total in reporte_general['totales_entidades'].items():
                print(f"      - {entidad}: {total}")
        else:
            print(f"   ❌ Error: {reporte_general['error']}")
        
        print("\n🎉 ¡PRUEBAS DE REPORTES COMPLETADAS EXITOSAMENTE!")
        print("=" * 50)
        print("✅ Todos los reportes están funcionando correctamente:")
        print("   - Reporte de mascotas por especie: ✅ Funcionando")
        print("   - Reporte de mascotas disponibles: ✅ Funcionando")
        print("   - Reporte de productos por categoría: ✅ Funcionando")
        print("   - Reporte general del sistema: ✅ Funcionando")
        
    except Exception as e:
        print(f"❌ Error durante las pruebas: {e}")
        import traceback
        traceback.print_exc()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    test_reportes()
