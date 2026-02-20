#Objetivo: Obtener plantillas de equipos para la temporada.
import requests
from bs4 import BeautifulSoup
import pandas as pd

URL_PLANTILLAS = "https://www.acb.com/plantillas-temporada/2025-2026"
response = requests.get(URL_PLANTILLAS, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(response.text, "html.parser")
plantillas = []

for equipo_div in soup.select("div.equipo"):
    equipo = equipo_div.find("h2").text.strip()
    for jugador_li in equipo_div.select("ul.jugadores li"):
        nombre = jugador_li.text.strip()
        plantillas.append({"equipo": equipo, "jugador": nombre})

df_plantillas = pd.DataFrame(plantillas)
df_plantillas.to_csv("data/plantillas_25_26.csv", index=False)
print("Plantillas guardadas en data/plantillas_25_26.csv")