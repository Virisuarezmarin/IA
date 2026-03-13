import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# -----------------------------
# CONFIGURACIÓN DE PÁGINA
# -----------------------------
st.set_page_config(
    page_title="Neurología Digital y Ética de la IA",
    layout="wide",
)

# -----------------------------
# TÍTULO PRINCIPAL
# -----------------------------
st.title("El Algoritmo del Olvido y el Paso del Tiempo")
st.subheader("Cómo la IA y la Ética Redefinen la Neurología")

st.markdown("""
### Propósito del Dashboard

Este dashboard presenta una exploración interactiva de la convergencia entre **Inteligencia Artificial, neurociencia y ética** en el diagnóstico temprano de enfermedades neurodegenerativas como **Alzheimer y Parkinson**.

A partir de investigaciones científicas recientes, se muestran:

- Cómo el **machine learning** permite detectar patrones neurológicos antes de los síntomas.
- El papel de **biomarcadores digitales**, como la marcha.
- El uso de **wearables y sensores** para monitoreo continuo.
- Los **desafíos éticos** relacionados con privacidad mental, sesgos algorítmicos y gobernanza de datos.

El objetivo es ofrecer una **visualización accesible de evidencia científica** y promover una reflexión sobre la **neurología digital responsable**.
""")

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.header("Filtros del Dashboard")

tema = st.sidebar.selectbox(
    "Selecciona un área de análisis",
    [
        "Panorama general",
        "Diagnóstico de Alzheimer",
        "Detección de Parkinson",
        "Neuroética y Gobernanza"
    ]
)

metodo = st.sidebar.multiselect(
    "Tecnologías utilizadas",
    [
        "Machine Learning",
        "Redes Neuronales (CNN)",
        "Máquinas de Soporte Vectorial",
        "Wearables",
        "Análisis de Marcha"
    ],
    default=["Machine Learning"]
)

# -----------------------------
# DATOS SIMULADOS PARA VISUALIZACIONES
# -----------------------------

np.random.seed(42)

data_alzheimer = pd.DataFrame({
    "Modelo": ["CNN MRI", "CNN + SMOTE", "Random Forest", "Logistic Regression"],
    "Precisión": [92, 98.67, 88, 82]
})

data_parkinson = pd.DataFrame({
    "Variable de marcha": [
        "Velocidad del paso",
        "Longitud del paso",
        "Variabilidad longitud",
        "Ancho del paso",
        "Variabilidad ancho"
    ],
    "Importancia": [0.82, 0.91, 0.77, 0.69, 0.74]
})

data_wearables = pd.DataFrame({
    "Estado": ["On (medicación efectiva)", "Off (medicación inefectiva)"],
    "Detecciones IA": [73, 27]
})

# -----------------------------
# VISUALIZACIONES
# -----------------------------

st.header("Visualización de Evidencia Científica")

if tema == "Panorama general":

    st.markdown("""
    La investigación reciente muestra una **convergencia entre neurociencia y aprendizaje automático** para mejorar el diagnóstico temprano de enfermedades neurodegenerativas.
    """)

    df = pd.DataFrame({
        "Área": ["Diagnóstico por imagen", "Análisis de marcha", "Wearables", "Ética y gobernanza"],
        "Impacto estimado": [90, 85, 80, 75]
    })

    fig = px.bar(
        df,
        x="Área",
        y="Impacto estimado",
        title="Áreas de impacto de la IA en neurología clínica"
    )

    st.plotly_chart(fig, use_container_width=True)


# -----------------------------

elif tema == "Diagnóstico de Alzheimer":

    st.subheader("Precisión de modelos de IA para diagnóstico temprano")

    fig = px.bar(
        data_alzheimer,
        x="Modelo",
        y="Precisión",
        title="Precisión de modelos de deep learning en diagnóstico de Alzheimer"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    Investigaciones como **Javid & Feghhi (2021)** demuestran que redes neuronales convolucionales aplicadas a resonancias magnéticas pueden alcanzar **precisiones cercanas al 98.67%** en diagnóstico temprano.
    """)

# -----------------------------

elif tema == "Detección de Parkinson":

    st.subheader("Variables de marcha relevantes para detectar Parkinson")

    fig = px.bar(
        data_parkinson,
        x="Variable de marcha",
        y="Importancia",
        title="Importancia de parámetros de marcha en detección temprana"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    El estudio de **Rehman et al. (2019)** identificó cinco variables clave de la marcha capaces de clasificar Parkinson temprano mediante modelos SVM.
    """)

# -----------------------------

elif tema == "Neuroética y Gobernanza":

    st.subheader("Uso de wearables para monitoreo de pacientes")

    fig = px.pie(
        data_wearables,
        values="Detecciones IA",
        names="Estado",
        title="Detección automática del estado On/Off en Parkinson"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    Los sensores portátiles permiten monitoreo continuo de pacientes, pero también plantean **desafíos éticos relacionados con privacidad mental y datos neurológicos**.
    """)

# -----------------------------
# ARTÍCULOS CIENTÍFICOS
# -----------------------------

st.header("Explorar artículos científicos")

articulos = {
    "Selecting Clinically Relevant Gait Characteristics for Classification of Early Parkinson’s Disease": 
    "Este estudio utiliza machine learning para identificar las características de la marcha más relevantes para clasificar Parkinson temprano. Con solo cinco variables logra alta precisión diagnóstica.",

    "A supervised machine learning approach to detect the On/Off state in Parkinson's disease":
    "Propone un modelo de machine learning supervisado que utiliza señales de acelerómetros en la rodilla para detectar automáticamente cuándo la medicación está funcionando.",

    "Neuroethics and AI ethics: a proposal for collaboration":
    "Argumenta que la convergencia entre IA y neurociencia requiere colaboración entre neuroética y ética de la IA para abordar cuestiones de privacidad, autonomía y sesgos.",

    "Predictive power of gait and gait-related cognitive measures in mild cognitive impairment":
    "Estudio que combina análisis de marcha y pruebas cognitivas para predecir la progresión de deterioro cognitivo leve a Alzheimer.",

    "Early diagnosis of Alzheimer's disease from MRI images with deep learning":
    "Modelo basado en redes neuronales convolucionales que analiza resonancias magnéticas para detectar Alzheimer en etapas tempranas."
}

titulo = st.selectbox("Selecciona un artículo", list(articulos.keys()))

st.info(articulos[titulo])

# -----------------------------
# CONCLUSIONES
# -----------------------------

st.header("Conclusiones")

st.markdown("""
La convergencia entre **Inteligencia Artificial y neurociencia** está redefiniendo el diagnóstico de enfermedades neurodegenerativas.

Los avances más prometedores incluyen:

- Diagnóstico temprano mediante **deep learning aplicado a neuroimágenes**.
- Uso de **biomarcadores digitales como la marcha**.
- Monitoreo continuo con **sensores portátiles**.
- Integración de **principios éticos y neurorights** en el desarrollo tecnológico.

El verdadero reto no es solo mejorar la precisión de los algoritmos, sino garantizar que estas tecnologías se integren en un sistema de salud que respete **la privacidad, la equidad y la dignidad humana**.

Mientras las máquinas aprenden a interpretar nuestro cerebro, la sociedad debe asegurar que el progreso tecnológico vaya acompañado de **responsabilidad ética y gobernanza transparente**.
""")

st.caption("Dashboard de divulgación científica sobre IA, neurología y ética.")
