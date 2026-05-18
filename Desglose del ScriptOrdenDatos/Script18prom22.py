import pandas as pd
import os

print("#Días con Temperatura Promedio en Rango (18°–22°C)#")
codigo_estacion = input("Por favor, ingresa el código de la estación meteorológica (Ej: 12345678): ").strip()
directorio_actual = os.getcwd()
archivo_consolidado = os.path.join(directorio_actual, f'datos_consolidados_{codigo_estacion}_5anios.csv')

try:
    df = pd.read_csv(archivo_consolidado)
    df['date'] = pd.to_datetime(df['date'])

    df['T_mean'] = (df['T_max'] + df['T_min']) / 2

    dias_en_rango = ((df['T_mean'] >= 18) & (df['T_mean'] <= 22)).sum()

    print(f"\nEstación: {codigo_estacion}")
    print(f"Días con 18°C ≤ T_promedio ≤ 22°C : {dias_en_rango}")

except FileNotFoundError:
    print(f"Error: No se encontró el archivo '{archivo_consolidado}'.")
except KeyError as e:
    print(f"Error: Columna no encontrada → {e}")