
def menu_principal():
    print("\n===== MI BOLSILLO =====")
    print("1. Registrar gasto")
    print("2. Listar gastos")
    print("3. Mostrar total gastado")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        registrar_gasto()
    elif opcion == "2":
        listar_gastos()
    elif opcion == "3":
        mostrar_total()
    elif opcion == "4":
        print("Gracias por utilizar MiBolsillo")
    else:
        print("Opción no válida")
        menu_principal()



def registrar_gasto():
    print("\n===== REGISTRAR GASTO =====")

    descripcion = input("Ingrese la descripción del gasto: ")

    if descripcion.strip() == "":
        print("La descripción no puede estar vacía.")
        menu_principal()
        return

    categoria = input("Ingrese la categoría del gasto: ")

    if categoria.strip() == "":
        print("La categoría no puede estar vacía.")
        menu_principal()
        return

    try:
        valor = float(input("Ingrese el valor del gasto: "))

        if valor <= 0:
            print("El valor debe ser mayor que cero.")
            menu_principal()
            return

    except ValueError:
        print("Debe ingresar un valor numérico.")
        menu_principal()
        return

    with open("gastos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"{descripcion};{categoria};{valor}\n")

    print("¡Gasto registrado correctamente!")

    menu_principal()


def listar_gastos():
    pass


def mostrar_total():
    pass


menu_principal()
