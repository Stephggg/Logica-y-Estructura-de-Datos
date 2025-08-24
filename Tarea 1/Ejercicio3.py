def AumentarSalario(salario):  # Función que recibe un salario y lo aumenta en un 25%.
    return salario * 1.25  # Se multiplica el salario por 1.25 para aplicar el aumento.

while True:  # Bucle principal que permite ingresar múltiples salarios hasta que el usuario decida salir.
    while True:  # Bucle interno para validar el ingreso del salario.
        salario = input("Ingrese el salario del empleado: ").strip()  # Solicita el salario y elimina espacios en blanco.
        
        try:
            salario = float(salario)  # Intentamos convertir la entrada a tipo float para admitir decimales.
            if salario >= 0:  # Verificamos que el salario no sea negativo.
                break  # Si el salario es válido, salimos del bucle interno.
            else:
                print("Error: El salario no puede ser negativo. Intente nuevamente.")  # Mensaje de error si el salario es negativo.
        except ValueError:
            print("Error: Ingrese un número válido.")  # Mensaje de error si la entrada no es un número válido.
    
    # Mostrar el cálculo del nuevo salario con el aumento del 25%.
    print(f"El salario aumentado en un 25% es: {AumentarSalario(salario):.2f}")
    
    # Preguntar al usuario si desea ingresar otro salario.
    while True:  # Bucle para validar la entrada del usuario.
        continuar = input("¿Desea ingresar otro salario? (s/n): ").strip().lower()  # Se obtiene la respuesta del usuario, eliminando espacios y convirtiendo a minúsculas.
        if continuar in ['s', 'n']:  # Verificar que la entrada sea solo 's' o 'n'.
            break  # Si es válida, salimos del bucle.
        print("Error: Responda solo con 's' para sí o 'n' para no.")  # Mensaje de error si la entrada no es válida.
    
    if continuar == 'n':  # Si la respuesta es 'n' (no), se termina el programa.
        print("Gracias por usar el programa. ")  
        break  # Se rompe el bucle principal para finalizar la ejecución.

