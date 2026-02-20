from sqlalchemy import Column, Integer, String, TIMESTAMP, Text
from app.models.base import Base

class ETLLog(Base):
    __tablename__ = "etl_log"

    id_etl = Column(Integer, primary_key=True)
    proceso = Column(String(100))
    inicio = Column(TIMESTAMP)
    fin = Column(TIMESTAMP)
    estado = Column(String(20))
    mensaje = Column(Text)


class FuenteScraping(Base):
    __tablename__ = "fuentes_scraping"

    id_fuente = Column(Integer, primary_key=True)
    nombre = Column(String(100))
    url = Column(Text)
    tipo_dato = Column(String(50))
    ultima_extraccion = Column(TIMESTAMP)
    intervalo_actualizacion = Column(String(50))