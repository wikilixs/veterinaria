from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, schemas, database

router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/productos/", response_model=list[schemas.Producto])
def read_productos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_productos(db, skip=skip, limit=limit)

@router.get("/productos/{producto_id}", response_model=schemas.Producto)
def read_producto(producto_id: int, db: Session = Depends(get_db)):
    db_producto = crud.get_producto(db, producto_id)
    if db_producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db_producto

@router.get("/productos/nombre/{nombre}", response_model=schemas.Producto)
def read_producto_by_nombre(nombre: str, db: Session = Depends(get_db)):
    db_producto = crud.get_producto_by_nombre(db, nombre)
    if db_producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db_producto

@router.get("/productos/categoria/{categoria}", response_model=list[schemas.Producto])
def read_productos_by_categoria(categoria: str, db: Session = Depends(get_db)):
    return crud.get_productos_by_categoria(db, categoria)

@router.get("/productos/stock/{stock_minimo}", response_model=list[schemas.Producto])
def read_productos_by_stock(stock_minimo: int = 0, db: Session = Depends(get_db)):
    return crud.get_productos_by_stock(db, stock_minimo)

@router.post("/productos/", response_model=schemas.Producto)
def create_producto(producto: schemas.ProductoCreate, db: Session = Depends(get_db)):
    return crud.create_producto(db, producto)

@router.put("/productos/{producto_id}", response_model=schemas.Producto)
def update_producto(producto_id: int, producto: schemas.ProductoCreate, db: Session = Depends(get_db)):
    db_producto = crud.update_producto(db, producto_id, producto)
    if db_producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db_producto

@router.put("/productos/nombre/{nombre}", response_model=schemas.Producto)
def update_producto_by_nombre(nombre: str, producto: schemas.ProductoCreate, db: Session = Depends(get_db)):
    db_producto = crud.update_producto_by_nombre(db, nombre, producto)
    if db_producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db_producto

@router.delete("/productos/{producto_id}", response_model=schemas.Producto)
def delete_producto(producto_id: int, db: Session = Depends(get_db)):
    db_producto = crud.delete_producto(db, producto_id)
    if db_producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db_producto

@router.delete("/productos/nombre/{nombre}", response_model=schemas.Producto)
def delete_producto_by_nombre(nombre: str, db: Session = Depends(get_db)):
    db_producto = crud.delete_producto_by_nombre(db, nombre)
    if db_producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db_producto

@router.get("/productos/buscar/", response_model=list[schemas.Producto])
def buscar_productos(
    nombre: str = None, 
    categoria: str = None, 
    precio_min: float = None, 
    precio_max: float = None,
    db: Session = Depends(get_db)
):
    return crud.buscar_productos(db, nombre=nombre, categoria=categoria, precio_min=precio_min, precio_max=precio_max)
