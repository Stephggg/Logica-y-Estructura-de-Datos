'''El aeropuerto internacional necesita un sistema para organizar el despegue de vuelos 
nacionales (hacia Bluefields, Corn Island) e internacionales (hacia Panamá, Miami). 
Cada vuelo tiene: código de vuelo, aerolínea, destino y tipo (comercial, carga, emergencia). 
El sistema debe:
+ Ingresar vuelos a la cola,
+ Priorizar vuelos de emergencia,
+ Autorizar el siguiente vuelo para despegar.'''

import queue  # Importa la librería para manejar colas

# Cola para vuelos de emergencia (lista normal)
cola_emergencia = []
# Cola para vuelos normales (FIFO)
cola_vuelos = queue.Queue()

# Valida si el tipo de vuelo es correcto
def validar_tipo(tipo):
    tipos_validos = ["comercial", "carga", "emergencia"]
    return tipo.lower() in tipos_validos

# Valida si el destino es uno de los permitidos
def validar_destino(destino):
    destinos_validos = ["bluefields", "corn island", "panama", "miami"]  # "panama" sin tilde
    return destino.lower() in destinos_validos

# Ingresa un vuelo a la cola correspondiente
def ingresar_vuelo():
    codigo = input("Código de vuelo: ").strip()
    aerolinea = input("Aerolínea: ").strip()
   
    # Solicita y valida el destino
    destino = input("Destino (Bluefields, Corn Island, Panamá, Miami): ").strip().lower()
    while not validar_destino(destino):
        print("Destino inválido. Intente nuevamente.")
        destino = input("Destino (Bluefields, Corn Island, Panamá, Miami): ").strip().lower()

    # Solicita y valida el tipo de vuelo
    tipo = input("Tipo de vuelo (comercial, carga, emergencia): ").strip().lower()
    while not validar_tipo(tipo):
        print("Tipo de vuelo inválido. Intente nuevamente.")
        tipo = input("Tipo de vuelo (comercial, carga, emergencia): ").strip().lower()

    # Crea un diccionario con los datos del vuelo
    vuelo = {
        "código": codigo,
        "aerolínea": aerolinea,
        "destino": destino.title(),
        "tipo": tipo
    }

    # Si es emergencia, va a la cola de emergencia; si no, a la cola normal
    if tipo == "emergencia":
        cola_emergencia.append(vuelo)
        print(" Vuelo de emergencia agregado con prioridad.")
    else:
        cola_vuelos.put(vuelo)
        print(" Vuelo agregado a la cola.")

# Autoriza el despegue del siguiente vuelo (emergencia tiene prioridad)
def autorizar_despegue():
    if cola_emergencia:
        vuelo = cola_emergencia.pop(0)
        print(f" Autorizado vuelo de emergencia: {vuelo['código']} - {vuelo['aerolínea']} hacia {vuelo['destino']}")
    elif not cola_vuelos.empty():
        vuelo = cola_vuelos.get()
        print(f" Autorizado vuelo: {vuelo['código']} - {vuelo['aerolínea']} hacia {vuelo['destino']}")
    else:
        print(" No hay vuelos en cola.")

# Muestra el estado de ambas colas
def mostrar_colas():
    print("\n Vuelos de emergencia en cola:")
    for vuelo in cola_emergencia:
        print(f"   {vuelo['código']} - {vuelo['aerolínea']} ({vuelo['tipo']}) -> {vuelo['destino']}")
   
    print("\n Vuelos normales en cola:")
    if cola_vuelos.empty():
        print("  (sin vuelos en cola)")
    else:
        for vuelo in list(cola_vuelos.queue):
            print(f"   {vuelo['código']} - {vuelo['aerolínea']} ({vuelo['tipo']}) -> {vuelo['destino']}")
    print()

# Menú principal del sistema
def menu():
    while True:
        print("\n--- SISTEMA DE DESPEGUE AEROPUERTO INTERNACIONAL ---")
        print("1. Ingresar vuelo")
        print("2. Autorizar despegue")
        print("3. Mostrar estado de las colas")
        print("4. Salir")
        opcion = input("Seleccione una opción: ").strip()

        # Ejecuta la opción seleccionada
        if opcion == "1":
            ingresar_vuelo()
        elif opcion == "2":
            autorizar_despegue()
        elif opcion == "3":
            mostrar_colas()
        elif opcion == "4":
            print(" Cerrando sistema...")
            break
        else:
            print(" Opción inválida. Intente nuevamente.")

# Ejecuta el menú principal
menu()