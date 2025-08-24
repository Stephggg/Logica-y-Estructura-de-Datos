import os
from datetime import datetime

def main():
    ''' Ejecuta el programa en un bucle hasta que el usuario decida salir. '''
    while True:
        determinar_edad()
        if not continuar():
            break
        clear_console()

def clear_console():
    ''' Limpia la consola después de cada iteración. '''
    input("Presiona cualquier tecla para continuar...")
    os.system('cls' if os.name == 'nt' else 'clear')  # Limpia la consola según el sistema operativo.

def determinar_edad():
    ''' Solicita la fecha de nacimiento, calcula y muestra la edad. '''
    try:
        fecha_nacimiento = datetime.strptime(input("Ingrese su fecha de nacimiento (DD/MM/YYYY): "), "%d/%m/%Y")
        fecha_actual = datetime.now()
        
        edad = fecha_actual.year - fecha_nacimiento.year
        
        # Ajusta si la fecha de cumpleaños aún no ha pasado este año
        if (fecha_actual.month, fecha_actual.day) < (fecha_nacimiento.month, fecha_nacimiento.day):
            edad -= 1

        if fecha_nacimiento.year < 1900 or fecha_nacimiento > fecha_actual:
            print("La fecha de nacimiento debe estar entre 1900 y la fecha actual.")
        else:
            print(f"Tienes {edad} años.")
    except ValueError:
        print("Por favor ingrese una fecha válida en formato DD/MM/YYYY.")

def continuar():
    ''' Pregunta si desea calcular otra edad. '''
    return input("¿Deseas seguir calculando la edad? (s/n): ").strip().lower() == 's'

# Inicia la ejecución del programa.
main()
