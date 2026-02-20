from sqlalchemy import Column, Integer, String, ForeignKey
from app.models.base import Base

class EstadisticaJugadorPartido(Base):
    __tablename__ = "estadisticas_jugador_partido"

    id_estadistica = Column(Integer, primary_key=True)
    id_partido = Column(Integer, ForeignKey("partidos.id_partido"))
    id_jugador = Column(Integer, ForeignKey("jugadores.id_jugador"))
    temporada = Column(String(20), nullable=False)

    minutos_jugados = Column(Integer)
    puntos = Column(Integer)
    rebotes_defensivos = Column(Integer)
    rebotes_ofensivos = Column(Integer)
    asistencias = Column(Integer)
    robos = Column(Integer)
    tapones_favor = Column(Integer)
    tapones_contra = Column(Integer)
    faltas_cometidas = Column(Integer)
    faltas_recibidas = Column(Integer)
    tiros2_anotados = Column(Integer)
    tiros2_intentados = Column(Integer)
    tiros3_anotados = Column(Integer)
    tiros3_intentados = Column(Integer)
    tiros_libres_anotados = Column(Integer)
    tiros_libres_intentados = Column(Integer)
    perdidas = Column(Integer)
    mas_menos = Column(Integer)
    valoracion_acb = Column(Integer)