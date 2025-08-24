'''En un mercado de Chinandega, los sacos con productos se cargan en camiones uno encima de otro. 
Al llegar a destino, el primer saco que se descarga es el último que se cargó. 
Simula este proceso con una pila que permita apilar sacos (push), descargar uno 
(pop) y visualizar el que está encima (peek).'''

# Clase que representa la pila de sacos en el camión
class PilaDeSacos:
    def __init__(self):
        # Inicializa una lista vacía que funcionará como la pila de sacos
        self.pila = []

    # Método para apilar (agregar) un saco al camión
    def push(self, saco):
        self.pila.append(saco)  # Agrega el saco al final de la lista (cima de la pila)
        print(f"Saco '{saco}' cargado al camión.\n")

    # Método para descargar (eliminar) el saco que está en la cima del camión
    def pop(self):
        if not self.esta_vacia():  # Verifica si la pila no está vacía
            saco = self.pila.pop()  # Elimina y obtiene el saco de la cima
            print(f"Saco '{saco}' descargado del camión.\n")
        else:
            print("No hay sacos para descargar.\n")  # Mensaje si la pila está vacía

    # Método para ver el saco que está en la cima sin descargarlo
    def peek(self):
        if not self.esta_vacia():  # Verifica si la pila no está vacía
            print(f"El saco en la cima es: '{self.pila[-1]}'\n")  # Muestra el último saco
        else:
            print("El camión está vacío.\n")  # Mensaje si la pila está vacía

    # Método para verificar si la pila está vacía
    def esta_vacia(self):
        return len(self.pila) == 0  # Devuelve True si la pila no tiene elementos

    # Método para mostrar todos los sacos en el camión
    def mostrar_pila(self):
        if self.esta_vacia():  # Verifica si la pila está vacía
            print("El camión está vacío.\n")
        else:
            print("Sacos en el camión (de abajo hacia arriba):")
            for saco in self.pila:  # Recorre la pila desde el fondo hasta la cima
                print(f"- {saco}")
            print()

# Función que muestra el menú interactivo para gestionar la pila de sacos
def menu():
    camion = PilaDeSacos()  # Crea una instancia de la clase PilaDeSacos

    while True:
        # Muestra las opciones del menú
        print("=== Menú de Camión de Carga ===")
        print("1. Cargar un saco")
        print("2. Descargar un saco")
        print("3. Ver el saco que está encima")
        print("4. Mostrar todos los sacos")
        print("5. Salir")
        opcion = input("Seleccione una opción: ")

        # Procesa la opción seleccionada por el usuario
        if opcion == "1":
            saco = input("Ingrese el nombre del saco: ")
            camion.push(saco)  # Apila un nuevo saco
        elif opcion == "2":
            camion.pop()  # Descarga el saco de la cima
        elif opcion == "3":
            camion.peek()  # Muestra el saco en la cima
        elif opcion == "4":
            camion.mostrar_pila()  # Muestra todos los sacos en el camión
        elif opcion == "5":
            print("¡Gracias por usar el sistema de carga!")  # Mensaje de despedida
            break  # Sale del ciclo y termina el programa
        else:
            print("Opción no válida. Intente de nuevo.\n")  # Mensaje para opción inválida

# Ejecutar el menú principal
menu()