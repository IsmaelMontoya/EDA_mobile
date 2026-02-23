import numpy as np
import pandas as pd

def clean_mobile(df: pd.DataFrame) -> pd.DataFrame:
    """Realiza la limpieza de datos en el DataFrame de móviles."""
    df = df.copy()

    # Preparamos las variables de cada caso
    nulos_a_eliminar = ['Internal Memory', 'RAM', 'Operating System', 'Wi-Fi', 'Front Camera', 'Battery', 'Capacity', 'Display Type']

    nulos_cat_moda_desconocido = ['Fabrication', 'Graphics', 'Brightness']

    nulos_cat_moda = ['Processor', 'Chipset', 'Display Type', 'Operating System', 'Expandable Memory', 'GPS', 'Audio Jack', 'Internal Memory', 
            'RAM', 'Wi-Fi', 'Front Camera', 'Battery', 'Capacity', 'Fingerprint Sensor', 'USB Type-C', 'Quick Charging']

    # 1 - Columnas basura
    if "Unnamed: 0" in df.columns:
        df.drop(columns=["Unnamed: 0"], inplace=True)

    # 2 - Convertir a tipos adecuados
    if "Price" in df.columns and df["Price"].dtype == "string":
        df["Price"] = (
            df["Price"]
            .astype("string")
            .str.replace("Rs. ", "", regex=False) # Regex=False para evitar advertencias de pandas sobre el uso de regex
            .str.replace(",", "", regex=False)
        )
        df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
        # errors="coerce" convierte los valores no numéricos a NaN, lo que puede ser útil para manejar datos sucios

    a_categoricas = ['Brand', 'Name', 'RAM', 'Processor', 'Battery', 'Rear Camera', 'Front Camera', 'Display', 'Operating System', 
                    'Chipset', 'Fabrication', 'Graphics', 'Display Type', 'Pixel Density', 'Screen to Body Ratio', 'Brightness', 
                    'Refresh Rate', 'Capacity', 'Quick Charging', 'USB Type-C','Internal Memory', 'Expandable Memory', 'Wi-Fi', 
                    'Bluetooth', 'GPS', 'Audio Jack', 'SIM Slot(s)', 'Fingerprint Sensor']

    for col in a_categoricas:
        df[col] = df[col].astype('category')


    # 3 - Launch Date quitar (Official) y (Expected)
    if "Launch Date" in df.columns: 
        df["Launch Date"] = (
            df["Launch Date"] 
            .astype("string") 
            .str.replace(" (Official)", "", regex=False)
            .str.replace(" (Expected)", "", regex=False)
        )
        df["Launch Date"] = pd.to_datetime(df["Launch Date"], errors="coerce")

    # 4 - Outlier en User Satisfaction Rating
    if "User Satisfaction Rating" in df.columns:
        mediana = df['User Satisfaction Rating'].median()
        # Reemplazar el valor atípico (28) con la mediana
        df['User Satisfaction Rating'] = df['User Satisfaction Rating'].replace(28,mediana)

    # 5 - Corrección de nulos
    df.dropna(subset=nulos_a_eliminar, inplace=True)

    for col in nulos_cat_moda_desconocido:
        df[col] = df[col].cat.add_categories('desconocido') #Añadimos categoria Desonocido
        df[col] = df[col].fillna('desconocido') # Cambiamos lo snuilos por la nueva ategoria

    for col in nulos_cat_moda:
        if df[col].isnull().sum() > 0:  # Aplicamos sólo a las necesarias
            moda = df[col].mode()[0]
            df[col] = df[col].fillna(moda)

    nulos_num =  df.select_dtypes(include=['float64', 'int64']).columns

    for col in nulos_num:
        if df[col].isnull().sum() > 0:  
            media = df[col].mean()
            df[col] = df[col].fillna(media)

    # 6 - Refresh Rate y Screen to body convertir a numérico
    if "Refresh Rate" in df.columns:
        df["Refresh Rate"] = (
            df["Refresh Rate"]
            .astype("string")
            .str.replace("Hz", "", regex=False)
        )
        df["Refresh Rate"] = pd.to_numeric(df["Refresh Rate"], errors="coerce")
    
    if "Screen to Body Ratio" in df.columns:
        df["Screen to Body Ratio"] = (
            df["Screen to Body Ratio"]
            .astype("string")
            .str.replace("%", "", regex=False)
            .str.strip()
        )
        df["Screen to Body Ratio"] = pd.to_numeric(df["Screen to Body Ratio"], errors="coerce")

    print(f"Dataset limpio: {df.shape[0]} filas, {df.shape[1]} columnas")

    return df
