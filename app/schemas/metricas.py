from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class MetricaBase(BaseModel):
    id_partido: int
    id_jugador: int
    temporada: str
    porcentaje_tiro_verdadero: Optional[float] = None
    uso_ofensivo: Optional[float] = None
    eficiencia_per: Optional[float] = None
    impacto_global: Optional[float] = None
    rating_ofensivo: Optional[float] = None
    rating_defensivo: Optional[float] = None
    tendencia_rendimiento: Optional[float] = None
    indice_exito_equipo: Optional[float] = None

class MetricaCreate(MetricaBase):
    pass

class MetricaResponse(MetricaBase):
    id_metrica: int
    fecha_calculo: datetime

    class Config:
        orm_mode = True