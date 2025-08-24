class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.enlace = None

class ListaEnlazada:
    def __init__(self):
        self.cabeza = None

    def insertar(self, nuevo_dato):
        nuevo_nodo = Nodo(nuevo_dato)
        nuevo_nodo.enlace = self.cabeza
        self.cabeza = nuevo_nodo

    def mostrar(self):
        # Almacenamos los datos en una lista temporal
        datos = []
        actual = self.cabeza
        while actual is not None:
            datos.append(actual.dato)
            actual = actual.enlace
        
        # Usamos reversed para imprimir la lista en orden inverso
        for dato in reversed(datos):
            print(dato, end=" -> ")
        print("None")

# Uso de la lista enlazada con entrada del usuario
lista = ListaEnlazada()

print("Ingresa números para agregar a la lista (presiona Enter sin escribir nada para terminar):")

while True:
    dato = input("Número: ")
    if dato == "":  # Si el usuario solo presiona Enter, se detiene el bucle
        break
    if dato.isdigit():
        lista.insertar(int(dato))
    else:
        print("Por favor, ingresa un número válido.")

print("Lista enlazada:")
lista.mostrar()
