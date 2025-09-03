#!/usr/bin/env python3
"""
Script para insertar datos de prueba válidos en la base de datos
"""

from sqlalchemy import create_engine, text
from app.database import SQLALCHEMY_DATABASE_URL

def insert_test_data():
    """Inserta datos de prueba válidos en la base de datos"""
    
    # Crear conexión directa a la base de datos
    engine = create_engine(SQLALCHEMY_DATABASE_URL)
    
    with engine.connect() as conn:
        try:
            print("🌱 Insertando datos de prueba...")
            
            # 1. Insertar veterinarias
            print("🏥 Insertando veterinarias...")
            conn.execute(text("""
                INSERT INTO veterinaria (nombre, direccion, telefono, email, especialidades, horario) VALUES
                ('Clínica Veterinaria Central', 'Av. Principal 123', '+34 123 456 789', 'central@vet.com', 'Medicina general, cirugía', 'Lun-Vie 9:00-18:00'),
                ('Hospital Veterinario Especializado', 'Calle Secundaria 456', '+34 987 654 321', 'especializado@vet.com', 'Cardiología, dermatología', 'Lun-Sab 8:00-20:00')
            """))
            
            # 2. Insertar veterinarios
            print("👨‍⚕️ Insertando veterinarios...")
            conn.execute(text("""
                INSERT INTO veterinario (nombre, especialidad, telefono, email) VALUES
                ('Dr. Carlos García', 'Medicina general', '+34 111 222 333', 'carlos@vet.com'),
                ('Dra. Ana López', 'Cirugía', '+34 444 555 666', 'ana@vet.com'),
                ('Dr. Miguel Rodríguez', 'Cardiología', '+34 777 888 999', 'miguel@vet.com')
            """))
            
            # 3. Insertar usuarios
            print("👥 Insertando usuarios...")
            conn.execute(text("""
                INSERT INTO usuario (nombre, apellido, email, telefono, direccion) VALUES
                ('Juan', 'Pérez', 'juan@email.com', '+34 123 123 123', 'Calle Usuario 1'),
                ('María', 'García', 'maria@email.com', '+34 456 456 456', 'Calle Usuario 2'),
                ('Pedro', 'López', 'pedro@email.com', '+34 789 789 789', 'Calle Usuario 3')
            """))
            
            # 4. Insertar mascotas (usando NULL para ubicacion_actual por ahora)
            print("🐕 Insertando mascotas...")
            conn.execute(text("""
                INSERT INTO mascota (nombre, especie, raza, edad, genero, estado_salud, vacunado, esterilizado, adoptado, foto_url) VALUES
                ('Luna', 'felino', 'Siamés', 3, 'Femenino', 'Excelente', true, true, false, 'https://example.com/luna.jpg'),
                ('Max', 'canino', 'Labrador', 5, 'Masculino', 'Bueno', true, true, false, 'https://example.com/max.jpg'),
                ('Bella', 'canino', 'Golden Retriever', 2, 'Femenino', 'Excelente', true, false, false, 'https://example.com/bella.jpg'),
                ('Simba', 'felino', 'Persa', 1, 'Masculino', 'Bueno', false, false, false, 'https://example.com/simba.jpg')
            """))
            
            # 5. Insertar productos
            print("🛍️ Insertando productos...")
            conn.execute(text("""
                INSERT INTO producto (nombre, categoria, descripcion, precio, stock, imagen_url) VALUES
                ('Comida Premium Canina', 'canino', 'Alimento de alta calidad para perros', 25.99, 50, 'https://example.com/comida-canina.jpg'),
                ('Comida Premium Felina', 'felino', 'Alimento de alta calidad para gatos', 22.99, 45, 'https://example.com/comida-felina.jpg'),
                ('Juguete para Perros', 'canino', 'Pelota de goma resistente', 12.50, 30, 'https://example.com/pelota.jpg'),
                ('Arena para Gatos', 'felino', 'Arena sanitaria premium', 15.99, 40, 'https://example.com/arena.jpg')
            """))
            
            # 6. Insertar adopciones
            print("🏠 Insertando adopciones...")
            conn.execute(text("""
                INSERT INTO adopcion (mascota_id, usuario_id, fecha_adopcion, estado, seguimiento_post_adopcion) VALUES
                (1, 1, '2024-01-15', 'completada', 'Luna se ha adaptado perfectamente a su nueva familia'),
                (2, 2, '2024-01-20', 'pendiente', 'Max está en proceso de adopción')
            """))
            
            # 7. Insertar consultas
            print("🏥 Insertando consultas...")
            conn.execute(text("""
                INSERT INTO consulta (usuario_id, mascota_id, veterinario_id, fecha, hora, motivo, estado, notas) VALUES
                (1, 1, 1, '2024-01-10', '10:00:00', 'Revisión rutinaria', 'completada', 'Mascota en excelente estado'),
                (2, 2, 2, '2024-01-12', '14:30:00', 'Vacunación', 'confirmada', 'Programada para la próxima semana')
            """))
            
            # 8. Insertar carritos
            print("🛒 Insertando carritos...")
            conn.execute(text("""
                INSERT INTO carrito (usuario_id, fecha_creacion, estado) VALUES
                (1, CURRENT_TIMESTAMP, 'activo'),
                (2, CURRENT_TIMESTAMP, 'activo')
            """))
            
            # 9. Insertar productos en carritos
            print("📦 Insertando productos en carritos...")
            conn.execute(text("""
                INSERT INTO carritoproducto (carrito_id, producto_id, cantidad) VALUES
                (1, 1, 2),
                (1, 3, 1),
                (2, 2, 1),
                (2, 4, 3)
            """))
            
            # Confirmar cambios
            conn.commit()
            
            print("✅ Datos de prueba insertados exitosamente!")
            
            # Mostrar resumen
            print("\n📊 Resumen de datos insertados:")
            
            # Contar registros por tabla
            tables = ['veterinaria', 'veterinario', 'usuario', 'mascota', 'producto', 'adopcion', 'consulta', 'carrito', 'carritoproducto']
            for table in tables:
                result = conn.execute(text(f"SELECT COUNT(*) FROM {table}"))
                count = result.scalar()
                print(f"   - {table.capitalize()}: {count} registros")
                
        except Exception as e:
            print(f"❌ Error al insertar datos de prueba: {e}")
            conn.rollback()
            raise
        finally:
            conn.close()

if __name__ == "__main__":
    insert_test_data()
