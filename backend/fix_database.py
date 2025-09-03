#!/usr/bin/env python3
"""
Script para limpiar la base de datos y aplicar las nuevas restricciones
"""

from sqlalchemy import create_engine, text
from app.database import SQLALCHEMY_DATABASE_URL

def fix_database():
    """Arregla la base de datos aplicando las nuevas restricciones"""
    
    # Crear conexión directa a la base de datos
    engine = create_engine(SQLALCHEMY_DATABASE_URL)
    
    with engine.connect() as conn:
        try:
            print("🔧 Arreglando la base de datos...")
            
            # 1. Limpiar datos inválidos en la tabla mascota
            print("📝 Limpiando datos inválidos en mascota...")
            
            # Corregir especies inválidas
            conn.execute(text("""
                UPDATE mascota 
                SET especie = 'canino' 
                WHERE especie NOT IN ('canino', 'felino') OR especie IS NULL
            """))
            
            # Corregir géneros inválidos
            conn.execute(text("""
                UPDATE mascota 
                SET genero = 'Masculino' 
                WHERE genero NOT IN ('Masculino', 'Femenino') OR genero IS NULL
            """))
            
            # Limpiar espacios en blanco
            conn.execute(text("""
                UPDATE mascota 
                SET especie = TRIM(especie), 
                    genero = TRIM(genero),
                    nombre = TRIM(nombre),
                    raza = TRIM(raza),
                    estado_salud = TRIM(estado_salud)
                WHERE especie LIKE '% %' OR genero LIKE '% %' OR nombre LIKE '% %' 
                   OR raza LIKE '% %' OR estado_salud LIKE '% %'
            """))
            
            # 2. Limpiar datos inválidos en la tabla adopcion
            print("📝 Limpiando datos inválidos en adopcion...")
            
            conn.execute(text("""
                UPDATE adopcion 
                SET estado = 'pendiente' 
                WHERE estado NOT IN ('pendiente', 'completada', 'cancelada') OR estado IS NULL
            """))
            
            # 3. Limpiar datos inválidos en la tabla consulta
            print("📝 Limpiando datos inválidos en consulta...")
            
            conn.execute(text("""
                UPDATE consulta 
                SET estado = 'pendiente' 
                WHERE estado NOT IN ('pendiente', 'confirmada', 'completada', 'cancelada') OR estado IS NULL
            """))
            
            # 4. Limpiar datos inválidos en la tabla producto
            print("📝 Limpiando datos inválidos en producto...")
            
            conn.execute(text("""
                UPDATE producto 
                SET categoria = 'canino' 
                WHERE categoria NOT IN ('canino', 'felino') OR categoria IS NULL
            """))
            
            # Corregir precios negativos
            conn.execute(text("""
                UPDATE producto 
                SET precio = 0.00 
                WHERE precio < 0
            """))
            
            # Corregir stock negativo
            conn.execute(text("""
                UPDATE producto 
                SET stock = 0 
                WHERE stock < 0
            """))
            
            # 5. Limpiar datos inválidos en la tabla carrito
            print("📝 Limpiando datos inválidos en carrito...")
            
            conn.execute(text("""
                UPDATE carrito 
                SET estado = 'activo' 
                WHERE estado NOT IN ('activo', 'comprado', 'cancelado') OR estado IS NULL
            """))
            
            # 6. Limpiar datos inválidos en la tabla carritoproducto
            print("📝 Limpiando datos inválidos en carritoproducto...")
            
            conn.execute(text("""
                UPDATE carritoproducto 
                SET cantidad = 1 
                WHERE cantidad <= 0 OR cantidad IS NULL
            """))
            
            # Confirmar cambios
            conn.commit()
            
            print("✅ Base de datos arreglada exitosamente!")
            
            # Mostrar resumen de cambios
            print("\n📊 Resumen de cambios:")
            
            # Contar registros por especie
            result = conn.execute(text("SELECT especie, COUNT(*) FROM mascota GROUP BY especie"))
            for row in result:
                print(f"   - Mascotas {row[0]}: {row[1]}")
            
            # Contar registros por estado de adopción
            result = conn.execute(text("SELECT estado, COUNT(*) FROM adopcion GROUP BY estado"))
            for row in result:
                print(f"   - Adopciones {row[0]}: {row[1]}")
            
            # Contar registros por categoría de producto
            result = conn.execute(text("SELECT categoria, COUNT(*) FROM producto GROUP BY categoria"))
            for row in result:
                print(f"   - Productos {row[0]}: {row[1]}")
                
        except Exception as e:
            print(f"❌ Error al arreglar la base de datos: {e}")
            conn.rollback()
            raise
        finally:
            conn.close()

if __name__ == "__main__":
    fix_database()
