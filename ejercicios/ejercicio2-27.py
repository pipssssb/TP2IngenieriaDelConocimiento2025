# 2.27 Escribe una función que reciba un array con las ventas de cada mes y
# devuelva un diccionario con el total de ventas, el promedio mensual, y el mes con
# mayores ventas.
# ventas_mensuales = [2000, 2500, 3000, 2800, 3500, 4000, 4200, 3800, 3600, 3900, 4100, 4500]

def analizarVentasAnuales(ventasMensuales):
    totalVentas = sum(ventasMensuales)
    promedioMensual = totalVentas / len(ventasMensuales)
    ventaMaxima = max(ventasMensuales)
    mesConMayorVenta = ventasMensuales.index(ventaMaxima) + 1
    resultado = {
        "total ventas": totalVentas,
        "promedio mensual": promedioMensual,
        "mes mayor venta": mesConMayorVenta,
        "valor mayor venta": ventaMaxima
    }
    return resultado

ventasMensuales = [2000, 2500, 3000, 2800, 3500, 4000, 4200, 3800, 3600, 3900, 4100, 4500]
resultado = analizarVentasAnuales(ventasMensuales)

print("--- ANÁLISIS ANUAL DE VENTAS ---")
print(f"Ventas por mes: {ventasMensuales}")
print(f"Total de ventas: ${resultado['total ventas']}")
print(f"Promedio mensual: ${resultado['promedio mensual']:.1f}")
print(f"Mes con mayores ventas: Mes {resultado['mes mayor venta']} (${resultado['valor mayor venta']})")



