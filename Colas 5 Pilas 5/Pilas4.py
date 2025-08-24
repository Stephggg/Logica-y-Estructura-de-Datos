'''Una docente de informática en una secundaria revisa tareas impresas que sus estudiantes 
colocan sobre su escritorio. Siempre revisa primero la última tarea entregada. 
Implementa un sistema que permita agregar tareas (push), revisar una (pop), 
y mostrar cuál es la siguiente en revisar (peek), todo usando una pila.'''

# Clase que implementa una pila para gestionar las tareas
class PilaTareas:
    def __init__(self):
        # Inicializa una lista vacía que actuará como la pila
        self.pila = []

    # Método para agregar una tarea a la pila
    def push(self, tarea):
        self.pila.append(tarea)  # Agrega la tarea al final de la lista
        print(f"\n Tarea '{tarea}' agregada a la pila.")

    # Método para revisar (eliminar) la última tarea de la pila
    def pop(self):
        if not self.esta_vacia():  # Verifica si la pila no está vacía
            tarea = self.pila.pop()  # Elimina y obtiene la última tarea
            print(f"\n Revisando tarea: '{tarea}'")
        else:
            print("\n No hay tareas para revisar.")  # Mensaje si la pila está vacía

    # Método para ver la última tarea sin eliminarla
    def peek(self):
        if not self.esta_vacia():  # Verifica si la pila no está vacía
            print(f"\n Siguiente tarea a revisar: '{self.pila[-1]}'")  # Muestra la última tarea
        else:
            print("\n No hay tareas en la pila.")  # Mensaje si la pila está vacía

    # Método para mostrar todas las tareas en la pila
    def mostrar_tareas(self):
        if self.esta_vacia():  # Verifica si la pila está vacía
            print("\n No hay tareas en la pila.")
        else:
            print("\n Tareas pendientes (de más reciente a más antigua):")
            # Recorre la pila en orden inverso para mostrar las tareas
            for i, tarea in enumerate(reversed(self.pila), 1):
                # enumerate() se usa para numerar las tareas empezando desde 1
                # reversed() invierte el orden de la lista para mostrar desde la más reciente
                print(f"{i}. {tarea}")

    # Método para verificar si la pila está vacía
    def esta_vacia(self):
        return len(self.pila) == 0  # Devuelve True si la pila no tiene elementos


# Función que muestra el menú interactivo para gestionar las tareas
def menu():
    pila_docente = PilaTareas()  # Crea una instancia de la clase PilaTareas
    while True:
        # Muestra las opciones del menú
        print("\n--- Menú de Tareas ---")
        print("1. Agregar tarea (push)")
        print("2. Revisar tarea (pop)")
        print("3. Ver siguiente tarea (peek)")
        print("4. Mostrar todas las tareas")
        print("5. Salir")

        # Solicita al usuario que seleccione una opción
        opcion = input("Seleccione una opción (1-5): ")

        # Procesa la opción seleccionada
        if opcion == "1":
            # Solicita al usuario que ingrese una tarea
            tarea = input("Ingrese el nombre del estudiante o descripción de la tarea: ")
            pila_docente.push(tarea)  # Agrega la tarea a la pila
        elif opcion == "2":
            pila_docente.pop()  # Revisa (elimina) la última tarea
        elif opcion == "3":
            pila_docente.peek()  # Muestra la siguiente tarea a revisar
        elif opcion == "4":
            pila_docente.mostrar_tareas()  # Muestra todas las tareas en la pila
        elif opcion == "5":
            print("Saliendo del programa. ¡Hasta luego!")  # Mensaje de salida
            break  # Termina el bucle
        else:
            print("Opción no válida. Intente de nuevo.")  # Mensaje para opción inválida


# Ejecuta el programa llamando a la función del menú
menu()