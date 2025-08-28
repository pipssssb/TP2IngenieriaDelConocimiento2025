# 2.22 Una agencia de viajes tiene diferentes paquetes turísticos, cada uno
# representado como una tupla (destino, precio, duración en días). Escribe una función que
# reciba una lista de estos paquetes y devuelva un diccionario con los destinos como claves
# y el precio total (precio por día * duración) como valor.
# paquetes = [
#  ("Paris", 200, 5),
#  ("Roma", 150, 4),
#  ("Londres", 180, 3)
# ]

def calcularPreciosTotales(paquetes):
    preciosTotales = {}
    for paquete in paquetes:
        destino, precioPorDia, dias = paquete
        precioTotal = precioPorDia * dias
        preciosTotales[destino] = precioTotal
    return preciosTotales

paquetes = [
  ("Paris", 200, 5),
  ("Roma", 150, 4),
  ("Londres", 180, 3)
 ]
resultado = calcularPreciosTotales(paquetes)
print("Paquetes disponibles: ")
for destino, precioPorDia, dias in paquetes:
    print(destino, ": ", "$", precioPorDia, "x", dias, "dias.")
print("Precios totales: ", resultado)