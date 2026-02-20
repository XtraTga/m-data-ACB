def normalizar_plantillas(lista):
    for j in lista:
        j["dorsal"] = int(j["dorsal_raw"])
    return lista