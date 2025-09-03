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

@router.get("/veterinarias/", response_model=list[schemas.Veterinaria])
def read_veterinarias(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_veterinarias(db, skip=skip, limit=limit)

@router.get("/veterinarias/{veterinaria_id}", response_model=schemas.Veterinaria)
def read_veterinaria(veterinaria_id: int, db: Session = Depends(get_db)):
    db_veterinaria = crud.get_veterinaria(db, veterinaria_id)
    if db_veterinaria is None:
        raise HTTPException(status_code=404, detail="Veterinaria no encontrada")
    return db_veterinaria

@router.get("/veterinarias/nombre/{nombre}", response_model=schemas.Veterinaria)
def read_veterinaria_by_nombre(nombre: str, db: Session = Depends(get_db)):
    db_veterinaria = crud.get_veterinaria_by_nombre(db, nombre)
    if db_veterinaria is None:
        raise HTTPException(status_code=404, detail="Veterinaria no encontrada")
    return db_veterinaria

@router.post("/veterinarias/", response_model=schemas.Veterinaria)
def create_veterinaria(veterinaria: schemas.VeterinariaCreate, db: Session = Depends(get_db)):
    return crud.create_veterinaria(db, veterinaria)

@router.put("/veterinarias/{veterinaria_id}", response_model=schemas.Veterinaria)
def update_veterinaria(veterinaria_id: int, veterinaria: schemas.VeterinariaCreate, db: Session = Depends(get_db)):
    db_veterinaria = crud.update_veterinaria(db, veterinaria_id, veterinaria)
    if db_veterinaria is None:
        raise HTTPException(status_code=404, detail="Veterinaria no encontrada")
    return db_veterinaria

@router.put("/veterinarias/nombre/{nombre}", response_model=schemas.Veterinaria)
def update_veterinaria_by_nombre(nombre: str, veterinaria: schemas.VeterinariaCreate, db: Session = Depends(get_db)):
    db_veterinaria = crud.update_veterinaria_by_nombre(db, nombre, veterinaria)
    if db_veterinaria is None:
        raise HTTPException(status_code=404, detail="Veterinaria no encontrada")
    return db_veterinaria

@router.delete("/veterinarias/{veterinaria_id}", response_model=schemas.Veterinaria)
def delete_veterinaria(veterinaria_id: int, db: Session = Depends(get_db)):
    db_veterinaria = crud.delete_veterinaria(db, veterinaria_id)
    if db_veterinaria is None:
        raise HTTPException(status_code=404, detail="Veterinaria no encontrada")
    return db_veterinaria

@router.delete("/veterinarias/nombre/{nombre}", response_model=schemas.Veterinaria)
def delete_veterinaria_by_nombre(nombre: str, db: Session = Depends(get_db)):
    db_veterinaria = crud.delete_veterinaria_by_nombre(db, nombre)
    if db_veterinaria is None:
        raise HTTPException(status_code=404, detail="Veterinaria no encontrada")
    return db_veterinaria
