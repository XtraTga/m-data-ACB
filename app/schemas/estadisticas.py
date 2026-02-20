from pydantic import BaseModel
from typing import Optional

class EstadisticaBase(BaseModel):
    id_partido: int
    id_jugador: int
    temporada: str
    minutos_jugados: Optional[int] = None
    puntos: Optional[int] = None
    rebotes_defensivos: Optional[int] = None
    rebotes_ofensivos: Optional[int] = None
    asistencias: Optional[int] = None
    robos: Optional[int] = None
    tapones_favor: Optional[int] = None
    tapones_contra: Optional[int] = None
    faltas_cometidas: Optional[int] = None
    faltas_recibidas: Optional[int] = None
    tiros2_anotados: Optional[int] = None
    tiros2_intentados: Optional[int] = None
    tiros3_anotados: Optional[int] = None
    tiros3_intentados: Optional[int] = None
    tiros_libres_anotados: Optional[int] = None
    tiros_libres_intentados: Optional[int] = None
    perdidas: Optional[int] = None
    mas_menos: Optional[int] = None
    valoracion_acb: Optional[int] = None

class EstadisticaCreate(EstadisticaBase):
    pass

class EstadisticaResponse(EstadisticaBase):
    id_estadistica: int

    class Config:
        orm_mode = True