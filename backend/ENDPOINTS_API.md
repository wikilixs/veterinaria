# Documentación de Endpoints API Veterinaria

Todos los endpoints aceptan y devuelven datos en formato JSON.
La URL base es: `http://localhost:8000`

---

## Veterinaria
- `GET /veterinarias/` — Listar todas
- `GET /veterinarias/{id}` — Obtener por ID
- `POST /veterinarias/` — Crear
- `PUT /veterinarias/{id}` — Actualizar
- `DELETE /veterinarias/{id}` — Eliminar

### Ejemplo GET todas
```js
fetch('http://localhost:8000/veterinarias/')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo GET por ID
```js
fetch('http://localhost:8000/veterinarias/1')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo PUT (actualizar)
```js
fetch('http://localhost:8000/veterinarias/1', {
  method: 'PUT',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    nombre: 'Vet Central Actualizada',
    direccion: 'Calle 456',
    telefono: '123456789',
    email: 'central@vet.com',
    especialidades: 'caninos, felinos',
    horario: '10:00-19:00'
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo DELETE
```js
fetch('http://localhost:8000/veterinarias/1', {
  method: 'DELETE'
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo crear veterinaria (JavaScript fetch)
```js
fetch('http://localhost:8000/veterinarias/', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    nombre: 'Vet Central',
    direccion: 'Calle 123',
    telefono: '123456789',
    email: 'central@vet.com',
    especialidades: 'caninos, felinos',
    horario: '9:00-18:00'
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

---

## Veterinario
- `GET /veterinarios/`
- `GET /veterinarios/{id}`
- `POST /veterinarios/`
- `PUT /veterinarios/{id}`
- `DELETE /veterinarios/{id}`

### Ejemplo GET todas
```js
fetch('http://localhost:8000/veterinarios/')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo GET por ID
```js
fetch('http://localhost:8000/veterinarios/1')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo PUT (actualizar)
```js
fetch('http://localhost:8000/veterinarios/1', {
  method: 'PUT',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    nombre: 'Dr. López Actualizado',
    especialidad: 'Caninos',
    telefono: '987654321',
    email: 'lopez@vet.com'
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo DELETE
```js
fetch('http://localhost:8000/veterinarios/1', {
  method: 'DELETE'
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo crear veterinario
```js
fetch('http://localhost:8000/veterinarios/', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    nombre: 'Dr. López',
    especialidad: 'Felinos',
    telefono: '987654321',
    email: 'lopez@vet.com'
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

---

## Usuario
- `GET /usuarios/`
- `GET /usuarios/{id}`
- `POST /usuarios/`
- `PUT /usuarios/{id}`
- `DELETE /usuarios/{id}`

### Ejemplo GET todas
```js
fetch('http://localhost:8000/usuarios/')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo GET por ID
```js
fetch('http://localhost:8000/usuarios/1')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo PUT (actualizar)
```js
fetch('http://localhost:8000/usuarios/1', {
  method: 'PUT',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    nombre: 'Juan Actualizado',
    apellido: 'Pérez',
    email: 'juan@correo.com',
    telefono: '5551234',
    direccion: 'Av. Siempre Viva 742'
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo DELETE
```js
fetch('http://localhost:8000/usuarios/1', {
  method: 'DELETE'
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo crear usuario
```js
fetch('http://localhost:8000/usuarios/', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    nombre: 'Juan',
    apellido: 'Pérez',
    email: 'juan@correo.com',
    telefono: '5551234',
    direccion: 'Av. Siempre Viva 742'
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

---

## Mascota
- `GET /mascotas/`
- `GET /mascotas/{id}`
- `POST /mascotas/`
- `PUT /mascotas/{id}`
- `DELETE /mascotas/{id}`

### Ejemplo GET todas
```js
fetch('http://localhost:8000/mascotas/')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo GET por ID
```js
fetch('http://localhost:8000/mascotas/1')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo PUT (actualizar)
```js
fetch('http://localhost:8000/mascotas/1', {
  method: 'PUT',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    nombre: 'Firulais Actualizado',
    especie: 'canino',
    raza: 'Labrador',
    edad: 4,
    genero: 'Macho',
    estado_salud: 'Sano',
    vacunado: true,
    esterilizado: true,
    adoptado: true,
    ubicacion_actual: 1,
    foto_url: 'https://ejemplo.com/foto.jpg'
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo DELETE
```js
fetch('http://localhost:8000/mascotas/1', {
  method: 'DELETE'
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo crear mascota
```js
fetch('http://localhost:8000/mascotas/', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    nombre: 'Firulais',
    especie: 'canino',
    raza: 'Labrador',
    edad: 3,
    genero: 'Macho',
    estado_salud: 'Sano',
    vacunado: true,
    esterilizado: false,
    adoptado: false,
    ubicacion_actual: 1,
    foto_url: 'https://ejemplo.com/foto.jpg'
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

---

## Adopción
- `GET /adopciones/`
- `GET /adopciones/{id}`
- `POST /adopciones/`
- `PUT /adopciones/{id}`
- `DELETE /adopciones/{id}`

### Ejemplo GET todas
```js
fetch('http://localhost:8000/adopciones/')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo GET por ID
```js
fetch('http://localhost:8000/adopciones/1')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo PUT (actualizar)
```js
fetch('http://localhost:8000/adopciones/1', {
  method: 'PUT',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    mascota_id: 1,
    usuario_id: 2,
    fecha_adopcion: '2025-08-29',
    estado: 'completada',
    seguimiento_post_adopcion: 'Visita de seguimiento realizada.'
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo DELETE
```js
fetch('http://localhost:8000/adopciones/1', {
  method: 'DELETE'
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo crear adopción
```js
fetch('http://localhost:8000/adopciones/', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    mascota_id: 1,
    usuario_id: 2,
    fecha_adopcion: '2025-08-29',
    estado: 'pendiente',
    seguimiento_post_adopcion: 'Visita de seguimiento en 1 mes.'
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

---

## Consulta
- `GET /consultas/`
- `GET /consultas/{id}`
- `POST /consultas/`
- `PUT /consultas/{id}`
- `DELETE /consultas/{id}`

### Ejemplo GET todas
```js
fetch('http://localhost:8000/consultas/')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo GET por ID
```js
fetch('http://localhost:8000/consultas/1')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo PUT (actualizar)
```js
fetch('http://localhost:8000/consultas/1', {
  method: 'PUT',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    usuario_id: 2,
    mascota_id: 1,
    veterinario_id: 3,
    fecha: '2025-08-29',
    hora: '11:00:00',
    motivo: 'Control anual',
    estado: 'completada',
    notas: 'Todo en orden.'
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo DELETE
```js
fetch('http://localhost:8000/consultas/1', {
  method: 'DELETE'
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo crear consulta
```js
fetch('http://localhost:8000/consultas/', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    usuario_id: 2,
    mascota_id: 1,
    veterinario_id: 3,
    fecha: '2025-08-29',
    hora: '10:30:00',
    motivo: 'Vacunación anual',
    estado: 'pendiente',
    notas: 'Traer carnet de vacunación.'
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

---

## Producto
- `GET /productos/`
- `GET /productos/{id}`
- `POST /productos/`
- `PUT /productos/{id}`
- `DELETE /productos/{id}`

### Ejemplo GET todas
```js
fetch('http://localhost:8000/productos/')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo GET por ID
```js
fetch('http://localhost:8000/productos/1')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo PUT (actualizar)
```js
fetch('http://localhost:8000/productos/1', {
  method: 'PUT',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    nombre: 'Alimento Premium Actualizado',
    categoria: 'canino',
    descripcion: 'Alimento balanceado para perros adultos. Nueva fórmula.',
    precio: 500.00,
    stock: 15,
    imagen_url: 'https://ejemplo.com/alimento.jpg'
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo DELETE
```js
fetch('http://localhost:8000/productos/1', {
  method: 'DELETE'
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo crear producto
```js
fetch('http://localhost:8000/productos/', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    nombre: 'Alimento Premium',
    categoria: 'canino',
    descripcion: 'Alimento balanceado para perros adultos.',
    precio: 450.00,
    stock: 20,
    imagen_url: 'https://ejemplo.com/alimento.jpg'
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

---

## Carrito
- `GET /carritos/`
- `GET /carritos/{id}`
- `POST /carritos/`
- `PUT /carritos/{id}`
- `DELETE /carritos/{id}`

### Ejemplo GET todas
```js
fetch('http://localhost:8000/carritos/')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo GET por ID
```js
fetch('http://localhost:8000/carritos/1')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo PUT (actualizar)
```js
fetch('http://localhost:8000/carritos/1', {
  method: 'PUT',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    usuario_id: 2,
    fecha_creacion: '2025-08-29T10:00:00',
    estado: 'comprado'
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo DELETE
```js
fetch('http://localhost:8000/carritos/1', {
  method: 'DELETE'
})
.then(res => res.json())
.then(data => console.log(data));
```

---

## CarritoProducto
- `GET /carrito_productos/`
- `GET /carrito_productos/{id}`
- `POST /carrito_productos/`
- `PUT /carrito_productos/{id}`
- `DELETE /carrito_productos/{id}`

### Ejemplo GET todas
```js
fetch('http://localhost:8000/carrito_productos/')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo GET por ID
```js
fetch('http://localhost:8000/carrito_productos/1')
  .then(res => res.json())
  .then(data => console.log(data));
```

### Ejemplo PUT (actualizar)
```js
fetch('http://localhost:8000/carrito_productos/1', {
  method: 'PUT',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    carrito_id: 1,
    producto_id: 2,
    cantidad: 3
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

### Ejemplo DELETE
```js
fetch('http://localhost:8000/carrito_productos/1', {
  method: 'DELETE'
})
.then(res => res.json())
.then(data => console.log(data));
```

---

## Notas
- Todos los endpoints POST y PUT requieren el cuerpo en formato JSON.
- Si el endpoint requiere un ID, pásalo en la URL.
- Si tienes dudas sobre los campos, revisa los modelos en `schemas.py`.
- Puedes probar los endpoints en el navegador en `/docs` (Swagger UI) o `/redoc`.
