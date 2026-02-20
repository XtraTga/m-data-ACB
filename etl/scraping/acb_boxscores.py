#Objetivo: Extraer estadísticas de cada partido (requiere el CSV generado antes).
import requests
from bs4 import BeautifulSoup
import pandas as pd

df_partidos = pd.read_csv("data/partidos_25_26.csv")
boxscores = []

for _, partido in df_partidos.iterrows():
    url = partido["url_partido"]
    if not url:
        continue
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(response.text, "html.parser")
    for tabla in soup.select("table.estadisticas"):
        equipo = tabla.find_previous("h2").text.strip()
        for fila in tabla.select("tr")[1:]:
            columnas = fila.find_all("td")
            if len(columnas) > 5:
                jugador = columnas[0].text.strip()
                puntos = columnas[1].text.strip()
                rebotes = columnas[2].text.strip()
                asistencias = columnas[3].text.strip()
                # Añade más campos según la estructura real
                boxscores.append({
                    "partido": url,
                    "equipo": equipo,
                    "jugador": jugador,
                    "puntos": puntos,
                    "rebotes": rebotes,
                    "asistencias": asistencias
                })

df_box = pd.DataFrame(boxscores)
df_box.to_csv("data/boxscores_25_26.csv", index=False)
print("Boxscores guardados en data/boxscores_25_26.csv")