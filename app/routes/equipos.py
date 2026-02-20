from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.utils.database import get_db
from app.models.equipos import Equipo
from app.schemas.equipos import EquipoCreate, EquipoResponse
from app.utils.validators import validar_equipo, validar_jugador, validar_partido, validar_estadistica, validar_metrica, validar_prediccion, validar_plantilla

router = APIRouter()

@router.post("/", response_model=EquipoResponse)
def crear_equipo(equipo: EquipoCreate, db: Session = Depends(get_db)):
    nuevo = Equipo(**equipo.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.get("/", response_model=list[EquipoResponse])
def listar_equipos(db: Session = Depends(get_db)):
    return db.query(Equipo).all()

@router.get("/{id_equipo}", response_model=EquipoResponse)
def obtener_equipo(id_equipo: int, db: Session = Depends(get_db)):
    equipo = db.query(Equipo).filter(Equipo.id_equipo == id_equipo).first()
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")
    return equipo