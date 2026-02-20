from pydantic import BaseModel
from datetime import date

class JugadorBase(BaseModel):
    nombre: str
    apellidos: str | None = None
    nombre_completo: str | None = None
    fecha_nacimiento: date | None = None
    nacionalidad: str | None = None
    altura_cm: int | None = None
    peso_kg: int | None = None
    posicion: str | None = None
    mano_dominante: str | None = None
    foto_url: str | None = None
    estado: str | None = None

class JugadorCreate(JugadorBase):
    pass

class JugadorResponse(JugadorBase):
    id_jugador: int
    
    class Config:
        orm_mode = True