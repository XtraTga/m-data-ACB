from scraping.acb_plantillas import scraping_plantilla_equipo
from transform.normalizar_plantillas import normalizar_plantillas
from load.cargar_plantillas import cargar_plantillas

def ejecutar_etl_plantillas(id_equipo_acb, temporada):
    crudos = scraping_plantilla_equipo(id_equipo_acb, temporada)
    norm = normalizar_plantillas(crudos)
    cargar_plantillas(norm)

if __name__ == "__main__":
    ejecutar_etl_plantillas(1, "2023-2024")