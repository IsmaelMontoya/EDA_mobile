import pandas as pd
from pathlib import Path


def load_csv(path: Path) -> pd.DataFrame:
    """Carga un archivo CSV desde la ruta especificada y devuelve un DataFrame de pandas."""
    try:
        df = pd.read_csv(path)
        print(f"Archivo cargado exitosamente desde: {path}")
        return df
    except Exception as e:
        print(f"Error al cargar el archivo: {e}")
        return pd.DataFrame()  # Devuelve un DataFrame vacío en caso de error

def save_csv(df: pd.DataFrame, path: Path) -> None:
    """Guarda un DataFrame de pandas en un archivo CSV en la ruta especificada."""
    try:
        path.parent.mkdir(parents=True, exist_ok=True)  # Crea el directorio si no existe
        df.to_csv(path, index=False)
        print(f"Archivo guardado exitosamente en: {path}")
    except Exception as e:
        print(f"Error al guardar el archivo: {e}")
