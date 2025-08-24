def validar_numeros(input_str):
    """Valida si la entrada es un número."""
    try:
        return float(input_str)
    except ValueError:
        return None


def mostrar_tabla(lista):
    """Muestra la lista en formato tabla."""
    print("\nLista ordenada:")
    print("-" * 20)
    for i, num in enumerate(lista, start=1):
        print(f"| {i:2} | {num:.2f} |")
    print("-" * 20)


def validar_respuesta(respuesta):
    """Valida si la respuesta es 's' o 'n'."""
    return respuesta in ['s', 'n']