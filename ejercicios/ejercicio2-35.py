# 2.35 Una empresa de logística necesita optimizar sus rutas de entrega. Cada ruta
# se representa como una tupla (origen, destino, distancia). Escribe una función que
# reciba una lista de rutas y un array con las distancias máximas permitidas para cada
# ruta. La función debe devolver las rutas que cumplen con las restricciones.
# rutas = [("Madrid", "Barcelona", 620), ("Madrid", "Valencia", 350), ("Barcelona",
# "Valencia", 350)]
# distancias_max = [600, 400, 500]

def optimizar_rutas(rutas, distancias_max):
    rutas_validas = []

    print("\n--- ANÁLISIS DE RUTAS ---")

    for i in range(len(rutas)):
        origen, destino, distancia = rutas[i]
        distancia_maxima = distancias_max[i]

        print(f"Ruta {i + 1}: {origen} → {destino}")
        print(f"  Distancia: {distancia} km")
        print(f"  Máximo permitido: {distancia_maxima} km")

        if distancia <= distancia_maxima:
            rutas_validas.append(rutas[i])
            print(f"  VÁLIDA (diferencia: {distancia_maxima - distancia} km)")
        else:
            exceso = distancia - distancia_maxima
            print(f"  RECHAZADA (exceso: {exceso} km)")

        print()

    return rutas_validas

def mostrar_rutas(rutas, titulo):
    print(f"\n--- {titulo} ---")
    if rutas:
        for i, (origen, destino, distancia) in enumerate(rutas, 1):
            print(f"{i}. {origen} → {destino}: {distancia} km")
    else:
        print("No hay rutas disponibles")
    print()

rutas = [
    ("Madrid", "Barcelona", 620),
    ("Madrid", "Valencia", 350),
    ("Barcelona", "Valencia", 350)
]
distancias_max = [600, 400, 500]

mostrar_rutas(rutas, "RUTAS PROPUESTAS")

print("Restricciones de distancia máxima:")
for i, dist_max in enumerate(distancias_max):
    print(f"  Ruta {i + 1}: {dist_max} km máximo")

rutas_optimizadas = optimizar_rutas(rutas, distancias_max)

mostrar_rutas(rutas_optimizadas, "RUTAS APROBADAS")

print("--- ESTADÍSTICAS ---")
print(f"Rutas propuestas: {len(rutas)}")
print(f"Rutas aprobadas: {len(rutas_optimizadas)}")
print(f"Rutas rechazadas: {len(rutas) - len(rutas_optimizadas)}")

if rutas_optimizadas:
    distancia_total = sum(ruta[2] for ruta in rutas_optimizadas)
    print(f"Distancia total de rutas aprobadas: {distancia_total} km")