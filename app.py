import streamlit as st
import pandas as pd
import plotly.express as px
from scipy import stats
from pathlib import Path

# 1. Configuración de la página
st.set_page_config(
    page_title="Panorama energético mundial",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Carga y validación de datos
@st.cache_data
def cargar_datos():
    ruta = Path(__file__).resolve().parent / "data" / "global_power_plant_database.csv"

    df = pd.read_csv(ruta, low_memory=False)

    # Renombrar fuel1 como primary_fuel sin modificar el CSV original
    df = df.rename(columns={'fuel1':'primary_fuel'})
    
    # Comprobar que existan las columnas necesarias para el dashboard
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


# 3. Filtros interactivos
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

# 4. Aplicación de filtros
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


# 5. Encabezado del dashboard
st.title("⚡ Panorama energético mundial")
st.caption("Global Power Plant Database | Análisis de centrales eléctricas")

st.write(
    "Explora la capacidad instalada, las fuentes energéticas "
    "y la generación eléctrica estimada de centrales de diferentes países."
)

# 6. Indicadores principales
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


# 7. Estadísticas globales: comparación carbón vs. gas

carbon = df.loc[
    df["primary_fuel"] == "Coal", "capacity_mw"
].dropna()

gas = df.loc[
    df["primary_fuel"] == "Gas", "capacity_mw"
].dropna()

media_carbon = carbon.mean()
media_gas = gas.mean()
diferencia = media_carbon - media_gas

if len(carbon) >= 2 and len(gas) >= 2:
    resultado = stats.ttest_ind(
        carbon,
        gas,
        equal_var=False
    )
    
    ic_95 = resultado.confidence_interval(confidence_level=0.95)

    # Tamaño del efecto: d de Cohen
    n1, n2 = len(carbon), len(gas)

    varianza_combinada = (
        ((n1 - 1) * carbon.var(ddof=1) +
        (n2 - 1) * gas.var(ddof=1))
        / (n1 + n2 - 2)
    )

    cohen_d = diferencia / (varianza_combinada ** 0.5)
else:
    resultado = None


# 8. Secciones principales del dashboard
tab1, tab2, tab3, tab4 = st.tabs([
    "📋 Exploración de datos",
    "📊 Visualizaciones",
    "📈 Validación estadística",
    "💡 Hallazgos"
])

# Pestaña 1: Exploración de datos
with tab1:
    st.subheader("Exploración de centrales eléctricas")

    st.write(
        "Consulta los registros que cumplen los filtros seleccionados. "
        "Puedes ordenar las columnas y descargar los resultados."
    )

    columnas_tabla = [
        "country_long",
        "name",
        "primary_fuel",
        "capacity_mw",
        "estimated_generation_gwh"
    ]

    tabla = df_filtrado[columnas_tabla].rename(columns={
        "country_long": "País",
        "name": "Central eléctrica",
        "primary_fuel": "Fuente energética",
        "capacity_mw": "Capacidad instalada (MW)",
        "estimated_generation_gwh": "Generación estimada (GWh)"
    })

    st.dataframe(
        tabla,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "📥 Descargar datos filtrados",
        data=tabla.to_csv(index=False).encode("utf-8-sig"),
        file_name="centrales_filtradas.csv",
        mime="text/csv"
    )

# Pestaña 2: Visualizaciones
with tab2:
    st.subheader("Panorama de la capacidad eléctrica")

    st.write(
        "Estos gráficos muestran cómo se distribuye la capacidad "
        "instalada de las centrales y su relación con la generación "
        "eléctrica estimada. Los resultados cambian con los filtros."
    )

    # Gráfico 1: Distribución de la capacidad instalada
    datos_capacidad = df_filtrado.dropna(subset=["capacity_mw"])

    st.markdown("### 1. ¿Cómo se distribuye la capacidad de las centrales?")

    if not datos_capacidad.empty:
        fig1 = px.histogram(
            datos_capacidad,
            x="capacity_mw",
            nbins=40,
            title="Cantidad de centrales según su capacidad",
            labels={
                "capacity_mw": "Capacidad instalada (MW)"
            }
        )

        fig1.update_layout(
            xaxis_title="Capacidad instalada (MW)",
            yaxis_title="Número de centrales"
        )

        st.plotly_chart(fig1, use_container_width=True)

        st.caption(
            "Las barras muestran cuántas centrales se encuentran "
            "en cada intervalo de capacidad. Una barra más alta "
            "indica una mayor concentración de centrales."
        )
    else:
        st.warning("No hay datos de capacidad para mostrar.")

    st.divider()

    # Gráfico 2: Capacidad total por fuente energética
    st.markdown("### 2. ¿Qué fuentes concentran más capacidad eléctrica?")

    if not datos_capacidad.empty:
        capacidad_fuentes = (
            datos_capacidad
            .groupby("primary_fuel", as_index=False)["capacity_mw"]
            .sum()
            .sort_values("capacity_mw", ascending=False)
        )

        fig2 = px.bar(
            capacidad_fuentes,
            x="primary_fuel",
            y="capacity_mw",
            title="Capacidad instalada total por fuente energética",
            labels={
                "primary_fuel": "Fuente energética",
                "capacity_mw": "Capacidad total (MW)"
            }
        )

        st.plotly_chart(fig2, use_container_width=True)

        fuente_principal = capacidad_fuentes.iloc[0]

        st.caption(
            f"En los datos filtrados, {fuente_principal['primary_fuel']} "
            f"concentra la mayor capacidad instalada, con "
            f"{fuente_principal['capacity_mw']:,.0f} MW."
        )
    else:
        st.warning("No hay datos para comparar fuentes energéticas.")

    st.divider()

    # Gráfico 3: Capacidad y generación estimada
    st.markdown(
        "### 3. ¿Cómo se relacionan la capacidad y la generación estimada?"
    )

    datos_relacion = df_filtrado.dropna(
        subset=["capacity_mw", "estimated_generation_gwh"]
    )

    if not datos_relacion.empty:
        fig3 = px.scatter(
            datos_relacion,
            x="capacity_mw",
            y="estimated_generation_gwh",
            color="primary_fuel",
            hover_name="name",
            opacity=0.6,
            title="Capacidad instalada y generación eléctrica estimada",
            labels={
                "capacity_mw": "Capacidad instalada (MW)",
                "estimated_generation_gwh": "Generación estimada (GWh)",
                "primary_fuel": "Fuente energética"
            }
        )

        st.plotly_chart(fig3, use_container_width=True)

        st.caption(
            "Cada punto representa una central eléctrica. "
            "El gráfico permite explorar si las centrales con mayor "
            "capacidad también presentan mayor generación estimada. "
            "Esta relación no demuestra por sí sola causalidad."
        )
    else:
        st.warning(
            "No hay registros completos de capacidad y generación "
            "estimada para mostrar esta relación."
        )



# Pestaña 3: Validación estadística
with tab3:
    st.subheader("¿Qué centrales tienen mayor capacidad: carbón o gas?")

    st.info(
        "Esta comparación utiliza todos los registros originales "
        "válidos de carbón y gas. No cambia con los filtros laterales."
    )

    if resultado is not None:
        
        # Mostrar indicadores
        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Capacidad media - Carbón",
            f"{media_carbon:,.2f} MW"
        )

        c2.metric(
            "Capacidad media - Gas",
            f"{media_gas:,.2f} MW"
        )

        c3.metric(
            "Diferencia de capacidad",
            f"{diferencia:,.2f} MW"
        )

        # Interpretación para audiencia no técnica
        if resultado.pvalue < 0.05:
            if diferencia > 0:
                comparacion = "carbón tienen mayor capacidad media que las de gas"
            elif diferencia < 0:
                comparacion = "gas tienen mayor capacidad media que las de carbón"
            else:
                comparacion = "carbón y gas presentan la misma capacidad media"

            st.success(
                f"En el conjunto analizado, las centrales de {comparacion}, "
                f"con una diferencia de {abs(diferencia):,.2f} MW. "
                "La prueba estadística indica que existe evidencia "
                "suficiente para considerar que los promedios son diferentes."
            )
        else:
            st.info(
                "La prueba no encontró evidencia estadística suficiente "
                "para concluir que las capacidades medias sean diferentes."
            )

        st.caption(
            "Esta comparación no demuestra que el combustible "
            "utilizado sea la causa de la diferencia."
        )

        # Detalles para quien desee profundizar
        with st.expander("Ver detalles de la prueba estadística"):
            st.write(f"Centrales de carbón: {len(carbon):,}")
            st.write(f"Centrales de gas: {len(gas):,}")
            st.write(f"Estadístico t: {resultado.statistic:.4f}")
            st.write(f"Valor p: {resultado.pvalue:.4e}")
            st.write(
                    f"Intervalo de confianza del 95 %: "
                    f"{ic_95.low:,.2f} a {ic_95.high:,.2f} MW"
                )
            st.write(f"Tamaño del efecto (d de Cohen): {cohen_d:.4f}")
            st.write(
                "El tamaño del efecto permite valorar la magnitud "
                "de la diferencia entre ambos grupos, más allá de "
                "determinar si es estadísticamente significativa."
            )
            st.write("Nivel de significancia: 0.05")

            st.write(
                "El valor p ayuda a evaluar si una diferencia como "
                "la observada sería poco compatible con la hipótesis "
                "de que ambos grupos tienen el mismo promedio."
            )

            st.warning(
                "La interpretación de esta prueba supone que las "
                "observaciones son independientes. Además, las "
                "diferencias de tecnología, ubicación y operación "
                "pueden influir en los resultados."
            )

        st.info(
            f"El análisis estima que la diferencia promedio entre carbón "
            f"y gas se encuentra entre {ic_95.low:,.2f} y "
            f"{ic_95.high:,.2f} MW, con un nivel de confianza del 95 %. "
            "Este intervalo expresa la incertidumbre estadística "
            "de la comparación."
        )

    else:
        st.warning(
            "No hay suficientes registros válidos de carbón y gas "
            "para realizar la comparación."
        )

   



# Pestaña 4: Hallazgos y recomendaciones
with tab4:
    st.header("Hallazgos y recomendaciones")

    st.info(
        "Esta sección presenta conclusiones generales del estudio. "
        "No cambia con los filtros de la barra lateral."
    )

    # Resultados generales del dataset
    total_centrales = len(df)
    total_paises = df["country_long"].nunique()

    capacidad_por_fuente = (
        df.groupby("primary_fuel", as_index=False)["capacity_mw"]
        .sum()
        .sort_values("capacity_mw", ascending=False)
    )

    fuente_mayor = capacidad_por_fuente.iloc[0]

    datos_completos = df.dropna(
        subset=["capacity_mw", "estimated_generation_gwh"]
    )

    correlacion_global = datos_completos[
        ["capacity_mw", "estimated_generation_gwh"]
    ].corr().iloc[0, 1]

    # Primera pregunta
    st.subheader("¿Qué analicé?")

    st.write(f"""
    Analicé información de {total_centrales:,} centrales eléctricas
    registradas en {total_paises} países, utilizando el
    Global Power Plant Database.

    Me concentré en conocer las fuentes de energía utilizadas,
    la capacidad instalada de las centrales y su generación
    eléctrica estimada.

    La capacidad instalada indica cuánta potencia puede
    proporcionar una central, mientras que la generación
    representa la cantidad de electricidad producida durante
    un periodo determinado. En este conjunto de datos, parte
    de esa generación corresponde a valores estimados.
    """)

    # Segunda pregunta
    st.subheader("¿Qué encontré?")

    st.write(f"""
    Al comparar las fuentes energéticas, encontré que
    {fuente_mayor['primary_fuel']} concentra la mayor
    capacidad instalada del conjunto, con
    {fuente_mayor['capacity_mw']:,.0f} MW.

    También observé que las centrales tienen tamaños muy
    diferentes: existen instalaciones pequeñas y otras con
    capacidades considerablemente mayores.

    En la comparación entre carbón y gas, las centrales
    de carbón presentaron una capacidad media de
    {media_carbon:,.2f} MW, frente a {media_gas:,.2f} MW
    de las centrales de gas.

    Además, la capacidad instalada y la generación estimada
    presentan una relación positiva importante entre
    los registros que cuentan con ambas mediciones.
    """)

    # Primera visualización de apoyo
    fig_h1 = px.bar(
        capacidad_por_fuente,
        x="primary_fuel",
        y="capacity_mw",
        title="¿Qué fuentes concentran mayor capacidad eléctrica?",
        labels={
            "primary_fuel": "Fuente de energía",
            "capacity_mw": "Capacidad total (MW)"
        }
    )

    st.plotly_chart(fig_h1, use_container_width=True)

    st.caption(
        "El gráfico compara la capacidad total registrada "
        "para cada fuente de energía."
    )

    # Tercera pregunta
    st.subheader("¿Qué significa?")

    st.write(f"""
    Estos resultados permiten identificar qué fuentes
    energéticas concentran mayor capacidad de generación
    y cómo se distribuye el tamaño de las centrales.

    La diferencia entre carbón y gas muestra que las
    centrales de ambos grupos no tienen, en promedio,
    la misma capacidad instalada dentro de este conjunto
    de datos.

    
    El análisis encontró una relación positiva muy fuerte
    entre la capacidad instalada y la generación eléctrica
    estimada, con una correlación de {correlacion_global:.4f}.

    Esto indica que, en general, las centrales con mayor
    capacidad instalada también presentan una mayor
    generación estimada. Sin embargo, no todas aprovechan
    su capacidad de la misma manera y esta relación
    no demuestra por sí sola una relación de causa y efecto.

    Por lo tanto, aunque la capacidad instalada es útil
    para comparar centrales, sería necesario contar con
    información de generación real y condiciones operativas
    antes de realizar proyecciones confiables.


    Es importante recordar que la capacidad disponible
    no equivale necesariamente a la electricidad
    que realmente produce una instalación.
    """)

    # Segunda visualización de apoyo
    fig_h2 = px.scatter(
        datos_completos,
        x="capacity_mw",
        y="estimated_generation_gwh",
        title="¿Las centrales más grandes generan más electricidad?",
        labels={
            "capacity_mw": "Capacidad instalada (MW)",
            "estimated_generation_gwh": "Generación estimada (GWh)"
        },
        opacity=0.5
    )

    st.plotly_chart(fig_h2, use_container_width=True)

    st.caption(
        "Cada punto representa una central. La generación "
        "mostrada es estimada y no necesariamente corresponde "
        "a producción real medida."
    )

    # Cuarta pregunta
    st.subheader("¿Qué se recomendaría?")

    st.write("""
    Recomendaría utilizar esta información como punto
    de partida para comparar la infraestructura energética
    y conocer la participación de las diferentes fuentes.

    Para tomar decisiones sobre nuevas inversiones,
    ampliaciones o cambios tecnológicos, sería necesario
    complementar estos resultados con información
    actualizada de producción real, costos, disponibilidad
    de las centrales e impacto ambiental.

    También es conveniente revisar por separado los países
    y las tecnologías, porque las diferencias observadas
    a escala mundial no necesariamente representan
    la situación de cada región.

    Este análisis permite identificar patrones generales,
    pero no debe utilizarse como único criterio para
    tomar decisiones de inversión energética.
    """)
