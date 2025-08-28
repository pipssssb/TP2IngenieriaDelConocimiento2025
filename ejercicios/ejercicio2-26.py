# 2.26 Escribe una función que reciba el nombre, edad, y salario de un empleado
# como parámetros obligatorios, y otros datos como dirección, número de teléfono, etc.,
# como **kwargs. La función debe devolver un diccionario con toda la información del
# empleado.
# registro_empleado("Ana", 30, 3000, direccion="Calle Falsa 123", telefono="123456789")

def registroEmpleados(nombre, edad, salario, **kwargs):
    empleado = {
        "nombre": nombre,
        "edad": edad,
        "salario": salario
    }
    for clave, valor in kwargs.items(): # "Para cada cosa que llegue, sin importar cómo se llame, agrégala al diccionario"
        empleado[clave] = valor

    print(f"Empleado registrado: {empleado}")
    return empleado

empleado1=registroEmpleados("Ana", 30, 3000, direccion="Calle Falsa 123", telefono="123456789")
