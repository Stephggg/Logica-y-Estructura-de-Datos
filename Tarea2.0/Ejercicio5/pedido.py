class Pedido:
    """Clase para representar un pedido que contiene productos y cliente"""
    def __init__(self, cliente):
        self.cliente = cliente
        self.productos = []  # Lista de tuplas: (nombre, precio)


    def agregar_producto(self, nombre, precio):
        """Agrega un producto al pedido"""
        self.productos.append((nombre, precio))


    def calcular_total(self):
        """Calcula el total aplicando el descuento del cliente"""
        subtotal = sum(precio for _, precio in self.productos)
        descuento = self.cliente.obtener_descuento()
        total = subtotal * (1 - descuento)
        return subtotal, descuento, total


    def mostrar_factura(self):
        """Muestra la factura detallada del pedido"""
        print("\n--- FACTURA ---")
        print(f"Cliente: {self.cliente.nombre} ({self.cliente.tipo()})")
        print(f"Contacto: {self.cliente.contacto}")
        print("\nProductos:")
        for nombre, precio in self.productos:
            print(f" - {nombre}: ${precio:.2f}")
        subtotal, descuento, total = self.calcular_total()
        print(f"\nSubtotal: ${subtotal:.2f}")
        print(f"Descuento aplicado: {descuento*100:.0f}%")
        print(f"Total a pagar: ${total:.2f}")
        print("---------------\n")
