def obtener_numero(mensaje):
    while True:
        try:
            numero = float(input(mensaje))
            return numero
        except ValueError:
            print("Error: Debes ingresar un número válido.")

while True:
    # Leer los dos números
    numero1 = obtener_numero("Ingresa el primer número: ")
    numero2 = obtener_numero("Ingresa el segundo número: ")

    # Mostrar los valores antes del intercambio
    print(f"Antes del intercambio: \nNúmero 1: {numero1} \nNúmero 2: {numero2}")

    # Intercambiar los valores
    numero1, numero2 = numero2, numero1

    # Mostrar los valores después del intercambio
    print(f"Después del intercambio: \nNúmero 1: {numero1} \nNúmero 2: {numero2}")

    # Preguntar si desea continuar
    continuar = input("¿Quieres seguir intercambiando números? (s/n): ").strip().lower()
    if continuar != 's':
        print("Programa finalizado.")
        break
