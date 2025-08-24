# cola_restaurante.py

class ColaCircular:
    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.cola = [None] * capacidad       
        self.frente = 0
        self.final = -1      #-1 un porque esta vacia
        self.tamano = 0

    def esta_llena(self):
        return self.tamano == self.capacidad    # devuelve true si es igual

    def esta_vacia(self):
        return self.tamano == 0      # devuelve trues si el tamaño es 0

    def enqueue(self, elemento):
        if self.esta_llena():
            print("⚠️ Cola llena. Sobrescribiendo elemento antiguo.")
            self.frente = (self.frente + 1) % self.capacidad
        else:
            self.tamano += 1

        self.final = (self.final + 1) % self.capacidad
        self.cola[self.final] = elemento
        print(f"➕ Añadido: {elemento}. Frente: {self.frente}, Final: {self.final}")

    def dequeue(self):        # Este método elimina el primer elemento de la cola (el que está en el índice frente) y actualiza el frente.
        if self.esta_vacia():
            print("❌ Cola vacía.")
            return None
        elemento = self.cola[self.frente]
        self.cola[self.frente] = None
        self.frente = (self.frente + 1) % self.capacidad
        self.tamano -= 1
        print(f"➖ Eliminado: {elemento}. Frente: {self.frente}, Final: {self.final}")
        return elemento

    def mostrar_cola(self):
        print("🎯 Cola actual:")
        for i in range(self.tamano):
            idx = (self.frente + i) % self.capacidad
            print(f"  - {self.cola[idx]}")

    def buscar(self, elemento):
        for i in range(self.tamano):
            idx = (self.frente + i) % self.capacidad
            if self.cola[idx] == elemento:
                return True
        return False

    def redimensionar(self, nueva_capacidad):
        nuevos_datos = []
        for i in range(min(self.tamano, nueva_capacidad)):
            idx = (self.frente + i) % self.capacidad
            nuevos_datos.append(self.cola[idx])
        
        self.capacidad = nueva_capacidad
        self.cola = [None] * nueva_capacidad
        for i in range(len(nuevos_datos)):
            self.cola[i] = nuevos_datos[i]
        
        self.frente = 0
        self.tamano = len(nuevos_datos)
        self.final = self.tamano - 1 if self.tamano > 0 else -1
        print(f"📦 Redimensionada a capacidad {self.capacidad}")
