# 2.12. Gestión de inventario con tuplas:
# Consigna: Una tienda tiene un inventario de productos, cada producto tiene un nombre,
# precio y cantidad disponible. Representa cada producto como una tupla (nombre, precio,
# cantidad). Escribe una función que reciba una lista de productos (tuplas) y devuelva el
# producto más caro.
# productos = [ ("laptop", 1200, 5), ("mouse", 25, 50), ("teclado", 100, 30) ]

productos = [("laptop", 1200, 5), ("mouse", 25, 50), ("teclado", 100, 30)]

def producto_mas_caro(lista_productos):
    return max(lista_productos, key=lambda p: p[1])

mas_caro = producto_mas_caro(productos)
print("El producto más caro es:", mas_caro)
