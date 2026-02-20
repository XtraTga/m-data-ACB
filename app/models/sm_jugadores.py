from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from app.models.base import Base

class SMJugador(Base):
    __tablename__ = "sm_jugadores"

    id_sm_jugador = Column(Integer, primary_key=True)
    id_jugador = Column(Integer, ForeignKey("jugadores.id_jugador"))
    temporada = Column(String(20))

    precio = Column(Integer)
    variacion_precio = Column(Integer)
    puntos_fantasy = Column(Integer)
    estado_mercado = Column(String(30))
    tendencia_7d = Column(Numeric(6,2))
    tendencia_30d = Column(Numeric(6,2))