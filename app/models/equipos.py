from sqlalchemy import Column, Integer, String, Text, TIMESTAMP
from sqlalchemy.sql import func
from app.models.base import Base

class Equipo(Base):
    __tablename__ = "equipos"

    id_equipo = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    nombre_corto = Column(String(50))
    ciudad = Column(String(100))
    acronimo = Column(String(10))
    url_logo = Column(Text)
    fecha_creacion_registro = Column(TIMESTAMP, server_default=func.now())
    fecha_actualizacion = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())