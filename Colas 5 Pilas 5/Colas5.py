'''En un centro de salud en León, los pacientes se registran para consultas médicas, 
pero se atienden según el orden de llegada. La consulta está basada en una cola, 
donde el paciente más reciente que llega espera en el final de la fila. 
Implementa el sistema de atención con las siguientes operaciones:
+ enqueue: agregar un nuevo paciente.
+ dequeue: atender al paciente en el frente de la cola.
+ peek: visualizar quién es el siguiente paciente sin atenderlo.'''

from collections import deque  # Importa deque para usarlo como estructura de cola

# Crear la cola de pacientes usando deque
cola_pacientes = deque()

# Función para registrar (agregar) un nuevo paciente a la cola
def enqueue(nombre, edad, tipo_consulta):
    paciente = {
        "nombre": nombre,
        "edad": edad,
        "tipo_consulta": tipo_consulta
    }
    cola_pacientes.append(paciente)  # Agrega el paciente al final de la cola
    print(f"Paciente '{nombre}' se ha registrado y está en espera.")

# Función para atender (eliminar) al paciente en el frente de la cola
def dequeue():
    if cola_pacientes:
        atendido = cola_pacientes.popleft()  # Elimina y obtiene el primer paciente de la cola
        print(f"Paciente '{atendido['nombre']}' ha sido atendido.")
    else:
        print("No hay pacientes en espera.")  # Mensaje si la cola está vacía

# Función para ver quién es el siguiente paciente sin atenderlo
def peek():
    if cola_pacientes:
        siguiente = cola_pacientes[0]
        print(f"El siguiente paciente en ser atendido es: '{siguiente['nombre']}' | Edad: {siguiente['edad']} | Tipo de consulta: {siguiente['tipo_consulta']}")
    else:
        print("No hay pacientes en espera.")  # Mensaje si la cola está vacía

# Función para mostrar toda la lista de pacientes en la cola
def mostrar_lista():
    if cola_pacientes:
        print("\nLista de pacientes en espera:")
        for i, paciente in enumerate(cola_pacientes, 1):
            print(f"{i}. Nombre: {paciente['nombre']} | Edad: {paciente['edad']} | Tipo de consulta: {paciente['tipo_consulta']}")
    else:
        print("No hay pacientes en espera.")

# Función principal que muestra el menú y gestiona las opciones del sistema
def main():
    while True:
        print("\nOpciones:")
        print("1. Registrar paciente.")
        print("2. Atender paciente.")
        print("3. Ver siguiente paciente.")
        print("4. Mostrar lista de pacientes.")
        print("5. Salir")
        opcion = input("Selecciona una opción (1-5): ")

        # Ejecuta la opción seleccionada por el usuario
        if opcion == "1":
            nombre = input("Nombre del paciente: ")
            edad = input("Edad del paciente: ")
            tipo_consulta = input("Tipo de consulta: ")
            enqueue(nombre, edad, tipo_consulta)  # Registra un nuevo paciente
        elif opcion == "2":
            dequeue()  # Atiende al siguiente paciente
        elif opcion == "3":
            peek()  # Muestra el siguiente paciente en la cola
        elif opcion == "4":
            mostrar_lista()  # Muestra toda la lista de pacientes
        elif opcion == "5":
            print("Sistema finalizado.")  # Mensaje de salida
            break
        else:
            print("Opción inválida. Intenta de nuevo.")  # Mensaje para opción no válida

# Ejecuta el sistema llamando a la función principal
main()