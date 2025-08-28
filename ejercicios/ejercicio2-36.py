# 2.36  Escribe una función que gestione el inventario de una cadena de tiendas. La
# función debe recibir el nombre de la tienda, el producto y la cantidad a actualizar
# usando **kwargs. Debe manejar un diccionario donde la clave es el nombre de la tienda
# y el valor es otro diccionario con los productos y sus cantidades. La función debe
# actualizar el inventario y devolver el estado actual.
# inventario = {
#  "Tienda A": {"producto_1": 50, "producto_2": 30},
#  "Tienda B": {"producto_1": 20, "producto_2": 40}
# }
# actualizar_inventario(tienda="Tienda A", producto_1=10, producto_2=-5)


inventario = {
    "Tienda A": {"producto_1": 50, "producto_2": 30},
    "Tienda B": {"producto_1": 20, "producto_2": 40}
}


def actualizar_inventario(tienda, **kwargs):
    if tienda not in inventario:
        inventario[tienda] = {}

    for producto, cantidad in kwargs.items():
        if producto not in inventario[tienda]:
            inventario[tienda][producto] = 0

        inventario[tienda][producto] += cantidad

        if inventario[tienda][producto] < 0:
            print(f"Advertencia: {producto} en {tienda} tiene cantidad negativa: {inventario[tienda][producto]}")

    return inventario


print("=== INVENTARIO INICIAL ===")
print(inventario)

def mostrar_inventario():
    print("\n=== RESUMEN DEL INVENTARIO ===")
    for nombre_tienda, productos in inventario.items():
        print(f"\n{nombre_tienda}:")
        for producto, cantidad in productos.items():
            print(f"  - {producto}: {cantidad} unidades")

mostrar_inventario()