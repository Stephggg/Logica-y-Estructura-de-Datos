'''En un local de comida rápida como Tip-Top Metrocentro, se desea simular la cola de 
atención para pedidos. Cada pedido incluye: número de orden, nombre del cliente, 
tipo de combo (Clásico, Familiar, Sándwich) y hora del pedido. El sistema debe:
+ Agregar pedidos en orden de llegada,
+ Mostrar la cola actual de pedidos,
+ Atender (eliminar) el primer pedido.'''

from collections import deque  # Importa deque para usarlo como cola
from datetime import datetime   # Importa datetime para registrar la hora

# Diccionario de combos con sus precios
COMBOS = {
    1: ("Clásico", 500),
    2: ("Familiar", 1200),
    3: ("Sándwich", 150)
}

# Cola de pedidos (FIFO)
cola_pedidos = deque()

# Variable global para llevar el control del número de orden
numero_orden_actual = 1

# Función para mostrar el menú de combos disponibles
def mostrar_menu_combos():
    print("Tipos de combo disponibles:")
    for clave, (nombre, precio) in COMBOS.items():
        print(f"{clave}. {nombre} - C${precio}")
    print()

# Función para agregar un nuevo pedido (puede tener varios combos)
def agregar_pedido():
    global numero_orden_actual  # Permite modificar la variable global
    try:
        # El número de orden se genera automáticamente
        numero_orden = numero_orden_actual
        numero_orden_actual += 1

        print(f"\nCódigo de pedido generado: {numero_orden}")  # Muestra el código generado

        nombre_cliente = input("Ingrese el nombre del cliente: ").strip().title()
        if not nombre_cliente:
            print("El nombre no puede estar vacío.\n")
            return

        combos_elegidos = []  # Lista para guardar los combos seleccionados
        total = 0             # Acumula el total a pagar

        # Permite agregar varios combos al mismo pedido
        while True:
            mostrar_menu_combos()
            tipo_combo = input("Seleccione un tipo de combo (1-3) o escriba el nombre: ").strip().lower()
            
            # Permitir seleccionar por nombre sin acento
            if tipo_combo in ["clasico", "clásico", "1"]:
                combo_key = 1
            elif tipo_combo in ["familiar", "2"]:
                combo_key = 2
            elif tipo_combo in ["sandwich", "sándwich", "3"]:
                combo_key = 3
            else:
                print("Opción inválida. Intente nuevamente.\n")
                continue

            combo_nombre, combo_precio = COMBOS[combo_key]
            combos_elegidos.append(combo_nombre)
            total += combo_precio
            print(f"Combo '{combo_nombre}' agregado. Subtotal actual: C${total}")

            # Pregunta si desea agregar otro combo al mismo pedido
            otro = input("¿Desea agregar otro combo para este cliente? (s/n): ").strip().lower()
            if otro != 's':
                break

        # Registra la hora del pedido
        hora_pedido = datetime.now().strftime("%H:%M:%S")
        # Crea un diccionario con los datos del pedido
        pedido = {
            "Orden": numero_orden,
            "Cliente": nombre_cliente,
            "Combos": combos_elegidos,
            "Total": total,
            "Hora": hora_pedido
        }
        cola_pedidos.append(pedido)  # Agrega el pedido a la cola
        print(f"Pedido completo agregado para {nombre_cliente}. Total a pagar: C${total}\n")

    except ValueError:
        print("Entrada inválida. Ingrese números válidos donde se requiera.\n")

# Función para mostrar todos los pedidos en la cola
def mostrar_pedidos():
    if not cola_pedidos:
        print("La cola de pedidos está vacía.\n")
    else:
        print("Cola actual de pedidos:")
        for idx, pedido in enumerate(cola_pedidos, 1):
            # Muestra el pedido con su número de orden, cliente, combos y total
            # Combina los nombres de los combos en una cadena
            combos_str = ", ".join(pedido['Combos'])
            print(f"{idx}. Orden #{pedido['Orden']} | Cliente: {pedido['Cliente']} | Combos: {combos_str} "
                  f"| Total: C${pedido['Total']} | Hora: {pedido['Hora']}")
        print()

# Función para atender (eliminar) el primer pedido de la cola
def atender_pedido():
    if not cola_pedidos:
        print("No hay pedidos para atender.\n")
    else:
        pedido_atendido = cola_pedidos.popleft()  # Elimina el primer pedido de la cola
        combos_str = ", ".join(pedido_atendido['Combos'])
        print(f"Pedido atendido: Orden #{pedido_atendido['Orden']} - {pedido_atendido['Cliente']}")
        print(f"   Combos: {combos_str} | Total pagado: C${pedido_atendido['Total']}\n")

# Menú principal del sistema
def menu():
    while True:
        print("==== Sistema de Cola - Tip-Top Metrocentro ====")
        print("1. Agregar nuevo pedido")
        print("2. Mostrar cola de pedidos")
        print("3. Atender siguiente pedido")
        print("4. Salir")
        opcion = input("Seleccione una opción (1-4): ")

        # Ejecuta la opción seleccionada
        if opcion == '1':
            agregar_pedido()
        elif opcion == '2':
            mostrar_pedidos()
        elif opcion == '3':
            atender_pedido()
        elif opcion == '4':
            print("¡Gracias por usar el sistema!")
            break
        else:
            print("Opción inválida. Por favor ingrese un número del 1 al 4.\n")

# Ejecutar el menú principal
menu()