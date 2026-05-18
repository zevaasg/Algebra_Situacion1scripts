import pandas as pd
import os

print("#Análisis de Temperatura Mínima#")
codigo_estacion = input("Por favor, ingresa el código de la estación meteorológica (Ej: 12345678): ").strip()
directorio_actual = os.getcwd()
archivo_consolidado = os.path.join(directorio_actual, f'datos_consolidados_{codigo_estacion}_5anios.csv')

try:
    df = pd.read_csv(archivo_consolidado)
    df['date'] = pd.to_datetime(df['date'])

    dias_tmin_bajo_10 = (df['T_min'] < 10).sum()

    print(f"\nEstación: {codigo_estacion}")
    print(f"Días con T_min < 10°C : {dias_tmin_bajo_10}")

except FileNotFoundError:
    print(f"Error: No se encontró el archivo '{archivo_consolidado}'.")
except KeyError as e:
    print(f"Error: Columna no encontrada → {e}")