class ColaCircular:
    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.cola = [None] * capacidad  # Arreglo para almacenar las temperaturas
        self.frente = 0                 # Siempre será 0
        self.final = -1                 # Última posición insertada
        self.contador = 0               # Cantidad de elementos actuales


    def esta_llena(self):
        return self.contador == self.capacidad


    def esta_vacia(self):
        return self.contador == 0


    def encolar(self, temperatura):
        """Añade una nueva temperatura, expande la capacidad si está llena."""
        if self.esta_llena():
            print(f" Cola llena. Expandiendo capacidad de {self.capacidad} a {self.capacidad * 2}")
            self.cola += [None] * self.capacidad  # Duplicar tamaño
            self.capacidad *= 2


        self.final += 1
        self.cola[self.final] = temperatura
        self.contador += 1
        print(f" Añadido: {temperatura}°C. Frente: {self.frente}, Final: {self.final}")


    def desencolar(self):
        """Elimina y retorna la temperatura más antigua."""
        if self.esta_vacia():
            print(" No hay temperaturas registradas.")
            return None
       
        temp = self.cola[self.frente]
        # Shift de todos los elementos hacia la izquierda
        for i in range(1, self.contador):
            self.cola[i-1] = self.cola[i]
        self.cola[self.contador-1] = None  # Limpia último espacio
        self.final -= 1
        self.contador -= 1
        print(f" Eliminada temperatura: {temp}°C")
        return temp


    def mostrar_temperaturas(self):
        """Muestra las temperaturas en orden cronológico."""
        if self.esta_vacia():
            print(" No hay temperaturas para mostrar.")
            return


        print(" Cola actual:")
        for i in range(self.contador):
            print(f"  - {self.cola[i]}°C")


    def calcular_promedio(self):
        """Calcula y muestra el promedio de las temperaturas almacenadas."""
        if self.esta_vacia():
            print(" No hay temperaturas para calcular el promedio.")
            return


        suma = 0
        for i in range(self.contador):
            suma += self.cola[i]
       
        promedio = suma / self.contador
        print(f"Promedio: {promedio:.2f}°C")
        return promedio


    def detectar_picos(self):
        """Detecta temperaturas mayores a 30°C y muestra su hora aproximada."""
        if self.esta_vacia():
            print(" No hay temperaturas para detectar picos.")
            return


        print(" Picos de temperatura detectados (> 30°C):")
        pico_encontrado = False
        for i in range(self.contador):
            temperatura = self.cola[i]
            if temperatura > 30:
                hora_aproximada = (i + 1)  # Hora aproximada (1-based)
                print(f"  - {temperatura}°C alrededor de la hora {hora_aproximada}:00")
                pico_encontrado = True


        if not pico_encontrado:
            print(" No se detectaron temperaturas mayores a 30°C.")


# Ahora el programa de ejemplo:


# Crear una cola circular para 10 temperaturas
registro_temperaturas = ColaCircular(10)


# Simular lecturas específicas
datos = [22.5, 29.1, 31.2, 33.0, 28.4, 27.8, 30.5, 32.1, 26.9, 25.0]


for temp in datos:
    registro_temperaturas.encolar(temp)


# Mostrar el registro actual
registro_temperaturas.mostrar_temperaturas()


# Calcular promedio
registro_temperaturas.calcular_promedio()


# Detectar picos
registro_temperaturas.detectar_picos()
