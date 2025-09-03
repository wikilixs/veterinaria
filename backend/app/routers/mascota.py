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

@router.get("/mascotas/", response_model=list[schemas.Mascota])
def read_mascotas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_mascotas(db, skip=skip, limit=limit)

@router.get("/mascotas/{mascota_id}", response_model=schemas.Mascota)
def read_mascota(mascota_id: int, db: Session = Depends(get_db)):
    db_mascota = crud.get_mascota(db, mascota_id)
    if db_mascota is None:
        raise HTTPException(status_code=404, detail="Mascota no encontrada")
    return db_mascota

@router.get("/mascotas/nombre/{nombre}", response_model=schemas.Mascota)
def read_mascota_by_nombre(nombre: str, db: Session = Depends(get_db)):
    db_mascota = crud.get_mascota_by_nombre(db, nombre)
    if db_mascota is None:
        raise HTTPException(status_code=404, detail="Mascota no encontrada")
    return db_mascota

@router.get("/mascotas/especie/{especie}", response_model=list[schemas.Mascota])
def read_mascotas_by_especie(especie: str, db: Session = Depends(get_db)):
    return crud.get_mascotas_by_especie(db, especie)

@router.get("/mascotas/disponibles/", response_model=list[schemas.Mascota])
def read_mascotas_disponibles(db: Session = Depends(get_db)):
    return crud.get_mascotas_disponibles(db)

@router.post("/mascotas/", response_model=schemas.Mascota)
def create_mascota(mascota: schemas.MascotaCreate, db: Session = Depends(get_db)):
    return crud.create_mascota(db, mascota)

@router.put("/mascotas/{mascota_id}", response_model=schemas.Mascota)
def update_mascota(mascota_id: int, mascota: schemas.MascotaCreate, db: Session = Depends(get_db)):
    db_mascota = crud.update_mascota(db, mascota_id, mascota)
    if db_mascota is None:
        raise HTTPException(status_code=404, detail="Mascota no encontrada")
    return db_mascota

@router.put("/mascotas/nombre/{nombre}", response_model=schemas.Mascota)
def update_mascota_by_nombre(nombre: str, mascota: schemas.MascotaCreate, db: Session = Depends(get_db)):
    db_mascota = crud.update_mascota_by_nombre(db, nombre, mascota)
    if db_mascota is None:
        raise HTTPException(status_code=404, detail="Mascota no encontrada")
    return db_mascota

@router.delete("/mascotas/{mascota_id}", response_model=schemas.Mascota)
def delete_mascota(mascota_id: int, db: Session = Depends(get_db)):
    db_mascota = crud.delete_mascota(db, mascota_id)
    if db_mascota is None:
        raise HTTPException(status_code=404, detail="Mascota no encontrada")
    return db_mascota

@router.delete("/mascotas/nombre/{nombre}", response_model=schemas.Mascota)
def delete_mascota_by_nombre(nombre: str, db: Session = Depends(get_db)):
    db_mascota = crud.delete_mascota_by_nombre(db, nombre)
    if db_mascota is None:
        raise HTTPException(status_code=404, detail="Mascota no encontrada")
    return db_mascota

@router.get("/mascotas/buscar/", response_model=list[schemas.Mascota])
def buscar_mascotas(
    nombre: str = None, 
    especie: str = None, 
    raza: str = None, 
    adoptado: bool = None,
    db: Session = Depends(get_db)
):
    return crud.buscar_mascotas(db, nombre=nombre, especie=especie, raza=raza, adoptado=adoptado)
