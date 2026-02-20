from sqlalchemy import Column, Integer, String, Date, Text, TIMESTAMP
from sqlalchemy.sql import func
from app.models.base import Base

class Jugador(Base):
    __tablename__ = "jugadores"

    id_jugador = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    apellidos = Column(String(100))
    nombre_completo = Column(String(200))
    fecha_nacimiento = Column(Date)
    nacionalidad = Column(String(50))
    altura_cm = Column(Integer)
    peso_kg = Column(Integer)
    posicion = Column(String(20))
    mano_dominante = Column(String(20))
    foto_url = Column(Text)
    estado = Column(String(30))
    fecha_creacion_registro = Column(TIMESTAMP, server_default=func.now())
    fecha_actualizacion = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())