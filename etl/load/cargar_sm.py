from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models.sm_jugadores import SMJugador
from app.models.sm_historial_mercado import SMHistorialMercado

def cargar_sm_jugadores(lista):
    db = SessionLocal()

    for j in lista:
        fila = SMJugador(
            id_sm_jugador=j["id_jugador_sm"],
            precio=j["precio"],
            variacion_precio=j["variacion"],
            puntos_fantasy=j["puntos"]
        )
        db.add(fila)

    db.commit()
    db.close()

def cargar_sm_historial(id_jugador, lista):
    db = SessionLocal()

    for h in lista:
        fila = SMHistorialMercado(
            id_jugador=id_jugador,
            fecha=h["fecha"],
            precio=h["precio"],
            puntos_fantasy=h["puntos"]
        )
        db.add(fila)

    db.commit()
    db.close()