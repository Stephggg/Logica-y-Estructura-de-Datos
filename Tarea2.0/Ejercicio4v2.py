import os
from tabulate import tabulate

# Función para limpiar la pantalla dependiendo del sistema operativo
def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')  #nt si es windows xd

# Clase Producto
class Producto:
    _codigo_actual = 1  # Código global para los productos, comienza en 1

    def __init__(self, nombre, precio, cantidad, codigo=None):
        # Si no se proporciona un código, asigna un código automático
        if codigo is None:
            self.codigo = Producto._codigo_actual
            Producto._codigo_actual += 1  # Incrementa el código para el siguiente producto
        else:
            self.codigo = codigo  # Si se proporciona un código, lo usa
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def __str__(self):
        # Representación del producto como string para mostrarlo fácilmente
        return f"Código: {self.codigo}, Nombre: {self.nombre}, Precio: {self.precio:.2f}, Cantidad: {self.cantidad}"

# Clase Inventario
class Inventario:
    def __init__(self):
        self.productos = []  # Lista para almacenar los productos
        self.cargar_productos()  # Cargar los productos desde el archivo al iniciar

    def cargar_productos(self):
        # Intenta cargar los productos desde el archivo
        try:
            with open('productos.txt', 'r') as file:
                for line in file:
                    datos = line.strip().split(';')  # Divide cada línea en los componentes
                    codigo = int(datos[0])  # El primer valor es el código del producto
                    nombre = datos[1]  # El segundo valor es el nombre
                    precio = float(datos[2])  # El tercer valor es el precio
                    cantidad = int(datos[3])  # El cuarto valor es la cantidad
                    producto = Producto(nombre, precio, cantidad, codigo)  # Crea un objeto Producto
                    self.productos.append(producto)  # Añade el producto a la lista
                    Producto._codigo_actual = max(Producto._codigo_actual, codigo + 1)  # Asegura que el código se mantenga secuencial
        except FileNotFoundError:
            # Si no se encuentra el archivo, informa que se creará uno nuevo
            print("No se encontró el archivo de productos. Se creará uno nuevo.")

    def guardar_productos(self):
        # Guarda todos los productos en el archivo
        with open('productos.txt', 'w') as file:
            for producto in self.productos:
                file.write(f"{producto.codigo};{producto.nombre};{producto.precio:.2f};{producto.cantidad}\n")

    def agregar_producto(self):
        # Solicita al usuario que ingrese los datos de un nuevo producto
        nombre = input("Ingrese el nombre del producto: ")

        # Validar precio (debe ser un número mayor a cero)
        while True:
            try:
                precio = float(input("Ingrese el precio del producto: "))
                if precio <= 0:
                    print("⚠ El precio debe ser mayor que cero.")
                else:
                    break
            except ValueError:
                print("⚠ Precio inválido. Intente nuevamente.")

        # Validar cantidad (debe ser un número entero no negativo)
        while True:
            try:
                cantidad = int(input("Ingrese la cantidad del producto: "))
                if cantidad < 0:
                    print("⚠ La cantidad no puede ser negativa.")
                else:
                    break
            except ValueError:
                print("⚠ Cantidad inválida. Intente nuevamente.")

        producto = Producto(nombre, precio, cantidad)  # Crea el producto
        self.productos.append(producto)  # Añade el producto al inventario
        self.guardar_productos()  # Guarda los productos en el archivo
        print("✅ Producto agregado con éxito.")

    def mostrar_productos(self):
        # Muestra todos los productos en formato de tabla
        if not self.productos:
            print("📦 El inventario está vacío.")
        else:
            tabla = []
            for producto in self.productos:
                tabla.append([producto.codigo, producto.nombre, f"{producto.precio:.2f}", producto.cantidad])
            encabezados = ["Código", "Nombre", "Precio", "Cantidad"]
            print(tabulate(tabla, headers=encabezados, tablefmt="grid"))  # Muestra la tabla usando tabulate

    def buscar_producto(self):
        # Solicita al usuario el código del producto a buscar
        try:
            codigo = int(input("Ingrese el código del producto a buscar: "))
        except ValueError:
            print("⚠ Código inválido.")
            return

        # Busca el producto en la lista
        for producto in self.productos:
            if producto.codigo == codigo:
                print("🔍 Producto encontrado:")
                print(producto)  # Muestra el producto encontrado
                return
        print("❌ Producto no encontrado.")

    def actualizar_producto(self):
        # Solicita al usuario el código del producto a actualizar
        try:
            codigo = int(input("Ingrese el código del producto a actualizar: "))
        except ValueError:
            print("⚠ Código inválido.")
            return

        # Busca el producto a actualizar
        for producto in self.productos:
            if producto.codigo == codigo:
                print("Producto actual:")
                print(producto)
                # Solicita nuevos datos para el producto
                nuevo_nombre = input("Nuevo nombre (dejar en blanco si no desea cambiar): ")
                nuevo_precio = input("Nuevo precio (dejar en blanco si no desea cambiar): ")
                nueva_cantidad = input("Nueva cantidad (dejar en blanco si no desea cambiar): ")

                # Actualiza los datos del producto si se proporcionan
                if nuevo_nombre:
                    producto.nombre = nuevo_nombre
                if nuevo_precio:
                    while True:
                        try:
                            precio = float(nuevo_precio)
                            if precio <= 0:
                                print("⚠ El precio debe ser mayor que cero.")
                                nuevo_precio = input("Ingrese un nuevo precio válido: ")
                            else:
                                producto.precio = precio
                                break
                        except ValueError:
                            nuevo_precio = input("⚠ Precio inválido. Intente nuevamente: ")
                if nueva_cantidad:
                    while True:
                        try:
                            cantidad = int(nueva_cantidad)
                            if cantidad < 0:
                                print("⚠ La cantidad no puede ser negativa.")
                                nueva_cantidad = input("Ingrese una nueva cantidad válida: ")
                            else:
                                producto.cantidad = cantidad
                                break
                        except ValueError:
                            nueva_cantidad = input("⚠ Cantidad inválida. Intente nuevamente: ")

                self.guardar_productos()  # Guarda los cambios en el archivo
                print("✅ Producto actualizado.")
                return
        print("❌ Producto no encontrado.")

    def eliminar_producto(self):
        # Solicita al usuario el código del producto a eliminar
        try:
            codigo = int(input("Ingrese el código del producto a eliminar: "))
        except ValueError:
            print("⚠ Código inválido.")
            return

        # Busca y elimina el producto
        for producto in self.productos:
            if producto.codigo == codigo:
                self.productos.remove(producto)
                self.guardar_productos()  # Guarda los cambios en el archivo
                print("🗑 Producto eliminado con éxito.")
                return
        print("❌ Producto no encontrado.")

# Menú principal
def menu():
    inventario = Inventario()  # Crea un inventario e inicializa los productos desde el archivo

    while True:
        limpiar_pantalla()  # Limpia la pantalla en cada iteración
        print("📦 GESTIÓN DE INVENTARIO")
        print("1. Agregar producto")
        print("2. Mostrar productos")
        print("3. Buscar producto")
        print("4. Actualizar producto")
        print("5. Eliminar producto")
        print("6. Salir")
        opcion = input("Seleccione una opción: ")

        # Dependiendo de la opción, llama a la función correspondiente
        if opcion == '1':
            limpiar_pantalla()
            inventario.agregar_producto()
        elif opcion == '2':
            limpiar_pantalla()
            inventario.mostrar_productos()
        elif opcion == '3':
            limpiar_pantalla()
            inventario.buscar_producto()
        elif opcion == '4':
            limpiar_pantalla()
            inventario.actualizar_producto()
        elif opcion == '5':
            limpiar_pantalla()
            inventario.eliminar_producto()
        elif opcion == '6':
            print("👋 Saliendo del programa. ¡Hasta luego!")
            break  # Sale del programa
        else:
            print("⚠ Opción inválida. Intente nuevamente.")

        input("\nPresione Enter para continuar...")  # Pausa para que el usuario pueda ver el resultado

# Ejecutar el programa
def MAIN():
    menu()  # Inicia el menú principal

MAIN()  # Llama a la función MAIN para ejecutar el programa
