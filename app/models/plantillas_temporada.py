from sqlalchemy import Column, Integer, String, Date, ForeignKey
from app.models.base import Base

class PlantillaTemporada(Base):
    __tablename__ = "plantillas_temporada"

    id_plantilla = Column(Integer, primary_key=True)
    id_jugador = Column(Integer, ForeignKey("jugadores.id_jugador"))
    id_equipo = Column(Integer, ForeignKey("equipos.id_equipo"))
    temporada = Column(String(20), nullable=False)
    fecha_alta = Column(Date)
    fecha_baja = Column(Date)
    dorsal = Column(Integer)