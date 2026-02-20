from etl.scraping.acb_partidos import scraping_partidos
from etl.transform.normalizar_partidos import (
    normalizar_fecha, parsear_resultado, crear_mapa_equipos, slug
)
from etl.load.cargar_partidos import cargar_partidos

from app.db import SessionLocal

def ejecutar_etl_partidos(temp="2023-2024"):
    db = SessionLocal()

    crudos = scraping_partidos(temp)
    mapa = crear_mapa_equipos(db)

    normalizados = []

    for p in crudos:
        fecha = normalizar_fecha(p["fecha_raw"])
        pl, pv = parsear_resultado(p["resultado_raw"])

        id_loc = mapa.get(slug(p["local_raw"]))
        id_vis = mapa.get(slug(p["visitante_raw"]))

        if id_loc and id_vis:
            normalizados.append({
                "temporada": temp,
                "jornada": p["jornada"],
                "fecha": fecha,
                "id_equipo_local": id_loc,
                "id_equipo_visitante": id_vis,
                "puntos_local": pl,
                "puntos_visitante": pv
            })

    cargar_partidos(normalizados)

if __name__ == "__main__":
    ejecutar_etl_partidos()