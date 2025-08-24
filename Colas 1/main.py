from cola_restaurante import ColaCircular
from cola_temperatura import ColaTemperatura

# Ejemplo con restaurante
cola = ColaCircular(5)
cola.enqueue("Arroz")
cola.enqueue("Pollo")
cola.enqueue("Sopa")
cola.enqueue("Fideos")
cola.enqueue("Wonton")
cola.mostrar_cola()

print("¿Está 'Pollo'?:", cola.buscar("Pollo"))
cola.redimensionar(7)
cola.enqueue("Té verde")
cola.mostrar_cola()

# Ejemplo con temperaturas
print("\n=== Temperaturas ===")
temp_cola = ColaTemperatura(10)
for temp in [22.5, 29.1, 31.2, 33.0, 28.4, 27.8, 30.5, 32.1, 26.9, 25.0]:
    temp_cola.enqueue(temp)

temp_cola.mostrar_cola()
print(f"Promedio: {temp_cola.calcular_promedio():.2f}°C")
temp_cola.detectar_picos()
