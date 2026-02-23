import pandas as pd

def assert_columns(df: pd.DataFrame, required_columns: list) -> None:
    """
    Lanza error si faltan columnas requeridas.
    Las columnas extra NO importan y no deben bloquear el pipeline.
    """
    actual_columns = set(df.columns)
    required_columns_set = set(required_columns)
    
    # Verificar si faltan columnas requeridas
    missing = list(required_columns_set - actual_columns)
    if missing:
        raise ValueError(f"Faltan columnas requeridas: {missing}")

def assert_no_missing_values(df: pd.DataFrame, cols: list[str] | None = None) -> None:
    """
    Lanza error si hay nulos en las columnas indicadas.
    Si cols=None, revisa todas las columnas (no recomendado en tu caso).
    """
    if cols is None:
        cols = df.columns.tolist()
    
    missing_counts = df[cols].isna().sum()
    missing_counts = missing_counts[missing_counts > 0]

    if not missing_counts.empty:
        raise ValueError(f"Hay nulos en columnas críticas: {missing_counts.to_dict()}")

def assert_no_empty(df: pd.DataFrame) -> None:
    """
    Lanza error si el DataFrame está vacío.
    """
    if df.empty:
        raise ValueError("El DataFrame está vacío.")