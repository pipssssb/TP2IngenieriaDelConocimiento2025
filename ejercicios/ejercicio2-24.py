# 2.24 Escribe una función que reciba un número variable de nombres de eventos y
# los imprima en un formato de lista numerada. Utiliza *args para recibir los nombres de
# los eventos.
# organizar_eventos("Concierto", "Exposición de arte", "Conferencia")

def organizarEventos(*args):
    print("Lista de eventos: ")
    for i in range(len(args)):
        print(f"{i + 1}. {args[i]}")

organizarEventos("Concierto", "Exposición de arte", "Conferencia")
