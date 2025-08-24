from cliente import Cliente, ClienteVIP
from pedido import Pedido
from descuentos import obtener_descuentos_disponibles


def solicitar_dato(texto, obligatorio=True):
    """Función para pedir entrada validando que no esté vacía si es obligatorio"""
    while True:
        valor = input(texto).strip()
        if not valor and obligatorio:
            print("Este campo es obligatorio. Inténtalo de nuevo.")
        else:
            return valor


def solicitar_float(texto):
    """Solicita un número decimal positivo"""
    while True:
        try:
            valor = float(input(texto))
            if valor < 0:
                print("El precio no puede ser negativo.")
            else:
                return valor
        except ValueError:
            print("Ingresa un número válido.")


def seleccionar_descuento():
    """Permite al usuario elegir un descuento de entre los disponibles"""
    descuentos = obtener_descuentos_disponibles()
    print("\nSelecciona un descuento especial para el cliente VIP:")
    for k, v in descuentos.items():
        print(f"{k}. {int(v*100)}%")
    while True:
        try:
            opcion = int(input("Elige una opción: "))
            if opcion in descuentos:
                return descuentos[opcion]
            else:
                print("Opción inválida. Intenta de nuevo.")
        except ValueError:
            print("Debes ingresar un número.")


def main():
    """Función principal del programa"""
    print("=== SISTEMA DE FACTURACIÓN ===\n")


    while True:
        # Recolección de datos del cliente
        cliente_id = solicitar_dato("ID del cliente: ")
        nombre = solicitar_dato("Nombre del cliente: ")
        contacto = solicitar_dato("Información de contacto: ")


        # Selección del tipo de cliente
        tipo_cliente = ""
        while tipo_cliente not in ["regular", "vip"]:
            tipo_cliente = input("¿Tipo de cliente? (regular/vip): ").lower()
            if tipo_cliente not in ["regular", "vip"]:
                print("Opción inválida. Escribe 'regular' o 'vip'.")


        if tipo_cliente == "vip":
            descuento = seleccionar_descuento()
            cliente = ClienteVIP(cliente_id, nombre, contacto, descuento)
        else:
            cliente = Cliente(cliente_id, nombre, contacto)


        pedido = Pedido(cliente)


        # Agregar productos
        print("\nAgrega productos al pedido. Escribe 'fin' para terminar.")
        while True:
            nombre_producto = solicitar_dato("Nombre del producto: ")
            if nombre_producto.lower() == "fin":
                break
            precio = solicitar_float("Precio del producto: $")
            pedido.agregar_producto(nombre_producto, precio)


        if not pedido.productos:
            print("No se han agregado productos. No se puede generar factura.")
        else:
            pedido.mostrar_factura()


        # ¿Repetir programa?
        repetir = input("¿Deseas realizar otro pedido? (s/n): ").strip().lower()
        if repetir != "s":
            print("Gracias por usar el sistema de facturación. ¡Hasta luego!")
            break


if __name__ == "__main__":
    main()



