from sqlalchemy import Column, Integer, String, Date, ForeignKey
from app.models.base import Base

class SMHistorialMercado(Base):
    __tablename__ = "sm_historial_mercado"

    id_historial = Column(Integer, primary_key=True)
    id_jugador = Column(Integer, ForeignKey("jugadores.id_jugador"))
    temporada = Column(String(20))
    fecha = Column(Date)
    precio = Column(Integer)
    puntos_fantasy = Column(Integer)