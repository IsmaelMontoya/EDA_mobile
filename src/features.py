import pandas as pd

def build_features(df: pd.DataFrame, tasa_cambio_rs_a_eur: float | None = None) -> pd.DataFrame:
    df = df.copy()

    # 1 - Convertir precio de Rs. a Euros
    if tasa_cambio_rs_a_eur is not None and "Price" in df.columns:
        df["Price Eur"] = (df["Price"] / tasa_cambio_rs_a_eur).round(2)
    
    # 2 - Launch Year +  Days Since Launch
    if "Launch Date" in df.columns:
        df["Launch Year"] = df["Launch Date"].dt.year
        # TimeStamp.now() devuelve la fecha y hora actual, y restarla de la fecha de lanzamiento 
        # nos da un objeto timedelta. Luego, al acceder al atributo .dt.days, obtenemos el 
        # número de días transcurridos desde el lanzamiento.
        df["Days Since Launch"] = (pd.Timestamp.now() - df["Launch Date"]).dt.days 

    # 3 - Price Segment
    if "Price Eur" in df.columns:
        bins = [0, 100, 300, float('inf')]
        labels = ['Low', 'Mid', 'High']
        df["Price Segment"] = pd.cut(df["Price Eur"], bins=bins, labels=labels)

    return df