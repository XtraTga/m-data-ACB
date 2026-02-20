# Objetivo: Extraer información detallada de cada jugador.
import requests
from bs4 import BeautifulSoup
import pandas as pd

df_plantillas = pd.read_csv("data/plantillas_25_26.csv")
jugadores = []

for _, fila in df_plantillas.iterrows():
    nombre = fila["jugador"]
    # Aquí deberías construir la URL del perfil del jugador según la web de la ACB
    url = f"https://www.acb.com/jugador/{nombre.replace(' ', '-').lower()}"
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(response.text, "html.parser")
    # Extrae datos como posición, nacionalidad, dorsal, etc.
    jugadores.append({
        "nombre": nombre,
        "url": url,
        # "posición": ...,
        # "nacionalidad": ...,
        # "dorsal": ...,
    })

df_jugadores = pd.DataFrame(jugadores)
df_jugadores.to_csv("data/jugadores_25_26.csv", index=False)
print("Jugadores guardados en data/jugadores_25_26.csv")