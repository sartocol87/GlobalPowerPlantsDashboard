
# ⚡ Panorama energético mundial

## Dashboard interactivo — Global Power Plant Database

Proyecto académico desarrollado para la asignatura **Programación para el Análisis de Datos**, de la Especialización en Ciencia de Datos y Analítica de la Universidad Nacional Abierta y a Distancia (UNAD).

**Estudiante:** Saady Alberto García Galvis  
**Grupo:** 15  
**Tecnologías:** Python, Pandas, Plotly, SciPy y Streamlit.

## 1. Aplicación publicada

**Dashboard interactivo:**

https://globalpowerplantsdashboard-nqfeqfyxd9gqwlfm22cxrt.streamlit.app/

**Repositorio del proyecto:**

https://github.com/sartocol87/GlobalPowerPlantsDashboard

### Vista previa

![Dashboard Panorama energético mundial](images/dashboard_principal.jpg)

## 2. Descripción del proyecto

Este proyecto presenta un dashboard interactivo desarrollado con Streamlit a partir del análisis exploratorio del Global Power Plant Database.

Su propósito es facilitar la exploración de información sobre centrales eléctricas de diferentes países, permitiendo analizar su capacidad instalada, las fuentes energéticas utilizadas y la generación eléctrica estimada.

El dashboard integra indicadores descriptivos, filtros interactivos, visualizaciones y una comparación estadística entre centrales de carbón y gas.

También incluye una sección de hallazgos y recomendaciones dirigida a usuarios sin conocimientos especializados en estadística.

## 3. Objetivos

**Objetivo general**

Comunicar los resultados del análisis exploratorio del Global Power Plant Database mediante una aplicación interactiva que facilite la interpretación de información energética.

**Objetivos específicos**

- Explorar las características de las centrales eléctricas registradas.
- Filtrar los datos por fuente energética y capacidad instalada.
- Visualizar la distribución de la capacidad y su relación con la generación estimada.
- Comparar estadísticamente la capacidad media de las centrales de carbón y gas.
- Comunicar hallazgos y recomendaciones en un lenguaje comprensible.

## 4. Conjunto de datos

Se utiliza el **Global Power Plant Database**, un conjunto de datos de centrales eléctricas de diferentes países.

El archivo original se encuentra en:

`data/global_power_plant_database.csv`

El dataset contiene 28.664 registros y diversas variables relacionadas con las características de las centrales.

Las principales variables del análisis son:

| Variable | Descripción |
|---|---|
| `country_long` | País donde se encuentra la central |
| `name` | Nombre de la central eléctrica |
| `fuel1` | Fuente energética principal en el CSV original |
| `capacity_mw` | Capacidad instalada en megavatios |
| `estimated_generation_gwh` | Generación eléctrica estimada en gigavatios-hora |

Durante la carga de datos, la aplicación renombra `fuel1` como `primary_fuel` para mantener la nomenclatura utilizada en el análisis.

Esta transformación no modifica el archivo CSV original.

## 5. Funcionalidades del dashboard

### Indicadores principales

La aplicación muestra cuatro indicadores que se actualizan de acuerdo con los filtros seleccionados:

- Número de centrales registradas.
- Capacidad instalada total.
- Capacidad media.
- Desviación estándar de la capacidad instalada.

### Filtros interactivos

Desde la barra lateral es posible seleccionar:

- La fuente energética principal, mediante `st.selectbox`.
- Un rango de capacidad instalada, mediante `st.slider`.

Estos filtros actualizan los indicadores, la tabla y las tres visualizaciones principales.

### Pestaña 1. Exploración de datos

Permite consultar los registros filtrados mediante una tabla interactiva y descargar los resultados en formato CSV.

### Pestaña 2. Visualizaciones

Incluye tres gráficos interactivos:

1. Histograma de distribución de la capacidad instalada.
2. Gráfico de barras de capacidad total por fuente energética.
3. Gráfico de dispersión entre capacidad instalada y generación eléctrica estimada.

Los gráficos cambian según los filtros seleccionados.

### Pestaña 3. Validación estadística

Presenta una comparación entre las capacidades medias de las centrales de carbón y gas utilizando la prueba t de Welch.

Incluye:

- Capacidad media de cada grupo.
- Diferencia entre las medias.
- Estadístico t.
- Valor p.
- Intervalo de confianza del 95 %.
- Tamaño del efecto mediante d de Cohen.
- Interpretación de resultados y limitaciones.

Esta comparación utiliza los registros originales válidos y no cambia con los filtros laterales.

### Pestaña 4. Hallazgos y recomendaciones

Presenta una narrativa de resultados organizada alrededor de cuatro preguntas:

1. ¿Qué analicé?
2. ¿Qué encontré?
3. ¿Qué significa?
4. ¿Qué se recomendaría?

Incluye dos visualizaciones de apoyo y utiliza el conjunto de datos completo para presentar conclusiones generales.

## 6. Principales resultados y conclusiones

El análisis permitió identificar los siguientes hallazgos:

1. **Diferencias importantes en la capacidad instalada.** Las centrales eléctricas presentan tamaños muy variados, desde instalaciones pequeñas hasta centrales de gran capacidad.

2. **Distribución desigual de la capacidad entre fuentes energéticas.** La capacidad instalada total no se distribuye uniformemente entre los distintos tipos de fuentes. Los gráficos permiten identificar cuáles concentran mayor capacidad en los registros analizados.

3. **Diferencia entre centrales de carbón y gas.** En el conjunto analizado, las centrales de carbón presentan una capacidad media aproximada de 856,42 MW, frente a 384,46 MW en las centrales de gas. La diferencia es de aproximadamente 471,97 MW.

4. **Evidencia estadística de diferencias entre grupos.** La prueba t de Welch encontró una diferencia estadísticamente significativa entre las capacidades medias de carbón y gas. El intervalo de confianza del 95 % para la diferencia fue aproximadamente de 431,29 a 512,65 MW y el tamaño del efecto de Cohen fue cercano a 0,6805.

5. **Asociación entre capacidad y generación estimada.** Se encontró una correlación positiva fuerte de aproximadamente 0,9090 entre la capacidad instalada y la generación eléctrica estimada. Esta asociación no demuestra, por sí sola, una relación causal ni garantiza predicciones confiables de generación real.

Estos hallazgos deben interpretarse considerando la calidad de los datos, la presencia de valores extremos y las diferencias operativas entre centrales.

## 7. Estructura del proyecto

```text
Global-Power-Plant-Dashboard/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── global_power_plant_database.csv
├── evidencias_IA/
│   ├── T4A_Prompt_vago.txt
│   ├── T4A_Prompt_Especifico.txt
│   ├── T4B_Revision_Codigo.txt
│   └── T4C_Narrativa_IA.txt
├── images/
│   └── dashboard_principal.jpg
└── notebooks/
    └── Tarea4_SaadyGarcia_Grupo15.ipynb
```

## 8. Requisitos de instalación

Se recomienda Python 3.10 o superior, con una versión compatible con las dependencias del proyecto.

Las bibliotecas utilizadas son:

- Streamlit
- Pandas
- NumPy
- Plotly
- SciPy

Las dependencias se encuentran especificadas en `requirements.txt`.

## 9. Ejecución local

### Paso 1. Clonar el repositorio

```bash
git clone https://github.com/sartocol87/GlobalPowerPlantsDashboard.git
```

### Paso 2. Entrar al proyecto

```bash
cd GlobalPowerPlantsDashboard
```

### Paso 3. Crear un entorno virtual

```bash
python -m venv .venv
```

Activar el entorno en Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Paso 4. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### Paso 5. Ejecutar la aplicación

```bash
python -m streamlit run app.py
```

El dashboard estará disponible normalmente en:

http://localhost:8501

Para ejecutar la aplicación es necesario conservar el archivo CSV en la carpeta `data/`.

## 10. Uso de inteligencia artificial

Durante el desarrollo se utilizó ChatGPT como herramienta de apoyo para generar propuestas, revisar código y evaluar la comunicación de los resultados.

Se realizaron tres ejercicios:

**T4-A. Comparación de prompts**

Se compararon las respuestas obtenidas mediante un prompt general y otro con requisitos específicos para el desarrollo del dashboard.

**T4-B. Revisión crítica del código**

Se solicitó una evaluación del código de Streamlit, identificando oportunidades de mejora. Las recomendaciones fueron examinadas individualmente antes de decidir cuáles aceptar, rechazar o adaptar.

**T4-C. Evaluación de narrativa**

Se evaluó una explicación generada por IA sobre la correlación entre capacidad instalada y generación estimada, con especial atención a la diferencia entre asociación y causalidad.

Los prompts y las respuestas originales están conservados en la carpeta `evidencias_IA/`.

El análisis crítico y las decisiones tomadas se documentan en el notebook académico de la Tarea 4.

## 11. Limitaciones del análisis

- Algunos registros pueden presentar valores faltantes.
- Existen diferencias importantes en el tamaño de las centrales y valores extremos.
- La generación eléctrica incluida en la variable principal es estimada y no necesariamente corresponde a producción real medida.
- Los resultados globales pueden ocultar diferencias entre países, tecnologías y condiciones operativas.
- Las correlaciones y diferencias estadísticas encontradas no constituyen evidencia de causalidad.
- La prueba t de Welch supone independencia de las observaciones, una condición que debe considerarse al interpretar los resultados.

Por estas razones, el dashboard es una herramienta de exploración y comunicación de resultados y no debe utilizarse como único fundamento para decisiones de inversión energética.

## 12. Referencia de los datos

World Resources Institute (WRI). (s. f.). *Global Power Plant Database*.

Repositorio público del conjunto de datos:

https://github.com/wri/global-power-plant-database

## 13. Autor

**Saady Alberto García Galvis**

Universidad Nacional Abierta y a Distancia — UNAD

Ingeniería de Sistemas

Especialización en Ciencia de Datos y Analítica

Asignatura: Programación para el Análisis de Datos

Grupo 15 — 2026
