from functools import reduce


def obtener_datos():
    """
    Solicita al usuario ingresar registros de ventas.
    Valida que cantidad y precio sean positivos.
    """
    ventas = []
    while True:
        producto = input("Ingrese el nombre o código del producto: ").strip()
        if not producto:
            print("Error: El nombre del producto no puede estar vacío.")
            continue


        try:
            cantidad = int(input("Ingrese la cantidad vendida: "))
            if cantidad <= 0:
                raise ValueError
        except ValueError:
            print("Error: La cantidad debe ser un número entero positivo.")
            continue


        try:
            precio = float(input("Ingrese el precio unitario: "))
            if precio <= 0:
                raise ValueError
        except ValueError:
            print("Error: El precio debe ser un número decimal positivo.")
            continue


        ventas.append({
            "producto": producto,
            "cantidad": cantidad,
            "precio": precio
        })


        continuar = input("¿Desea agregar otra venta? (s/n): ").strip().lower()
        if continuar != 's':
            break


    return ventas


def calcular_totales(ventas):
    """
    Usa map para calcular el total por producto.
    total = cantidad * precio
    """
    return list(map(lambda v: {
        "producto": v["producto"],
        "total": v["cantidad"] * v["precio"]
    }, ventas))




def filtrar_altas(ventas, umbral=100):
    """
    Usa filter para obtener productos con total mayor al umbral.
    """
    return list(filter(lambda v: v["total"] > umbral, ventas))


def calcular_total_general(ventas):
    """
    Usa reduce para sumar todos los totales.
    """
    return reduce(lambda acc, v: acc + v["total"], ventas, 0)


def calcular_promedio(ventas):
    """
    Calcula el promedio del total de ventas.
    """
    if len(ventas) == 0:
        return 0
    return calcular_total_general(ventas) / len(ventas)


def mostrar_tabla(ventas, titulo):
    """
    Muestra una tabla con productos y sus totales.
    """
    print(f"\n{titulo}")
    print("+-----------------+------------+")
    print("| Producto        | Total ($)  |")
    print("+-----------------+------------+")
    for v in ventas:
        print(f"| {v['producto']:<15} | {v['total']:<10.2f} |")
    print("+-----------------+------------+")


def main():
    """
    Programa principal que coordina el análisis de ventas.
    """
    while True:
        print("\n=== Registro y Análisis de Ventas ===")
        ventas = obtener_datos()


        ventas_totales = calcular_totales(ventas)
        mostrar_tabla(ventas_totales, "Totales por Producto")


        ventas_altas = filtrar_altas(ventas_totales)
        mostrar_tabla(ventas_altas, "Productos con Ventas > $100")


        total_general = calcular_total_general(ventas_totales)
        print(f"\nTotal general de ventas: ${total_general:.2f}")


        promedio = calcular_promedio(ventas_totales)
        print(f"Promedio por producto: ${promedio:.2f}")


        repetir = input("\n¿Desea realizar otro análisis? (s/n): ").strip().lower()
        if repetir != 's':
            print("\nGracias por usar el sistema.")
            break


# Ejecutar el programa
if __name__ == "__main__":
    main()
