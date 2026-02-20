import requests

def scraping_sm_historial(id_sm_jugador):
    url = f"https://supermanager.acb.com/historial/{id_sm_jugador}"
    html = requests.get(url).json()

    hist = []
    for h in html.get("historial", []):
        hist.append({
            "fecha": h["fecha"],
            "precio": h["precio"],
            "puntos": h["puntos"]
        })

    return hist