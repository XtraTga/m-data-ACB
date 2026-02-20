from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.utils.database import get_db
from app.models.plantillas_temporada import PlantillaTemporada
from app.schemas.plantillas import PlantillaCreate, PlantillaResponse
from app.utils.validators import validar_equipo, validar_jugador, validar_partido, validar_estadistica, validar_metrica, validar_prediccion, validar_plantilla

router = APIRouter()

@router.post("/", response_model=PlantillaResponse)
def crear_plantilla(data: PlantillaCreate, db: Session = Depends(get_db)):
    nueva = PlantillaTemporada(**data.dict())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva

@router.get("/", response_model=list[PlantillaResponse])
def listar_plantillas(db: Session = Depends(get_db)):
    return db.query(PlantillaTemporada).all()

@router.get("/equipo/{id_equipo}", response_model=list[PlantillaResponse])
def plantilla_por_equipo(id_equipo: int, temporada: str, db: Session = Depends(get_db)):
    return db.query(PlantillaTemporada).filter(
        PlantillaTemporada.id_equipo == id_equipo,
        PlantillaTemporada.temporada == temporada
    ).all()

@router.get("/jugador/{id_jugador}", response_model=list[PlantillaResponse])
def historial_jugador(id_jugador: int, db: Session = Depends(get_db)):
    return db.query(PlantillaTemporada).filter(
        PlantillaTemporada.id_jugador == id_jugador
    ).all()