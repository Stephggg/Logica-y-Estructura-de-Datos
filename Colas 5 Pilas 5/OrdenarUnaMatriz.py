import random
from collections import Counter  # Counter es una clase de la librería estándar para contar elementos

# Paso 1: Generar matriz 10x10 con números aleatorios del 1 al 100
filas, columnas = 10, 10
# random.randint(a, b): función nativa que genera un número entero aleatorio entre a y b (incluidos)
matriz = [[random.randint(1, 100) for _ in range(columnas)] for _ in range(filas)]

print("Matriz original:")
for fila in matriz:
    print(fila)

# Paso 2: Aplanar la matriz, ordenar los números y volver a formar la matriz ordenada
# sum(lista_de_listas, []): función nativa que concatena todas las sublistas en una sola lista
todos_los_numeros = sum(matriz, [])  # Aplana la matriz a una sola lista
# list.sort(): método nativo que ordena la lista de menor a mayor
todos_los_numeros.sort()             # Ordena la lista de menor a mayor

# range(inicio, fin, paso): función nativa que genera una secuencia de números
# [lista[i:i+n] for i in range(0, len(lista), n)]: forma nativa de dividir una lista en sublistas de tamaño n
matriz_ordenada = [todos_los_numeros[i:i+columnas] for i in range(0, 100, columnas)]

print("\nMatriz ordenada:")
for fila in matriz_ordenada:
    print(fila)

# Paso 3: Contar las repeticiones de cada número en la matriz
# Counter(lista): clase nativa que cuenta la frecuencia de cada elemento en la lista
contador = Counter(todos_los_numeros)

print("\nNúmero | Frecuencia")
print("--------------------")
# sorted(diccionario.items()): función nativa que ordena los pares clave-valor por clave
for numero, frecuencia in sorted(contador.items()):
    print(f"{numero:7} | {frecuencia}")