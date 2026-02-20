from scraping.sm_precios import scraping_sm_precios
from scraping.sm_historial import scraping_sm_historial
from load.cargar_sm import cargar_sm_jugadores, cargar_sm_historial

def ejecutar_etl_sm():
    precios = scraping_sm_precios()
    cargar_sm_jugadores(precios)

    for j in precios:
        hist = scraping_sm_historial(j["id_jugador_sm"])
        cargar_sm_historial(j["id_jugador_sm"], hist)

if __name__ == "__main__":
    ejecutar_etl_sm()