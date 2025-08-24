import random
from collections import Counter

def generar_matriz_numeros(filas, columnas, minimo, maximo):
    """Genera una matriz de números aleatorios y la ordena."""
    matriz = [[random.randint(minimo, maximo) for _ in range(columnas)] for _ in range(filas)]
    print("\nMatriz original:")
    for fila in matriz:
        print(fila)

    # Aplana, ordena y reconstruye la matriz
    todos = sum(matriz, [])
    todos.sort()
    # [lista[i:i+n] for i in range(0, len(lista), n)]: forma nativa de dividir una lista en sublistas de tamaño n
    matriz_ordenada = [todos[i:i+columnas] for i in range(0, len(todos), columnas)]

    print("\nMatriz ordenada:")
    for fila in matriz_ordenada:
        print(fila)

    # Cuenta repeticiones
    contador = Counter(todos)
    print("\nNúmero | Frecuencia")
    print("--------------------")
    # sorted(diccionario.items()): función nativa que ordena los pares clave-valor por clave
    for numero, frecuencia in sorted(contador.items()):
        print(f"{numero:7} | {frecuencia}")

def generar_matriz_letras(filas, columnas):
    """Genera una matriz de letras aleatorias y la ordena."""
    letras = [chr(random.randint(65, 90)) for _ in range(filas * columnas)]  # Letras mayúsculas A-Z
    # [lista[i:i+n] for i in range(0, len(lista), n)]: forma nativa de dividir una lista en sublistas de tamaño n
    matriz = [letras[i:i+columnas] for i in range(0, len(letras), columnas)]

    print("\nMatriz original:")
    for fila in matriz:
        print(fila)

    # Ordena y reconstruye la matriz
    letras.sort()
    matriz_ordenada = [letras[i:i+columnas] for i in range(0, len(letras), columnas)]

    print("\nMatriz ordenada:")
    for fila in matriz_ordenada:
        print(fila)

    # Cuenta repeticiones
    contador = Counter(letras)
    print("\nLetra  | Frecuencia")
    print("--------------------")
    for letra, frecuencia in sorted(contador.items()):
        print(f"{letra:6} | {frecuencia}")

def main():
    while True:
        print("\n--- Menú de Matrices ---")
        print("1. Matriz de números")
        print("2. Matriz de letras")
        print("3. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            try:
                filas = int(input("Ingrese el número de filas: "))
                columnas = int(input("Ingrese el número de columnas: "))
                minimo = int(input("Ingrese el valor mínimo para los números aleatorios: "))
                maximo = int(input("Ingrese el valor máximo para los números aleatorios: "))
                if filas <= 0 or columnas <= 0 or minimo > maximo:
                    print("Datos inválidos. Intente de nuevo.")
                    continue
                generar_matriz_numeros(filas, columnas, minimo, maximo)
            except ValueError:
                print("Entrada inválida. Intente de nuevo.")
        elif opcion == "2":
            try:
                filas = int(input("Ingrese el número de filas: "))
                columnas = int(input("Ingrese el número de columnas: "))
                if filas <= 0 or columnas <= 0:
                    print("Datos inválidos. Intente de nuevo.")
                    continue
                generar_matriz_letras(filas, columnas)
            except ValueError:
                print("Entrada inválida. Intente de nuevo.")
        elif opcion == "3":
            print("Programa finalizado.")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    main()