# 2.34 Una empresa realiza encuestas de satisfacción y registra las respuestas en un
# diccionario donde la clave es la pregunta y el valor es un array con las respuestas
# recibidas. Escribe una función que calcule la frecuencia de cada respuesta para cada
# pregunta y devuelva un diccionario con estos resultados.
# encuestas = {
#  "¿Cómo califica el servicio?": [5, 4, 5, 3, 5, 4],
#  "¿Recomendaría nuestro producto?": [1, 1, 0, 1, 1, 0]
# }

def analizar_encuestas(encuestas):
    resultados = {}

    for pregunta, respuestas in encuestas.items():
        frecuencias = {}

        for respuesta in respuestas:
            if respuesta in frecuencias:
                frecuencias[respuesta] += 1
            else:
                frecuencias[respuesta] = 1

        resultados[pregunta] = frecuencias

    return resultados


def mostrar_resultados(resultados):
    print("--- ANÁLISIS DE ENCUESTAS ---")

    for pregunta, frecuencias in resultados.items():
        print(f"\nPregunta: '{pregunta}'")

        total_respuestas = sum(frecuencias.values())

        for respuesta, cantidad in frecuencias.items():
            porcentaje = (cantidad / total_respuestas) * 100
            print(f"  Respuesta {respuesta}: {cantidad} veces ({porcentaje:.1f}%)")

        print(f"  Total respuestas: {total_respuestas}")


encuestas = {
    "¿Cómo califica el servicio?": [5, 4, 5, 3, 5, 4],
    "¿Recomendaría nuestro producto?": [1, 1, 0, 1, 1, 0]
}
resultados = analizar_encuestas(encuestas)

print("\n--- DATOS ORIGINALES ---")
for pregunta, respuestas in encuestas.items():
    print(f"'{pregunta}': {respuestas}")

print()
mostrar_resultados(resultados)