import pandas as pd

def importar_datos(nombre_archivo):
    """
    Intenta leer un archivo Excel y cargarlo en un DataFrame.
    Verifica que las columnas necesarias existan y que no haya datos vacíos.

    Parámetros:
        nombre_archivo (str): nombre del archivo Excel.

    Retorna:
        DataFrame con los datos si es válido, None en caso de error.
    """
    try:
        df = pd.read_excel(nombre_archivo)
        
        # Verificamos que tenga las columnas requeridas
        if 'Nombre del estudiante' not in df.columns or 'Nota' not in df.columns:
            print("Error: El archivo debe tener las columnas 'Nombre del estudiante' y 'Nota'.")
            return None

        # Verificamos si hay datos faltantes
        if df.isnull().values.any():
            print("Advertencia: El archivo contiene datos faltantes. Se eliminarán filas incompletas.")
            df = df.dropna()

        return df

    except FileNotFoundError:
        print(f"Error: El archivo '{nombre_archivo}' no fue encontrado.")
        return None
    except Exception as e:
        print(f"Error al leer el archivo: {e}")
        return None

def calcular_estadisticas(df):
    """
    Realiza los cálculos estadísticos requeridos sobre las notas.

    Parámetros:
        df (DataFrame): Datos de estudiantes y notas.

    Retorna:
        Diccionario con todas las estadísticas calculadas.
    """
    total = len(df)
    
    # Filtramos estudiantes aprobados y reprobados según la nota
    aprobados = df[df['Nota'] >= 70]
    reprobados = df[df['Nota'] < 70]
    reprobados_60_69 = df[(df['Nota'] >= 60) & (df['Nota'] < 70)]

    # Calculamos media y desviación estándar
    media = df['Nota'].mean()
    desviacion = df['Nota'].std()

    # Devolvemos todos los datos en un diccionario
    return {
        'total': total,
        'aprobados': len(aprobados),
        'porc_aprobados': len(aprobados) / total * 100,
        'reprobados': len(reprobados),
        'porc_reprobados': len(reprobados) / total * 100,
        'reprobados_60_69': len(reprobados_60_69),
        'porc_reprobados_60_69': len(reprobados_60_69) / total * 100,
        'media': media,
        'desviacion': desviacion
    }

def generar_informe(est):
    """
    Muestra en consola un informe con los resultados del análisis.

    Parámetros:
        est (dict): Diccionario con estadísticas.
    """
    print("\n📄 Informe de Análisis de Notas")
    print(f"Número total de estudiantes: {est['total']}")
    print(f"Estudiantes aprobados: {est['aprobados']} ({est['porc_aprobados']:.2f}%)")
    print(f"Estudiantes reprobados: {est['reprobados']} ({est['porc_reprobados']:.2f}%)")
    print(f"Estudiantes reprobados (60-69): {est['reprobados_60_69']} ({est['porc_reprobados_60_69']:.2f}%)")
    print(f"Media de las notas: {est['media']:.2f}")
    print(f"Desviación estándar de las notas: {est['desviacion']:.2f}")

def main():
    """
    Función principal que orquesta la ejecución del programa:
    - Importa datos
    - Calcula estadísticas
    - Genera el informe
    """
    archivo = 'notas_estudiantes.xlsx'  # Nombre del archivo a analizar
    df = importar_datos(archivo)

    if df is not None:
        est = calcular_estadisticas(df)
        generar_informe(est)
    else:
        print("No se pudo realizar el análisis debido a un error en la importación de datos.")

# Punto de entrada del programa
if __name__ == '__main__':
    main()
