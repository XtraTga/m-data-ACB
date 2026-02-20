import pandas as pd
import os

ruta_origen = "data/calendario25_26.csv"
ruta_destino = "data/calendario_acb_25_26_limpio.csv"

os.makedirs("data", exist_ok=True)

# Leer SIEMPRE en latin-1 (Windows España)
df = pd.read_csv(ruta_origen, encoding="latin-1", sep=",")

# Guardar SIEMPRE en UTF-8 para que no se rompan los acentos
df.to_csv(ruta_destino, index=False, encoding="utf-8")

print(f"Archivo guardado en {ruta_destino}")
print(df[df['Home'].str.contains('R', na=False)].head())