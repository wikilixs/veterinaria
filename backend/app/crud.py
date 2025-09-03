from sqlalchemy.orm import Session
from . import models, schemas

# CRUD para Veterinaria

def get_veterinarias(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Veterinaria).offset(skip).limit(limit).all()

def get_veterinaria(db: Session, veterinaria_id: int):
    return db.query(models.Veterinaria).filter(models.Veterinaria.id == veterinaria_id).first()

def get_veterinaria_by_nombre(db: Session, nombre: str):
    return db.query(models.Veterinaria).filter(models.Veterinaria.nombre == nombre).first()

def create_veterinaria(db: Session, veterinaria: schemas.VeterinariaCreate):
    db_veterinaria = models.Veterinaria(**veterinaria.dict())
    db.add(db_veterinaria)
    db.commit()
    db.refresh(db_veterinaria)
    return db_veterinaria

def update_veterinaria(db: Session, veterinaria_id: int, veterinaria: schemas.VeterinariaCreate):
    db_veterinaria = get_veterinaria(db, veterinaria_id)
    if db_veterinaria:
        for key, value in veterinaria.dict().items():
            setattr(db_veterinaria, key, value)
        db.commit()
        db.refresh(db_veterinaria)
    return db_veterinaria

def update_veterinaria_by_nombre(db: Session, nombre: str, veterinaria: schemas.VeterinariaCreate):
    db_veterinaria = get_veterinaria_by_nombre(db, nombre)
    if db_veterinaria:
        for key, value in veterinaria.dict().items():
            setattr(db_veterinaria, key, value)
        db.commit()
        db.refresh(db_veterinaria)
    return db_veterinaria

def delete_veterinaria(db: Session, veterinaria_id: int):
    db_veterinaria = get_veterinaria(db, veterinaria_id)
    if db_veterinaria:
        db.delete(db_veterinaria)
        db.commit()
    return db_veterinaria

def delete_veterinaria_by_nombre(db: Session, nombre: str):
    db_veterinaria = get_veterinaria_by_nombre(db, nombre)
    if db_veterinaria:
        db.delete(db_veterinaria)
        db.commit()
    return db_veterinaria

# CRUD para Veterinario
def get_veterinarios(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Veterinario).offset(skip).limit(limit).all()

def get_veterinario(db: Session, veterinario_id: int):
    return db.query(models.Veterinario).filter(models.Veterinario.id == veterinario_id).first()

def get_veterinario_by_nombre(db: Session, nombre: str):
    return db.query(models.Veterinario).filter(models.Veterinario.nombre == nombre).first()

def create_veterinario(db: Session, veterinario: schemas.VeterinarioCreate):
    db_veterinario = models.Veterinario(**veterinario.dict())
    db.add(db_veterinario)
    db.commit()
    db.refresh(db_veterinario)
    return db_veterinario

def update_veterinario(db: Session, veterinario_id: int, veterinario: schemas.VeterinarioCreate):
    db_veterinario = get_veterinario(db, veterinario_id)
    if db_veterinario:
        for key, value in veterinario.dict().items():
            setattr(db_veterinario, key, value)
        db.commit()
        db.refresh(db_veterinario)
    return db_veterinario

def update_veterinario_by_nombre(db: Session, nombre: str, veterinario: schemas.VeterinarioCreate):
    db_veterinario = get_veterinario_by_nombre(db, nombre)
    if db_veterinario:
        for key, value in veterinario.dict().items():
            setattr(db_veterinario, key, value)
        db.commit()
        db.refresh(db_veterinario)
    return db_veterinario

def delete_veterinario(db: Session, veterinario_id: int):
    db_veterinario = get_veterinario(db, veterinario_id)
    if db_veterinario:
        db.delete(db_veterinario)
        db.commit()
    return db_veterinario

def delete_veterinario_by_nombre(db: Session, nombre: str):
    db_veterinario = get_veterinario_by_nombre(db, nombre)
    if db_veterinario:
        db.delete(db_veterinario)
        db.commit()
    return db_veterinario

# CRUD para Usuario
def get_usuarios(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Usuario).offset(skip).limit(limit).all()

def get_usuario(db: Session, usuario_id: int):
    return db.query(models.Usuario).filter(models.Usuario.id == usuario_id).first()

def get_usuario_by_nombre(db: Session, nombre: str):
    return db.query(models.Usuario).filter(models.Usuario.nombre == nombre).first()

def get_usuario_by_email(db: Session, email: str):
    return db.query(models.Usuario).filter(models.Usuario.email == email).first()

def create_usuario(db: Session, usuario: schemas.UsuarioCreate):
    db_usuario = models.Usuario(**usuario.dict())
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario

def update_usuario(db: Session, usuario_id: int, usuario: schemas.UsuarioCreate):
    db_usuario = get_usuario(db, usuario_id)
    if db_usuario:
        for key, value in usuario.dict().items():
            setattr(db_usuario, key, value)
        db.commit()
        db.refresh(db_usuario)
    return db_usuario

def update_usuario_by_nombre(db: Session, nombre: str, usuario: schemas.UsuarioCreate):
    db_usuario = get_usuario_by_nombre(db, nombre)
    if db_usuario:
        for key, value in usuario.dict().items():
            setattr(db_usuario, key, value)
        db.commit()
        db.refresh(db_usuario)
    return db_usuario

def delete_usuario(db: Session, usuario_id: int):
    db_usuario = get_usuario(db, usuario_id)
    if db_usuario:
        db.delete(db_usuario)
        db.commit()
    return db_usuario

def delete_usuario_by_nombre(db: Session, nombre: str):
    db_usuario = get_usuario_by_nombre(db, nombre)
    if db_usuario:
        db.delete(db_usuario)
        db.commit()
    return db_usuario

# CRUD para Mascota
def get_mascotas(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Mascota).offset(skip).limit(limit).all()

def get_mascota(db: Session, mascota_id: int):
    return db.query(models.Mascota).filter(models.Mascota.id == mascota_id).first()

def get_mascota_by_nombre(db: Session, nombre: str):
    return db.query(models.Mascota).filter(models.Mascota.nombre == nombre).first()

def get_mascotas_by_especie(db: Session, especie: str):
    return db.query(models.Mascota).filter(models.Mascota.especie == especie).all()

def get_mascotas_disponibles(db: Session):
    return db.query(models.Mascota).filter(models.Mascota.adoptado == False).all()

def create_mascota(db: Session, mascota: schemas.MascotaCreate):
    db_mascota = models.Mascota(**mascota.dict())
    db.add(db_mascota)
    db.commit()
    db.refresh(db_mascota)
    return db_mascota

def update_mascota(db: Session, mascota_id: int, mascota: schemas.MascotaCreate):
    db_mascota = get_mascota(db, mascota_id)
    if db_mascota:
        for key, value in mascota.dict().items():
            setattr(db_mascota, key, value)
        db.commit()
        db.refresh(db_mascota)
    return db_mascota

def update_mascota_by_nombre(db: Session, nombre: str, mascota: schemas.MascotaCreate):
    db_mascota = get_mascota_by_nombre(db, nombre)
    if db_mascota:
        for key, value in mascota.dict().items():
            setattr(db_mascota, key, value)
        db.commit()
        db.refresh(db_mascota)
    return db_mascota

def delete_mascota(db: Session, mascota_id: int):
    db_mascota = get_mascota(db, mascota_id)
    if db_mascota:
        db.delete(db_mascota)
        db.commit()
    return db_mascota

def delete_mascota_by_nombre(db: Session, nombre: str):
    db_mascota = get_mascota_by_nombre(db, nombre)
    if db_mascota:
        db.delete(db_mascota)
        db.commit()
    return db_mascota

# CRUD para Adopcion
def get_adopciones(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Adopcion).offset(skip).limit(limit).all()

def get_adopcion(db: Session, adopcion_id: int):
    return db.query(models.Adopcion).filter(models.Adopcion.id == adopcion_id).first()

def get_adopciones_by_estado(db: Session, estado: str):
    return db.query(models.Adopcion).filter(models.Adopcion.estado == estado).all()

def get_adopciones_by_usuario(db: Session, usuario_id: int):
    return db.query(models.Adopcion).filter(models.Adopcion.usuario_id == usuario_id).all()

def get_adopciones_by_mascota(db: Session, mascota_id: int):
    return db.query(models.Adopcion).filter(models.Adopcion.mascota_id == mascota_id).all()

def create_adopcion(db: Session, adopcion: schemas.AdopcionCreate):
    db_adopcion = models.Adopcion(**adopcion.dict())
    db.add(db_adopcion)
    db.commit()
    db.refresh(db_adopcion)
    return db_adopcion

def update_adopcion(db: Session, adopcion_id: int, adopcion: schemas.AdopcionCreate):
    db_adopcion = get_adopcion(db, adopcion_id)
    if db_adopcion:
        for key, value in adopcion.dict().items():
            setattr(db_adopcion, key, value)
        db.commit()
        db.refresh(db_adopcion)
    return db_adopcion

def delete_adopcion(db: Session, adopcion_id: int):
    db_adopcion = get_adopcion(db, adopcion_id)
    if db_adopcion:
        db.delete(db_adopcion)
        db.commit()
    return db_adopcion

# CRUD para Consulta
def get_consultas(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Consulta).offset(skip).limit(limit).all()

def get_consulta(db: Session, consulta_id: int):
    return db.query(models.Consulta).filter(models.Consulta.id == consulta_id).first()

def get_consultas_by_estado(db: Session, estado: str):
    return db.query(models.Consulta).filter(models.Consulta.estado == estado).all()

def get_consultas_by_usuario(db: Session, usuario_id: int):
    return db.query(models.Consulta).filter(models.Consulta.usuario_id == usuario_id).all()

def get_consultas_by_veterinario(db: Session, veterinario_id: int):
    return db.query(models.Consulta).filter(models.Consulta.veterinario_id == veterinario_id).all()

def get_consultas_by_fecha(db: Session, fecha):
    return db.query(models.Consulta).filter(models.Consulta.fecha == fecha).all()

def create_consulta(db: Session, consulta: schemas.ConsultaCreate):
    db_consulta = models.Consulta(**consulta.dict())
    db.add(db_consulta)
    db.commit()
    db.refresh(db_consulta)
    return db_consulta

def update_consulta(db: Session, consulta_id: int, consulta: schemas.ConsultaCreate):
    db_consulta = get_consulta(db, consulta_id)
    if db_consulta:
        for key, value in consulta.dict().items():
            setattr(db_consulta, key, value)
        db.commit()
        db.refresh(db_consulta)
    return db_consulta

def delete_consulta(db: Session, consulta_id: int):
    db_consulta = get_consulta(db, consulta_id)
    if db_consulta:
        db.delete(db_consulta)
        db.commit()
    return db_consulta

# CRUD para Producto
def get_productos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Producto).offset(skip).limit(limit).all()

def get_producto(db: Session, producto_id: int):
    return db.query(models.Producto).filter(models.Producto.id == producto_id).first()

def get_producto_by_nombre(db: Session, nombre: str):
    return db.query(models.Producto).filter(models.Producto.nombre == nombre).first()

def get_productos_by_categoria(db: Session, categoria: str):
    return db.query(models.Producto).filter(models.Producto.categoria == categoria).all()

def get_productos_by_stock(db: Session, stock_minimo: int = 0):
    return db.query(models.Producto).filter(models.Producto.stock > stock_minimo).all()

def create_producto(db: Session, producto: schemas.ProductoCreate):
    db_producto = models.Producto(**producto.dict())
    db.add(db_producto)
    db.commit()
    db.refresh(db_producto)
    return db_producto

def update_producto(db: Session, producto_id: int, producto: schemas.ProductoCreate):
    db_producto = get_producto(db, producto_id)
    if db_producto:
        for key, value in producto.dict().items():
            setattr(db_producto, key, value)
        db.commit()
        db.refresh(db_producto)
    return db_producto

def update_producto_by_nombre(db: Session, nombre: str, producto: schemas.ProductoCreate):
    db_producto = get_producto_by_nombre(db, nombre)
    if db_producto:
        for key, value in producto.dict().items():
            setattr(db_producto, key, value)
        db.commit()
        db.refresh(db_producto)
    return db_producto

def delete_producto(db: Session, producto_id: int):
    db_producto = get_producto(db, producto_id)
    if db_producto:
        db.delete(db_producto)
        db.commit()
    return db_producto

def delete_producto_by_nombre(db: Session, nombre: str):
    db_producto = get_producto_by_nombre(db, nombre)
    if db_producto:
        db.delete(db_producto)
        db.commit()
    return db_producto

# CRUD para Carrito
def get_carritos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Carrito).offset(skip).limit(limit).all()

def get_carrito(db: Session, carrito_id: int):
    return db.query(models.Carrito).filter(models.Carrito.id == carrito_id).first()

def get_carrito_by_usuario(db: Session, usuario_id: int):
    return db.query(models.Carrito).filter(models.Carrito.usuario_id == usuario_id).filter(models.Carrito.estado == "activo").first()

def get_carritos_by_estado(db: Session, estado: str):
    return db.query(models.Carrito).filter(models.Carrito.estado == estado).all()

def create_carrito(db: Session, carrito: schemas.CarritoCreate):
    db_carrito = models.Carrito(**carrito.dict())
    db.add(db_carrito)
    db.commit()
    db.refresh(db_carrito)
    return db_carrito

def update_carrito(db: Session, carrito_id: int, carrito: schemas.CarritoCreate):
    db_carrito = get_carrito(db, carrito_id)
    if db_carrito:
        for key, value in carrito.dict().items():
            setattr(db_carrito, key, value)
        db.commit()
        db.refresh(db_carrito)
    return db_carrito

def delete_carrito(db: Session, carrito_id: int):
    db_carrito = get_carrito(db, carrito_id)
    if db_carrito:
        db.delete(db_carrito)
        db.commit()
    return db_carrito

# CRUD para CarritoProducto
def get_carrito_productos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.CarritoProducto).offset(skip).limit(limit).all()

def get_carrito_producto(db: Session, carrito_producto_id: int):
    return db.query(models.CarritoProducto).filter(models.CarritoProducto.id == carrito_producto_id).first()

def get_productos_en_carrito(db: Session, carrito_id: int):
    return db.query(models.CarritoProducto).filter(models.CarritoProducto.carrito_id == carrito_id).all()

def create_carrito_producto(db: Session, carrito_producto: schemas.CarritoProductoCreate):
    db_carrito_producto = models.CarritoProducto(**carrito_producto.dict())
    db.add(db_carrito_producto)
    db.commit()
    db.refresh(db_carrito_producto)
    return db_carrito_producto

def update_carrito_producto(db: Session, carrito_producto_id: int, carrito_producto: schemas.CarritoProductoCreate):
    db_carrito_producto = get_carrito_producto(db, carrito_producto_id)
    if db_carrito_producto:
        for key, value in carrito_producto.dict().items():
            setattr(db_carrito_producto, key, value)
        db.commit()
        db.refresh(db_carrito_producto)
    return db_carrito_producto

def delete_carrito_producto(db: Session, carrito_producto_id: int):
    db_carrito_producto = get_carrito_producto(db, carrito_producto_id)
    if db_carrito_producto:
        db.delete(db_carrito_producto)
        db.commit()
    return db_carrito_producto

# Funciones de búsqueda avanzada
def buscar_mascotas(db: Session, nombre: str = None, especie: str = None, raza: str = None, adoptado: bool = None):
    query = db.query(models.Mascota)
    
    if nombre:
        query = query.filter(models.Mascota.nombre.ilike(f"%{nombre}%"))
    if especie:
        query = query.filter(models.Mascota.especie == especie)
    if raza:
        query = query.filter(models.Mascota.raza.ilike(f"%{raza}%"))
    if adoptado is not None:
        query = query.filter(models.Mascota.adoptado == adoptado)
    
    return query.all()

def buscar_productos(db: Session, nombre: str = None, categoria: str = None, precio_min: float = None, precio_max: float = None):
    query = db.query(models.Producto)
    
    if nombre:
        query = query.filter(models.Producto.nombre.ilike(f"%{nombre}%"))
    if categoria:
        query = query.filter(models.Producto.categoria == categoria)
    if precio_min is not None:
        query = query.filter(models.Producto.precio >= precio_min)
    if precio_max is not None:
        query = query.filter(models.Producto.precio <= precio_max)
    
    return query.all()

def buscar_usuarios(db: Session, nombre: str = None, apellido: str = None, email: str = None):
    query = db.query(models.Usuario)
    
    if nombre:
        query = query.filter(models.Usuario.nombre.ilike(f"%{nombre}%"))
    if apellido:
        query = query.filter(models.Usuario.apellido.ilike(f"%{apellido}%"))
    if email:
        query = query.filter(models.Usuario.email.ilike(f"%{email}%"))
    
    return query.all()

def buscar_veterinarios(db: Session, nombre: str = None, especialidad: str = None):
    query = db.query(models.Veterinario)
    
    if nombre:
        query = query.filter(models.Veterinario.nombre.ilike(f"%{nombre}%"))
    if especialidad:
        query = query.filter(models.Veterinario.especialidad.ilike(f"%{especialidad}%"))
    
    return query.all()
