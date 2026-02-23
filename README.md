## README

### 1) Objetivo

- Analizar el mercado de dispositivos móviles para comprender cómo se relacionan el precio, las características técnicas, el volumen de ventas y la satisfacción del usuario.

Intentamos identificar:
- Qué variables influyen en el precio.
- Si el precio determina el volumen de ventas.
- Si el precio impacta en la satisfacción del usuario.
- Qué estrategias siguen las distintas marcas.
- Si el descuento es un factor competitivo relevante.

### 2) Dataset

- Fuente: Dataset de dispositivos móviles (mobile.csv)
- Nº filas/columnas: (1376, 36)
- Variables clave:
    -Price
    -Units Sold
    -RAM
    -User Satisfaction Rating
    -Discount
    -Brand
    -Launch Date

### 3) Preguntas

- ¿Existe relación entre precio y unidades vendidas?

- ¿La característica técnica RAM influye en el precio?

- ¿Qué marcas dominan en volumen vs precio medio?

- ¿Existe relación entre precio y satisfacción del usuario?

- ¿Qué marcas aplican mayores descuentos?

### 4) Data issues & fixes

- Precio en formato texto → Limpieza y conversión a float.

- Fechas con texto adicional → Limpieza y conversión a datetime.

- Outlier en rating → Imputación por mediana.

- Nulos en variables críticas → Eliminación o imputación.

- Variables numéricas con texto (Hz, %) → Limpieza y conversión.

### 5) Pipeline

raw → limpieza → corrección de tipos → tratamiento de nulos → detección y corrección de outliers → exportacion de dataset a processed → análisis exploratorio desde dataset processed → visualización

### 6) Hallazgos

- El precio no muestra relación significativa con las unidades vendidas (r = 0.033).

- El precio no presenta correlación relevante con la satisfacción del usuario (r = -0.026).

- La RAM actúa como driver técnico del precio, con saltos significativos a partir de 6 GB.

- El mercado está claramente segmentado:

    - Apple → posicionamiento premium.

    - Samsung → liderazgo en volumen y diversificación.

    - Xiaomi / Realme → estrategia de volumen en gama media.

- El descuento no parece ser el principal motor competitivo del mercado.

## Visualizaciones clave

### 1️⃣ Distribución del Precio

![Distribución del Precio](reports/figures/price_distribution.png)

---

### 2️⃣ Precio vs Unidades Vendidas

![Precio vs Unidades](reports/figures/price_vs_units_sold.png)

---

### 3️⃣ Precio Medio por RAM

![Precio por RAM](reports/figures/price_by_ram.png)

### 7) Estructura del proyecto

- `data/raw/` contiene dataset original.

- `data/processed/` contiene el dataset limpio.

- `notebooks/` contiene análisis exploratorio.

- `src/` contiene funciones reutilizables (`io`, `cleaning`, `features`, `viz`).

- `main.py` ejecuta el pipeline end-to-end.

### 8) Cómo ejecutar
- `pip install -r requirements.txt`
- Ejecutar pipeline: `python main.py`
- (Opcional) Abrir y ejecutar: `notebooks/EDA_Analisis_Eploratorio_De_Datos.ipynb`