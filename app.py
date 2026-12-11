
from funcion import *


paquetes = {

    "TW001": ["Caribe Express", "relax", 7, True, False, "Santiago"],
    "TW002": ["Aventura Patagonia", "aventura", 10, False, True, "Puerto Montt"],
    "TW003": ["Europa Cultural", "cultural", 15, True, True, "Santiago"],
    "TW004": ["Altiplano Trek", "aventura", 8, False, True, "Arica"],
    "TW005": ["Playa Relax", "relax", 5, True, False, "La Serena"],
    "TW006": ["Santiago Histórico", "cultural", 3, False, True, "Santiago"]

}


oferta = {

    "TW001": [850000, 20],
    "TW002": [620000, 12],
    "TW003": [2990000, 0],
    "TW004": [480000, 8],
    "TW005": [390000, 15],
    "TW006": [180000, 25]

}


while True:

    mostrar_menu()

    opcion = leer_opcion()


    if opcion == 1:

        tipo = input("Ingrese tipo de paquete a consultar:\n")

        cupos_tipo(tipo, paquetes, oferta)


    elif opcion == 2:

        while True:

            try:
                p_min = int(input("Ingrese precio mínimo:\n"))
                p_max = int(input("Ingrese precio máximo:\n"))

                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    break
                else:
                    print("Ingrese valores válidos")

            except:
                print("Debe ingresar valores enteros")

        busqueda_precio(p_min, p_max, paquetes, oferta)



    elif opcion == 3:

        while True:

            codigo = input("Ingrese código del paquete:\n")

            try:
                nuevo_precio = int(input("Ingrese nuevo precio:\n"))

                if validar_precio(nuevo_precio):

                    resultado = actualizar_precio(
                        codigo, nuevo_precio, oferta
                    )

                    if resultado:
                        print("Precio actualizado")
                    else:
                        print("El código no existe")

                else:
                    print("El precio debe ser mayor que cero")

            except:
                print("Debe ingresar un número entero")

            respuesta = input("¿Desea actualizar otro precio (s/n)?:\n")

            if respuesta.lower() == "n":
                break


    elif opcion == 4:

        codigo = input("Ingrese código del paquete:\n").strip().upper()

        nombre = input("Ingrese nombre del paquete:\n")

        tipo = input("Ingrese tipo (aventura/relax/cultural):\n").lower()

        try:
            duracion = int(input("Ingrese duración (días):\n"))
        except:
            duracion = 0

        vuelo = input("¿Incluye vuelo? (s/n):\n").lower()

        guia = input("¿Incluye guía turístico? (s/n):\n").lower()

        ciudad = input("Ingrese ciudad base:\n")

        try:
            precio = int(input("Ingrese precio:\n"))
        except:
            precio = 0

        try:
            cupos = int(input("Ingrese cupos:\n"))
        except:
            cupos = -1


        # VALIDACIONES

        if not validar_codigo(codigo, paquetes, oferta):
            print("Error: El código está vacío o ya existe")

        elif not validar_nombre(nombre):
            print("Error: El nombre no puede estar vacío")

        elif not validar_tipo(tipo):
            print("Error: Tipo de paquete inválido")

        elif not validar_duracion(duracion):
            print("Error: La duración debe ser mayor que cero")

        elif not validar_si_no(vuelo):
            print("Error: Debe ingresar s o n para el vuelo")

        elif not validar_si_no(guia):
            print("Error: Debe ingresar s o n para el guía")

        elif not validar_ciudad(ciudad):
            print("Error: La ciudad no puede estar vacía")

        elif not validar_precio(precio):
            print("Error: El precio debe ser mayor que cero")

        elif not validar_cupos(cupos):
            print("Error: Los cupos deben ser mayores o iguales a cero")

        else:

            if vuelo == "s":
                incluye_vuelo = True
            else:
                incluye_vuelo = False

            if guia == "s":
                incluye_guia = True
            else:
                incluye_guia = False


            resultado = agregar_paquete(
                codigo,
                nombre,
                tipo,
                duracion,
                incluye_vuelo,
                incluye_guia,
                ciudad,
                precio,
                cupos,
                paquetes,
                oferta
            )

            if resultado:
                print("Paquete agregado")
            else:
                print("El código ya existe")



    elif opcion == 5:

        codigo = input("Ingrese código del paquete a eliminar:\n")

        resultado = eliminar_paquete(codigo, paquetes, oferta)

        if resultado:
            print("Paquete eliminado")
        else:
            print("El código no existe")



    elif opcion == 6:

        print("Programa finalizado.")
        break