from src.config import (
    DATA_RAW, DATA_PROCESSED, REPORT_FIGURES, 
    RAW_FILENAME, CLEAN_FILENAME, tasa_cambio_rs_a_eur
)
from src.io import load_csv, save_csv
from src.utils import assert_columns, assert_no_missing_values, assert_no_empty
from src.cleaning import clean_mobile
from src.features import build_features
from src.viz import (
    plot_price_distribution, plot_price_vs_units,
    plot_price_by_ram, plot_price_vs_rating,
    plot_discount_by_brand, plot_price_by_brand
)

def main() -> None:
    # Rutas
    raw_path = DATA_RAW / RAW_FILENAME
    clean_path = DATA_PROCESSED / CLEAN_FILENAME

    # Cargar datos
    df = load_csv(raw_path)

    # Limpiar datos
    required_columns = ["Price", "Units Sold", "Brand", "RAM", "Discount", "Launch Date", "User Satisfaction Rating"]
        # Validar columnas requeridas antes de la limpieza (esto puede ayudar a identificar problemas de formato o cambios en el dataset original)
    assert_columns(df, required_columns)
        # Limpiar df
    df_clean = clean_mobile(df)

    # Validar datos limpios
    assert_no_missing_values(df_clean, cols=["Price", "Units Sold"])
    assert_no_empty(df_clean)

    # Guardar datos limpios
    df_features = build_features(df_clean, tasa_cambio_rs_a_eur)
    save_csv(df_features, clean_path)

    # Visualizaciones
    plot_price_distribution(df_features, REPORT_FIGURES / 'price_distribution.png')
    plot_price_vs_units(df_features, REPORT_FIGURES / 'price_vs_units_sold.png')
    plot_price_by_ram(df_features, REPORT_FIGURES / 'price_by_ram.png')
    plot_price_vs_rating(df_features, REPORT_FIGURES / 'price_vs_user_satisfaction.png')
    plot_price_by_brand(df_features, REPORT_FIGURES / 'price_by_brand.png')
    plot_discount_by_brand(df_features, REPORT_FIGURES / 'discount_by_brand.png')
    

    print(f"Exportado con exito en: {clean_path}")
    print(f"Figuras en: {REPORT_FIGURES}")

if __name__ == "__main__":
    main()


