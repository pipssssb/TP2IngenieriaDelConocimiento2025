# 2.40 Una universidad lleva un registro de las calificaciones de los estudiantes en
# diferentes materias. Cada estudiante tiene un ID único y su información se almacena en
# un diccionario donde la clave es el ID y el valor es otro diccionario con las materias y
# sus respectivas calificaciones (arrays). Escribe una función que reciba este diccionario y
# devuelva un ranking de estudiantes basado en su promedio general.
# estudiantes = {
#  101: {"matemáticas": [85, 90, 78], "ciencias": [88, 85, 80]},
#  102: {"matemáticas": [92, 88, 84], "ciencias": [75, 80, 85]},
#  103: {"matemáticas": [78, 85, 88], "ciencias": [90, 95, 92]}

def ranking_estudiantes(estudiantes):
    promedios = []

    for id_estudiante, materias in estudiantes.items():
        total_notas = 0
        cantidad_notas = 0

        for materia, calificaciones in materias.items():
            total_notas += sum(calificaciones)
            cantidad_notas += len(calificaciones)

        promedio = total_notas / cantidad_notas
        promedios.append((id_estudiante, promedio))

    promedios.sort(key=lambda x: x[1], reverse=True)

    return promedios

estudiantes = {
    101: {"matemáticas": [85, 90, 78], "ciencias": [88, 85, 80]},
    102: {"matemáticas": [92, 88, 84], "ciencias": [75, 80, 85]},
    103: {"matemáticas": [78, 85, 88], "ciencias": [90, 95, 92]}
}

ranking = ranking_estudiantes(estudiantes)

print("\nRanking de estudiantes por promedio general:")
for i, (id_estudiante, promedio) in enumerate(ranking, 1):
    print(f"{i}. Estudiante {id_estudiante}: {promedio:.2f}")