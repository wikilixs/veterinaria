from sqlalchemy import Column, Integer, String, Text, Boolean, Date, Time, ForeignKey, DECIMAL, TIMESTAMP, CheckConstraint
from sqlalchemy.orm import relationship
from .database import Base

class Veterinaria(Base):
    __tablename__ = "veterinaria"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    direccion = Column(String(200))
    telefono = Column(String(20))
    email = Column(String(100), unique=True)
    especialidades = Column(Text)
    horario = Column(String(100))

class Veterinario(Base):
    __tablename__ = "veterinario"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    especialidad = Column(String(100))
    telefono = Column(String(20))
    email = Column(String(100), unique=True)

class Usuario(Base):
    __tablename__ = "usuario"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    apellido = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    telefono = Column(String(20))
    direccion = Column(String(200))

class Mascota(Base):
    __tablename__ = "mascota"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    especie = Column(String(20))
    raza = Column(String(100))
    edad = Column(Integer)
    genero = Column(String(20))
    estado_salud = Column(String(100))
    vacunado = Column(Boolean, default=False)
    esterilizado = Column(Boolean, default=False)
    adoptado = Column(Boolean, default=False)
    ubicacion_actual = Column(Integer, ForeignKey("veterinaria.id"), nullable=True)
    foto_url = Column(Text)
    
    __table_args__ = (
        CheckConstraint("especie IN ('canino', 'felino')", name='mascota_especie_check'),
        CheckConstraint("genero IN ('Masculino', 'Femenino')", name='mascota_genero_check'),
    )

class Adopcion(Base):
    __tablename__ = "adopcion"
    id = Column(Integer, primary_key=True, index=True)
    mascota_id = Column(Integer, ForeignKey("mascota.id", ondelete="CASCADE"))
    usuario_id = Column(Integer, ForeignKey("usuario.id", ondelete="CASCADE"))
    fecha_adopcion = Column(Date)
    estado = Column(String(20), default="pendiente")
    seguimiento_post_adopcion = Column(Text)
    
    __table_args__ = (
        CheckConstraint("estado IN ('pendiente', 'completada', 'cancelada')", name='adopcion_estado_check'),
    )

class Consulta(Base):
    __tablename__ = "consulta"
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuario.id", ondelete="CASCADE"))
    mascota_id = Column(Integer, ForeignKey("mascota.id", ondelete="CASCADE"))
    veterinario_id = Column(Integer, ForeignKey("veterinario.id", ondelete="CASCADE"))
    fecha = Column(Date, nullable=False)
    hora = Column(Time, nullable=False)
    motivo = Column(Text)
    estado = Column(String(20), default="pendiente")
    notas = Column(Text)
    
    __table_args__ = (
        CheckConstraint("estado IN ('pendiente', 'confirmada', 'completada', 'cancelada')", name='consulta_estado_check'),
    )

class Producto(Base):
    __tablename__ = "producto"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    categoria = Column(String(20))
    descripcion = Column(Text)
    precio = Column(DECIMAL(10,2), nullable=False)
    stock = Column(Integer, default=0)
    imagen_url = Column(Text)
    
    __table_args__ = (
        CheckConstraint("categoria IN ('canino', 'felino')", name='producto_categoria_check'),
        CheckConstraint("precio >= 0", name='producto_precio_check'),
        CheckConstraint("stock >= 0", name='producto_stock_check'),
    )

class Carrito(Base):
    __tablename__ = "carrito"
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuario.id", ondelete="CASCADE"))
    fecha_creacion = Column(TIMESTAMP)
    estado = Column(String(20), default="activo")
    
    __table_args__ = (
        CheckConstraint("estado IN ('activo', 'comprado', 'cancelado')", name='carrito_estado_check'),
    )

class CarritoProducto(Base):
    __tablename__ = "carritoproducto"
    id = Column(Integer, primary_key=True, index=True)
    carrito_id = Column(Integer, ForeignKey("carrito.id", ondelete="CASCADE"))
    producto_id = Column(Integer, ForeignKey("producto.id", ondelete="CASCADE"))
    cantidad = Column(Integer, nullable=False)
    
    __table_args__ = (
        CheckConstraint("cantidad > 0", name='carritoproducto_cantidad_check'),
    )
