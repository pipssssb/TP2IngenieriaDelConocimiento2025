# 2.20 Escribe una función que reciba configuraciones opcionales para una
# aplicación como modo oscuro, idioma, notificaciones, etc., usando **kwargs. La función
# debe devolver un diccionario con las configuraciones aplicadas.
# configurar_app(modo_oscuro=True, idioma="es", notificaciones=False)

def configurarApp(**kwargs):
    print("Configuracion recibida: ", kwargs)
    return kwargs

configuracion = configurarApp(modo_oscuro=True, idioma="es", notificaciones=False)
print("Configuracion aplicada: ", configuracion)
