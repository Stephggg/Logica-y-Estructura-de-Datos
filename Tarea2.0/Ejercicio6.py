import os
from datetime import datetime       # agarramos la clase datetime de la biblioteca datetime

# Clase Factura que representa una factura con sus datos
class Factura:
    def __init__(self, numero_factura, cliente, productos):
        self.numero_factura = numero_factura  # Código único de la factura (por ejemplo: F0001)
        self.fecha = datetime.now()  # Fecha y hora actual
        self.cliente = cliente  # Nombre del cliente
        self.productos = productos  # Lista de productos (nombre, cantidad, precio)
        self.total = 0.0  # Total con IVA, se calcula más adelante
        self.iva = 0.15  # Porcentaje de IVA (15%)

        # Validamos que los datos sean correctos
        if not self.validar_datos():                       #verificar si la condicion es falza
            raise ValueError("Datos de factura inválidos.")     #lanzar excepcion

    # Método para verificar que todos los datos estén bien
    def validar_datos(self):
        # Validar número de factura y nombre del cliente
        if not self.numero_factura or not isinstance(self.numero_factura, str):   #verificar si es instancia de tipo str
            return False
        if not self.cliente or not isinstance(self.cliente, str):
            return False
        # Validar que haya al menos un producto
        if not isinstance(self.productos, list) or len(self.productos) == 0:
            return False
        for producto in self.productos:
            # Cada producto debe ser una tupla con 3 elementos: (nombre, cantidad, precio)
            if (not isinstance(producto, tuple) or
                len(producto) != 3 or
                not isinstance(producto[0], str) or  # nombre
                not isinstance(producto[1], int) or producto[1] <= 0 or  # cantidad
                not isinstance(producto[2], (int, float)) or producto[2] < 0):  # precio
                return False
        return True

    # Método que calcula el total incluyendo el IVA
    def calcular_total(self):
        subtotal = sum(cantidad * precio for _, cantidad, precio in self.productos)
        self.total = subtotal + (subtotal * self.iva)
        return round(self.total, 2)

    # Método que genera un texto con todos los datos de la factura
    def generar_reporte(self):
        reporte = f"\n--- Factura #{self.numero_factura} ---\n"
        reporte += f"Cliente: {self.cliente}\n"
        reporte += f"Fecha: {self.fecha.strftime('%Y-%m-%d %H:%M:%S')}\n"
        reporte += "Productos:\n"

        for nombre, cantidad, precio in self.productos:
            subtotal = cantidad * precio
            reporte += f"  - {nombre}: {cantidad} x C${precio:.2f} = C${subtotal:.2f}\n"

        total = self.calcular_total()
        reporte += f"Subtotal sin IVA: C${total / 1.15:.2f}\n"    # += concatena si es str
        reporte += f"IVA (15%): C${(total * 0.15) / 1.15:.2f}\n"
        reporte += f"Total a pagar (con IVA): C${total:.2f}\n"
        reporte += "-" * 40 + "\n"
        return reporte

    # Método que guarda la factura en el archivo de facturas
    def guardar_en_reporte_general(self):
        archivo = "reporte_facturas.txt"  # Archivo donde se guardan todas las facturas
        total_actual = self.calcular_total()  # Calculamos el total antes de guardar

        with open(archivo, "a", encoding="utf-8") as f:   # El encoding="utf-8" garantiza que los caracteres especiales se manejen correctamente.
            f.write(self.generar_reporte())  # Guardamos el reporte completo en el archivo

        print(f"🧾 Factura guardada en: {archivo}")

# Función que genera un resumen general de las ventas
def generar_reporte_simple():
    archivo = "reporte_facturas.txt"
    total_facturas = 0
    total_acumulado = 0.0
    ultima_fecha = ""

    if not os.path.exists(archivo):
        print("❌ No hay ventas registradas aún.")
        return

    # Leemos el archivo línea por línea para extraer información
    with open(archivo, "r", encoding="utf-8") as f:
        for linea in f:
            if linea.startswith("--- Factura #"):
                total_facturas += 1
            elif linea.startswith("Fecha:"):
                ultima_fecha = linea.strip().split("Fecha: ")[1]
            elif "Total a pagar (con IVA):" in linea:
                try:
                    total = float(linea.strip().split("C$")[1])
                    total_acumulado += total
                except:
                    pass

    # Creamos el texto con el resumen de ventas
    reporte = f"=== REPORTE SIMPLE DE VENTAS ===\n"
    reporte += f"Total de facturas emitidas: {total_facturas}\n"
    reporte += f"Total acumulado en ventas: C${total_acumulado:.2f}\n"
    reporte += f"Fecha de la última factura: {ultima_fecha}\n"
    reporte += "=" * 35 + "\n"

    # Guardamos el resumen en otro archivo
    with open("reporte_simple.txt", "w", encoding="utf-8") as f:
        f.write(reporte)

    print("📄 Reporte simple generado: reporte_simple.txt")

# Función que solicita productos al usuario
def solicitar_productos():
    productos = []
    while True:
        nombre = input("Nombre del producto: ").strip()
        try:
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio unitario: "))
            if cantidad <= 0 or precio < 0:
                print("⚠️ La cantidad debe ser mayor que 0 y el precio no puede ser negativo.")
                continue
            productos.append((nombre, cantidad, precio))  # Guardamos el producto como tupla
        except ValueError:
            print("⚠️ Entrada inválida. Intente de nuevo.")
            continue

        continuar = input("¿Desea agregar otro producto? (s/n): ").strip().lower()
        if continuar != 's':
            break
    return productos

# Función que genera un nuevo número de factura automático
def obtener_numero_factura():
    archivo_contador = "contador_facturas.txt"
    if os.path.exists(archivo_contador):
        with open(archivo_contador, "r") as archivo:
            numero = int(archivo.read().strip()) + 1
    else:
        numero = 1

    with open(archivo_contador, "w") as archivo:
        archivo.write(str(numero))

    return f"F{numero:04d}"  # Ejemplo: F0001. el número siempre tendrá 4 dígitos, añadiendo ceros a la izquierda

# Función principal del programa
def main():
    print("=== Sistema de Facturación ===")
    numero_factura = obtener_numero_factura()  # Generamos número de factura único
    print(f"Número de factura generado: {numero_factura}")

    cliente = input("Nombre del cliente: ").strip()  # Solicitamos nombre del cliente
    productos = solicitar_productos()  # Solicitamos productos

    try:
        factura = Factura(numero_factura, cliente, productos)  # Creamos la factura
        print(factura.generar_reporte())  # Mostramos en pantalla
        factura.guardar_en_reporte_general()  # Guardamos en archivo de facturas
        generar_reporte_simple()  # Generamos el resumen simple
    except ValueError as e:
        print(f"❌ Error al generar la factura: {e}")                 # variable e que almacena el objeto de la excepcion

# Ejecutamos el programa
main()
