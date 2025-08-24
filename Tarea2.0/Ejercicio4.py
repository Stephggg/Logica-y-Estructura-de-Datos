import os
from tabulate import tabulate

# Función para limpiar la pantalla
def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

# Clase Producto
class Producto:
    _codigo_actual = 1

    def __init__(self, nombre, precio, cantidad):
        self.codigo = Producto._codigo_actual
        Producto._codigo_actual += 1
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def __str__(self):
        return f"Código: {self.codigo}, Nombre: {self.nombre}, Precio: {self.precio:.2f}, Cantidad: {self.cantidad}"

# Clase Inventario
class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self):
        nombre = input("Ingrese el nombre del producto: ")

        # Validar precio
        while True:
            try:
                precio = float(input("Ingrese el precio del producto: "))
                if precio <= 0:
                    print("⚠ El precio debe ser mayor que cero.")
                else:
                    break
            except ValueError:
                print("⚠ Precio inválido. Intente nuevamente.")

        # Validar cantidad
        while True:
            try:
                cantidad = int(input("Ingrese la cantidad del producto: "))
                if cantidad < 0:
                    print("⚠ La cantidad no puede ser negativa.")
                else:
                    break
            except ValueError:
                print("⚠ Cantidad inválida. Intente nuevamente.")

        producto = Producto(nombre, precio, cantidad)
        self.productos.append(producto)
        print("✅ Producto agregado con éxito.")

    def mostrar_productos(self):
        if not self.productos:
            print("📦 El inventario está vacío.")
        else:
            tabla = []
            for producto in self.productos:
                tabla.append([producto.codigo, producto.nombre, f"{producto.precio:.2f}", producto.cantidad])
            encabezados = ["Código", "Nombre", "Precio", "Cantidad"]
            print(tabulate(tabla, headers=encabezados, tablefmt="grid"))

    def buscar_producto(self):
        try:
            codigo = int(input("Ingrese el código del producto a buscar: "))
        except ValueError:
            print("⚠ Código inválido.")
            return

        for producto in self.productos:
            if producto.codigo == codigo:
                print("🔍 Producto encontrado:")
                print(producto)
                return
        print("❌ Producto no encontrado.")

    def actualizar_producto(self):
        try:
            codigo = int(input("Ingrese el código del producto a actualizar: "))
        except ValueError:
            print("⚠ Código inválido.")
            return

        for producto in self.productos:
            if producto.codigo == codigo:
                print("Producto actual:")
                print(producto)
                nuevo_nombre = input("Nuevo nombre (dejar en blanco si no desea cambiar): ")
                nuevo_precio = input("Nuevo precio (dejar en blanco si no desea cambiar): ")
                nueva_cantidad = input("Nueva cantidad (dejar en blanco si no desea cambiar): ")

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

                print("✅ Producto actualizado.")
                return
        print("❌ Producto no encontrado.")

    def eliminar_producto(self):
        try:
            codigo = int(input("Ingrese el código del producto a eliminar: "))
        except ValueError:
            print("⚠ Código inválido.")
            return

        for producto in self.productos:
            if producto.codigo == codigo:
                self.productos.remove(producto)
                print("🗑 Producto eliminado con éxito.")
                return
        print("❌ Producto no encontrado.")

# Menú principal
def menu():
    inventario = Inventario()

    while True:
        limpiar_pantalla()
        print("📦 GESTIÓN DE INVENTARIO")
        print("1. Agregar producto")
        print("2. Mostrar productos")
        print("3. Buscar producto")
        print("4. Actualizar producto")
        print("5. Eliminar producto")
        print("6. Salir")
        opcion = input("Seleccione una opción: ")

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
            break
        else:
            print("⚠ Opción inválida. Intente nuevamente.")

        input("\nPresione Enter para continuar...")

# Ejecutar el programa
if __name__ == "__main__":
    menu()
