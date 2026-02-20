from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models.partidos import Partido

def cargar_partidos(lista):
    db: Session = SessionLocal()

    for p in lista:
        fila = Partido(
            temporada=p["temporada"],
            jornada=p["jornada"],
            fecha=p["fecha"],
            id_equipo_local=p["id_equipo_local"],
            id_equipo_visitante=p["id_equipo_visitante"],
            puntos_local=p["puntos_local"],
            puntos_visitante=p["puntos_visitante"],
            pabellon=None,
            estado="jugado",
            prorroga=False,
            minutos_prorroga=None
        )
        db.add(fila)

    db.commit()
    db.close()