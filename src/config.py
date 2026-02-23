from pathlib import Path

# Configuración de rutas
# La variable 'ROOT' se establece como el directorio raíz del proyecto, que es el
#  padre del directorio actual (donde se encuentra este archivo de configuración).
ROOT = Path.cwd() 

# Se definen las rutas para los datos en bruto y los datos procesados, utilizando la variable 'ROOT' como base.
DATA_RAW = ROOT / 'data' / 'raw'
DATA_PROCESSED = ROOT / 'data' / 'processed'

# Se define la ruta para los informes y las figuras, también utilizando 'ROOT' como base.
REPORT_FIGURES = ROOT / 'reports' / 'figures'

# Se definen las rutas para los scripts de utilidad y de entrada/salida, utilizando 'ROOT' como base.
SRC = ROOT / 'src'
NOTEBOOKS = ROOT / 'notebooks'

# Se definen los nombres de los archivos para los datos en bruto y los datos limpios.
RAW_FILENAME = 'mobile.csv'
CLEAN_FILENAME = 'clean_mobile.csv'

# Se define la tasa de cambio de rupias a euros, que se utilizará para convertir los precios en el análisis.
tasa_cambio_rs_a_eur = 89