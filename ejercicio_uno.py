
# ejercicio1.py

# Validación de la cantidad de médicos
cantidad_medicos = 0

while cantidad_medicos <= 0:
    try:
        cantidad_medicos = int(input("Ingrese la cantidad de médicos a registrar: "))

        if cantidad_medicos <= 0:
            print("¡Registro médico inválido! Ingresa un entero positivo para continuar.")

    except ValueError:
        print("¡Registro médico inválido! Ingresa un entero positivo para continuar.")
        cantidad_medicos = 0

# Contadores
especialistas_senior = 0
residentes_junior = 0

# Registro de médicos
for i in range(cantidad_medicos):

    print(f"\n--- Registro Médico {i + 1} ---")

    # Validación del nombre profesional
    nombre = ""

    while len(nombre) < 6 or " " in nombre:
        nombre = input("Ingrese nombre profesional: ")

        if len(nombre) < 6 or " " in nombre:
            print("Nombre inválido. Debe tener al menos 6 caracteres y no contener espacios.")

    # Validación de la experiencia clínica
    experiencia = 0

    while experiencia <= 0:
        try:
            experiencia = int(input("Ingrese años de experiencia clínica: "))

            if experiencia <= 0:
                print("¡Error clínico! Ingresa un número entero positivo para la experiencia.")

        except ValueError:
            print("¡Error clínico! Ingresa un número entero positivo para la experiencia.")
            experiencia = 0

    # Clasificación del médico
    if experiencia > 5:
        clasificacion = "Especialista Senior"
        especialistas_senior += 1
    else:
        clasificacion = "Residente Junior"
        residentes_junior += 1

    print("Clasificación:", clasificacion)

# Resumen final
print("\n===== RESUMEN FINAL =====")
print(
    f"El hospital cuenta con {especialistas_senior} Especialistas Senior y "
    f"{residentes_junior} Residentes Junior."
)
print("¡Sistema listo para operar!")