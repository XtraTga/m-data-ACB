from sqlalchemy import Column, Integer, String, Numeric, TIMESTAMP, ForeignKey
from sqlalchemy.sql import func
from app.models.base import Base

class MetricaAvanzada(Base):
    __tablename__ = "metricas_avanzadas"

    id_metrica = Column(Integer, primary_key=True)
    id_partido = Column(Integer, ForeignKey("partidos.id_partido"))
    id_jugador = Column(Integer, ForeignKey("jugadores.id_jugador"))
    temporada = Column(String(20))

    porcentaje_tiro_verdadero = Column(Numeric(5,2))
    uso_ofensivo = Column(Numeric(5,2))
    eficiencia_per = Column(Numeric(6,2))
    impacto_global = Column(Numeric(6,2))
    rating_ofensivo = Column(Numeric(6,2))
    rating_defensivo = Column(Numeric(6,2))
    tendencia_rendimiento = Column(Numeric(6,2))
    indice_exito_equipo = Column(Numeric(6,2))

    fecha_calculo = Column(TIMESTAMP, server_default=func.now())