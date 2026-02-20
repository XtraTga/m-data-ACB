from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models.sm_jugadores import SMJugador
from app.models.sm_historial_mercado import SMHistorialMercado

router = APIRouter(prefix="/supermanager", tags=["SuperManager ACB"])

@router.get("/jugadores")
def get_sm_jugadores(db: Session = Depends(get_db)):
    """
    Devuelve la lista completa de jugadores del SuperManager
    con su precio actual y equipo.
    """
    return db.query(SMJugador).all()


@router.get("/jugadores/{jugador_id}")
def get_sm_jugador(jugador_id: int, db: Session = Depends(get_db)):
    jugador = db.query(SMJugador).filter(SMJugador.jugador_id == jugador_id).first()
    if not jugador:
        raise HTTPException(status_code=404, detail="Jugador SuperManager no encontrado")
    return jugador


@router.get("/mercado/{jugador_id}")
def get_historial_mercado(jugador_id: int, db: Session = Depends(get_db)):
    """
    Historial de subidas/bajadas, % equipos, tendencia...
    """
    historial = (
        db.query(SMHistorialMercado)
        .filter(SMHistorialMercado.jugador_id == jugador_id)
        .order_by(SMHistorialMercado.fecha.desc())
        .all()
    )
    if not historial:
        raise HTTPException(status_code=404, detail="Sin historial disponible")
    return historial


@router.get("/top/{jornada}")
def get_top_jornada(jornada: int, db: Session = Depends(get_db)):
    """
    Devuelve los jugadores con mayor valoración estimada en una jornada.
    """
    return (
        db.query(SMJugador)
        .filter(SMJugador.jornada == jornada)
        .order_by(SMJugador.valoracion.desc())
        .limit(20)
        .all()
    )

