import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind
from pathlib import Path

# 1. CONFIGURACION GENERAL

st.set_page_config(
    page_title="IBM HR Analytics",
    page_icon="📊",
    layout="wide"
)

sns.set_theme(style="whitegrid")

COLORES = {
    "Permanecieron": "#2E86AB",
    "Abandonaron": "#E76F51"
}

ETIQUETAS = {
    "No": "Permanecieron",
    "Yes": "Abandonaron"
}

ORDEN = ["Permanecieron", "Abandonaron"]

st.title("📊 Análisis de rotación laboral")

st.markdown("""
**IBM HR Analytics Employee Attrition & Performance**

Dashboard interactivo para apoyar la toma de
decisiones en la gestión de recursos humanos.

UNAD - Programación para el análisis de datos
""")

# 2. CARGA Y VALIDACION DEL DATASET

@st.cache_data
def cargar_datos():
    ruta = Path(__file__).parent / "dataset.csv"
    datos = pd.read_csv(ruta)

    columnas = [
        "Attrition",
        "Age",
        "MonthlyIncome",
        "TotalWorkingYears"
    ]

    faltantes = [
        columna for columna in columnas
        if columna not in datos.columns
    ]

    if faltantes:
        raise ValueError(
            f"Columnas faltantes: {faltantes}"
        )

    return datos


try:
    df = cargar_datos()

except Exception as error:
    st.error(f"Error al cargar el dataset: {error}")
    st.stop()

if df.empty:
    st.error("El dataset no contiene registros.")
    st.stop()

# 3. FILTROS INTERACTIVOS

edad_min = int(df["Age"].min())
edad_max = int(df["Age"].max())

def restablecer_filtros():
    st.session_state["rotacion"] = "Todos"
    st.session_state["edad"] = (
        edad_min,
        edad_max
    )

st.sidebar.header("Filtros del dashboard")

opciones = {
    "Todos": None,
    "Permanecieron": "No",
    "Abandonaron": "Yes"
}

rotacion = st.sidebar.selectbox(
    "Estado de rotación laboral",
    list(opciones.keys()),
    key="rotacion"
)

rango_edad = st.sidebar.slider(
    "Rango de edad",
    min_value=edad_min,
    max_value=edad_max,
    value=(edad_min, edad_max),
    key="edad"
)

st.sidebar.button(
    "Restablecer filtros",
    on_click=restablecer_filtros
)

df_filtrado = df[
    df["Age"].between(
        rango_edad[0],
        rango_edad[1]
    )
].copy()

if opciones[rotacion] is not None:
    df_filtrado = df_filtrado[
        df_filtrado["Attrition"] == opciones[rotacion]
    ].copy()

df_filtrado["Estado laboral"] = (
    df_filtrado["Attrition"].map(ETIQUETAS)
)

st.sidebar.info(
    f"Registros seleccionados: {len(df_filtrado)}"
)

# 4. EXPLORACION DE DATOS

st.header("1. Exploración de datos")

if df_filtrado.empty:

    st.warning(
        "No existen registros para los filtros "
        "seleccionados. Modifique los filtros."
    )

else:

    porcentaje_rotacion = (
        df_filtrado["Attrition"].eq("Yes").mean()
        * 100
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total de empleados",
        len(df_filtrado)
    )

    col2.metric(
        "Edad promedio",
        f'{df_filtrado["Age"].mean():.2f} años'
    )

    col3.metric(
        "Ingreso mensual promedio",
        f'{df_filtrado["MonthlyIncome"].mean():,.2f}'
    )

    col4, col5 = st.columns(2)

    desviacion = df_filtrado["MonthlyIncome"].std()

    col4.metric(
        "Desviación estándar del ingreso",
        f"{desviacion:,.2f}"
        if pd.notna(desviacion)
        else "No disponible"
    )

    col5.metric(
        "Porcentaje de rotación en la selección",
        f"{porcentaje_rotacion:.2f}%"
    )

    st.caption(
        "El porcentaje corresponde únicamente a "
        "los registros seleccionados. Los ingresos "
        "se expresan en las unidades monetarias "
        "originales del dataset."
    )

    st.subheader("Resumen estadístico")

    resumen = df_filtrado[
        ["Age", "MonthlyIncome"]
    ].agg(["mean", "std", "count"]).T

    resumen.columns = [
        "Media",
        "Desviación estándar",
        "Cantidad"
    ]

    resumen.index = [
        "Edad",
        "Ingreso mensual"
    ]

    st.dataframe(resumen.round(2))

    st.subheader("Tabla de empleados seleccionados")

    st.dataframe(
        df_filtrado,
        hide_index=True
    )

# 5. VISUALIZACIONES INTERACTIVAS

st.header("2. Visualizaciones")

def mostrar_grafico(fig):
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


def grafico_barras(datos, titulo, ylabel):

    fig, ax = plt.subplots(figsize=(7, 5))

    barras = ax.bar(
        datos.index,
        datos.values,
        color=[
            COLORES[categoria]
            for categoria in datos.index
        ]
    )

    ax.bar_label(
        barras,
        fmt="%.2f" if ylabel == "Ingreso mensual"
        else "%.0f",
        padding=3
    )

    ax.set_ylim(
        0,
        max(datos.values) * 1.15
    )

    ax.set_ylabel(ylabel)
    ax.set_xlabel("Estado laboral")
    ax.set_title(titulo)

    mostrar_grafico(fig)


if df_filtrado.empty:

    st.info(
        "Seleccione otros filtros para visualizar "
        "los gráficos."
    )

else:

    conteo = (
        df_filtrado["Estado laboral"]
        .value_counts()
        .reindex(ORDEN, fill_value=0)
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Distribución de empleados")

        grafico_barras(
            conteo,
            "Cantidad de empleados por grupo",
            "Cantidad de empleados"
        )

    with col2:

        st.subheader("Proporción de rotación laboral")

        conteo_pie = conteo[conteo > 0]

        fig, ax = plt.subplots(figsize=(7, 5))

        ax.pie(
            conteo_pie.values,
            labels=conteo_pie.index,
            autopct="%1.1f%%",
            colors=[
                COLORES[categoria]
                for categoria in conteo_pie.index
            ],
            startangle=90
        )

        ax.axis("equal")

        mostrar_grafico(fig)

    col3, col4 = st.columns(2)

    with col3:

        st.subheader("Ingresos según estado laboral")

        fig, ax = plt.subplots(figsize=(7, 5))

        sns.boxplot(
            data=df_filtrado,
            x="Estado laboral",
            y="MonthlyIncome",
            hue="Estado laboral",
            order=ORDEN,
            palette=COLORES,
            legend=False,
            ax=ax
        )

        ax.set_xlabel("Estado laboral")
        ax.set_ylabel("Ingreso mensual")

        mostrar_grafico(fig)

    with col4:

        st.subheader("Experiencia laboral e ingresos")

        fig, ax = plt.subplots(figsize=(7, 5))

        sns.scatterplot(
            data=df_filtrado,
            x="TotalWorkingYears",
            y="MonthlyIncome",
            hue="Estado laboral",
            palette=COLORES,
            alpha=0.65,
            ax=ax
        )

        ax.set_xlabel("Años de experiencia laboral")
        ax.set_ylabel("Ingreso mensual")
        ax.legend(title="Estado laboral")

        mostrar_grafico(fig)

# 6. VALIDACION ESTADISTICA

@st.cache_data
def calcular_estadisticas(datos):

    permanecieron = datos.loc[
        datos["Attrition"] == "No",
        "MonthlyIncome"
    ].dropna()

    abandonaron = datos.loc[
        datos["Attrition"] == "Yes",
        "MonthlyIncome"
    ].dropna()

    estadistico_t, valor_p = ttest_ind(
        permanecieron,
        abandonaron,
        equal_var=False
    )

    correlacion = datos[
        "TotalWorkingYears"
    ].corr(datos["MonthlyIncome"])

    return (
        permanecieron.mean(),
        abandonaron.mean(),
        estadistico_t,
        valor_p,
        correlacion
    )


(
    media_permanecieron,
    media_abandonaron,
    estadistico_t,
    valor_p,
    correlacion
) = calcular_estadisticas(df)

diferencia = (
    media_permanecieron - media_abandonaron
)

st.header("3. Validación estadística")

st.info("""
La prueba estadística conserva los resultados
originales de la Tarea 3 utilizando todos los
registros, independientemente de los filtros.
""")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Ingreso promedio: permanecieron",
    f"{media_permanecieron:,.2f}"
)

col2.metric(
    "Ingreso promedio: abandonaron",
    f"{media_abandonaron:,.2f}"
)

col3.metric(
    "Diferencia de ingresos",
    f"{diferencia:,.2f}"
)

st.subheader("Comparación de ingresos entre empleados")

# Los resultados de Welch se calculan internamente.
# No se muestran el estadístico t ni el valor p.
if pd.isna(valor_p):
    st.warning("No fue posible completar la comparación de ingresos.")

elif valor_p < 0.05:
    if diferencia > 0:
        mensaje = (
            "Los empleados que permanecieron en la empresa "
            "registraron ingresos promedio superiores a los "
            "empleados que abandonaron la organización."
        )
    else:
        mensaje = (
            "Los empleados que abandonaron la empresa "
            "registraron ingresos promedio superiores a los "
            "empleados que permanecieron en la organización."
        )

    st.success(
        mensaje + "\n\n"
        "El análisis indica que esta diferencia difícilmente "
        "se explica solo por el azar. Sin embargo, esto no "
        "demuestra que los ingresos sean la causa directa "
        "de la rotación laboral."
    )

else:
    st.info(
        "Los datos no aportan evidencia suficiente para "
        "confirmar una diferencia entre los ingresos promedio "
        "de ambos grupos."
    )

st.subheader("Correlación entre experiencia e ingresos")

st.metric(
    "Correlación de Pearson",
    f"{correlacion:.3f}"
)

st.write("""
Se observa una asociación positiva fuerte entre
la experiencia laboral y los ingresos mensuales.
En general, los empleados con mayor experiencia
tienden a registrar ingresos más elevados.

Esta relación no demuestra causalidad.
""")

# 7. NARRATIVA ANALITICA

st.header("4. Hallazgos y recomendaciones")

st.caption(
    "Resultados generales del análisis original "
    "de la Tarea 3."
)

st.markdown("""
### ¿Qué analicé?

Se analizaron los registros de 1.470 empleados
del conjunto de datos IBM HR Analytics Employee
Attrition & Performance, compuesto por 35
variables personales y laborales. El propósito
fue identificar diferencias entre los empleados
que permanecieron en la organización y aquellos
que abandonaron la empresa, considerando la
edad, los ingresos mensuales y la experiencia.

### ¿Qué encontré?

El 83,88 % de los empleados permaneció en la
empresa, mientras que el 16,12 % la abandonó.
Los empleados que permanecieron registraron
un ingreso mensual promedio de 6.832,74,
frente a 4.787,09 de quienes abandonaron
la organización.

La diferencia promedio fue de 2.045,65.
El gráfico de dispersión muestra que los empleados
con mayor experiencia laboral tienden a registrar
ingresos mensuales más elevados. La correlación
positiva de 0,773 indica una relación fuerte entre
ambas variables.

Sin embargo, esto no demuestra que la experiencia
sea la causa directa de los mayores ingresos,
ya que también pueden intervenir factores como
el cargo y las responsabilidades laborales.

Se recomienda revisar las escalas salariales y
las oportunidades de crecimiento profesional.
Los datos analizados son ficticios, por lo que
los resultados no deben generalizarse directamente
a empresas reales.

### ¿Qué significa?

Los resultados muestran que existen diferencias
económicas entre ambos grupos de empleados.
La remuneración representa un aspecto relevante
para investigar dentro de las estrategias de
retención laboral.

La relación entre experiencia e ingresos indica
que los trabajadores con mayor experiencia
tienden a registrar ingresos superiores.

Sin embargo, estas asociaciones no demuestran
que los ingresos o la experiencia sean causas
directas de la rotación laboral. También pueden
intervenir las oportunidades de crecimiento,
la satisfacción y las condiciones de trabajo.

### ¿Qué se recomendaría?

Se recomienda revisar las políticas de
remuneración, evaluar las oportunidades de
ascenso y fortalecer los programas de bienestar.

También sería conveniente realizar encuestas
de satisfacción y entrevistas de retiro para
comprender mejor las razones de salida.

La gerencia debería utilizar estos resultados
como punto de partida para investigar posibles
mejoras en la retención del personal, evitando
tomar decisiones basadas exclusivamente en
una variable.

El conjunto de datos es ficticio, por lo que
los resultados no deben generalizarse
automáticamente a empresas reales.
""")

# 8. EVIDENCIAS VISUALES DE LOS HALLAZGOS

st.subheader("Evidencias visuales del análisis general")

col1, col2 = st.columns(2)

with col1:

    st.markdown(
        "**Empleados que permanecieron o salieron**"
    )

    conteo_general = (
        df["Attrition"]
        .map(ETIQUETAS)
        .value_counts()
        .reindex(ORDEN, fill_value=0)
    )

    grafico_barras(
        conteo_general,
        "Distribución general de empleados",
        "Cantidad de empleados"
    )

with col2:

    st.markdown(
        "**Ingreso mensual promedio por grupo**"
    )

    ingresos = (
        df.groupby("Attrition")["MonthlyIncome"]
        .mean()
    )

    ingresos.index = ingresos.index.map(ETIQUETAS)
    ingresos = ingresos.reindex(ORDEN)

    grafico_barras(
        ingresos,
        "Comparación de ingresos promedio",
        "Ingreso mensual"
    )

# 9. PIE DE PAGINA

st.divider()

st.caption("""
Universidad Nacional Abierta y a Distancia - UNAD

Curso: Programación para el análisis de datos

Tarea 4 - Comunicación de resultados mediante
dashboard interactivo | 2026
""")