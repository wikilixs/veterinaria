from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, schemas, database, models

router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/consultas/", response_model=list[schemas.ConsultaDetalle])
def read_consultas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    consultas = crud.get_consultas(db, skip=skip, limit=limit)
    resultado = []
    for consulta in consultas:
        usuario = db.query(models.Usuario).filter_by(id=consulta.usuario_id).first()
        mascota = db.query(models.Mascota).filter_by(id=consulta.mascota_id).first()
        veterinario = db.query(models.Veterinario).filter_by(id=consulta.veterinario_id).first()
        resultado.append(schemas.ConsultaDetalle(
            id=consulta.id,
            usuario_id=consulta.usuario_id,
            usuario_nombre=usuario.nombre if usuario else "",
            mascota_id=consulta.mascota_id,
            mascota_nombre=mascota.nombre if mascota else "",
            veterinario_id=consulta.veterinario_id,
            veterinario_nombre=veterinario.nombre if veterinario else "",
            fecha=consulta.fecha,
            hora=consulta.hora,
            motivo=consulta.motivo,
            estado=consulta.estado,
            notas=consulta.notas
        ))
    return resultado

@router.get("/consultas/{consulta_id}", response_model=schemas.Consulta)
def read_consulta(consulta_id: int, db: Session = Depends(get_db)):
    db_consulta = crud.get_consulta(db, consulta_id)
    if db_consulta is None:
        raise HTTPException(status_code=404, detail="Consulta no encontrada")
    return db_consulta

@router.post("/consultas/", response_model=schemas.Consulta)
def create_consulta(consulta: schemas.ConsultaCreate, db: Session = Depends(get_db)):
    return crud.create_consulta(db, consulta)

@router.put("/consultas/{consulta_id}", response_model=schemas.Consulta)
def update_consulta(consulta_id: int, consulta: schemas.ConsultaCreate, db: Session = Depends(get_db)):
    db_consulta = crud.update_consulta(db, consulta_id, consulta)
    if db_consulta is None:
        raise HTTPException(status_code=404, detail="Consulta no encontrada")
    return db_consulta

@router.delete("/consultas/{consulta_id}", response_model=schemas.Consulta)
def delete_consulta(consulta_id: int, db: Session = Depends(get_db)):
    db_consulta = crud.delete_consulta(db, consulta_id)
    if db_consulta is None:
        raise HTTPException(status_code=404, detail="Consulta no encontrada")
    return db_consulta
