# 2.14 Un meteorólogo registra las temperaturas diarias durante un mes y las
# almacena en un array. Escribe una función que reciba este array y devuelva la temperatura
# media del mes, la máxima y la mínima.
# temperaturas = [22.5, 23.0, 21.0, 19.5, 25.0, 26.5, 24.0]

temperaturas = [22.5, 23.0, 21.0, 19.5, 25.0, 26.5, 24.0]

def analizarTemperaturas(temperaturas):
    media = sum(temperaturas) / len(temperaturas)
    maxima = max(temperaturas)
    minima = min(temperaturas)
    return media, maxima, minima
media, maxima, minima = analizarTemperaturas(temperaturas)

print("Temperatura media: ", media)
print("Temperatura maxima: ", maxima)
print("Temperatura minima: ", minima)