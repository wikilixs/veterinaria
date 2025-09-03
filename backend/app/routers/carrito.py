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

@router.get("/carritos/", response_model=list[schemas.Carrito])
def read_carritos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_carritos(db, skip=skip, limit=limit)

@router.get("/carritos/{carrito_id}", response_model=schemas.Carrito)
def read_carrito(carrito_id: int, db: Session = Depends(get_db)):
    db_carrito = crud.get_carrito(db, carrito_id)
    if db_carrito is None:
        raise HTTPException(status_code=404, detail="Carrito no encontrado")
    return db_carrito

@router.post("/carritos/", response_model=schemas.Carrito)
def create_carrito(carrito: schemas.CarritoCreate, db: Session = Depends(get_db)):
    return crud.create_carrito(db, carrito)

@router.put("/carritos/{carrito_id}", response_model=schemas.Carrito)
def update_carrito(carrito_id: int, carrito: schemas.CarritoCreate, db: Session = Depends(get_db)):
    db_carrito = crud.update_carrito(db, carrito_id, carrito)
    if db_carrito is None:
        raise HTTPException(status_code=404, detail="Carrito no encontrado")
    return db_carrito

@router.delete("/carritos/{carrito_id}", response_model=schemas.Carrito)
def delete_carrito(carrito_id: int, db: Session = Depends(get_db)):
    db_carrito = crud.delete_carrito(db, carrito_id)
    if db_carrito is None:
        raise HTTPException(status_code=404, detail="Carrito no encontrado")
    return db_carrito
