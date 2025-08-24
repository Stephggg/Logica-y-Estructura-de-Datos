''' Una oficina de atención ciudadana en una alcaldía municipal en Nicaragua recibe documentos para revisión. 
Por cada solicitud, se apilan los documentos entregados en el orden en que llegan. 
El personal debe revisar el último documento entregado primero. Se debe simular el proceso de revisión, 
utilizando una pila, y permitir agregar nuevos documentos, eliminar el último revisado y mostrar los pendientes.'''

class OficinaAtencion:
    def __init__(self):
        # Crea una pila vacía para los documentos
        self.pila_documentos = []

    def agregar_documento(self, documento):
        # Agrega un documento si no está repetido
        if documento in self.pila_documentos:
            print(f"El documento '{documento}' ya existe. No se puede agregar duplicado.")
        else:
            self.pila_documentos.append(documento)  # Agrega el documento al final de la lista (cima de la pila)
            print(f"Documento '{documento}' agregado correctamente.")

    def revisar_documento(self):
        # Revisa y elimina el último documento agregado
        if self.pila_documentos:
            doc = self.pila_documentos.pop()  # pop() elimina y devuelve el último elemento de la lista (último documento ingresado)
            print(f"Revisando y eliminando documento: '{doc}'")
        else:
            print("No hay documentos para revisar.")

    def mostrar_pendientes(self):
        # Muestra los documentos aún no revisados
        if self.pila_documentos:
            print("\nDocumentos pendientes de revisión:")
            # reversed() invierte el orden para mostrar desde el más reciente hasta el primero
            # enumerate() se usa para numerar cada documento empezando desde 1
            for i, doc in enumerate(reversed(self.pila_documentos), start=1):
                print(f"{i}. {doc}")
        else:
            print("No hay documentos pendientes.")

# Menú del sistema
def menu():
    # Crea una instancia de la clase OficinaAtencion
    oficina = OficinaAtencion()
    while True:
        print("\n--- Oficina de Atención Ciudadana ---")
        print("1. Agregar nuevo documento")
        print("2. Revisar último documento")
        print("3. Mostrar documentos pendientes")
        print("4. Salir")

        # Captura la opción del usuario
        opcion = input("Seleccione una opción: ")

        # Lógica según la opción seleccionada
        if opcion == '1':
            doc = input("Ingrese el nombre o código del documento: ")
            oficina.agregar_documento(doc)
        elif opcion == '2':
            oficina.revisar_documento()
        elif opcion == '3':
            oficina.mostrar_pendientes()
        elif opcion == '4':
            print("Saliendo del sistema. ¡Hasta pronto!")
            break  # Termina el ciclo y finaliza el programa
        else:
            print("Opción inválida. Intente de nuevo.")

# Inicia la ejecución del programa
menu()
