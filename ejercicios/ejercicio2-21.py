# 2.21 Escribe una función que reciba una lista de tuplas donde cada tupla contiene
# un nombre y una puntuación. La función debe devolver la lista ordenada por puntuación
# de mayor a menor.
# puntuaciones = [("Ana", 85), ("Luis", 90), ("María", 78)]

def ordenarPorPuntuacion(puntuaciones):
    return sorted(puntuaciones, key=lambda x: x[1], reverse=True)

puntuaciones = [("Ana", 85), ("Luis", 90), ("María", 78)]
resultado = ordenarPorPuntuacion(puntuaciones)

print("Orden original: ", puntuaciones)
print("Orden final: ", resultado)

