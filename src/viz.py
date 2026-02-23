from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Funciones de visualización
# Estas funciones generan gráficos para analizar la distribución de precios y la relación entre precio y unidades vendidas.

# Distribución de precios
def plot_price_distribution(df: pd.DataFrame, outpath: Path) -> None:
    outpath.parent.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(8, 4))
    sns.histplot(df["Price"].dropna(), bins=30)
    plt.title("Distribución de Price")
    plt.tight_layout()
    plt.savefig(outpath, dpi=150)
    plt.close()

# Relación entre precio y unidades vendidas
def plot_price_vs_units(df: pd.DataFrame, outpath: Path) -> None:
    outpath.parent.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(7, 4))
    sns.scatterplot(data=df, x="Price", y="Units Sold", alpha=0.5)
    plt.title("Price vs Units Sold")
    plt.tight_layout()
    plt.savefig(outpath, dpi=150)
    plt.close()

# Precio medio por RAM
def plot_price_by_ram(df: pd.DataFrame, outpath: Path) -> None:
    outpath.parent.mkdir(parents=True, exist_ok=True)
    
    ram_summary = (
        df.groupby("RAM")["Price"]
        .mean()
        .sort_values()
    )
    
    plt.figure(figsize=(8, 4))
    ram_summary.plot(kind="bar")
    plt.title("Precio Medio por RAM")
    plt.ylabel("Precio Medio")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(outpath, dpi=150)
    plt.close()

# Relación entre precio y satisfacción del usuario
def plot_price_vs_rating(df: pd.DataFrame, outpath: Path) -> None:
    outpath.parent.mkdir(parents=True, exist_ok=True)
    
    plt.figure(figsize=(7, 4))
    sns.regplot(data=df, x="Price", y="User Satisfaction Rating",
                scatter_kws={'alpha': 0.4})
    plt.title("Precio vs Satisfacción del Usuario")
    plt.tight_layout()
    plt.savefig(outpath, dpi=150)
    plt.close()

# Precio medio por Marca
def plot_price_by_brand(df: pd.DataFrame, outpath: Path) -> None:
    outpath.parent.mkdir(parents=True, exist_ok=True)
    
    price_summary = (
        df.groupby("Brand")["Price"]
        .mean()
        .sort_values(ascending=False)
    )
    
    plt.figure(figsize=(10, 5))
    price_summary.plot(kind="bar")
    plt.title("Precio Medio por Marca")
    plt.ylabel("Precio Medio")
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.savefig(outpath, dpi=150)
    plt.close()

# Descuento medio por marca
def plot_discount_by_brand(df: pd.DataFrame, outpath: Path) -> None:
    outpath.parent.mkdir(parents=True, exist_ok=True)
    
    discount_summary = (
        df.groupby("Brand")["Discount"]
        .mean()
        .sort_values(ascending=False)
    )
    
    plt.figure(figsize=(10, 5))
    discount_summary.plot(kind="bar")
    plt.title("Descuento Medio por Marca")
    plt.ylabel("Descuento Medio (%)")
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.savefig(outpath, dpi=150)
    plt.close()

