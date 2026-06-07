
# ejercicio2.py

print("¡Bienvenido al sistema de gestión de préstamos de la Biblioteca Central!")

stock_libros = 120
prestamos_activos = 0
total_prestamos = 0

opcion = 0

while opcion != 5:

    print("\n==== MENÚ PRINCIPAL ====")
    print("1. Libros disponibles")
    print("2. Realizar préstamo")
    print("3. Devolver préstamo")
    print("4. Historial de préstamos")
    print("5. Salir")

    try:
        opcion = int(input("Seleccione una opción: "))

        if opcion == 1:

            print(f"\nCantidad actual de libros disponibles: {stock_libros}")

        elif opcion == 2:

            cantidad = 0

            while cantidad <= 0:

                try:
                    cantidad = int(input("Ingrese cantidad de libros a prestar: "))

                    if cantidad <= 0:
                        print("La cantidad debe ser mayor a 0.")

                    elif cantidad > stock_libros:
                        print("No hay suficientes libros disponibles.")
                        cantidad = 0

                except ValueError:
                    print("Debe ingresar un número entero.")
                    cantidad = 0

            stock_libros -= cantidad
            prestamos_activos += cantidad
            total_prestamos += cantidad

            print("Préstamo realizado correctamente.")

        elif opcion == 3:

            cantidad = 0

            while cantidad <= 0:

                try:
                    cantidad = int(input("Ingrese cantidad de libros a devolver: "))

                    if cantidad <= 0:
                        print("La cantidad debe ser mayor a 0.")

                    elif stock_libros + cantidad > 120:
                        print("La devolución supera la capacidad máxima de la biblioteca.")
                        cantidad = 0

                except ValueError:
                    print("Debe ingresar un número entero.")
                    cantidad = 0

            stock_libros += cantidad
            prestamos_activos -= cantidad

            if prestamos_activos < 0:
                prestamos_activos = 0

            print("Devolución realizada correctamente.")

        elif opcion == 4:

            print("\n===== HISTORIAL DE PRÉSTAMOS =====")
            print(f"Préstamos activos: {prestamos_activos}")
            print(f"Total de préstamos realizados durante la sesión: {total_prestamos}")

        elif opcion == 5:

            print("\nGracias por utilizar nuestro software, hasta la próxima.")

        else:

            print("Opción no válida. Intente nuevamente.")

    except ValueError:

        print("Debe ingresar una opción numérica.")