from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.equipos import Equipo
from app.models.jugadores import Jugador
from app.models.partidos import Partido
from app.models.estadisticas import EstadisticaJugadorPartido
from app.models.metricas_avanzadas import MetricaAvanzada
from app.models.predicciones import PrediccionModelo
from app.models.plantillas_temporada import PlantillaTemporada
from app.models.sm_jugadores import SMJugador
from app.models.sm_historial_mercado import SMHistorialMercado


def validar_equipo(db: Session, id_equipo: int):
    equipo = db.query(Equipo).filter(Equipo.id_equipo == id_equipo).first()
    if equipo is None:
        raise HTTPException(
            status_code=400,
            detail=f"El equipo con id {id_equipo} no existe"
        )
    return equipo


def validar_jugador(db: Session, id_jugador: int):
    jugador = db.query(Jugador).filter(Jugador.id_jugador == id_jugador).first()
    if jugador is None:
        raise HTTPException(
            status_code=400,
            detail=f"El jugador con id {id_jugador} no existe"
        )
    return jugador


def validar_partido(db: Session, id_partido: int):
    partido = db.query(Partido).filter(Partido.id_partido == id_partido).first()
    if partido is None:
        raise HTTPException(
            status_code=400,
            detail=f"El partido con id {id_partido} no existe"
        )
    return partido


def validar_estadistica(db: Session, id_estadistica: int):
    estad = db.query(EstadisticaJugadorPartido).filter(
        EstadisticaJugadorPartido.id_estadistica == id_estadistica
    ).first()
    if estad is None:
        raise HTTPException(
            status_code=400,
            detail=f"La estadística con id {id_estadistica} no existe"
        )
    return estad


def validar_metrica(db: Session, id_metrica: int):
    metr = db.query(MetricaAvanzada).filter(
        MetricaAvanzada.id_metrica == id_metrica
    ).first()
    if metr is None:
        raise HTTPException(
            status_code=400,
            detail=f"La métrica con id {id_metrica} no existe"
        )
    return metr


def validar_prediccion(db: Session, id_prediccion: int):
    pred = db.query(PrediccionModelo).filter(
        PrediccionModelo.id_prediccion == id_prediccion
    ).first()
    if pred is None:
        raise HTTPException(
            status_code=400,
            detail=f"La predicción con id {id_prediccion} no existe"
        )
    return pred


def validar_plantilla(db: Session, id_plantilla: int):
    plant = db.query(PlantillaTemporada).filter(
        PlantillaTemporada.id_plantilla == id_plantilla
    ).first()
    if plant is None:
        raise HTTPException(
            status_code=400,
            detail=f"La plantilla con id {id_plantilla} no existe"
        )
    return plant