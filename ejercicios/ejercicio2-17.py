# 2.17 Una empresa quiere administrar la información de sus empleados, donde cada
# empleado se representa como una tupla (nombre, edad, salario). Escribe una función que
# reciba un diccionario donde la clave es el ID del empleado y el valor es la tupla con su
# información. La función debe devolver un diccionario con los empleados que ganan más
# de un salario dado.
# empleados = {
#  1: ("Ana", 30, 3000),
#  2: ("Luis", 25, 2500),
#  3: ("María", 35, 4000)
# }

def filtrarPorSalario(empleados, salarioMin):
    empleadosFiltrados = {}
    for idEmpleado, info in empleados.items():
        nombre, edad, salario = info
        if salario > salarioMin:
            empleadosFiltrados[idEmpleado] = info
    return empleadosFiltrados

empleados = {
  1: ("Ana", 30, 3000),
  2: ("Luis", 25, 2500),
  3: ("María", 35, 4000)
 }

resultado = filtrarPorSalario(empleados, 2800)
print("Empleados con salario mayor al minimo: " ,resultado)