def mostrar_menu():

    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de paquete")
    print("2. Búsqueda de paquetes por rango de precio")
    print("3. Actualizar precio de paquete")
    print("4. Agregar paquete")
    print("5. Eliminar paquete")
    print("6. Salir")
    print("=====================================")


def leer_opcion():

    while True:

        try:
            opcion = int(input("Ingrese opción:\n"))

            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")

        except:
            print("Debe ingresar un número entero")


def validar_codigo(codigo, paquetes, oferta):

    if codigo.strip() == "":
        return False

    for clave in paquetes:
        if clave.lower() == codigo.strip().lower():
            return False

    return True


def validar_nombre(nombre):

    if nombre.strip() != "":
        return True
    else:
        return False


def validar_tipo(tipo):

    if tipo in ["aventura", "relax", "cultural"]:
        return True
    else:
        return False


def validar_duracion(duracion):

    if duracion > 0:
        return True
    else:
        return False


def validar_si_no(dato):

    if dato.lower() == "s" or dato.lower() == "n":
        return True
    else:
        return False


def validar_ciudad(ciudad):

    if ciudad.strip() != "":
        return True
    else:
        return False


def validar_precio(precio):

    if precio > 0:
        return True
    else:
        return False


def validar_cupos(cupos):

    if cupos >= 0:
        return True
    else:
        return False


def cupos_tipo(tipo, paquetes, oferta):

    total = 0

    for codigo in paquetes:

        if paquetes[codigo][1].lower() == tipo.lower():

            total = total + oferta[codigo][1]

    print(f"El total de cupos disponibles es: {total}")


def busqueda_precio(p_min, p_max, paquetes, oferta):

    lista = []

    for codigo in oferta:

        precio = oferta[codigo][0]
        cupos = oferta[codigo][1]

        if precio >= p_min and precio <= p_max and cupos != 0:

            nombre = paquetes[codigo][0]

            lista.append(nombre + "--" + codigo)

    lista.sort()

    if len(lista) > 0:
        print("Los paquetes encontrados son:", lista)
    else:
        print("No hay paquetes en ese rango de precios.")


def buscar_codigo(codigo, oferta):

    for clave in oferta:

        if clave.lower() == codigo.lower():
            return True

    return False


def obtener_codigo(codigo, oferta):

    for clave in oferta:

        if clave.lower() == codigo.lower():
            return clave

    return None


def actualizar_precio(codigo, nuevo_precio, oferta):

    if buscar_codigo(codigo, oferta):

        clave = obtener_codigo(codigo, oferta)

        oferta[clave][0] = nuevo_precio

        return True

    else:
        return False


def agregar_paquete(codigo, nombre, tipo, duracion_dias,
                    incluye_vuelo, incluye_guia, ciudad_base,
                    precio, cupos, paquetes, oferta):

    if buscar_codigo(codigo, oferta):
        return False

    paquetes[codigo] = [
        nombre,
        tipo,
        duracion_dias,
        incluye_vuelo,
        incluye_guia,
        ciudad_base
    ]

    oferta[codigo] = [precio, cupos]

    return True


def eliminar_paquete(codigo, paquetes, oferta):

    if buscar_codigo(codigo, oferta):

        clave = obtener_codigo(codigo, oferta)

        del paquetes[clave]
        del oferta[clave]

        return True

    else:
        return False