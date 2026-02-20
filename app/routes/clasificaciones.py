from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models.partidos import Partido
from app.models.equipos import Equipo
from app.models.metricas_avanzadas import MetricaAvanzada

router = APIRouter(prefix="/clasificaciones", tags=["Clasificaciones"])

@router.get("/general/{temporada}")
def clasificacion_general(temporada: str, db: Session = Depends(get_db)):
    """
    Ranking por victorias y puntos totales anotados/recibidos.
    """
    equipos = db.query(Equipo).all()
    tabla = []

    for eq in equipos:
        partidos = (
            db.query(Partido)
            .filter(Partido.temporada == temporada)
            .filter((Partido.local_id == eq.id) | (Partido.visitante_id == eq.id))
            .all()
        )

        victorias = 0
        derrotas = 0
        puntos_favor = 0
        puntos_contra = 0

        for p in partidos:
            if p.local_id == eq.id:
                puntos_favor += p.puntos_local
                puntos_contra += p.puntos_visitante
                if p.puntos_local > p.puntos_visitante:
                    victorias += 1
                else:
                    derrotas += 1
            else:
                puntos_favor += p.puntos_visitante
                puntos_contra += p.puntos_local
                if p.puntos_visitante > p.puntos_local:
                    victorias += 1
                else:
                    derrotas += 1

        tabla.append({
            "equipo": eq.nombre,
            "victorias": victorias,
            "derrotas": derrotas,
            "puntos_favor": puntos_favor,
            "puntos_contra": puntos_contra,
            "diferencia": puntos_favor - puntos_contra
        })

    tabla_ordenada = sorted(tabla, key=lambda x: (-x["victorias"], -x["diferencia"]))
    return tabla_ordenada


@router.get("/eficiencia/{temporada}")
def clasificacion_eficiencia(temporada: str, db: Session = Depends(get_db)):
    """
    Ranking según eficiencia avanzada de la tabla metricas_avanzadas.
    """
    metricas = (
        db.query(MetricaAvanzada)
        .filter(MetricaAvanzada.temporada == temporada)
        .order_by(MetricaAvanzada.rating_equipo.desc())
        .all()
    )

    return metricas