# Dashboard interactivo de rotación laboral – IBM HR Analytics

## Descripción del proyecto

Este proyecto corresponde a la Tarea 4: Comunicación de resultados mediante dashboard interactivo, del curso Programación para el análisis de datos de la Universidad Nacional Abierta y a Distancia (UNAD).

El dashboard fue desarrollado en Python mediante Streamlit, utilizando el conjunto de datos IBM HR Analytics Employee Attrition & Performance, compuesto por 1.470 registros de empleados y 35 variables personales y laborales.

El propósito es comunicar los resultados del análisis exploratorio realizado en la Tarea 3 mediante visualizaciones interactivas, filtros dinámicos, indicadores estadísticos y recomendaciones dirigidas a gerentes de recursos humanos.

## Funcionalidades

- Filtro por estado de rotación laboral.
- Filtro por rango de edad.
- Indicadores estadísticos dinámicos.
- Tabla interactiva de registros.
- Gráficos de distribución y comparación.
- Prueba t de Welch.
- Análisis de correlación de Pearson.
- Hallazgos y recomendaciones gerenciales.

## Principales hallazgos

1. El 83,88 % de los empleados permaneció en la empresa y el 16,12 % la abandonó.
2. La edad promedio de los empleados fue de 36,92 años.
3. Los empleados que permanecieron registraron un ingreso mensual promedio de 6.832,74, frente a 4.787,09 de quienes abandonaron la organización.
4. La prueba t de Welch identificó diferencias estadísticamente significativas entre los ingresos de ambos grupos.
5. La correlación entre la experiencia laboral y los ingresos mensuales fue de 0,773, indicando una relación positiva fuerte, sin demostrar causalidad.

## Tecnologías utilizadas

- Python
- Streamlit
- Pandas
- Matplotlib
- Seaborn
- SciPy

## Archivos del proyecto

- app.py: código principal del dashboard.
- dataset.csv: conjunto de datos utilizado.
- requirements.txt: dependencias necesarias.
- README.md: documentación del proyecto.
- Dashboard_Publicado.png: captura del dashboard publicado.

## Instalación y ejecución local

Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

Ejecutar el dashboard:

```bash
python -m streamlit run app.py
```

Abrir en el navegador:

http://localhost:8501

## Dashboard publicado

[Acceder al dashboard interactivo](https://tarea4-dashboard-ibm-hr-analytics.streamlit.app/)

## Repositorio de GitHub

https://github.com/haiderverdesia-cmd/Tarea4-Dashboard-IBM-HR-Analytics

## Captura del dashboard

![Dashboard publicado](Dashboard_Publicado.png)

## Limitaciones

El conjunto de datos contiene información ficticia. Los resultados tienen fines académicos y no deben generalizarse directamente a organizaciones reales. Las asociaciones estadísticas identificadas no demuestran relaciones de causa y efecto.

## Uso de inteligencia artificial

Se utilizó ChatGPT como herramienta de apoyo para la generación inicial del código, la revisión de buenas prácticas de programación y la adaptación de la narrativa analítica. Las respuestas fueron revisadas y ajustadas antes de su incorporación al proyecto.

## Información académica

- Estudiante: Haider Andrés Verdesia Fuentes.
- Curso: Programación para el análisis de datos.
- Código del curso: 203008069.
- Actividad: Tarea 4 – Comunicación de resultados mediante dashboard interactivo.
- Universidad: Universidad Nacional Abierta y a Distancia (UNAD).
- Fecha: 30 de noviembre de 2026.
