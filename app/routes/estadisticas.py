from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.utils.database import get_db
from app.models.estadisticas import EstadisticaJugadorPartido
from app.schemas.estadisticas import EstadisticaCreate, EstadisticaResponse
from app.utils.validators import validar_equipo, validar_jugador, validar_partido, validar_estadistica, validar_metrica, validar_prediccion, validar_plantilla

router = APIRouter()

@router.post("/", response_model=EstadisticaResponse)
def crear_estadistica(data: EstadisticaCreate, db: Session = Depends(get_db)):
    nueva = EstadisticaJugadorPartido(**data.dict())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva

@router.get("/", response_model=list[EstadisticaResponse])
def listar_estadisticas(db: Session = Depends(get_db)):
    return db.query(EstadisticaJugadorPartido).all()

@router.get("/partido/{id_partido}", response_model=list[EstadisticaResponse])
def estadisticas_por_partido(id_partido: int, db: Session = Depends(get_db)):
    return db.query(EstadisticaJugadorPartido).filter(
        EstadisticaJugadorPartido.id_partido == id_partido
    ).all()

@router.get("/{id_estadistica}", response_model=EstadisticaResponse)
def obtener_estadistica(id_estadistica: int, db: Session = Depends(get_db)):
    estad = db.query(EstadisticaJugadorPartido).filter(
        EstadisticaJugadorPartido.id_estadistica == id_estadistica
    ).first()

    if not estad:
        raise HTTPException(status_code=404, detail="Estadística no encontrada")

    return estad