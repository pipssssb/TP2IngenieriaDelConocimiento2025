# 2-31 Escribe una función que administre publicaciones de una red social. La
# función debe recibir el nombre del usuario, el texto de la publicación y un número
# variable de etiquetas usando **kwargs y arrays. Además, debe manejar opciones
# adicionales como visibilidad pública o privada. La función debe devolver un
# diccionario con todos los detalles de la publicación.
# publicar("Juan", "Mi primer post!", etiquetas=["#hola", "#primerPost"],
# visibilidad="publica", likes=100)

def publicar(usuario, texto, **kwargs):
    publicacion = {
        "usuario": usuario,
        "texto": texto
    }
    for clave, valor in kwargs.items():
        publicacion[clave] = valor
    print(f"--- PUBLICACIÓN CREADA ---")
    print(f"Usuario: {publicacion['usuario']}")
    print(f"Texto: '{publicacion['texto']}'")

    if "etiquetas" in publicacion:
        print(f"Etiquetas: {publicacion['etiquetas']}")

    if "visibilidad" in publicacion:
        print(f"Visibilidad: {publicacion['visibilidad']}")

    if "likes" in publicacion:
        print(f"Likes: {publicacion['likes']}")

    return publicacion

post1 = publicar("Juan", "Mi primer post!", etiquetas=["#hola", "#primerPost"], visibilidad="publica", likes=100)
print()

post2 = publicar("Ana", "¡Qué hermoso día!", etiquetas=["#feliz", "#sol", "#vida"], visibilidad="publica", likes=25, comentarios=5)
print()

post3 = publicar("Luis", "Trabajando en mi nuevo proyecto", etiquetas=["#coding", "#python", "#proyecto"], visibilidad="privada", compartidos=0)
print()