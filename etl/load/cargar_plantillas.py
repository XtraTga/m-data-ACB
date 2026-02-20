from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models.plantillas_temporada import PlantillaTemporada

def cargar_plantillas(lista):
    db = SessionLocal()

    for p in lista:
        fila = PlantillaTemporada(
            id_jugador=p["id_jugador"],
            id_equipo=p["id_equipo"],
            temporada=p["temporada"],
            dorsal=p["dorsal"]
        )
        db.add(fila)

    db.commit()
    db.close()