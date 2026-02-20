from sqlalchemy import Column, Integer, String, Date, Boolean, ForeignKey
from app.models.base import Base

class Partido(Base):
    __tablename__ = "partidos"

    id_partido = Column(Integer, primary_key=True)
    temporada = Column(String(20), nullable=False)
    jornada = Column(Integer)
    fecha = Column(Date)

    id_equipo_local = Column(Integer, ForeignKey("equipos.id_equipo"))
    id_equipo_visitante = Column(Integer, ForeignKey("equipos.id_equipo"))

    puntos_local = Column(Integer)
    puntos_visitante = Column(Integer)

    pabellon = Column(String(100))
    estado = Column(String(30))
    prorroga = Column(Boolean, default=False)
    minutos_prorroga = Column(Integer)