import pandas as pd
import glob
from tabulate import tabulate
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

def importar_datos(nombre_archivo):
    try:
        df = pd.read_excel(nombre_archivo)

        if 'Nombre del estudiante' not in df.columns or 'Nota' not in df.columns:
            print(f"⚠️ Error en '{nombre_archivo}': faltan columnas 'Nombre del estudiante' y/o 'Nota'.")
            return None

        if df.isnull().values.any():
            print(f"⚠️ Advertencia en '{nombre_archivo}': contiene datos faltantes. Se eliminarán filas incompletas.")
            df = df.dropna()

        return df

    except FileNotFoundError:
        print(f"❌ Error: El archivo '{nombre_archivo}' no fue encontrado.")
        return None
    except Exception as e:
        print(f"❌ Error al leer el archivo '{nombre_archivo}': {e}")
        return None

def calcular_estadisticas(df):
    total = len(df)
    aprobados = df[df['Nota'] >= 70]
    reprobados = df[df['Nota'] < 70]
    reprobados_60_69 = df[(df['Nota'] >= 60) & (df['Nota'] < 70)]

    media = df['Nota'].mean()
    desviacion = df['Nota'].std()

    return {
        'Total Estudiantes': total,
        'Aprobados': len(aprobados),
        '% Aprobados': len(aprobados) / total * 100 if total > 0 else 0,
        'Reprobados': len(reprobados),
        '% Reprobados': len(reprobados) / total * 100 if total > 0 else 0,
        'Reprobados 60-69': len(reprobados_60_69),
        '% Reprobados 60-69': len(reprobados_60_69) / total * 100 if total > 0 else 0,
        'Media Notas': media,
        'Desviación Estándar': desviacion
    }

def generar_informe(nombre_archivo, est):
    print(f"\n📄 Informe de Análisis de Notas - Archivo: {nombre_archivo}\n")

    headers = ["Métrica", "Valor"]
    data = [
        ["Total Estudiantes", est['Total Estudiantes']],
        ["Aprobados", est['Aprobados']],
        ["% Aprobados", f"{est['% Aprobados']:.2f}%"],
        ["Reprobados", est['Reprobados']],
        ["% Reprobados", f"{est['% Reprobados']:.2f}%"],
        ["Reprobados (60-69)", est['Reprobados 60-69']],
        ["% Reprobados (60-69)", f"{est['% Reprobados 60-69']:.2f}%"],
        ["Media de Notas", f"{est['Media Notas']:.2f}"],
        ["Desviación Estándar", f"{est['Desviación Estándar']:.2f}"]
    ]

    # Mostrar como tabla en consola
    print(tabulate(data, headers=headers, tablefmt="grid"))

    # Guardar el informe en una nueva hoja en el archivo Excel
    try:
        # Cargar el archivo Excel
        libro = load_workbook(nombre_archivo)
        
        # Crear una nueva hoja de trabajo para el informe
        hoja_informe = libro.create_sheet('Informe_Análisis')
        
        # Escribir los encabezados
        hoja_informe.append(["Métrica", "Valor"])

        # Escribir los datos del informe
        for row in data:
            hoja_informe.append(row)

        # Ajustar el tamaño de las columnas
        for col in range(1, 3):  # Columnas A y B
            max_length = 0
            column = get_column_letter(col)
            for row in hoja_informe.iter_rows(min_col=col, max_col=col):
                for cell in row:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(cell.value)
                    except:
                        pass
            adjusted_width = (max_length + 2)
            hoja_informe.column_dimensions[column].width = adjusted_width

        # Ajustar el tamaño de las filas para que se vea bien el contenido
        for row in hoja_informe.iter_rows():
            for cell in row:
                cell.alignment = cell.alignment.copy(wrap_text=True)

        # Guardar el archivo con la nueva hoja
        libro.save(nombre_archivo)
        print(f"✅ Informe guardado en la hoja 'Informe_Análisis' de '{nombre_archivo}'.")

    except Exception as e:
        print(f"❌ Error al guardar el informe en '{nombre_archivo}': {e}")

def main():
    archivos = glob.glob('*.xlsx')

    if not archivos:
        print("⚠️ No se encontraron archivos Excel (.xlsx) en la carpeta.")
        return

    for archivo in archivos:
        print(f"\n🔵 Procesando archivo: {archivo}")
        df = importar_datos(archivo)

        if df is not None:
            est = calcular_estadisticas(df)
            generar_informe(archivo, est)
        else:
            print(f"⚠️ Se omitió el archivo '{archivo}' por errores.")

if __name__ == '__main__':
    main()
