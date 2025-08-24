from busquedas import busqueda_lineal, busqueda_binaria


# Función para leer una lista de entrada del usuario
def leer_lista(tipo):
    while True:
        entrada = input(f"Ingrese una lista de {'números (pueden incluir decimales)' if tipo == 'n' else 'palabras'} separados por comas: ")
        try:
            lista = [x.strip() for x in entrada.split(",")]
            if tipo == 'n':
                # Convertimos a float para permitir decimales
                lista = [float(x) for x in lista]
            if len(lista) == 0:
                raise ValueError("La lista no puede estar vacía.")
            return lista
        except ValueError:
            print(f"Entrada inválida. Asegúrese de ingresar {'números válidos' if tipo == 'n' else 'palabras válidas'} separados por comas.")


# Función para leer el objetivo que el usuario desea buscar
def leer_objetivo(tipo):
    while True:
        entrada = input(f"Ingrese el {'número (puede ser decimal)' if tipo == 'n' else 'texto'} que desea buscar: ")
        try:
            return float(entrada) if tipo == 'n' else entrada.strip()
        except ValueError:
            print("Entrada inválida.")


# Selección del tipo de dato con el que se desea trabajar: números o palabras
def seleccionar_tipo():
    while True:
        print("\n¿Con qué tipo de datos desea trabajar?")
        print("n. Números")
        print("p. Palabras")
        opcion = input("Opción (n/p): ").lower()
        if opcion in ['n', 'p']:
            return opcion
        else:
            print("Opción inválida. Por favor elija 'n' o 'p'.")


# Selección del método de búsqueda a utilizar
def seleccionar_metodo():
    while True:
        print("\nSeleccione el método de búsqueda:")
        print("1. Búsqueda Lineal")
        print("2. Búsqueda Binaria")
        opcion = input("Opción (1 o 2): ")
        if opcion in ['1', '2']:
            return opcion
        else:
            print("Opción inválida. Por favor elija 1 o 2.")


# Función principal que ejecuta el programa
def main():
    print("=== Programa de Búsqueda ===")


    tipo = seleccionar_tipo()  # Elegir entre números o palabras
    lista_original = leer_lista(tipo)  # Leer la lista ingresada
    objetivo = leer_objetivo(tipo)  # Leer el valor a buscar
    metodo = seleccionar_metodo()  # Elegir el algoritmo de búsqueda


    # BÚSQUEDA LINEAL
    if metodo == '1':
        pos = busqueda_lineal(lista_original, objetivo)
        if pos != -1:
            print(f"\n✅ Resultado: Se encontró en la posición {pos} de la lista original (búsqueda lineal).")
        else:
            print("\n❌ Resultado: No se encuentra en la lista.")


    # BÚSQUEDA BINARIA (requiere lista ordenada)
    else:
        lista_ordenada = sorted(lista_original)
        print(f"\n🔢 Lista ordenada para búsqueda binaria: {lista_ordenada}")
        pos_en_ordenada = busqueda_binaria(lista_ordenada, objetivo)


        if pos_en_ordenada != -1:
            # Buscamos la posición en la lista original también
            try:
                pos_en_original = lista_original.index(objetivo)
            except ValueError:
                pos_en_original = "N/A"
            print(f"\n✅ Resultado: Se encontró en la posición {pos_en_ordenada} de la lista ordenada.")
            print(f"📌 Posición original en la lista ingresada: {pos_en_original}")
        else:
            print("\n❌ Resultado: No se encuentra en la lista.")


# Bucle principal del programa
if __name__ == "__main__":
    while True:
        main()
        repetir = input("\n¿Desea realizar otra búsqueda? (s/n): ").strip().lower()
        if repetir != 's':
            print("👋 Gracias por usar el programa. ¡Hasta pronto!")
            break




