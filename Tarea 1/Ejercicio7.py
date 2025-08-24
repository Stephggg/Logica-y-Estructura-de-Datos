''' Calcular el total a pagar por la compra de artículos en una tienda.
Se sabe que el impuesto que se aplica es el 10% y se realiza un descuento del 5%
sobre la compra. '''

import os

def main():
    while True:
        calcular_pago()
        clearConsole()
        if not continuar():
            break

def clearConsole():
    ''' Limpia la consola después de cada iteración. '''
    input("Presiona cualquier tecla para continuar...")
    try:
        os.system('cls')  # Comando para limpiar consola en Windows
    except ValueError:
        os.system('clear')  # Comando para limpiar consola en Linux/Mac

def calcular_pago():
    ''' Solicita el precio total de la compra, calcula el total con descuento e impuesto y lo muestra. '''
    try:
        pago = float(input("Ingresa el precio total de la compra: "))
    except ValueError:
        print("Por favor, ingresa un número válido.")
        return

    if pago <= 0:
        print("Por favor, ingresa un número mayor a 0.")
        return

    descuento = pago * 0.05  # 5% de descuento
    impuesto = pago * 0.10   # 10% de impuesto
    pago_total = (pago - descuento) + impuesto

    print(f"Pago original:    {pago:.2f}")
    print(f"Descuento (5%):  -{descuento:.2f}")
    print(f"Impuesto (10%):  +{impuesto:.2f}")
    print("-" * 30)
    print(f"Total a pagar:    {pago_total:.2f}")

def continuar():
    ''' Pregunta al usuario si desea realizar otra compra. '''
    return input("¿Deseas realizar otra compra? (s/n): ").strip().lower() == 's'

main()