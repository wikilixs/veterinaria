# Documentación del CRUD - API de Veterinaria

## Funcionalidades Principales

El CRUD ahora incluye funcionalidades para buscar, actualizar y eliminar registros por nombre en lugar de solo por ID, lo que hace más fácil la gestión de datos.

## Endpoints Disponibles

### Mascotas

#### Búsqueda por Nombre
- `GET /mascotas/nombre/{nombre}` - Buscar mascota por nombre
- `GET /mascotas/especie/{especie}` - Buscar mascotas por especie
- `GET /mascotas/disponibles/` - Obtener mascotas disponibles para adopción
- `GET /mascotas/buscar/` - Búsqueda avanzada con filtros múltiples

#### Actualización por Nombre
- `PUT /mascotas/nombre/{nombre}` - Actualizar mascota por nombre

#### Eliminación por Nombre
- `DELETE /mascotas/nombre/{nombre}` - Eliminar mascota por nombre

### Productos

#### Búsqueda por Nombre
- `GET /productos/nombre/{nombre}` - Buscar producto por nombre
- `GET /productos/categoria/{categoria}` - Buscar productos por categoría
- `GET /productos/stock/{stock_minimo}` - Buscar productos con stock mínimo
- `GET /productos/buscar/` - Búsqueda avanzada con filtros múltiples

#### Actualización por Nombre
- `PUT /productos/nombre/{nombre}` - Actualizar producto por nombre

#### Eliminación por Nombre
- `DELETE /productos/nombre/{nombre}` - Eliminar producto por nombre

### Usuarios

#### Búsqueda por Nombre
- `GET /usuarios/nombre/{nombre}` - Buscar usuario por nombre
- `GET /usuarios/email/{email}` - Buscar usuario por email
- `GET /usuarios/buscar/` - Búsqueda avanzada con filtros múltiples

#### Actualización por Nombre
- `PUT /usuarios/nombre/{nombre}` - Actualizar usuario por nombre

#### Eliminación por Nombre
- `DELETE /usuarios/nombre/{nombre}` - Eliminar usuario por nombre

### Veterinarios

#### Búsqueda por Nombre
- `GET /veterinarios/nombre/{nombre}` - Buscar veterinario por nombre
- `GET /veterinarios/buscar/` - Búsqueda avanzada con filtros múltiples

#### Actualización por Nombre
- `PUT /veterinarios/nombre/{nombre}` - Actualizar veterinario por nombre

#### Eliminación por Nombre
- `DELETE /veterinarios/nombre/{nombre}` - Eliminar veterinario por nombre

### Veterinarias

#### Búsqueda por Nombre
- `GET /veterinarias/nombre/{nombre}` - Buscar veterinaria por nombre

#### Actualización por Nombre
- `PUT /veterinarias/nombre/{nombre}` - Actualizar veterinaria por nombre

#### Eliminación por Nombre
- `DELETE /veterinarias/nombre/{nombre}` - Eliminar veterinaria por nombre

## Funciones de Búsqueda Avanzada

### Buscar Mascotas
```python
# Ejemplo de uso en el código
mascotas = crud.buscar_mascotas(
    db, 
    nombre="Luna", 
    especie="felino", 
    raza="Siamés", 
    adoptado=False
)
```

### Buscar Productos
```python
# Ejemplo de uso en el código
productos = crud.buscar_productos(
    db, 
    nombre="Comida", 
    categoria="canino", 
    precio_min=10.0, 
    precio_max=50.0
)
```

### Buscar Usuarios
```python
# Ejemplo de uso en el código
usuarios = crud.buscar_usuarios(
    db, 
    nombre="Juan", 
    apellido="Pérez", 
    email="juan@email.com"
)
```

### Buscar Veterinarios
```python
# Ejemplo de uso en el código
veterinarios = crud.buscar_veterinarios(
    db, 
    nombre="Dr. García", 
    especialidad="Cardiología"
)
```

## Ejemplos de Uso

### Actualizar una Mascota por Nombre
```bash
curl -X PUT "http://localhost:8000/mascotas/nombre/Luna" \
     -H "Content-Type: application/json" \
     -d '{
       "nombre": "Luna",
       "especie": "felino",
       "raza": "Siamés",
       "edad": 3,
       "genero": "hembra",
       "estado_salud": "Saludable",
       "vacunado": true,
       "esterilizado": true,
       "adoptado": false
     }'
```

### Eliminar un Producto por Nombre
```bash
curl -X DELETE "http://localhost:8000/productos/nombre/Comida para Perros"
```

### Buscar Mascotas Disponibles
```bash
curl "http://localhost:8000/mascotas/disponibles/"
```

## Ventajas de las Nuevas Funcionalidades

1. **Facilidad de Uso**: No es necesario conocer el ID para operaciones básicas
2. **Búsqueda Intuitiva**: Los usuarios pueden buscar por nombres descriptivos
3. **Filtros Avanzados**: Múltiples criterios de búsqueda en una sola consulta
4. **Flexibilidad**: Mantiene la funcionalidad original por ID y agrega nuevas opciones
5. **Mejor UX**: Interfaz más amigable para el usuario final

## Notas Importantes

- Las búsquedas por nombre son exactas (no case-sensitive)
- Las búsquedas avanzadas usan `ilike` para búsquedas parciales
- Todas las operaciones mantienen la integridad referencial de la base de datos
- Los endpoints por nombre devuelven 404 si no se encuentra el registro
- Se mantiene la compatibilidad con los endpoints existentes por ID
