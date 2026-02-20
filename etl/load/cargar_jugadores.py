from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models.jugadores import Jugador

def cargar_jugadores(lista):
    db: Session = SessionLocal()

    for j in lista:
        fila = Jugador(
            nombre=j["nombre"],
            nombre_completo=j["nombre"],
            estado="activo"
        )
        db.add(fila)

    db.commit()
    db.close()