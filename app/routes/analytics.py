from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models.estadisticas import EstadisticaJugadorPartido
from app.models.jugadores import Jugador

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("/jugador/tendencia/{jugador_id}")
def tendencia_jugador(jugador_id: int, db: Session = Depends(get_db)):
    """
    Devuelve las últimas 10 actuaciones del jugador y tendencia general.
    """
    stats = (
        db.query(EstadisticaJugadorPartido)
        .filter(EstadisticaJugadorPartido.jugador_id == jugador_id)
        .order_by(EstadisticaJugadorPartido.fecha.desc())
        .limit(10)
        .all()
    )
    return stats


@router.get("/jugador/ranking/{temporada}")
def ranking_jugadores(temporada: str, db: Session = Depends(get_db)):
    """
    Ranking de jugadores por valoración acumulada.
    """
    ranking = (
        db.query(Jugador.nombre, EstadisticaJugadorPartido.jugador_id,
                 db.func.sum(EstadisticaJugadorPartido.valoracion).label("total"))
        .join(EstadisticaJugadorPartido, Jugador.id == EstadisticaJugadorPartido.jugador_id)
        .filter(EstadisticaJugadorPartido.temporada == temporada)
        .group_by(Jugador.nombre, EstadisticaJugadorPartido.jugador_id)
        .order_by(db.desc("total"))
        .all()
    )
    return ranking