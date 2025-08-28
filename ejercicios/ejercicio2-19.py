# Un club deportivo registra los resultados de sus partidos en un diccionario
# donde la clave es el nombre del equipo rival y el valor es una tupla con los goles anotados
# y recibidos. Escribe una función que calcule el total de goles anotados y recibidos en la
# temporada.
# resultados = {
#  "Equipo A": (3, 2),
#  "Equipo B": (1, 1),
#  "Equipo C": (4, 0)
# }

def calcularGolesTotales(resultados):
    totalAnotados = 0
    totalRecibidos = 0
    for equipo, goles in resultados.items():
        anotados, recibidos = goles
        totalAnotados += anotados
        totalRecibidos += recibidos
    return totalAnotados, totalRecibidos

resultados = {
  "Equipo A": (3, 2),
  "Equipo B": (1, 1),
  "Equipo C": (4, 0)
 }
anotados, recibidos = calcularGolesTotales(resultados)

print("Resultados de la temporada: ", resultados)
print("Total de goles anotados: ", anotados)
print("Total de goles recibidos: ", recibidos)