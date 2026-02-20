from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

# Import correcto del get_db (ahora está en app.db)
from app.db import get_db

# Import correcto del modelo
from app.models.metricas_avanzadas import MetricaAvanzada

# Esquemas
from app.schemas.metricas import MetricaCreate, MetricaResponse

# Validadores
from app.utils.validators import (
    validar_equipo,
    validar_jugador,
    validar_partido,
    validar_estadistica,
    validar_metrica,
    validar_prediccion,
    validar_plantilla
)

router = APIRouter(prefix="/metricas", tags=["Métricas avanzadas"])


@router.post("/", response_model=MetricaResponse)
def crear_metrica(data: MetricaCreate, db: Session = Depends(get_db)):
    nueva = MetricaAvanzada(**data.dict())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva


@router.get("/", response_model=list[MetricaResponse])
def listar_metricas(db: Session = Depends(get_db)):
    return db.query(MetricaAvanzada).all()


@router.get("/partido/{id_partido}", response_model=list[MetricaResponse])
def metricas_por_partido(id_partido: int, db: Session = Depends(get_db)):
    # ⚠️ IMPORTANTE: verifica que tu modelo realmente tiene "id_partido"
    return db.query(MetricaAvanzada).filter(
        MetricaAvanzada.id_partido == id_partido
    ).all()


@router.get("/jugador/{id_jugador}", response_model=list[MetricaResponse])
def metricas_por_jugador(id_jugador: int, db: Session = Depends(get_db)):
    # ⚠️ IMPORTANTE: verifica que tu modelo realmente tiene "id_jugador"
    return db.query(MetricaAvanzada).filter(
        MetricaAvanzada.id_jugador == id_jugador
    ).all()


@router.get("/{id_metrica}", response_model=MetricaResponse)
def obtener_metrica(id_metrica: int, db: Session = Depends(get_db)):
    # ⚠️ IMPORTANTE: verifica que tu modelo realmente tiene "id_metrica"
    metr = db.query(MetricaAvanzada).filter(
        MetricaAvanzada.id_metrica == id_metrica
    ).first()

    if not metr:
        raise HTTPException(status_code=404, detail="Métrica no encontrada")

    return metr