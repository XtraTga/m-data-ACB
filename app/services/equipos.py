from sqlalchemy.orm import Session
from app.models.equipos import Equipo

def crear_equipo_service(db: Session, data):
    equipo = Equipo(**data.dict())
    db.add(equipo)
    db.commit()
    db.refresh(equipo)
    return equipo