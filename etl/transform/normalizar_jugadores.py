def normalizar_jugadores(lista):
    for j in lista:
        j["nombre"] = j["nombre_raw"].title()
    return lista