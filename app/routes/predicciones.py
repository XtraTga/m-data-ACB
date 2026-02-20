from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.utils.database import get_db
from app.models.predicciones import PrediccionModelo
from app.schemas.predicciones import PrediccionCreate, PrediccionResponse
from app.utils.validators import validar_equipo, validar_jugador, validar_partido, validar_estadistica, validar_metrica, validar_prediccion, validar_plantilla

router = APIRouter()

@router.post("/", response_model=PrediccionResponse)
def crear_prediccion(data: PrediccionCreate, db: Session = Depends(get_db)):
    nueva = PrediccionModelo(**data.dict())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva


@router.get("/", response_model=list[PrediccionResponse])
def listar_predicciones(db: Session = Depends(get_db)):
    return db.query(PrediccionModelo).all()


@router.get("/partido/{id_partido}", response_model=list[PrediccionResponse])
def predicciones_por_partido(id_partido: int, db: Session = Depends(get_db)):
    return db.query(PrediccionModelo).filter(
        PrediccionModelo.id_partido == id_partido
    ).all()


@router.get("/jugador/{id_jugador}", response_model=list[PrediccionResponse])
def predicciones_por_jugador(id_jugador: int, db: Session = Depends(get_db)):
    return db.query(PrediccionModelo).filter(
        PrediccionModelo.id_jugador == id_jugador
    ).all()


@router.get("/{id_prediccion}", response_model=PrediccionResponse)
def obtener_prediccion(id_prediccion: int, db: Session = Depends(get_db)):
    pred = db.query(PrediccionModelo).filter(
        PrediccionModelo.id_prediccion == id_prediccion
    ).first()

    if not pred:
        raise HTTPException(status_code=404, detail="Predicción no encontrada")

    return pred