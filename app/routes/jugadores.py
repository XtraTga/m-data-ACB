from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.utils.database import get_db
from app.models.jugadores import Jugador
from app.schemas.jugadores import JugadorCreate, JugadorResponse
from app.utils.validators import validar_equipo, validar_jugador, validar_partido, validar_estadistica, validar_metrica, validar_prediccion, validar_plantilla

router = APIRouter()

@router.post("/", response_model=JugadorResponse)
def crear_jugador(jugador: JugadorCreate, db: Session = Depends(get_db)):
    nuevo = Jugador(**jugador.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.get("/", response_model=list[JugadorResponse])
def listar_jugadores(db: Session = Depends(get_db)):
    return db.query(Jugador).all()

@router.get("/{id_jugador}", response_model=JugadorResponse)
def obtener_jugador(id_jugador: int, db: Session = Depends(get_db)):
    jugador = db.query(Jugador).filter(Jugador.id_jugador == id_jugador).first()
    if not jugador:
        raise HTTPException(status_code=404, detail="Jugador no encontrado")
    return jugador