# Script para copiar name,designer,gender,url,picture de un perfume de fragrantica
- Abrir la consola de chrome.
- Ejecutar artoo mediante el bookmark como lo dice en la pagina oficial https://medialab.github.io/artoo/
- Copiar y pegar el script scriptArtoo.js en la consola de chrome.
- Enter

## Script para juntar archivos de csv en uno solo
- Luego de scrappear todas las paginas de perfumes, debemos meter todos los csv en la carpeta del proyecto
- Ejecutar en la terminal:
`pip install pandas`
- Configurar la Ruta: Edita la línea 7 del script
- Ejecutar en la terminal:
`python unir_csv.py`


## Script para convertir url de fragrantica en url de imagen
- Lee source.csv en la raíz del proyecto. Este archivo debe contener una porpiedad url con las url del perfume en fragrantica.
- Ejecutar desde la raíz del proyecto:
`python url_to_picture.py`
- El script crea un nuevo archivo source_updated.csv en la raíz del proyecto, que contiene la nueva propiedad picture.