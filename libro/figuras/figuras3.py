"""Figuras calculadas a partir de ecuaciones con parámetros ilustrativos (no son datos medidos).
Ejecutar desde libro/figuras."""
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

def save(fig, n):
    fig.savefig(f"../images/{n}.png", dpi=150, bbox_inches="tight"); plt.close(fig); print("ok", n)

R = 8.314
# 1. Cinética: temperatura y afinidad
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.2))
T = np.linspace(0, 35, 200)
for Ea, c in [(30, "#d8a066"), (60, "#c4663a"), (90, "#7b2d1e")]:
    a.plot(T, np.exp(-Ea*1000/R*(1/(T+273.15)-1/298.15)), color=c, lw=2, label=f"Ea = {Ea} kJ/mol")
a.set_yscale("log"); a.set_xlabel("Temperatura (°C)"); a.set_ylabel("k(T) / k(25 °C)"); a.legend(); a.grid(alpha=.3); a.set_title("Arrhenius")
W = np.logspace(-6, 0, 300)  # saturación Q/K
b.plot(W, 1-W, color="#2b6ca3", lw=2)
b.set_xscale("log"); b.set_xlabel("Cociente de saturación Q/K"); b.set_ylabel("f(ΔG) = 1 − Q/K")
b.axvspan(.3, 1, color="#b5432f", alpha=.12); b.text(.45, .85, "cerca del\nequilibrio", fontsize=9, ha="center"); b.grid(alpha=.3); b.set_title("Efecto de la saturación (forma TST simple)")
save(fig, "cinetica")

# 2. Evolución del espesor: dh/dt = P0 exp(-h/h*) - E
P0, hs = 0.1, 0.5  # mm/año, m
fig, ax = plt.subplots(figsize=(8, 4.6))
dt = 100.0; t = np.arange(0, 100000+dt, dt)
for E, c in [(0.01, "#7b2d1e"), (0.03, "#c4663a"), (0.07, "#d8a066"), (0.12, "#2b6ca3")]:
    h = np.zeros_like(t); h[0] = 0.8
    for i in range(1, len(t)):
        h[i] = max(h[i-1] + dt*(P0*np.exp(-h[i-1]/hs) - E)/1000.0, 0)
    ax.plot(t/1000, h, color=c, lw=2, label=f"E = {E} mm/año")
ax.set_xlabel("Tiempo (miles de años)"); ax.set_ylabel("Espesor de suelo h (m)"); ax.legend(); ax.grid(alpha=.3)
ax.set_title("P0 = 0,1 mm/año; h* = 0,5 m; h inicial = 0,8 m", fontsize=10)
save(fig, "evolucion_espesor")

# 3. Saturación del CIA y respuesta de tau para una pérdida progresiva
f = np.linspace(0, 1, 200)  # fracción perdida de plagioclasa
# composición molar ilustrativa (Al, Ca, Na, K) de un granitoide
Al, Ca, Na, K = .165, .09, .058, .018
cia = 100*Al/(Al + Ca*(1-f) + Na*(1-f) + K*(1-.5*f**2))
fig, ax = plt.subplots(figsize=(7.5, 4.5))
ax.plot(f*100, cia, color="#7b2d1e", lw=2, label="CIA")
ax.plot(f*100, f*100, color="#2b6ca3", lw=2, ls="--", label="−τ de Ca y Na (%)")
ax.set_xlabel("Ca y Na perdidos (%)"); ax.set_ylabel("Valor"); ax.set_ylim(0, 105); ax.legend(); ax.grid(alpha=.3)
save(fig, "cia_vs_tau")
