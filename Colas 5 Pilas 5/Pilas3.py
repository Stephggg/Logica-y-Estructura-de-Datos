'''En una campaña de donación de sangre en un hospital de Estelí, 
los datos de los donantes se almacenan en una pila según el orden en que se procesan. 
Si ocurre un problema técnico, se debe revertir el último registro. 
Implementa un sistema para registrar donantes (push), eliminar el último (pop), 
y mostrar el donante actual en proceso.'''

# Sistema de registro de donantes con pila
donantes = []  # Lista que actúa como pila para almacenar los donantes

# Función para registrar un nuevo donante (push)
def push(nombre, edad, tipo_sangre):
    donantes.append({"nombre": nombre, "edad": edad, "tipo_sangre": tipo_sangre})  # Guarda los datos como diccionario
    print(f"Donante '{nombre}' registrado exitosamente.")

# Función para eliminar el último donante registrado (pop)
def pop():
    if donantes:  # Verifica si hay donantes en la pila
        eliminado = donantes.pop()  # Elimina el último donante
        print(f"Donante '{eliminado['nombre']}' eliminado (revertido).")
    else:
        print("No hay donantes para eliminar.")  # Mensaje si la pila está vacía

# Función para mostrar el donante actual en proceso (peek)
def peek():
    if donantes:  # Verifica si hay donantes en la pila
        actual = donantes[-1]
        print(f"Donante actual en proceso: {actual['nombre']} | Edad: {actual['edad']} | Tipo de sangre: {actual['tipo_sangre']}")
    else:
        print("No hay donantes en proceso.")  # Mensaje si la pila está vacía

# Función para mostrar todos los donantes registrados
def mostrar():
    if donantes:  # Verifica si hay donantes en la pila
        print("\nLista de donantes registrados:")
        # Recorre la pila en orden inverso para mostrar los donantes
        for i, d in enumerate(reversed(donantes), 1):
            print(f"{i}. Nombre: {d['nombre']} | Edad: {d['edad']} | Tipo de sangre: {d['tipo_sangre']}")
    else:
        print("No hay donantes registrados.")  # Mensaje si la pila está vacía

# Función principal que muestra el menú y gestiona las opciones
def menu():
    while True:
        # Menú principal del sistema
        print("\n--- Sistema de Donación de Sangre - Hospital Estelí ---")
        print("1. Registrar donante")
        print("2. Revertir último registro (Eliminar)")
        print("3. Mostrar donante actual en proceso")
        print("4. Mostrar todos los donantes")
        print("5. Salir")
        opcion = input("Seleccione una opción: ")

        # Procesa la opción seleccionada
        if opcion == "1":
            nombre = input("Ingrese el nombre del donante: ")
            edad = input("Ingrese la edad del donante: ")
            tipo_sangre = input("Ingrese el tipo de sangre del donante: ")
            push(nombre, edad, tipo_sangre)  # Llama a la función para registrar un donante
        elif opcion == "2":
            pop()  # Llama a la función para eliminar el último donante
        elif opcion == "3":
            peek()  # Llama a la función para mostrar el donante actual
        elif opcion == "4":
            mostrar()  # Llama a la función para mostrar todos los donantes
        elif opcion == "5":
            print("Saliendo del sistema...")  # Mensaje de salida
            break  # Termina el bucle
        else:
            print("Opción no válida. Intente de nuevo.")  # Mensaje para opción inválida

# Iniciar el sistema
menu()  # Llama a la función principal para iniciar el programa