from pydantic import BaseModel
from datetime import date
from typing import Optional

class PlantillaBase(BaseModel):
    id_jugador: int
    id_equipo: int
    temporada: str
    fecha_alta: Optional[date] = None
    fecha_baja: Optional[date] = None
    dorsal: Optional[int] = None

class PlantillaCreate(PlantillaBase):
    pass

class PlantillaResponse(PlantillaBase):
    id_plantilla: int

    class Config:
        orm_mode = True