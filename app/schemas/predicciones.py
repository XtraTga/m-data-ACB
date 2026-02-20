from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class PrediccionBase(BaseModel):
    id_partido: Optional[int] = None
    id_jugador: Optional[int] = None
    temporada: str
    tipo_prediccion: str
    valor_predicho: float
    confianza: float
    version_modelo: str

class PrediccionCreate(PrediccionBase):
    pass

class PrediccionResponse(PrediccionBase):
    id_prediccion: int
    fecha_generacion: datetime

    class Config:
        orm_mode = True