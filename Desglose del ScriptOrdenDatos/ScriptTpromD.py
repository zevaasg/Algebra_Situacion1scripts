import pandas as pd
import os

print("#Temperatura Promedio Diaria#")
codigo_estacion = input("Por favor, ingresa el código de la estación meteorológica (Ej: 12345678): ").strip()
directorio_actual = os.getcwd()
archivo_consolidado = os.path.join(directorio_actual, f'datos_consolidados_{codigo_estacion}_5anios.csv')

try:
    df = pd.read_csv(archivo_consolidado)
    df['date'] = pd.to_datetime(df['date'])

    df['T_mean'] = (df['T_max'] + df['T_min']) / 2

    print(f"\nEstación: {codigo_estacion}")
    print(f"\nTemperatura promedio diaria (primeras 10 filas):")
    print(df[['date', 'T_max', 'T_min', 'T_mean']].head(10).to_string(index=False))

    promedio_global = df['T_mean'].mean()
    print(f"\nPromedio global del período: {promedio_global:.2f}°C")

    # Guarda resultado
    archivo_salida = os.path.join(directorio_actual, f'tpromedio_{codigo_estacion}.csv')
    df[['date', 'T_max', 'T_min', 'T_mean']].to_csv(archivo_salida, index=False)
    print(f"Archivo guardado como: {archivo_salida}")

except FileNotFoundError:
    print(f"Error: No se encontró el archivo '{archivo_consolidado}'.")
except KeyError as e:
    print(f"Error: Columna no encontrada → {e}")