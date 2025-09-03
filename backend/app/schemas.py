from pydantic import BaseModel
from typing import Optional

class VeterinariaBase(BaseModel):
    nombre: str
    direccion: Optional[str] = None
    telefono: Optional[str] = None
    email: str
    especialidades: Optional[str] = None
    horario: Optional[str] = None
class VeterinariaCreate(VeterinariaBase):
    pass
class Veterinaria(VeterinariaBase):
    id: int
    class Config:
        from_attributes = True

class VeterinarioBase(BaseModel):
    nombre: str
    especialidad: Optional[str] = None
    telefono: Optional[str] = None
    email: str
class VeterinarioCreate(VeterinarioBase):
    pass
class Veterinario(VeterinarioBase):
    id: int
    class Config:
        from_attributes = True

class UsuarioBase(BaseModel):
    nombre: str
    apellido: str
    email: str
    telefono: Optional[str] = None
    direccion: Optional[str] = None
class UsuarioCreate(UsuarioBase):
    pass
class Usuario(UsuarioBase):
    id: int
    class Config:
        from_attributes = True

class MascotaBase(BaseModel):
    nombre: str
    especie: str
    raza: Optional[str] = None
    edad: Optional[int] = None
    genero: Optional[str] = None
    estado_salud: Optional[str] = None
    vacunado: Optional[bool] = False
    esterilizado: Optional[bool] = False
    adoptado: Optional[bool] = False
    ubicacion_actual: Optional[int] = None
    foto_url: Optional[str] = None
class MascotaCreate(MascotaBase):
    pass
class Mascota(MascotaBase):
    id: int
    class Config:
        from_attributes = True


# ...agrega los demás esquemas siguiendo el mismo patrón...

# Adopcion
from datetime import date
class AdopcionBase(BaseModel):
    mascota_id: int
    usuario_id: int
    fecha_adopcion: Optional[date] = None
    estado: Optional[str] = 'pendiente'
    seguimiento_post_adopcion: Optional[str] = None
class AdopcionCreate(AdopcionBase):
    pass
class Adopcion(AdopcionBase):
    id: int
    class Config:
        from_attributes = True

# Consulta
from datetime import time
class ConsultaBase(BaseModel):
    usuario_id: int
    mascota_id: int
    veterinario_id: int
    fecha: date
    hora: time
    motivo: Optional[str] = None
    estado: Optional[str] = 'pendiente'
    notas: Optional[str] = None
class ConsultaCreate(ConsultaBase):
    pass
class Consulta(ConsultaBase):
    id: int
    class Config:
        from_attributes = True

# Esquema para mostrar nombres en vez de IDs en Consulta
class ConsultaDetalle(BaseModel):
    id: int
    usuario_id: int
    usuario_nombre: str
    mascota_id: int
    mascota_nombre: str
    veterinario_id: int
    veterinario_nombre: str
    fecha: date
    hora: time
    motivo: Optional[str] = None
    estado: Optional[str] = 'pendiente'
    notas: Optional[str] = None
    class Config:
        from_attributes = True

# Producto
class ProductoBase(BaseModel):
    nombre: str
    categoria: str
    descripcion: Optional[str] = None
    precio: float
    stock: Optional[int] = 0
    imagen_url: Optional[str] = None
class ProductoCreate(ProductoBase):
    pass
class Producto(ProductoBase):
    id: int
    class Config:
        from_attributes = True

# Carrito
from datetime import datetime
class CarritoBase(BaseModel):
    usuario_id: int
    fecha_creacion: Optional[datetime] = None
    estado: Optional[str] = 'activo'
class CarritoCreate(CarritoBase):
    pass
class Carrito(CarritoBase):
    id: int
    class Config:
        from_attributes = True

# CarritoProducto
class CarritoProductoBase(BaseModel):
    carrito_id: int
    producto_id: int
    cantidad: int
class CarritoProductoCreate(CarritoProductoBase):
    pass
class CarritoProducto(CarritoProductoBase):
    id: int
    class Config:
        from_attributes = True
