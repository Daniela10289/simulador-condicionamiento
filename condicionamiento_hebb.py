import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

# --------- 1. Parámetros del modelo ---------
eta = 0.15        # tasa de aprendizaje: qué tan rápido se fortalece la asociación
decay = 0.05      # tasa de olvido: qué tan rápido se debilita si no se refuerza
w = 0.0           # peso sináptico inicial = 0 (sin asociación aprendida)

n_adquisicion = 15   # número de ensayos donde EC y EI aparecen juntos
n_extincion = 15      # número de ensayos donde solo aparece EC (sin EI)

pesos = []   # aquí guardamos la evolución del peso (la "fuerza de la asociación")
fases = []

# --------- 2. Fase de ADQUISICIÓN: campana + comida juntas ---------
for t in range(n_adquisicion):
    CS = 1.0   # estímulo condicionado (campana) presente
    US = 1.0   # estímulo incondicionado (comida) presente
    # Regla de Hebb con decaimiento: fortalece la conexión si EC y EI ocurren juntos
    w += eta * CS * US - decay * w
    pesos.append(w)
    fases.append("Adquisición")

# --------- 3. Fase de EXTINCIÓN: solo campana, sin comida ---------
for t in range(n_extincion):
    CS = 1.0
    US = 0.0   # ya no llega comida
    w += eta * CS * US - decay * w
    pesos.append(w)
    fases.append("Extinción")

# --------- 4. Resultados numéricos ---------
for i, (p, f) in enumerate(zip(pesos, fases), start=1):
    print(f"Ensayo {i:2d} [{f:12s}] peso w = {p:.3f}")

# --------- 5. Prueba final: presentar solo la campana ---------
respuesta_final = w * 1.0
print(f"\nRespuesta condicionada final ante la campana sola: {respuesta_final:.3f}")

# --------- 6. Gráfica de la curva de aprendizaje ---------
plt.figure(figsize=(8, 5))
plt.plot(range(1, len(pesos) + 1), pesos, marker='o', markersize=3)
plt.axvline(x=n_adquisicion + 0.5, color='red', linestyle='--', label='Inicio extinción')
plt.title("Evolución de la asociación EC-EI (regla de Hebb)")
plt.xlabel("Número de ensayo")
plt.ylabel("Peso sináptico w (fuerza de la asociación)")
plt.legend()
plt.grid(True)
plt.show()
