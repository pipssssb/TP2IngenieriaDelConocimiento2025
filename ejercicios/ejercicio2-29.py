# 2.29 Escribe una función que reciba una lista de tuplas donde cada tupla contiene
# el nombre de un estudiante y sus calificaciones en un array. La función debe devolver
# un diccionario con el nombre del estudiante como clave y su promedio de calificaciones
# como valor.
# notasEstudiantes = [
#  ("Ana", [85, 90, 78]),
#  ("Luis", [88, 92, 80]),
#  ("María", [75, 85, 70])
# ]

def calcularPromedios(notasEstudiantes):
    promedios = {}
    for estudiante in notasEstudiantes:
        nombre, notas = estudiante
        promedio = sum(notas) / len(notas)
        promedios[nombre] = promedio
    return promedios

notasEstudiantes = [
    ("Ana", [85, 90, 78]),
    ("Luis", [88, 92, 80]),
    ("María", [75, 85, 70])
]
resultado = calcularPromedios(notasEstudiantes)

print("--- NOTAS POR ESTUDIANTE ---")
for nombre, notas in notasEstudiantes:
    print(f"{nombre}: {notas}")

print(f"\n--- PROMEDIOS CALCULADOS ---")
print(f"Resultado: {resultado}")

print(f"\n--- DETALLE DE PROMEDIOS ---")
for nombre, promedio in resultado.items():
    print(f"{nombre}: {promedio:.1f}")