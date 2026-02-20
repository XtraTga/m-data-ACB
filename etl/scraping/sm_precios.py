import requests

def scraping_sm_precios():
    url = "https://supermanager.acb.com/precios"
    html = requests.get(url).json()

    precios = []
    for jugador in html.get("jugadores", []):
        precios.append({
            "id_jugador_sm": jugador["id"],
            "precio": jugador["precio"],
            "variacion": jugador["variacion"],
            "puntos": jugador["puntos"]
        })

    return precios