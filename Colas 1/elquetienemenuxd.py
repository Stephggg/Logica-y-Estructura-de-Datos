class ColaCircular:
    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.cola = [None] * capacidad
        self.frente = 0
        self.final = -1
        self.tamano = 0


    def esta_llena(self):
        return self.tamano == self.capacidad


    def esta_vacia(self):
        return self.tamano == 0


    def redimensionar(self, nueva_capacidad):
        """Redimensiona la cola a una nueva capacidad."""
        nueva_cola = [None] * nueva_capacidad
        for i in range(self.tamano):
            nueva_cola[i] = self.cola[(self.frente + i) % self.capacidad]
        self.cola = nueva_cola
        self.capacidad = nueva_capacidad
        self.frente = 0
        self.final = self.tamano - 1 if self.tamano > 0 else -1
        print(f" Cola redimensionada a capacidad {self.capacidad}.")


    def enqueue(self, elemento):
        """Añade un elemento. Si está llena, redimensiona automáticamente."""
        if self.esta_llena():
            self.redimensionar(self.capacidad * 2)
        self.final = (self.final + 1) % self.capacidad
        self.cola[self.final] = elemento
        self.tamano += 1
        print(f" Añadido: {elemento}. Frente: {self.frente}, Final: {self.final}")


    def dequeue(self):
        """Elimina y retorna el elemento más antiguo."""
        if self.esta_vacia():
            print(" Cola vacía.")
            return None
        elemento = self.cola[self.frente]
        self.cola[self.frente] = None
        self.frente = (self.frente + 1) % self.capacidad
        self.tamano -= 1
        print(f" Eliminado: {elemento}. Frente: {self.frente}, Final: {self.final}")
        return elemento


    def buscar(self, elemento):
        """Busca un elemento en la cola."""
        for i in range(self.tamano):
            if self.cola[(self.frente + i) % self.capacidad] == elemento:
                print(f" Elemento '{elemento}' encontrado.")
                return True
        print(f" Elemento '{elemento}' no encontrado.")
        return False


    def mostrar_cola(self):
        """Muestra la cola actual."""
        elementos = [self.cola[(self.frente + i) % self.capacidad] for i in range(self.tamano)]
        print(f" Cola actual: {elementos}")
        print(f"Frente: {self.frente}, Final: {self.final}, Capacidad: {self.capacidad}")


# Programa principal
def menu_restaurante():
    capacidad_inicial = 3
    buffet = ColaCircular(capacidad_inicial)


    while True:
        print("\n Menú Restaurante Chino")
        print("1. Añadir plato")
        print("2. Servir plato (retirar)")
        print("3. Mostrar buffet")
        print("4. Buscar plato")
        print("5. Salir")
        opcion = input("Selecciona una opción (1-5): ")


        if opcion == "1":
            plato = input(" Nombre del plato a añadir: ").strip()
            if plato:
                buffet.enqueue(plato)
            else:
                print(" El nombre del plato no puede estar vacío.")
        elif opcion == "2":
            buffet.dequeue()
        elif opcion == "3":
            buffet.mostrar_cola()
        elif opcion == "4":
            buscar_plato = input(" Nombre del plato a buscar: ").strip()
            if buscar_plato:
                buffet.buscar(buscar_plato)
            else:
                print(" El nombre del plato no puede estar vacío.")
        elif opcion == "5":
            print(" Cerrando restaurante. ¡Buen provecho!")
            break
        else:
            print(" Opción inválida. Intenta otra vez.")


# Ejecutar programa
menu_restaurante()



