from ordenamiento import bubble_sort
from validaciones import validar_numeros, mostrar_tabla, validar_respuesta


def main():
    while True:
        entrada = input("Ingrese una lista de números separados por comas (ej. 1, 2, 3.5): ")
        lista_numeros = entrada.split(",")


        lista_validada = []
        hay_error = False


        for num in lista_numeros:
            num = num.strip()
            if validar_numeros(num) is not None:
                lista_validada.append(float(num))
            else:
                print(f"Entrada inválida: '{num}'. Solo se aceptan números.")
                hay_error = True


        if hay_error:
            print("Por favor, intente de nuevo ingresando solo números.")
            continue


        lista_ordenada = bubble_sort(lista_validada)
        mostrar_tabla(lista_ordenada)


        while True:
            continuar = input("¿Desea ordenar otra lista? (s/n): ").strip().lower()
            if validar_respuesta(continuar):
                break
            else:
                print("Entrada inválida. Por favor, ingrese 's' para sí o 'n' para no.")


        if continuar != 's':
            print("Gracias por usar el programa. ¡Hasta luego!")
            break


if __name__ == "__main__":
    main()
