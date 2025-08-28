# 2.15 Escribe una función que reciba datos de un usuario como nombre, edad,
# correo electrónico, y cualquier otro dato adicional usando **kwargs. La función debe
# devolver un diccionario con toda la información del usuario.
# crear_perfil(nombre="Luis", edad=25, email="juan@mail.com", ciudad="Mendoza")

def crearPerfil(**kwargs):
    print("Datos: ", kwargs)
    return kwargs

perfil = crearPerfil(nombre="Luis", edad=25, email="juan@mail.com", ciudad="Mendoza")
print("Perfil creado: ",perfil)