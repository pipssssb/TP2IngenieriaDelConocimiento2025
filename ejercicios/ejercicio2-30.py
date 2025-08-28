# 2.30 Escribe una función que reciba una lista de usuarios y sus preferencias de
# configuración como **kwargs. La función debe devolver un diccionario donde la
# clave es el nombre del usuario y el valor es un array con las configuraciones aplicadas.
# usuarios = ["Ana", "Luis", "María"]
# configurarPerfiles(usuarios, idioma="es", modoOscuro=True, notificaciones=False)

def configurarPerfiles(usuarios, **kwargs):
    perfiles = {}

    configuraciones = []
    for clave, valor in kwargs.items():
        configuraciones.append(f"{clave}: {valor}")

    for usuario in usuarios:
        perfiles[usuario] = configuraciones

    return perfiles

usuarios = ["Ana", "Luis", "María"]
resultado = configurarPerfiles(usuarios, idioma="es", modoOscuro=True, notificaciones=False)

print("--- USUARIOS ---")
print(f"Lista de usuarios: {usuarios}")

print(f"\n--- CONFIGURACIONES APLICADAS ---")
print(f"Resultado: {resultado}")

print(f"\n--- DETALLE POR USUARIO ---")
for usuario, config in resultado.items():
    print(f"{usuario}:")
    for configuracion in config:
        print(f"  - {configuracion}")