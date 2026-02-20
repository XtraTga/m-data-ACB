from datetime import datetime
import unicodedata
from sqlalchemy.orm import Session
from app.models.equipos import Equipo

def slug(texto):
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return t.lower().strip().replace(".", "").replace("-", " ").replace("  ", " ")

def crear_mapa_equipos(db: Session):
    equipos = db.query(Equipo).all()
    mapa = {}

    for e in equipos:
        variantes = [e.nombre, e.nombre_corto, e.acronimo]
        for v in variantes:
            if v:
                mapa[slug(v)] = e.id_equipo

    return mapa

def normalizar_fecha(texto):
    try:
        return datetime.strptime(texto, "%d/%m/%Y").date()
    except:
        return None

def parsear_resultado(txt):
    if "-" not in txt:
        return None, None
    a, b = txt.split("-")
    return int(a.strip()), int(b.strip())