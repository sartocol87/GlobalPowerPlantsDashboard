import streamlit as st
import pandas as pd
from pathlib import Path

# 1. Configuración de la página
st.set_page_config(
    page_title="Panorama energético mundial",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Carga de datos
@st.cache_data
def cargar_datos():
    ruta = Path(__file__).resolve().parent / "data" / "global_power_plant_database.csv"

    df = pd.read_csv(ruta, low_memory=False)

    # Adaptar el nombre de la columna al utilizado en el análisis
    df = df.rename(columns={'fuel1':'primary_fuel'})
    
    columnas_requeridas = [
        "country_long",
        "primary_fuel",
        "capacity_mw",
        "estimated_generation_gwh"
    ]

    faltantes = [
        columna for columna in columnas_requeridas
        if columna not in df.columns
    ]

    if faltantes:
        raise ValueError(f"Faltan columnas: {faltantes}")

    for columna in ["capacity_mw", "estimated_generation_gwh"]:
        df[columna] = pd.to_numeric(df[columna], errors="coerce")

    return df


try:
    df = cargar_datos()
except Exception as error:
    st.error(f"No se pudieron cargar los datos: {error}")
    st.stop()


# Filtros interactivos
with st.sidebar:
    st.header("⚡ Filtros")

    combustibles = sorted(df["primary_fuel"].dropna().unique().tolist())

    combustible = st.selectbox(
        "Fuente energética",
        ["Todas"] + combustibles
    )

    capacidad_min = float(df["capacity_mw"].min())
    capacidad_max = float(df["capacity_mw"].max())

    rango_capacidad = st.slider(
        "Capacidad instalada (MW)",
        min_value=capacidad_min,
        max_value=capacidad_max,
        value=(capacidad_min, capacidad_max)
    )

# Aplicar filtros sin modificar el DataFrame original
df_filtrado = df.copy()

if combustible != "Todas":
    df_filtrado = df_filtrado[
        df_filtrado["primary_fuel"] == combustible
    ]

df_filtrado = df_filtrado[
    df_filtrado["capacity_mw"].between(
        rango_capacidad[0],
        rango_capacidad[1]
    )
]




# 3. Encabezado
st.title("⚡ Panorama energético mundial")
st.caption("Global Power Plant Database | Análisis de centrales eléctricas")

st.write(
    "Explora la capacidad instalada, las fuentes energéticas "
    "y la generación eléctrica estimada de centrales de diferentes países."
)

# 5. Indicadores principales
st.subheader("Indicadores principales")

cantidad = len(df_filtrado)
capacidad_total = df_filtrado["capacity_mw"].sum()
capacidad_media = df_filtrado["capacity_mw"].mean()
desviacion = df_filtrado["capacity_mw"].std()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Centrales registradas", f"{cantidad:,}")

with col2:
    st.metric("Capacidad total", f"{capacidad_total:,.0f} MW")

with col3:
    st.metric(
        "Capacidad promedio",
        f"{capacidad_media:,.2f} MW" if pd.notna(capacidad_media) else "Sin datos"
    )

with col4:
    st.metric(
        "Desviación estándar",
        f"{desviacion:,.2f} MW" if pd.notna(desviacion) else "Sin datos"
    )

st.caption(
    "La capacidad promedio representa el tamaño medio de las centrales. "
    "La desviación estándar indica cuánto varía su capacidad respecto a ese promedio."
)

st.subheader("Vista previa de los datos filtrados")
st.dataframe(df_filtrado.head(10), use_container_width=True)
