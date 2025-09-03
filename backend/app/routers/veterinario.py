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

@router.get("/veterinarios/", response_model=list[schemas.Veterinario])
def read_veterinarios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_veterinarios(db, skip=skip, limit=limit)

@router.get("/veterinarios/{veterinario_id}", response_model=schemas.Veterinario)
def read_veterinario(veterinario_id: int, db: Session = Depends(get_db)):
    db_veterinario = crud.get_veterinario(db, veterinario_id)
    if db_veterinario is None:
        raise HTTPException(status_code=404, detail="Veterinario no encontrado")
    return db_veterinario

@router.get("/veterinarios/nombre/{nombre}", response_model=schemas.Veterinario)
def read_veterinario_by_nombre(nombre: str, db: Session = Depends(get_db)):
    db_veterinario = crud.get_veterinario_by_nombre(db, nombre)
    if db_veterinario is None:
        raise HTTPException(status_code=404, detail="Veterinario no encontrado")
    return db_veterinario

@router.post("/veterinarios/", response_model=schemas.Veterinario)
def create_veterinario(veterinario: schemas.VeterinarioCreate, db: Session = Depends(get_db)):
    return crud.create_veterinario(db, veterinario)

@router.put("/veterinarios/{veterinario_id}", response_model=schemas.Veterinario)
def update_veterinario(veterinario_id: int, veterinario: schemas.VeterinarioCreate, db: Session = Depends(get_db)):
    db_veterinario = crud.update_veterinario(db, veterinario_id, veterinario)
    if db_veterinario is None:
        raise HTTPException(status_code=404, detail="Veterinario no encontrado")
    return db_veterinario

@router.put("/veterinarios/nombre/{nombre}", response_model=schemas.Veterinario)
def update_veterinario_by_nombre(nombre: str, veterinario: schemas.VeterinarioCreate, db: Session = Depends(get_db)):
    db_veterinario = crud.update_veterinario_by_nombre(db, nombre, veterinario)
    if db_veterinario is None:
        raise HTTPException(status_code=404, detail="Veterinario no encontrado")
    return db_veterinario

@router.delete("/veterinarios/{veterinario_id}", response_model=schemas.Veterinario)
def delete_veterinario(veterinario_id: int, db: Session = Depends(get_db)):
    db_veterinario = crud.delete_veterinario(db, veterinario_id)
    if db_veterinario is None:
        raise HTTPException(status_code=404, detail="Veterinario no encontrado")
    return db_veterinario

@router.delete("/veterinarios/nombre/{nombre}", response_model=schemas.Veterinario)
def delete_veterinario_by_nombre(nombre: str, db: Session = Depends(get_db)):
    db_veterinario = crud.delete_veterinario_by_nombre(db, nombre)
    if db_veterinario is None:
        raise HTTPException(status_code=404, detail="Veterinario no encontrado")
    return db_veterinario

@router.get("/veterinarios/buscar/", response_model=list[schemas.Veterinario])
def buscar_veterinarios(
    nombre: str = None, 
    especialidad: str = None,
    db: Session = Depends(get_db)
):
    return crud.buscar_veterinarios(db, nombre=nombre, especialidad=especialidad)
