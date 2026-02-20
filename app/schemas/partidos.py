from pydantic import BaseModel
from datetime import date

class PartidoBase(BaseModel):
    temporada: str
    jornada: int | None = None
    fecha: date | None = None
    id_equipo_local: int
    id_equipo_visitante: int
    puntos_local: int | None = None
    puntos_visitante: int | None = None
    pabellon: str | None = None
    estado: str | None = None
    prorroga: bool | None = False
    minutos_prorroga: int | None = None

class PartidoCreate(PartidoBase):
    pass

class PartidoResponse(PartidoBase):
    id_partido: int

    class Config:
        orm_mode = True