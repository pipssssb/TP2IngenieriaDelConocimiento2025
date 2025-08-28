# 2.25 Escribe una función que reciba diferentes tipos de ingresos y gastos como
# **kwargs y calcule el balance final. La función debe manejar ingresos como positivos y
# gastos como negativos.
# analizar_finanzas(sueldo=2000, renta=-800, transporte=-150, comida=-300,
# freelance=500)

def analizarFinanzas(**kwargs):
    print("Movimientos financieros: ")
    balance = 0
    for concepto, monto in kwargs.items():
        print(f"  {concepto}: ${monto}")
        balance += monto
    print(f"Balance final: ${balance}")
    return balance
analizarFinanzas(sueldo=2000, renta=-800, transporte=-150, comida=-300, freelance=500)
