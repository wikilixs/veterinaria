#!/usr/bin/env python3
"""
Script para probar las funciones del CRUD
"""

from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models, crud, schemas

def test_crud_functions():
    """Prueba todas las funciones del CRUD"""
    
    # Crear sesión de base de datos
    db = SessionLocal()
    
    try:
        print("🧪 Probando funciones del CRUD...")
        
        # 1. Crear datos de prueba
        print("\n1. Creando datos de prueba...")
        
        # Crear veterinaria
        veterinaria_data = schemas.VeterinariaCreate(
            nombre="Clínica Veterinaria Central",
            direccion="Av. Principal 123",
            telefono="+34 123 456 789",
            email="central@vet.com",
            especialidades="Medicina general, cirugía",
            horario="Lun-Vie 9:00-18:00"
        )
        veterinaria = crud.create_veterinaria(db, veterinaria_data)
        print(f"✅ Veterinaria creada: {veterinaria.nombre}")
        
        # Crear veterinario
        veterinario_data = schemas.VeterinarioCreate(
            nombre="Dr. Juan García",
            especialidad="Medicina general",
            telefono="+34 111 222 333",
            email="juan@vet.com"
        )
        veterinario = crud.create_veterinario(db, veterinario_data)
        print(f"✅ Veterinario creado: {veterinario.nombre}")
        
        # Crear usuario
        usuario_data = schemas.UsuarioCreate(
            nombre="María",
            apellido="López",
            email="maria@email.com",
            telefono="+34 123 123 123",
            direccion="Calle Usuario 1"
        )
        usuario = crud.create_usuario(db, usuario_data)
        print(f"✅ Usuario creado: {usuario.nombre} {usuario.apellido}")
        
        # Crear mascota
        mascota_data = schemas.MascotaCreate(
            nombre="Luna",
            especie="felino",
            raza="Siamés",
            edad=3,
            genero="Femenino",  # Corregido: "Femenino" en lugar de "hembra"
            estado_salud="Saludable",
            vacunado=True,
            esterilizado=True,
            adoptado=False,
            ubicacion_actual=veterinaria.id,
            foto_url="https://example.com/luna.jpg"
        )
        mascota = crud.create_mascota(db, mascota_data)
        print(f"✅ Mascota creada: {mascota.nombre}")
        
        # Crear producto
        producto_data = schemas.ProductoCreate(
            nombre="Comida Premium Felina",
            categoria="felino",
            descripcion="Alimento de alta calidad para gatos",
            precio=22.99,
            stock=45,
            imagen_url="https://example.com/comida-felina.jpg"
        )
        producto = crud.create_producto(db, producto_data)
        print(f"✅ Producto creado: {producto.nombre}")
        
        # 2. Probar búsquedas por nombre
        print("\n2. Probando búsquedas por nombre...")
        
        # Buscar veterinaria por nombre
        vet_found = crud.get_veterinaria_by_nombre(db, "Clínica Veterinaria Central")
        if vet_found:
            print(f"✅ Veterinaria encontrada por nombre: {vet_found.nombre}")
        
        # Buscar veterinario por nombre
        vet_found = crud.get_veterinario_by_nombre(db, "Dr. Juan García")
        if vet_found:
            print(f"✅ Veterinario encontrado por nombre: {vet_found.nombre}")
        
        # Buscar usuario por nombre
        user_found = crud.get_usuario_by_nombre(db, "María")
        if user_found:
            print(f"✅ Usuario encontrado por nombre: {user_found.nombre}")
        
        # Buscar mascota por nombre
        mascota_found = crud.get_mascota_by_nombre(db, "Luna")
        if mascota_found:
            print(f"✅ Mascota encontrada por nombre: {mascota_found.nombre}")
        
        # Buscar producto por nombre
        producto_found = crud.get_producto_by_nombre(db, "Comida Premium Felina")
        if producto_found:
            print(f"✅ Producto encontrado por nombre: {producto_found.nombre}")
        
        # 3. Probar actualizaciones por nombre
        print("\n3. Probando actualizaciones por nombre...")
        
        # Actualizar veterinaria por nombre
        vet_update = schemas.VeterinariaCreate(
            nombre="Clínica Veterinaria Central Actualizada",
            direccion="Av. Principal 123",
            telefono="+34 123 456 789",
            email="central@vet.com",
            especialidades="Medicina general, cirugía, emergencias",
            horario="Lun-Vie 9:00-18:00"
        )
        vet_updated = crud.update_veterinaria_by_nombre(db, "Clínica Veterinaria Central", vet_update)
        if vet_updated:
            print(f"✅ Veterinaria actualizada por nombre: {vet_updated.nombre}")
        
        # Actualizar mascota por nombre
        mascota_update = schemas.MascotaCreate(
            nombre="Luna",
            especie="felino",
            raza="Siamés",
            edad=4,
            genero="Femenino",
            estado_salud="Excelente",
            vacunado=True,
            esterilizado=True,
            adoptado=False,
            ubicacion_actual=veterinaria.id,
            foto_url="https://example.com/luna.jpg"
        )
        mascota_updated = crud.update_mascota_by_nombre(db, "Luna", mascota_update)
        if mascota_updated:
            print(f"✅ Mascota actualizada por nombre: {mascota_updated.nombre} (edad: {mascota_updated.edad})")
        
        # 4. Probar búsquedas avanzadas
        print("\n4. Probando búsquedas avanzadas...")
        
        # Buscar mascotas por especie
        mascotas_felinas = crud.get_mascotas_by_especie(db, "felino")
        print(f"✅ Mascotas felinas encontradas: {len(mascotas_felinas)}")
        
        # Buscar productos por categoría
        productos_felinos = crud.get_productos_by_categoria(db, "felino")
        print(f"✅ Productos felinos encontrados: {len(productos_felinos)}")
        
        # 5. Probar eliminaciones por nombre
        print("\n5. Probando eliminaciones por nombre...")
        
        # Eliminar producto por nombre
        producto_deleted = crud.delete_producto_by_nombre(db, "Comida Premium Felina")
        if producto_deleted:
            print(f"✅ Producto eliminado por nombre: {producto_deleted.nombre}")
        
        # Eliminar mascota por nombre
        mascota_deleted = crud.delete_mascota_by_nombre(db, "Luna")
        if mascota_deleted:
            print(f"✅ Mascota eliminada por nombre: {mascota_deleted.nombre}")
        
        # Eliminar usuario por nombre
        usuario_deleted = crud.delete_usuario_by_nombre(db, "María")
        if usuario_deleted:
            print(f"✅ Usuario eliminado por nombre: {usuario_deleted.nombre}")
        
        # Eliminar veterinario por nombre
        veterinario_deleted = crud.delete_veterinario_by_nombre(db, "Dr. Juan García")
        if veterinario_deleted:
            print(f"✅ Veterinario eliminado por nombre: {veterinario_deleted.nombre}")
        
        # Eliminar veterinaria por nombre
        veterinaria_deleted = crud.delete_veterinaria_by_nombre(db, "Clínica Veterinaria Central Actualizada")
        if veterinaria_deleted:
            print(f"✅ Veterinaria eliminada por nombre: {veterinaria_deleted.nombre}")
        
        print("\n🎉 ¡Todas las pruebas del CRUD completadas exitosamente!")
        
    except Exception as e:
        print(f"❌ Error durante las pruebas: {e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    test_crud_functions()
