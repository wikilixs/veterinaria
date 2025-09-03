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

@router.get("/adopciones/", response_model=list[schemas.Adopcion])
def read_adopciones(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_adopciones(db, skip=skip, limit=limit)

@router.get("/adopciones/{adopcion_id}", response_model=schemas.Adopcion)
def read_adopcion(adopcion_id: int, db: Session = Depends(get_db)):
    db_adopcion = crud.get_adopcion(db, adopcion_id)
    if db_adopcion is None:
        raise HTTPException(status_code=404, detail="Adopción no encontrada")
    return db_adopcion

@router.post("/adopciones/", response_model=schemas.Adopcion)
def create_adopcion(adopcion: schemas.AdopcionCreate, db: Session = Depends(get_db)):
    return crud.create_adopcion(db, adopcion)

@router.put("/adopciones/{adopcion_id}", response_model=schemas.Adopcion)
def update_adopcion(adopcion_id: int, adopcion: schemas.AdopcionCreate, db: Session = Depends(get_db)):
    db_adopcion = crud.update_adopcion(db, adopcion_id, adopcion)
    if db_adopcion is None:
        raise HTTPException(status_code=404, detail="Adopción no encontrada")
    return db_adopcion

@router.delete("/adopciones/{adopcion_id}", response_model=schemas.Adopcion)
def delete_adopcion(adopcion_id: int, db: Session = Depends(get_db)):
    db_adopcion = crud.delete_adopcion(db, adopcion_id)
    if db_adopcion is None:
        raise HTTPException(status_code=404, detail="Adopción no encontrada")
    return db_adopcion
