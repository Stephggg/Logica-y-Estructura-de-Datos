import os

def main():
    notas()

def calcular_promedio(notas):
    return sum(notas) / len(notas) if notas else 0  # Evita división por cero

def imprimir_tabla(promedios_cortes, promedio_total, todas_las_notas):
    print("\n" + "=" * 80)
    
    # Usando ljust() para alinear las columnas
    print("Corte".ljust(10) + "Notas".ljust(30) + "Promedio".rjust(15))
    print("=" * 80)

    for i, (notas, promedio) in enumerate(zip(todas_las_notas, promedios_cortes), start=1):
        notas_str = ", ".join(f"{nota:.2f}" for nota in notas)  # Convierte las notas a formato de cadena
        # Justificamos las columnas con ljust() y rjust()
        print(f"Corte {i}".ljust(10) + notas_str.ljust(30) + f"{promedio:.2f}".rjust(15))

    print("=" * 80)
    print("Total".ljust(10) + "".ljust(30) + f"{promedio_total:.2f}".rjust(15))
    print("=" * 80)

def notas():
    cortes = 3  # Número de cortes
    promedios_cortes = []  # Lista para almacenar los promedios de cada corte
    todas_las_notas = []  # Lista para almacenar todas las notas de cada corte

    for corte in range(cortes):
        while True:
            try:
                n = int(input(f"\n¿Cuántas notas deseas ingresar para el Corte {corte + 1}? "))
                if n <= 0:
                    print("El número de notas debe ser mayor a 0.")
                    continue
                break
            except ValueError:
                print("Por favor, ingresa un número válido.")

        notas_corte = []  # Lista de notas para este corte
        for i in range(n):
            while True:
                try:
                    nota = float(input(f"Ingrese la nota {i + 1} para el Corte {corte + 1}: "))
                    if 0 <= nota <= 100:
                        notas_corte.append(nota)
                        break
                    else:
                        print("La nota debe estar entre 0 y 100.")
                except ValueError:
                    print("Por favor, ingresa un número válido.")

        promedio_corte = calcular_promedio(notas_corte)  # Calculamos el promedio manualmente
        promedios_cortes.append(promedio_corte)
        todas_las_notas.append(notas_corte)  # Guardamos las notas del corte

    promedio_total = calcular_promedio(promedios_cortes)  # Calculamos el promedio total

    # Mostrar la tabla con todos los resultados al final
    imprimir_tabla(promedios_cortes, promedio_total, todas_las_notas)

main()
