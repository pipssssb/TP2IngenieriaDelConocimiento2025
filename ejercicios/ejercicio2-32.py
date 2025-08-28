# 2.32 Una empresa quiere simular las ventas de diferentes productos. Escribe una
# función que reciba un número variable de ventas (tuplas) donde cada tupla contiene el
# producto, la cantidad vendida, y el precio por unidad. La función debe devolver el total
# de ingresos generados por las ventas.
# simular_ventas(("Producto A", 10, 15.0), ("Producto B", 5, 25.0), ("Producto C", 3,
# 50.0))

def simularVentas(*ventas):
    totalIngresos = 0
    print("--- DETALLE DE VENTAS ---")
    for venta in ventas:
        producto, cantidad, precioUnitario = venta
        ingresoProducto = cantidad * precioUnitario
        totalIngresos += ingresoProducto

        print(f"{producto}: {cantidad} x ${precioUnitario} = ${ingresoProducto}")

    print(f"\n--- TOTAL DE INGRESOS ---")
    print(f"Ingresos totales: ${totalIngresos}")

    return totalIngresos

total1 = simularVentas(
    ("Producto A", 10, 15.0),
    ("Producto B", 5, 25.0),
    ("Producto C", 3, 50.0)
)