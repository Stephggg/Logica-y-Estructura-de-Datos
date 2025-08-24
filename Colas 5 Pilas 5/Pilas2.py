'''En una panadería tradicional en León, los panes recién horneados se apilan en una bandeja. 
El primero que se vende es el último que se colocó. Simula el proceso de agregar panes a la bandeja (push), 
vender uno (pop), y visualizar qué tipo de pan está listo para vender (peek).'''

class Panaderia:
    def __init__(self):
        self.bandeja = []

    def agregar_pan(self, pan):
        self.bandeja.append(pan)
        print(f" Se agregó un pan de tipo '{pan}' a la bandeja.")

    def vender_pan(self):
        if self.bandeja:
            pan = self.bandeja.pop()
            print(f" Se vendió un pan de tipo '{pan}'.")
        else:
            print(" No hay panes en la bandeja para vender.")

    def pan_listo_para_vender(self):
        if self.bandeja:
            print(f" El pan listo para vender es: '{self.bandeja[-1]}'")
        else:
            print(" No hay panes en la bandeja.")

    def mostrar_bandeja(self):
        if self.bandeja:
            print("\n Panes en la bandeja (de abajo hacia arriba):")
            for i, pan in enumerate(self.bandeja):
                print(f"{i + 1}. {pan}")
        else:
            print("La bandeja está vacía.")

# Simulación de uso
def iniciar_panaderia():
    panaderia = Panaderia()

    while True:
        print("\n===== MENÚ DE PANADERÍA =====")
        print("1. Agregar pan")
        print("2. Vender pan")
        print("3. Ver pan listo para vender")
        print("4. Ver todos los panes en la bandeja")
        print("5. Salir")
        opcion = input("Elige una opción (1-5): ")

        if opcion == "1":
            tipo_pan = input("Escribe el tipo de pan a agregar: ")
            panaderia.agregar_pan(tipo_pan)
        elif opcion == "2":
            panaderia.vender_pan()
        elif opcion == "3":
            panaderia.pan_listo_para_vender()
        elif opcion == "4":
            panaderia.mostrar_bandeja()
        elif opcion == "5":
            print("Saliendo de la panadería. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")

# Ejecutar el programa
iniciar_panaderia()
