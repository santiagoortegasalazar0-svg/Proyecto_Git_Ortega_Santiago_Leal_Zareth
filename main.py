import math


def registrar_gasto():
    print("\n===== REGISTRAR GASTO =====")

    descripcion = input("Ingrese la descripción del gasto: ").strip()

    while descripcion == "" or ";" in descripcion:
        print("La descripción no puede estar vacía ni contener punto y coma.")
        descripcion = input("Ingrese la descripción del gasto: ").strip()

    categoria = input("Ingrese la categoría del gasto: ").strip()

    while categoria == "" or ";" in categoria:
        print("La categoría no puede estar vacía ni contener punto y coma.")
        categoria = input("Ingrese la categoría del gasto: ").strip()

    while True:
        try:
            valor = float(input("Ingrese el valor del gasto: "))

            if valor > 0 and math.isfinite(valor):
              break
            else:
                 print("El valor debe ser mayor que cero y debe ser válido.")

        except ValueError:
            print("Debe ingresar un valor numérico válido.")

    with open("gastos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"{descripcion};{categoria};{valor}\n")

    print("\n¡Gasto registrado correctamente!")

def leer_gastos():
    gastos = []
    try:
        with open("gastos.txt", "r", encoding="utf-8") as archivo:
            for linea in archivo:
                descripcion, categoria, valor = linea.strip().split(";")
                gastos.append((descripcion, categoria, float(valor)))
    except FileNotFoundError:
        return []
    return gastos

def listar_gastos():
    print("\n===== LISTA DE GASTOS =====")
    gastos = leer_gastos()
    if not gastos:
        print("No hay gastos registrados.")
        return

    for descripcion, categoria, valor in gastos:
        print(f"{descripcion} | {categoria} | ${valor:.2f}")

def mostrar_total():
    print("\n===== TOTAL GASTADO =====")
    total = 0
    for descripcion, categoria, valor in leer_gastos():
        total += valor
    print(f"Total gastado: ${total:.2f}")


def menu_principal():
    while True:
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
            print("\nGracias por utilizar MiBolsillo.")
            print("Programa finalizado.")
            break

        else:
            print("\nOpción no válida. Intente nuevamente.")


if __name__ == "__main__":
    menu_principal()
    print("Mensaje de prueba para Git Revert")
