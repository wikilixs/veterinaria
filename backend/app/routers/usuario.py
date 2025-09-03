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

@router.get("/usuarios/", response_model=list[schemas.Usuario])
def read_usuarios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_usuarios(db, skip=skip, limit=limit)

@router.get("/usuarios/{usuario_id}", response_model=schemas.Usuario)
def read_usuario(usuario_id: int, db: Session = Depends(get_db)):
    db_usuario = crud.get_usuario(db, usuario_id)
    if db_usuario is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return db_usuario

@router.get("/usuarios/nombre/{nombre}", response_model=schemas.Usuario)
def read_usuario_by_nombre(nombre: str, db: Session = Depends(get_db)):
    db_usuario = crud.get_usuario_by_nombre(db, nombre)
    if db_usuario is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return db_usuario

@router.get("/usuarios/email/{email}", response_model=schemas.Usuario)
def read_usuario_by_email(email: str, db: Session = Depends(get_db)):
    db_usuario = crud.get_usuario_by_email(db, email)
    if db_usuario is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return db_usuario

@router.post("/usuarios/", response_model=schemas.Usuario)
def create_usuario(usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    return crud.create_usuario(db, usuario)

@router.put("/usuarios/{usuario_id}", response_model=schemas.Usuario)
def update_usuario(usuario_id: int, usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    db_usuario = crud.update_usuario(db, usuario_id, usuario)
    if db_usuario is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return db_usuario

@router.put("/usuarios/nombre/{nombre}", response_model=schemas.Usuario)
def update_usuario_by_nombre(nombre: str, usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    db_usuario = crud.update_usuario_by_nombre(db, nombre, usuario)
    if db_usuario is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return db_usuario

@router.delete("/usuarios/{usuario_id}", response_model=schemas.Usuario)
def delete_usuario(usuario_id: int, db: Session = Depends(get_db)):
    db_usuario = crud.delete_usuario(db, usuario_id)
    if db_usuario is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return db_usuario

@router.delete("/usuarios/nombre/{nombre}", response_model=schemas.Usuario)
def delete_usuario_by_nombre(nombre: str, db: Session = Depends(get_db)):
    db_usuario = crud.delete_usuario_by_nombre(db, nombre)
    if db_usuario is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return db_usuario

@router.get("/usuarios/buscar/", response_model=list[schemas.Usuario])
def buscar_usuarios(
    nombre: str = None, 
    apellido: str = None, 
    email: str = None,
    db: Session = Depends(get_db)
):
    return crud.buscar_usuarios(db, nombre=nombre, apellido=apellido, email=email)
