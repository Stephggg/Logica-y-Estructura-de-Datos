def obtener_numero(mensaje):
    while True:
        try:
            numero = float(input(mensaje))
            return numero
        except ValueError:
            print("Error: Debes ingresar un número válido.")

while True:
    # Leer la base y el exponente
    base = obtener_numero("Ingresa la base: ")
    exponente = obtener_numero("Ingresa el exponente: ")

    # Calcular el resultado de base^exponente
    resultado = base ** exponente

    # Mostrar el resultado
    print(f"\nEl resultado de {base} elevado a {exponente} es: {resultado}")

    # Preguntar si desea continuar
    continuar = input("\n¿Deseas calcular otra potencia? (s/n): ").strip().lower()
    if continuar != 's':
        print("Programa finalizado.")
        break
