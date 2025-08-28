# 2.37 Una empresa de marketing digital desea analizar las tendencias de hashtags
# en las redes sociales. Escribe una función que reciba un array de hashtags y una lista de
# tuplas donde cada tupla contiene un hashtag y su frecuencia de uso. La función debe
# devolver los hashtags que han sido mencionados más de una cierta cantidad de veces.
# hashtags = ["#verano", "#moda", "#viajes", "#verano", "#moda", "#tecnologia"]
# tendencias = [("#verano", 120), ("#moda", 80), ("#tecnologia", 150)]

def analizar_hashtags(hashtags, tendencias, limite):
    resultado = []

    for hashtag, frecuencia in tendencias:
        if frecuencia > limite:
            resultado.append(hashtag)

    return resultado

hashtags = ["#verano", "#moda", "#viajes", "#verano", "#moda", "#tecnologia"]
tendencias = [("#verano", 120), ("#moda", 80), ("#tecnologia", 150)]

hashtags_populares = analizar_hashtags(hashtags, tendencias, 100)
print(hashtags_populares)