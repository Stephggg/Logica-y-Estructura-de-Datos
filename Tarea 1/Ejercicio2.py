def CalcularIVA(precio):  # Función que recibe un precio y calcula su IVA, aplicando un 15%.
    return precio * 0.15  # Se multiplica el precio por 0.15 para calcular el IVA.

while True:  # Bucle principal que permite ingresar múltiples precios hasta que el usuario decida salir.
    while True:  # Bucle interno para validar el ingreso del precio.
        precio = input("Ingrese el precio del producto: ").strip()  # Solicita al usuario que ingrese el precio y elimina espacios en blanco.
        
        # Validar que la entrada sea un número positivo con un posible punto decimal.
        if precio.replace(".", "", 1).isdigit():  # Se permite un solo punto decimal en la entrada.
            precio = float(precio)  # Convertimos la entrada a tipo float para poder operar con decimales.
            if precio >= 0:  # Verificamos que el precio no sea negativo.
                break  # Si el precio es válido, salimos del bucle interno.
            else:
                print("Error: El precio no puede ser negativo. Intente nuevamente.")  # Mensaje de error si el precio es negativo.
        else:
            print("Error: Ingrese un número válido.")  # Mensaje de error si la entrada no es numérica.
    
    # Mostrar el cálculo del IVA usando la función CalcularIVA y redondeando a 2 decimales.
    print(f"El IVA es: {CalcularIVA(precio):.2f}")
    
    # Preguntar al usuario si desea ingresar otro precio.
    while True:  # Bucle para validar la entrada del usuario.
        continuar = input("¿Desea ingresar otro precio? (s/n): ").strip().lower()  # Se obtiene la respuesta del usuario, eliminando espacios y convirtiendo a minúsculas.
        if continuar in ['s', 'n']:  # Verificar que la entrada sea solo 's' o 'n'.
            break  # Si es válida, salimos del bucle.
        print("Error: Responda solo con 's' para sí o 'n' para no.")  # Mensaje de error si la entrada no es válida.
    
    if continuar == 'n':  # Si la respuesta es 'n' (no), se termina el programa.
        print("Gracias por usar el programa.") 
        break  # Se rompe el bucle principal para finalizar la ejecución.
