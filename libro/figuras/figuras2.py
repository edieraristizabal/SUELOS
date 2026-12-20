"""Figuras originales adicionales (catena, volcánicos, lateritas). Esquemas, no datos medidos,
salvo que se indique. Ejecutar desde libro/figuras."""
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

def save(fig, n):
    fig.savefig(f"../images/{n}.png", dpi=150, bbox_inches="tight"); plt.close(fig); print("ok", n)

# 1. Arquetipos de catena (según el concepto de Sommer y Schlichting, 1997)
x = np.linspace(0, 1, 200)
fig, axs = plt.subplots(1, 3, figsize=(11, 3.4), sharey=True)
curvas = [("Transformación", np.zeros_like(x), "sin ganancias ni pérdidas netas"),
          ("Lixiviación", -0.7*np.exp(-((x-.25)/.3)**2), "pérdidas en parte; sin ganancias"),
          ("Acumulación", 0.7*np.exp(-((x-.82)/.2)**2), "ganancias en parte; sin pérdidas")]
for ax, (t, y, s) in zip(axs, curvas):
    ax.axhline(0, color="gray", lw=.8, ls="--"); ax.plot(x, y, color="#b5432f", lw=2.2)
    ax.fill_between(x, 0, y, alpha=.25, color="#b5432f")
    ax.set_title(f"{t}\n{s}", fontsize=10); ax.set_xticks([0, .5, 1], ["cima", "ladera", "fondo"]); ax.set_ylim(-1, 1)
axs[0].set_ylabel("Balance del componente (τ)")
save(fig, "catena_arquetipos")

# 2. Modelo de nueve unidades (Dalrymple et al., 1968), esquema
xs = [0, 1.2, 2.2, 3.0, 3.35, 4.7, 5.8, 7.0, 7.7, 8.3, 9.6]
ys = [6.0, 5.9, 5.5, 4.8, 3.5, 1.9, 1.15, .95, .75, .2, .2]
fig, ax = plt.subplots(figsize=(11, 4.6))
ax.plot(xs, ys, color="#3d2b1f", lw=2.5); ax.fill_between(xs, -0.3, ys, color="#d8c3a5", alpha=.6)
lab = [(.6, 6.0, "1"), (1.7, 5.75, "2"), (2.6, 5.2, "3"), (3.2, 4.2, "4"), (4.0, 2.75, "5"),
       (5.6, 1.3, "6"), (7.0, .97, "7"), (8.0, .5, "8"), (9.0, .2, "9")]
for a, b, n in lab:
    ax.annotate(n, (a, b), xytext=(0, 14), textcoords="offset points", ha="center", weight="bold", fontsize=12)
txt = ("1 interfluvio: procesos verticales\n2 vertiente de infiltración: eluviación lateral\n3 convexidad: reptación\n"
       "4 escarpe: caídas y deslizamientos\n5 pendiente de transporte\n6 pie coluvial: depósito\n"
       "7 llanura aluvial\n8 margen del cauce\n9 lecho")
ax.text(5.6, 6.3, txt, fontsize=9, va="top"); ax.axis("off"); ax.set_ylim(-.3, 6.8)
save(fig, "nueve_unidades")

# 3. Crecimiento por agradación frente a profundización
fig, axs = plt.subplots(1, 3, figsize=(10, 4.6))
def col(ax, capas, t):
    y = 0
    for h, c, l in capas:
        ax.add_patch(plt.Rectangle((0, -y-h), 1, h, fc=c, ec="k", lw=.6)); ax.text(1.05, -y-h/2, l, va="center", fontsize=9); y += h
    ax.set_xlim(0, 2.1); ax.set_ylim(-10, 1.5); ax.axis("off"); ax.set_title(t, fontsize=10)
col(axs[0], [(2, "#4a3426", "A"), (3, "#b9855a", "Bw"), (5, "#d9c7ab", "tefra poco\nalterada")], "Profundización\n(un solo depósito)")
col(axs[1], [(1.5, "#4a3426", "A"), (1.5, "#b9855a", "Bw"), (1.2, "#5b4332", "Ab"), (2, "#a9744c", "Bwb"), (1, "#5b4332", "Ab2"), (2.8, "#9a6540", "Bwb2")],
    "Agradación lenta\n(tefras finas y frecuentes)")
col(axs[2], [(.8, "#6b5a4a", "A incipiente"), (4, "#cfc6b8", "tefra gruesa"), (1.5, "#4a3426", "Ab (sellado)"), (2, "#a9744c", "Bwb"), (1.7, "#d9c7ab", "C")],
    "Enterramiento\n(erupción mayor)")
save(fig, "agradacion_tefra")

# 4. Vías de formación en ceniza según pH/materia orgánica y sílice
from matplotlib.patches import FancyBboxPatch
fig, ax = plt.subplots(figsize=(10.5, 4.8)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 6)
def box(x, y, w, h, t, c):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05", fc=c, ec="#333")); ax.text(x+w/2, y+h/2, t, ha="center", va="center", fontsize=9)
def arr(a, b): ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color="#333"))
box(.1, 2.4, 1.9, 1.2, "Vidrio y\nminerales\nvolcánicos", "#e3e6ea")
box(3.0, 4.4, 2.7, 1.2, "pH < 5, mucho humus:\nel Al queda complejado", "#fff")
box(3.0, 2.4, 2.7, 1.2, "pH 5–7, H₄SiO₄ baja,\nlavado intenso", "#fff")
box(3.0, .4, 2.7, 1.2, "H₄SiO₄ alta, drenaje\nlento o estación seca", "#fff")
box(6.9, 4.4, 2.9, 1.2, "Complejos Al/Fe–humus\n(Andosol no alofánico)", "#e8dccb")
box(6.9, 2.4, 2.9, 1.2, "Alófana, imogolita,\nferrihidrita\n(Andosol alofánico)", "#f3e3d3")
box(6.9, .4, 2.9, 1.2, "Halloysita\n(y sílice opalina)", "#e5ecf6")
for y in (5.0, 3.0, 1.0): arr((2.05, 3.0), (2.95, y)); arr((5.75, y), (6.85, y))
save(fig, "vias_ceniza")

# 5. Perfil ferruginoso y nivel freático
fig, ax = plt.subplots(figsize=(10, 4.8)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 8)
for y0, h, c, l in [(6.6, .9, "#7b2d1e", "Coraza"), (5.0, 1.6, "#c4663a", "Zona moteada"), (2.8, 2.2, "#e8dcc8", "Zona pálida"), (1.0, 1.8, "#d8a066", "Saprolito"), (0, 1.0, "#9aa1ac", "Roca")]:
    ax.add_patch(plt.Rectangle((1.6, y0), 3.2, h, fc=c, ec="k", lw=.6)); ax.text(3.2, y0+h/2, l, ha="center", va="center", fontsize=10)
for y, t in [(5.8, "nivel freático, estación húmeda"), (3.3, "nivel freático, estación seca")]:
    ax.plot([1.3, 5.2], [y, y], color="#1f5f99", ls="--"); ax.text(5.3, y, t, va="center", fontsize=9, color="#1f5f99")
ax.annotate("", (1.0, 6.0), (1.0, 3.3), arrowprops=dict(arrowstyle="<->", color="#1f5f99")); ax.text(.85, 4.6, "franja de fluctuación", rotation=90, va="center", ha="right", fontsize=9)
ax.text(5.3, 4.6, "Saturado: Fe³⁺ → Fe²⁺ (móvil)\nDrenado: Fe²⁺ → Fe³⁺ (precipita en poros\ny sobre óxidos previos)", fontsize=10, va="center")
save(fig, "fe_freatico")

# 6. Tasas de avance y tiempo necesario (cálculo con 4–40 m/Ma, Nahon 2003)
h = np.linspace(1, 100, 200)
fig, ax = plt.subplots(figsize=(7.5, 4.5))
for v, c in [(4, "#7b2d1e"), (10, "#c4663a"), (40, "#d8a066")]:
    ax.plot(h, h/v, color=c, lw=2, label=f"{v} m/Ma")
ax.set_xlabel("Espesor del manto (m)"); ax.set_ylabel("Tiempo mínimo (millones de años)"); ax.legend(title="Avance del frente"); ax.grid(alpha=.3)
save(fig, "tiempo_laterita")
