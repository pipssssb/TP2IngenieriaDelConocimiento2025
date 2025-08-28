# 2.18 Una tienda quiere procesar sus ventas diarias almacenadas en un array.
# Escribe una función que reciba el array de ventas diarias y devuelva el total de ventas y
# el promedio de ventas por día.
# ventas_diarias = [200, 450, 300, 400, 350, 500, 600]

def calculosVentas(ventasDiarias):
    total = sum(ventasDiarias)
    promedio = total/len(ventasDiarias)
    return total,promedio

ventasDiarias = [200, 450, 300, 400, 350, 500, 600]
total, promedio = calculosVentas(ventasDiarias)

print("Ventas diarias: " ,ventasDiarias)
print("Total de ventas: " ,total)
print("Promedio de ventas: " ,promedio)