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

@router.get("/carrito_productos/", response_model=list[schemas.CarritoProducto])
def read_carrito_productos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_carrito_productos(db, skip=skip, limit=limit)

@router.get("/carrito_productos/{carrito_producto_id}", response_model=schemas.CarritoProducto)
def read_carrito_producto(carrito_producto_id: int, db: Session = Depends(get_db)):
    db_carrito_producto = crud.get_carrito_producto(db, carrito_producto_id)
    if db_carrito_producto is None:
        raise HTTPException(status_code=404, detail="CarritoProducto no encontrado")
    return db_carrito_producto

@router.post("/carrito_productos/", response_model=schemas.CarritoProducto)
def create_carrito_producto(carrito_producto: schemas.CarritoProductoCreate, db: Session = Depends(get_db)):
    return crud.create_carrito_producto(db, carrito_producto)

@router.put("/carrito_productos/{carrito_producto_id}", response_model=schemas.CarritoProducto)
def update_carrito_producto(carrito_producto_id: int, carrito_producto: schemas.CarritoProductoCreate, db: Session = Depends(get_db)):
    db_carrito_producto = crud.update_carrito_producto(db, carrito_producto_id, carrito_producto)
    if db_carrito_producto is None:
        raise HTTPException(status_code=404, detail="CarritoProducto no encontrado")
    return db_carrito_producto

@router.delete("/carrito_productos/{carrito_producto_id}", response_model=schemas.CarritoProducto)
def delete_carrito_producto(carrito_producto_id: int, db: Session = Depends(get_db)):
    db_carrito_producto = crud.delete_carrito_producto(db, carrito_producto_id)
    if db_carrito_producto is None:
        raise HTTPException(status_code=404, detail="CarritoProducto no encontrado")
    return db_carrito_producto
