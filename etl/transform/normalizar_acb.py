import unicodedata

def normalizar_nombre(texto):
    """
    Limpia y homogeneiza nombres de jugadores/equipos.
    """
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return t.strip().lower().replace(".", "")

def transformar_partidos(partidos):
    normalizados = []
    for p in partidos:
        normalizados.append({
            "fecha": p["fecha"],
            "local": normalizar_nombre(p["local"]),
            "visitante": normalizar_nombre(p["visitante"]),
            "resultado": p["resultado"],
            "temporada": p["temporada"]
        })
    return normalizados