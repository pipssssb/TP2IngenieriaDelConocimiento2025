# 2.23 Una tienda maneja su inventario de productos en un array donde cada índice
# representa un producto específico y su valor es la cantidad disponible. Escribe una
# función que reciba el array de inventario y un número de productos vendidos (otro array)
# y devuelva el inventario actualizado.
# inventario = [50, 30, 20, 10]
# ventas = [5, 10, 5, 2]

def actualizarInventario(inventario, ventas):
    inventarioActualizado = []
    for i in range(len(inventario)):
        nuevaCantidad = inventario[i] - ventas[i]
        inventarioActualizado.append(nuevaCantidad)
    return inventarioActualizado

inventario = [50, 30, 20, 10]
ventas = [5, 10, 5, 2]
nuevoInventario = actualizarInventario(inventario, ventas)

print("Inventario inicial: ", inventario)
print("Productos vendidos: ", ventas)
print("Inventario actualizado: ", nuevoInventario)