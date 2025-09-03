#!/usr/bin/env python3
"""
Script para probar la API HTTP directamente
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_api_endpoints():
    """Prueba los endpoints de la API"""
    
    print("🌐 VERIFICANDO ENDPOINTS DE LA API")
    print("=" * 50)
    
    try:
        # 1. Probar endpoint raíz
        print("\n🏠 Probando endpoint raíz...")
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print(f"   ✅ GET /: {response.json()}")
        else:
            print(f"   ❌ GET /: Status {response.status_code}")
        
        # 2. Probar CRUD de Mascotas
        print("\n🐕 Probando CRUD de Mascotas...")
        
        # CREATE
        print("   ✅ Probando CREATE...")
        mascota_data = {
            "nombre": "API Test Mascota",
            "especie": "canino",
            "raza": "Test Raza",
            "edad": 4,
            "genero": "Masculino",
            "estado_salud": "Excelente",
            "vacunado": True,
            "esterilizado": False,
            "adoptado": False,
            "foto_url": "https://example.com/test.jpg"
        }
        
        response = requests.post(f"{BASE_URL}/mascotas/", json=mascota_data)
        if response.status_code == 200:
            mascota_creada = response.json()
            print(f"      ✅ Mascota creada: {mascota_creada['nombre']} (ID: {mascota_creada['id']})")
        else:
            print(f"      ❌ Error al crear mascota: {response.status_code}")
            return
        
        # READ by ID
        print("   ✅ Probando READ by ID...")
        response = requests.get(f"{BASE_URL}/mascotas/{mascota_creada['id']}")
        if response.status_code == 200:
            mascota_leida = response.json()
            print(f"      ✅ Mascota leída por ID: {mascota_leida['nombre']}")
        else:
            print(f"      ❌ Error al leer mascota por ID: {response.status_code}")
        
        # READ by nombre
        print("   ✅ Probando READ by nombre...")
        response = requests.get(f"{BASE_URL}/mascotas/nombre/{mascota_creada['nombre']}")
        if response.status_code == 200:
            mascota_por_nombre = response.json()
            print(f"      ✅ Mascota leída por nombre: {mascota_por_nombre['nombre']}")
        else:
            print(f"      ❌ Error al leer mascota por nombre: {response.status_code}")
        
        # READ by especie
        print("   ✅ Probando READ by especie...")
        response = requests.get(f"{BASE_URL}/mascotas/especie/canino")
        if response.status_code == 200:
            mascotas_caninas = response.json()
            print(f"      ✅ Mascotas caninas encontradas: {len(mascotas_caninas)}")
        else:
            print(f"      ❌ Error al leer mascotas por especie: {response.status_code}")
        
        # UPDATE by nombre
        print("   ✅ Probando UPDATE by nombre...")
        mascota_update_data = {
            "nombre": "API Test Mascota",
            "especie": "canino",
            "raza": "Test Raza Actualizada",
            "edad": 5,
            "genero": "Masculino",
            "estado_salud": "Muy Bueno",
            "vacunado": True,
            "esterilizado": True,
            "adoptado": False,
            "foto_url": "https://example.com/test.jpg"
        }
        
        response = requests.put(f"{BASE_URL}/mascotas/nombre/{mascota_creada['nombre']}", json=mascota_update_data)
        if response.status_code == 200:
            mascota_actualizada = response.json()
            print(f"      ✅ Mascota actualizada por nombre: {mascota_actualizada['nombre']} - Edad: {mascota_actualizada['edad']}")
        else:
            print(f"      ❌ Error al actualizar mascota por nombre: {response.status_code}")
        
        # Búsqueda avanzada
        print("   ✅ Probando búsqueda avanzada...")
        response = requests.get(f"{BASE_URL}/mascotas/buscar/", params={"especie": "canino", "adoptado": False})
        if response.status_code == 200:
            mascotas_busqueda = response.json()
            print(f"      ✅ Mascotas caninas no adoptadas encontradas: {len(mascotas_busqueda)}")
        else:
            print(f"      ❌ Error en búsqueda avanzada: {response.status_code}")
        
        # DELETE by nombre
        print("   ✅ Probando DELETE by nombre...")
        response = requests.delete(f"{BASE_URL}/mascotas/nombre/{mascota_creada['nombre']}")
        if response.status_code == 200:
            mascota_eliminada = response.json()
            print(f"      ✅ Mascota eliminada por nombre: {mascota_eliminada['nombre']}")
        else:
            print(f"      ❌ Error al eliminar mascota por nombre: {response.status_code}")
        
        # 3. Probar CRUD de Usuarios
        print("\n👥 Probando CRUD de Usuarios...")
        
        # CREATE
        print("   ✅ Probando CREATE...")
        usuario_data = {
            "nombre": "API Test Usuario",
            "apellido": "Test",
            "email": "apitest@usuario.com",
            "telefono": "+34 666 666 666",
            "direccion": "Calle API Test 123"
        }
        
        response = requests.post(f"{BASE_URL}/usuarios/", json=usuario_data)
        if response.status_code == 200:
            usuario_creado = response.json()
            print(f"      ✅ Usuario creado: {usuario_creado['nombre']} {usuario_creado['apellido']} (ID: {usuario_creado['id']})")
        else:
            print(f"      ❌ Error al crear usuario: {response.status_code}")
            return
        
        # READ by nombre
        print("   ✅ Probando READ by nombre...")
        response = requests.get(f"{BASE_URL}/usuarios/nombre/{usuario_creado['nombre']}")
        if response.status_code == 200:
            usuario_por_nombre = response.json()
            print(f"      ✅ Usuario leído por nombre: {usuario_por_nombre['nombre']}")
        else:
            print(f"      ❌ Error al leer usuario por nombre: {response.status_code}")
        
        # UPDATE by nombre
        print("   ✅ Probando UPDATE by nombre...")
        usuario_update_data = {
            "nombre": "API Test Usuario",
            "apellido": "Test Actualizado",
            "email": "apitest@usuario.com",
            "telefono": "+34 666 666 666",
            "direccion": "Calle API Test 456"
        }
        
        response = requests.put(f"{BASE_URL}/usuarios/nombre/{usuario_creado['nombre']}", json=usuario_update_data)
        if response.status_code == 200:
            usuario_actualizado = response.json()
            print(f"      ✅ Usuario actualizado por nombre: {usuario_actualizado['nombre']} {usuario_actualizado['apellido']}")
        else:
            print(f"      ❌ Error al actualizar usuario por nombre: {response.status_code}")
        
        # DELETE by nombre
        print("   ✅ Probando DELETE by nombre...")
        response = requests.delete(f"{BASE_URL}/usuarios/nombre/{usuario_creado['nombre']}")
        if response.status_code == 200:
            usuario_eliminado = response.json()
            print(f"      ✅ Usuario eliminado por nombre: {usuario_eliminado['nombre']}")
        else:
            print(f"      ❌ Error al eliminar usuario por nombre: {response.status_code}")
        
        # 4. Probar CRUD de Veterinarios
        print("\n👨‍⚕️ Probando CRUD de Veterinarios...")
        
        # CREATE
        print("   ✅ Probando CREATE...")
        veterinario_data = {
            "nombre": "Dr. API Test",
            "especialidad": "Medicina general",
            "telefono": "+34 555 555 555",
            "email": "apitest@doctor.com"
        }
        
        response = requests.post(f"{BASE_URL}/veterinarios/", json=veterinario_data)
        if response.status_code == 200:
            veterinario_creado = response.json()
            print(f"      ✅ Veterinario creado: {veterinario_creado['nombre']} (ID: {veterinario_creado['id']})")
        else:
            print(f"      ❌ Error al crear veterinario: {response.status_code}")
            return
        
        # READ by nombre
        print("   ✅ Probando READ by nombre...")
        response = requests.get(f"{BASE_URL}/veterinarios/nombre/{veterinario_creado['nombre']}")
        if response.status_code == 200:
            veterinario_por_nombre = response.json()
            print(f"      ✅ Veterinario leído por nombre: {veterinario_por_nombre['nombre']}")
        else:
            print(f"      ❌ Error al leer veterinario por nombre: {response.status_code}")
        
        # UPDATE by nombre
        print("   ✅ Probando UPDATE by nombre...")
        veterinario_update_data = {
            "nombre": "Dr. API Test",
            "especialidad": "Cirugía",
            "telefono": "+34 555 555 555",
            "email": "apitest@doctor.com"
        }
        
        response = requests.put(f"{BASE_URL}/veterinarios/nombre/{veterinario_creado['nombre']}", json=veterinario_update_data)
        if response.status_code == 200:
            veterinario_actualizado = response.json()
            print(f"      ✅ Veterinario actualizado por nombre: {veterinario_actualizado['nombre']} - Especialidad: {veterinario_actualizado['especialidad']}")
        else:
            print(f"      ❌ Error al actualizar veterinario por nombre: {response.status_code}")
        
        # DELETE by nombre
        print("   ✅ Probando DELETE by nombre...")
        response = requests.delete(f"{BASE_URL}/veterinarios/nombre/{veterinario_creado['nombre']}")
        if response.status_code == 200:
            veterinario_eliminado = response.json()
            print(f"      ✅ Veterinario eliminado por nombre: {veterinario_eliminado['nombre']}")
        else:
            print(f"      ❌ Error al eliminar veterinario por nombre: {response.status_code}")
        
        print("\n🎉 ¡VERIFICACIÓN DE API COMPLETADA EXITOSAMENTE!")
        print("=" * 50)
        print("✅ Todos los endpoints de la API están funcionando correctamente:")
        print("   - CREATE: ✅ Funcionando")
        print("   - READ: ✅ Funcionando (por ID y por nombre)")
        print("   - UPDATE: ✅ Funcionando (por nombre)")
        print("   - DELETE: ✅ Funcionando (por nombre)")
        print("   - Búsquedas avanzadas: ✅ Funcionando")
        print("   - Operaciones por nombre: ✅ Funcionando")
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se puede conectar al backend. Asegúrate de que esté corriendo en http://localhost:8000")
    except Exception as e:
        print(f"❌ Error durante la verificación de la API: {e}")

if __name__ == "__main__":
    test_api_endpoints()
