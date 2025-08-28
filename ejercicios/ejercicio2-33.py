# 2.33 Un hotel maneja sus reservas utilizando un diccionario donde la clave es la
# fecha y el valor es una lista de tuplas, cada tupla contiene el nombre del huésped, la
# habitación asignada y el precio. Escribe una función que permita hacer una nueva
# reserva verificando primero si la habitación está disponible en la fecha seleccionada.
# reservas = {
#  "2024-08-15": [("Juan", 101, 150), ("Ana", 102, 180)],
#  "2024-08-16": [("Luis", 101, 150)]
# }

def hacerReserva(reservas, fecha, huesped, habitacion, precio):
    print(f"\n--- Intento de reserva ---")
    print(f"Fecha: {fecha}")
    print(f"Huésped: {huesped}")
    print(f"Habitación: {habitacion}")
    print(f"Precio: ${precio}")

    if fecha in reservas:
        for reserva in reservas[fecha]:
            nombre, habOcupada, precioHabitacion = reserva
            if habOcupada == habitacion:
                print(f" RESERVA FALLIDA: La habitación {habitacion} ya está ocupada por {nombre} el {fecha}")
                return False
        reservas[fecha].append((huesped, habitacion, precio))
        print(f" RESERVA EXITOSA: Habitación {habitacion} agregada para {huesped}")
        return True
    else:
        reservas[fecha] = [(huesped, habitacion, precio)]
        print(f" RESERVA EXITOSA: Nueva fecha {fecha} creada con habitación {habitacion} para {huesped}")
        return True

def mostrarReserva(reservas):
    print("\n--- Reservas actuales ---")
    for fecha, lista_reservas in reservas.items():
        print(f"Fecha {fecha}:")
        for huesped, habitacion, precio in lista_reservas:
            print(f"  - {huesped}: Habitación {habitacion} (${precio})")

reservas = {
    "2024-08-15": [("Juan", 101, 150), ("Ana", 102, 180)],
    "2024-08-16": [("Luis", 101, 150)]
}
mostrarReserva(reservas)

hacerReserva(reservas, "2024-08-15", "María", 101, 150)
hacerReserva(reservas, "2024-08-15", "Carlos", 103, 200)
