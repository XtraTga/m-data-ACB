from pydantic import BaseModel

class EquipoBase(BaseModel):
    nombre: str
    nombre_corto: str | None = None
    ciudad: str | None = None
    acronimo: str | None = None
    url_logo: str | None = None

class EquipoCreate(EquipoBase):
    pass

class EquipoResponse(EquipoBase):
    id_equipo: int

    class Config:
        orm_mode = True