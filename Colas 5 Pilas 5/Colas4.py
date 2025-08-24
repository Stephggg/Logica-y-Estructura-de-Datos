'''Un centro de distribución en el mercado Oriental recibe camiones para 
 entregar productos como arroz, frijoles, aceite o gaseosas. Cada camión debe
   registrarse con: número de placa, nombre del conductor, empresa de origen y hora de llegada. 
   Se debe implementar:
+ La cola de espera de camiones,
+ Visualización del orden actual,
+ Salida del camión ya descargado.'''

from collections import deque  # Importa deque para manejar la cola de camiones
from datetime import datetime   # Importa datetime para registrar la hora de llegada

# Clase que representa un camión en la cola
class Camion:
    def __init__(self, placa, conductor, empresa, hora_llegada):
        self.placa = placa
        self.conductor = conductor
        self.empresa = empresa
        self.hora_llegada = hora_llegada

    def __str__(self):
        # Representación en texto del camión
        return (f"Placa: {self.placa} | Conductor: {self.conductor} | "
                f"Empresa: {self.empresa} | Hora de llegada: {self.hora_llegada}")

# Creamos una cola usando deque para almacenar los camiones
cola_camiones = deque()

# Función para registrar un camión nuevo en la cola
def registrar_camion():
    print("\n--- Registro de Camión ---")

    # Solicita y valida el número de placa (en mayúsculas)
    placa = input("Número de placa: ").strip().upper()
    if not placa:
        print(" La placa no puede estar vacía.")
        return

    # Solicita y valida el nombre del conductor
    conductor = input("Nombre del conductor: ").strip()
    if not conductor:
        print(" El nombre del conductor es obligatorio.")
        return

    # Solicita y valida la empresa de origen
    empresa = input("Empresa de origen: ").strip()
    if not empresa:
        print(" La empresa de origen es obligatoria.")
        return

    # Toma la hora actual automáticamente
    hora = datetime.now().strftime("%H:%M:%S")

    # Crea una nueva instancia de Camion y lo agrega a la cola
    nuevo_camion = Camion(placa, conductor, empresa, hora)
    cola_camiones.append(nuevo_camion)

    print(" Camión registrado exitosamente.\n")

# Función para mostrar la cola actual de camiones
def mostrar_cola():
    print("\n--- Cola de Camiones ---")
    if not cola_camiones:
        print("No hay camiones en espera.")
    else:
        # Recorre y muestra todos los camiones en la cola
        for i, camion in enumerate(cola_camiones, 1):
            print(f"{i}. {camion}")

# Función para retirar al primer camión de la cola (ya descargado)
def salir_camion():
    print("\n--- Salida de Camión ---")
    if cola_camiones:
        # Elimina el camión más antiguo (FIFO)
        camion_saliente = cola_camiones.popleft()
        hora_salida = datetime.now().strftime("%H:%M:%S")  # Hora de salida actual
        print(f" Camión con placa {camion_saliente.placa} ha salido de la cola a las {hora_salida}.")
    else:
        print(" No hay camiones en la cola.")

# Menú principal del sistema
def menu():
    while True:
        print("\n--- MENÚ ---")
        print("1. Registrar camión")
        print("2. Ver cola actual")
        print("3. Salida de camión ya descargado")
        print("4. Salir")

        opcion = input("Selecciona una opción: ")

        # Ejecuta la opción seleccionada
        if opcion == '1':
            registrar_camion()
        elif opcion == '2':
            mostrar_cola()
        elif opcion == '3':
            salir_camion()
        elif opcion == '4':
            print("Saliendo del sistema.")
            break
        else:
            print(" Opción inválida. Intenta de nuevo.")

# Ejecuta el menú principal
menu()