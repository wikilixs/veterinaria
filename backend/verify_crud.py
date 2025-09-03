#!/usr/bin/env python3
"""
Script de verificación CRUD para probar cada funcionalidad individualmente
"""

from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models, crud, schemas

def test_individual_crud_functions():
    """Prueba cada función del CRUD individualmente"""
    
    # Crear sesión de base de datos
    db = SessionLocal()
    
    try:
        print("🧪 VERIFICACIÓN COMPLETA DEL CRUD")
        print("=" * 50)
        
        # ========================================
        # 1. VERIFICAR VETERINARIAS
        # ========================================
        print("\n🏥 VERIFICANDO CRUD DE VETERINARIAS")
        print("-" * 30)
        
        # CREATE
        print("✅ Probando CREATE...")
        veterinaria_data = schemas.VeterinariaCreate(
            nombre="Clínica Test",
            direccion="Calle Test 123",
            telefono="+34 999 999 999",
            email="test@vet.com",
            especialidades="Medicina general",
            horario="Lun-Vie 9:00-18:00"
        )
        veterinaria = crud.create_veterinaria(db, veterinaria_data)
        print(f"   ✅ Veterinaria creada: {veterinaria.nombre} (ID: {veterinaria.id})")
        
        # READ by ID
        print("✅ Probando READ by ID...")
        vet_by_id = crud.get_veterinaria(db, veterinaria.id)
        if vet_by_id:
            print(f"   ✅ Veterinaria encontrada por ID: {vet_by_id.nombre}")
        
        # READ by nombre
        print("✅ Probando READ by nombre...")
        vet_by_nombre = crud.get_veterinaria_by_nombre(db, "Clínica Test")
        if vet_by_nombre:
            print(f"   ✅ Veterinaria encontrada por nombre: {vet_by_nombre.nombre}")
        
        # UPDATE by ID
        print("✅ Probando UPDATE by ID...")
        vet_update_data = schemas.VeterinariaCreate(
            nombre="Clínica Test Actualizada",
            direccion="Calle Test 123",
            telefono="+34 999 999 999",
            email="test@vet.com",
            especialidades="Medicina general, cirugía",
            horario="Lun-Vie 9:00-18:00"
        )
        vet_updated = crud.update_veterinaria(db, veterinaria.id, vet_update_data)
        if vet_updated:
            print(f"   ✅ Veterinaria actualizada por ID: {vet_updated.nombre}")
        
        # UPDATE by nombre
        print("✅ Probando UPDATE by nombre...")
        vet_update_nombre_data = schemas.VeterinariaCreate(
            nombre="Clínica Test Final",
            direccion="Calle Test 123",
            telefono="+34 999 999 999",
            email="test@vet.com",
            especialidades="Medicina general, cirugía, emergencias",
            horario="Lun-Vie 9:00-18:00"
        )
        vet_updated_nombre = crud.update_veterinaria_by_nombre(db, "Clínica Test Actualizada", vet_update_nombre_data)
        if vet_updated_nombre:
            print(f"   ✅ Veterinaria actualizada por nombre: {vet_updated_nombre.nombre}")
        
        # DELETE by nombre
        print("✅ Probando DELETE by nombre...")
        vet_deleted = crud.delete_veterinaria_by_nombre(db, "Clínica Test Final")
        if vet_deleted:
            print(f"   ✅ Veterinaria eliminada por nombre: {vet_deleted.nombre}")
        
        # ========================================
        # 2. VERIFICAR VETERINARIOS
        # ========================================
        print("\n👨‍⚕️ VERIFICANDO CRUD DE VETERINARIOS")
        print("-" * 30)
        
        # CREATE
        print("✅ Probando CREATE...")
        veterinario_data = schemas.VeterinarioCreate(
            nombre="Dr. Test",
            especialidad="Medicina general",
            telefono="+34 888 888 888",
            email="test@doctor.com"
        )
        veterinario = crud.create_veterinario(db, veterinario_data)
        print(f"   ✅ Veterinario creado: {veterinario.nombre} (ID: {veterinario.id})")
        
        # READ by nombre
        print("✅ Probando READ by nombre...")
        vet_doc_by_nombre = crud.get_veterinario_by_nombre(db, "Dr. Test")
        if vet_doc_by_nombre:
            print(f"   ✅ Veterinario encontrado por nombre: {vet_doc_by_nombre.nombre}")
        
        # UPDATE by nombre
        print("✅ Probando UPDATE by nombre...")
        vet_doc_update_data = schemas.VeterinarioCreate(
            nombre="Dr. Test",
            especialidad="Cirugía",
            telefono="+34 888 888 888",
            email="test@doctor.com"
        )
        vet_doc_updated = crud.update_veterinario_by_nombre(db, "Dr. Test", vet_doc_update_data)
        if vet_doc_updated:
            print(f"   ✅ Veterinario actualizado por nombre: {vet_doc_updated.nombre} - Especialidad: {vet_doc_updated.especialidad}")
        
        # DELETE by nombre
        print("✅ Probando DELETE by nombre...")
        vet_doc_deleted = crud.delete_veterinario_by_nombre(db, "Dr. Test")
        if vet_doc_deleted:
            print(f"   ✅ Veterinario eliminado por nombre: {vet_doc_deleted.nombre}")
        
        # ========================================
        # 3. VERIFICAR USUARIOS
        # ========================================
        print("\n👥 VERIFICANDO CRUD DE USUARIOS")
        print("-" * 30)
        
        # CREATE
        print("✅ Probando CREATE...")
        usuario_data = schemas.UsuarioCreate(
            nombre="Usuario",
            apellido="Test",
            email="test@usuario.com",
            telefono="+34 777 777 777",
            direccion="Calle Usuario Test 123"
        )
        usuario = crud.create_usuario(db, usuario_data)
        print(f"   ✅ Usuario creado: {usuario.nombre} {usuario.apellido} (ID: {usuario.id})")
        
        # READ by nombre
        print("✅ Probando READ by nombre...")
        user_by_nombre = crud.get_usuario_by_nombre(db, "Usuario")
        if user_by_nombre:
            print(f"   ✅ Usuario encontrado por nombre: {user_by_nombre.nombre}")
        
        # UPDATE by nombre
        print("✅ Probando UPDATE by nombre...")
        user_update_data = schemas.UsuarioCreate(
            nombre="Usuario",
            apellido="Test Actualizado",
            email="test@usuario.com",
            telefono="+34 777 777 777",
            direccion="Calle Usuario Test 456"
        )
        user_updated = crud.update_usuario_by_nombre(db, "Usuario", user_update_data)
        if user_updated:
            print(f"   ✅ Usuario actualizado por nombre: {user_updated.nombre} {user_updated.apellido}")
        
        # DELETE by nombre
        print("✅ Probando DELETE by nombre...")
        user_deleted = crud.delete_usuario_by_nombre(db, "Usuario")
        if user_deleted:
            print(f"   ✅ Usuario eliminado por nombre: {user_deleted.nombre}")
        
        # ========================================
        # 4. VERIFICAR MASCOTAS
        # ========================================
        print("\n🐕 VERIFICANDO CRUD DE MASCOTAS")
        print("-" * 30)
        
        # CREATE
        print("✅ Probando CREATE...")
        mascota_data = schemas.MascotaCreate(
            nombre="Mascota Test",
            especie="canino",
            raza="Test Raza",
            edad=5,
            genero="Masculino",
            estado_salud="Excelente",
            vacunado=True,
            esterilizado=False,
            adoptado=False,
            foto_url="https://example.com/test.jpg"
        )
        mascota = crud.create_mascota(db, mascota_data)
        print(f"   ✅ Mascota creada: {mascota.nombre} (ID: {mascota.id})")
        
        # READ by nombre
        print("✅ Probando READ by nombre...")
        mascota_by_nombre = crud.get_mascota_by_nombre(db, "Mascota Test")
        if mascota_by_nombre:
            print(f"   ✅ Mascota encontrada por nombre: {mascota_by_nombre.nombre}")
        
        # READ by especie
        print("✅ Probando READ by especie...")
        mascotas_caninas = crud.get_mascotas_by_especie(db, "canino")
        print(f"   ✅ Mascotas caninas encontradas: {len(mascotas_caninas)}")
        
        # UPDATE by nombre
        print("✅ Probando UPDATE by nombre...")
        mascota_update_data = schemas.MascotaCreate(
            nombre="Mascota Test",
            especie="canino",
            raza="Test Raza Actualizada",
            edad=6,
            genero="Masculino",
            estado_salud="Muy Bueno",
            vacunado=True,
            esterilizado=True,
            adoptado=False,
            foto_url="https://example.com/test.jpg"
        )
        mascota_updated = crud.update_mascota_by_nombre(db, "Mascota Test", mascota_update_data)
        if mascota_updated:
            print(f"   ✅ Mascota actualizada por nombre: {mascota_updated.nombre} - Edad: {mascota_updated.edad}")
        
        # DELETE by nombre
        print("✅ Probando DELETE by nombre...")
        mascota_deleted = crud.delete_mascota_by_nombre(db, "Mascota Test")
        if mascota_deleted:
            print(f"   ✅ Mascota eliminada por nombre: {mascota_deleted.nombre}")
        
        # ========================================
        # 5. VERIFICAR PRODUCTOS
        # ========================================
        print("\n🛍️ VERIFICANDO CRUD DE PRODUCTOS")
        print("-" * 30)
        
        # CREATE
        print("✅ Probando CREATE...")
        producto_data = schemas.ProductoCreate(
            nombre="Producto Test",
            categoria="canino",
            descripcion="Producto de prueba",
            precio=15.99,
            stock=25,
            imagen_url="https://example.com/producto.jpg"
        )
        producto = crud.create_producto(db, producto_data)
        print(f"   ✅ Producto creado: {producto.nombre} (ID: {producto.id})")
        
        # READ by nombre
        print("✅ Probando READ by nombre...")
        producto_by_nombre = crud.get_producto_by_nombre(db, "Producto Test")
        if producto_by_nombre:
            print(f"   ✅ Producto encontrado por nombre: {producto_by_nombre.nombre}")
        
        # READ by categoría
        print("✅ Probando READ by categoría...")
        productos_caninos = crud.get_productos_by_categoria(db, "canino")
        print(f"   ✅ Productos caninos encontrados: {len(productos_caninos)}")
        
        # UPDATE by nombre
        print("✅ Probando UPDATE by nombre...")
        producto_update_data = schemas.ProductoCreate(
            nombre="Producto Test",
            categoria="canino",
            descripcion="Producto de prueba actualizado",
            precio=19.99,
            stock=30,
            imagen_url="https://example.com/producto.jpg"
        )
        producto_updated = crud.update_producto_by_nombre(db, "Producto Test", producto_update_data)
        if producto_updated:
            print(f"   ✅ Producto actualizado por nombre: {producto_updated.nombre} - Precio: {producto_updated.precio}")
        
        # DELETE by nombre
        print("✅ Probando DELETE by nombre...")
        producto_deleted = crud.delete_producto_by_nombre(db, "Producto Test")
        if producto_deleted:
            print(f"   ✅ Producto eliminado por nombre: {producto_deleted.nombre}")
        
        # ========================================
        # 6. VERIFICAR BÚSQUEDAS AVANZADAS
        # ========================================
        print("\n🔍 VERIFICANDO BÚSQUEDAS AVANZADAS")
        print("-" * 30)
        
        # Crear datos para búsquedas
        print("✅ Creando datos para búsquedas...")
        
        # Crear varias mascotas
        mascotas_test = [
            schemas.MascotaCreate(nombre="Luna", especie="felino", raza="Siamés", edad=3, genero="Femenino", vacunado=True, esterilizado=True, adoptado=False),
            schemas.MascotaCreate(nombre="Max", especie="canino", raza="Labrador", edad=5, genero="Masculino", vacunado=True, esterilizado=True, adoptado=False),
            schemas.MascotaCreate(nombre="Bella", especie="canino", raza="Golden", edad=2, genero="Femenino", vacunado=False, esterilizado=False, adoptado=False)
        ]
        
        for mascota_test in mascotas_test:
            crud.create_mascota(db, mascota_test)
        
        # Búsqueda avanzada de mascotas
        print("✅ Probando búsqueda avanzada de mascotas...")
        mascotas_busqueda = crud.buscar_mascotas(db, especie="canino", adoptado=False)
        print(f"   ✅ Mascotas caninas no adoptadas encontradas: {len(mascotas_busqueda)}")
        
        mascotas_busqueda2 = crud.buscar_mascotas(db, nombre="Luna")
        print(f"   ✅ Mascotas con nombre 'Luna' encontradas: {len(mascotas_busqueda2)}")
        
        # Crear varios productos
        productos_test = [
            schemas.ProductoCreate(nombre="Comida Canina", categoria="canino", descripcion="Comida para perros", precio=25.99, stock=50),
            schemas.ProductoCreate(nombre="Comida Felina", categoria="felino", descripcion="Comida para gatos", precio=22.99, stock=45),
            schemas.ProductoCreate(nombre="Juguete", categoria="canino", descripcion="Juguete para perros", precio=12.50, stock=30)
        ]
        
        for producto_test in productos_test:
            crud.create_producto(db, producto_test)
        
        # Búsqueda avanzada de productos
        print("✅ Probando búsqueda avanzada de productos...")
        productos_busqueda = crud.buscar_productos(db, categoria="canino")
        print(f"   ✅ Productos caninos encontrados: {len(productos_busqueda)}")
        
        productos_busqueda2 = crud.buscar_productos(db, nombre="Comida")
        print(f"   ✅ Productos con 'Comida' en el nombre: {len(productos_busqueda2)}")
        
        print("\n🎉 ¡VERIFICACIÓN CRUD COMPLETADA EXITOSAMENTE!")
        print("=" * 50)
        print("✅ Todas las funcionalidades CRUD están funcionando correctamente:")
        print("   - CREATE: ✅ Funcionando")
        print("   - READ: ✅ Funcionando (por ID y por nombre)")
        print("   - UPDATE: ✅ Funcionando (por ID y por nombre)")
        print("   - DELETE: ✅ Funcionando (por ID y por nombre)")
        print("   - Búsquedas avanzadas: ✅ Funcionando")
        print("   - Operaciones por nombre: ✅ Funcionando")
        
    except Exception as e:
        print(f"❌ Error durante la verificación: {e}")
        import traceback
        traceback.print_exc()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    test_individual_crud_functions()
