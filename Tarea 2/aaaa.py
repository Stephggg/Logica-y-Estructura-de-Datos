def contar_vocales(lista):
    # Definir las vocales
    vocales = "aeiouAEIOUáíóúÁÉÍÓÚ"
    
    # Inicializar un contador
    total_vocales = 0
    
    # Recorrer cada palabra en la lista
    for palabra in lista:
        # Recorrer cada letra en la palabra
        for letra in palabra:
            # Si la letra es una vocal, sumar al contador
            if letra in vocales:
                total_vocales += 1
                
    return total_vocales

# Pedir al usuario que ingrese la cantidad de elementos de la lista
n = int(input("¿Cuántas palabras deseas ingresar? "))

# Crear una lista vacía
palabras = []

# Pedir las palabras al usuario
for i in range(n):
    palabra = input(f"Ingresa la palabra {i+1}: ")
    palabras.append(palabra)

# Llamar a la función y mostrar el resultado2
print(f"Total de vocales en la lista: {contar_vocales(palabras)}")
