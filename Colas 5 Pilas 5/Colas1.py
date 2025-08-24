'''En la ventanilla única de la Alcaldía de Managua, los ciudadanos hacen fila para trámites 
como solicitudes de permisos de construcción, pagos de impuestos o certificaciones. 
Cada ciudadano se registra con su cédula, nombre completo, tipo de trámite y hora de llegada. 
Se requiere simular:
+ El ingreso de ciudadanos a la fila,
+ La visualización del orden de atención,
+ El retiro del ciudadano atendido.'''

from collections import deque  # Importa deque para usarlo como estructura de cola
import datetime  # Importa datetime para registrar la hora de llegada

# Estructura de la cola para almacenar los ciudadanos
fila = deque()

# Función para validar la cédula (debe tener 14 caracteres alfanuméricos)
def validar_cedula(cedula):
    return cedula.isalnum() and len(cedula) == 14

# Función para formatear la cédula como 000-000000-00000
def formatear_cedula(cedula):
    return f"{cedula[:3]}-{cedula[3:9]}-{cedula[9:]}"

# Función para registrar un ciudadano en la cola
def registrar_ciudadano():
    # Solicita y valida la cédula del ciudadano
    while True:
        cedula = input("Ingrese la cédula del ciudadano (14 dígitos): ")
        if validar_cedula(cedula):
            break
        else:
            print("Cédula inválida. Debe contener exactamente 14 dígitos numéricos.")
    nombre = input("Ingrese el nombre completo: ")
    tramite = input("Ingrese el tipo de trámite (Ej: Permiso de construcción, Pago de impuestos, etc.): ")
    hora_llegada = datetime.datetime.now().strftime("%H:%M:%S")  # Obtiene la hora actual

    # Crea un diccionario con los datos del ciudadano
    ciudadano = {
        "Cédula": cedula,
        "Nombre": nombre,
        "Trámite": tramite,
        "Hora de llegada": hora_llegada
    }
   
    fila.append(ciudadano)  # Agrega el ciudadano al final de la cola
    print(" Ciudadano registrado exitosamente.\n")

# Función para mostrar la fila actual de ciudadanos
def mostrar_fila():
    if not fila:  # Verifica si la cola está vacía
        print(" No hay ciudadanos en la fila.\n")
    else:
        print("\n Orden actual de atención:")
        # Recorre la cola y muestra el orden de atención con todos los datos
        for i, ciudadano in enumerate(fila, start=1):
            cedula_formateada = formatear_cedula(ciudadano['Cédula'])
            print(f"{i}. Cédula: {cedula_formateada} | Nombre: {ciudadano['Nombre']} | Trámite: {ciudadano['Trámite']} | Hora de llegada: {ciudadano['Hora de llegada']}")
        print()

# Función para atender (retirar) al primer ciudadano de la cola
def atender_ciudadano():
    if not fila:  # Verifica si la cola está vacía
        print(" No hay ciudadanos para atender.\n")
    else:
        atendido = fila.popleft()  # Elimina y obtiene al primer ciudadano de la cola
        cedula_formateada = formatear_cedula(atendido['Cédula'])
        print(f"Ciudadano atendido: {atendido['Nombre']} ({atendido['Trámite']}) - Cédula: {cedula_formateada}\n")

# Menú interactivo principal del sistema
def menu():
    while True:
        # Muestra las opciones del menú
        print("=== Ventanilla Única - Alcaldía de Managua ===")
        print("1. Registrar ciudadano")
        print("2. Mostrar orden de atención")
        print("3. Atender ciudadano")
        print("4. Salir")
       
        opcion = input("Seleccione una opción: ")
       
        # Procesa la opción seleccionada
        if opcion == "1":
            registrar_ciudadano()
        elif opcion == "2":
            mostrar_fila()
        elif opcion == "3":
            atender_ciudadano()
        elif opcion == "4":
            print(" Saliendo del sistema. ¡Buen día!")
            break
        else:
            print(" Opción inválida. Intente de nuevo.\n")

# Ejecutar el programa llamando al menú principal
menu()