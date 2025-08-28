# 2.13 Una escuela lleva un registro de estudiantes donde la clave es el número de
# matrícula y el valor es un diccionario con nombre, edad y calificaciones en distintas
# materias. Escribe una función que reciba el registro de estudiantes y devuelva el promedio
# de calificaciones de un estudiante dado su número de matrícula.

estudiantes = {
    101: {"nombre": "Ana", "edad": 16, "calificaciones": {"matemáticas": 85, "ciencias": 90}},
    102: {"nombre": "Luis", "edad": 17, "calificaciones": {"matemáticas": 78, "ciencias": 88}},
    103: {"nombre": "Emilia", "edad": 19, "calificaciones": {"matemáticas": 94, "ciencias": 71}},
    104: {"nombre": "Sol", "edad": 20, "calificaciones": {"matemáticas": 60, "ciencias": 97}}
}

def promedioEstudiante(registro, matricula):
    if matricula in registro:
        calificaciones = registro[matricula]["calificaciones"].values()
        promedio = sum(calificaciones) / len(calificaciones)
        return promedio
    else:
        return "Matricula invalida."

print("Promedio Ana: ", promedioEstudiante(estudiantes, 101))
print("Promedio Luis: ", promedioEstudiante(estudiantes, 102))
print("Promedio Emilia: ", promedioEstudiante(estudiantes, 103))
print("Promedio Sol: ", promedioEstudiante(estudiantes, 104))