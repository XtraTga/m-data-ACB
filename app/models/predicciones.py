from sqlalchemy import Column, Integer, String, Numeric, TIMESTAMP, ForeignKey
from sqlalchemy.sql import func
from app.models.base import Base

class PrediccionModelo(Base):
    __tablename__ = "predicciones_modelos"

    id_prediccion = Column(Integer, primary_key=True, index=True)
    id_partido = Column(Integer, ForeignKey("partidos.id_partido"), nullable=True)
    id_jugador = Column(Integer, ForeignKey("jugadores.id_jugador"), nullable=True)
    temporada = Column(String(20))
    tipo_prediccion = Column(String(50))
    valor_predicho = Column(Numeric(10,2))
    confianza = Column(Numeric(5,2))
    version_modelo = Column(String(20))
    fecha_generacion = Column(TIMESTAMP, server_default=func.now())