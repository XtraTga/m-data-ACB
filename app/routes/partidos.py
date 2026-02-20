from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.utils.database import get_db
from app.models.partidos import Partido
from app.schemas.partidos import PartidoCreate, PartidoResponse
from app.utils.validators import validar_equipo, validar_jugador, validar_partido, validar_estadistica, validar_metrica, validar_prediccion, validar_plantilla

router = APIRouter()

@router.post("/", response_model=PartidoResponse)
def crear_partido(data: PartidoCreate, db: Session = Depends(get_db)):
    nuevo = Partido(**data.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.get("/", response_model=list[PartidoResponse])
def listar_partidos(db: Session = Depends(get_db)):
    return db.query(Partido).all()

@router.get("/{id_partido}", response_model=PartidoResponse)
def obtener_partido(id_partido: int, db: Session = Depends(get_db)):
    partido = db.query(Partido).filter(Partido.id_partido == id_partido).first()
    if not partido:
        raise HTTPException(status_code=404, detail="Partido no encontrado")
    return partido