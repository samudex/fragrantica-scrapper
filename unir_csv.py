import pandas as pd
import glob
import os

# 1. CONFIGURACIÓN
# Cambia esta variable por la ruta de la carpeta que contiene tus archivos CSV.
# ¡IMPORTANTE! Usa la doble barra invertida (\\) o una barra normal (/) en la ruta.
carpeta_archivos = r"C:\projects\fragrantica-scrapper\put_csv_here"

# Define el nombre del archivo CSV final.
nombre_archivo_salida = 'csv_unido_final.csv'

# 2. ENCONTRAR ARCHIVOS
# Esto busca todos los archivos que terminan en .csv dentro de la carpeta_archivos.
todos_los_archivos = glob.glob(os.path.join(carpeta_archivos, "*.csv"))

# 3. LEER Y CONCATENAR
# Creamos una lista para almacenar cada DataFrame (tabla de Pandas)
lista_dataframes = []

print(f"Archivos CSV encontrados: {len(todos_los_archivos)}")

# Iteramos sobre cada archivo encontrado
for nombre_archivo in todos_los_archivos:
    try:
        # Lee el archivo CSV en un DataFrame de Pandas
        df = pd.read_csv(nombre_archivo, encoding='utf-8')
        
        # Agrega el DataFrame a la lista
        lista_dataframes.append(df)
        
        print(f" - Leído: {os.path.basename(nombre_archivo)}")
        
    except Exception as e:
        # Si hay un error al leer un archivo (ej. encoding o formato), lo reporta y lo salta
        print(f"ERROR al leer {nombre_archivo}: {e}")

# Combina todos los DataFrames de la lista en uno solo.
# `ignore_index=True` asegura que los índices se reorganicen de 0 a N.
df_final = pd.concat(lista_dataframes, ignore_index=True)

# 4. GUARDAR ARCHIVO ÚNICO
# Guarda el DataFrame final en un nuevo archivo CSV en la misma carpeta.
ruta_salida = os.path.join(carpeta_archivos, nombre_archivo_salida)
df_final.to_csv(ruta_salida, index=False, encoding='utf-8')

print("\n--- ✅ PROCESO TERMINADO ---")
print(f"Total de filas unidas: {len(df_final)}")
print(f"Archivo de salida creado en: {ruta_salida}")