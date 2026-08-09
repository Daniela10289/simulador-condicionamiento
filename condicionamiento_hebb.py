import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Simulador de Condicionamiento - Regla de Hebb", layout="wide")
st.title("Simulador de Condicionamiento Clasico - Regla de Hebb")
st.write("Este modelo simula como se fortalece y se debilita la asociacion entre un "
         "estimulo condicionado (EC, campana) y un estimulo incondicionado (EI, comida), "
         "usando la regla de aprendizaje de Hebb con decaimiento (olvido).")

st.sidebar.header("Parametros del modelo")
eta = st.sidebar.slider("Tasa de aprendizaje (eta)", 0.01, 0.5, 0.15, 0.01)
decay = st.sidebar.slider("Tasa de olvido (decay)", 0.0, 0.3, 0.05, 0.01)
n_adquisicion = st.sidebar.slider("Ensayos de adquisicion", 5, 50, 15, 1)
n_extincion = st.sidebar.slider("Ensayos de extincion", 5, 50, 15, 1)

if st.button("Correr simulacion"):

    w = 0.0
    pesos = []
    fases = []

    for t in range(n_adquisicion):
        CS = 1.0
        US = 1.0
        w += eta * CS * US - decay * w
        pesos.append(w)
        fases.append("Adquisicion")

    for t in range(n_extincion):
        CS = 1.0
        US = 0.0
        w += eta * CS * US - decay * w
        pesos.append(w)
        fases.append("Extincion")

    respuesta_final = w * 1.0

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(range(1, len(pesos) + 1), pesos, marker="o", markersize=3)
    ax.axvline(x=n_adquisicion + 0.5, color="red", linestyle="--", label="Inicio extincion")
    ax.set_title("Evolucion de la asociacion EC-EI (regla de Hebb)")
    ax.set_xlabel("Numero de ensayo")
    ax.set_ylabel("Peso sinaptico w (fuerza de la asociacion)")
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)

    st.subheader("Resultados numericos por ensayo")
    import pandas as pd
    df = pd.DataFrame({"ensayo": range(1, len(pesos)+1), "fase": fases, "peso_w": pesos})
    st.dataframe(df)

    st.subheader("Prueba final")
    st.write(f"Respuesta condicionada final ante la campana sola: **{respuesta_final:.3f}**")

else:
    st.info("Ajusta los parametros en el panel izquierdo y presiona 'Correr simulacion'.")
