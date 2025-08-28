# 2.15 Escribe una función que reciba un número variable de notas de estudiantes y
# devuelva la nota promedio. Utiliza *args para recibir las notas
# calcular_promedio(85, 90, 78, 92)

def calcularPromedio(*args):
    promedio = sum(args) / len(args)
    print("Notas: ", args)
    return promedio

resultado = calcularPromedio(85, 90, 78, 92)
print("Promedio: ", resultado)