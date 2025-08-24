def obtener_numero_entero(mensaje):
    while True:
        try:
            # Solicitar al usuario un número entero
            numero = int(input(mensaje))
            if numero < 0:
                print("Por favor, ingresa un número entero no negativo.")
            else:
                return numero
        except ValueError:
            print("Por favor, ingresa un número entero válido.")

def main():
    while True:
        cantidad_numeros = obtener_numero_entero("¿Cuántos números enteros deseas promediar? ")
        # Solicitar al usuario una cantidad específica de números enteros y almacenarlos en un arreglo
        numeros = [obtener_numero_entero(f"Ingresa el número entero {i + 1}: ") for i in range(cantidad_numeros)]

        if cantidad_numeros > 0:
            promedio = sum(numeros) / cantidad_numeros
            print(f"El promedio de los números ingresados es: {promedio}")
        else:
            print("No se ingresaron números para calcular el promedio.")
        # Preguntar al usuario si desea promediar otros números
        if input("¿Deseas promediar otros números? (s/n): ").strip().lower() != 's':
            print("Gracias por usar el programa. ¡Hasta luego!")
            break

main()
