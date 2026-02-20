from scraping.acb_jugadores import scraping_jugadores
from transform.normalizar_jugadores import normalizar_jugadores
from load.cargar_jugadores import cargar_jugadores

def ejecutar_etl_jugadores():
    crudos = scraping_jugadores()
    norm = normalizar_jugadores(crudos)
    cargar_jugadores(norm)

if __name__ == "__main__":
    ejecutar_etl_jugadores()