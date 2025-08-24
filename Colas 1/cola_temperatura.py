# cola_temperatura.py

from cola_restaurante import ColaCircular  # Asegúrate de que esté en la misma carpeta

class ColaTemperatura(ColaCircular):
    def calcular_promedio(self):
        if self.esta_vacia():
            return 0
        suma = 0
        for i in range(self.tamano):
            idx = (self.frente + i) % self.capacidad
            suma += self.cola[idx]
        return suma / self.tamano

    def detectar_picos(self):
        print("🌡️ Picos de temperatura detectados (> 30°C):")
        for i in range(self.tamano):
            idx = (self.frente + i) % self.capacidad
            temp = self.cola[idx]
            if temp > 30:
                hora_aprox = (idx % 24)  # Asumiendo 1 dato por hora
                print(f"  - {temp}°C alrededor de la hora {hora_aprox}:00")
