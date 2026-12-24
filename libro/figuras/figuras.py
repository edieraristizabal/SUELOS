"""Genera todas las figuras del libro. Uso (desde libro/figuras): python figuras.py"""
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle, Circle

OUT = "../images/"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "savefig.dpi": 170,
                     "axes.spines.top": False, "axes.spines.right": False})
INK, GRIS = "#1f2933", "#6b7280"
ROCA, SAPR, RES, SOL, ORG = "#9aa3ad", "#d9a066", "#c4653a", "#8a5a3b", "#3f2e22"
AZ, VE, RO, AM, MO = "#2b6ca3", "#4a8a4f", "#b4452f", "#d9a31f", "#7a5ea8"


def save(fig, name):
    fig.savefig(OUT + name + ".png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def lienzo(w, h):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    return fig, ax


def caja(ax, x, y, w, h, text, fc="#eef2f6", ec=INK, fs=9, tc=INK, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.5",
                                fc=fc, ec=ec, lw=0.9))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc,
            fontweight="bold" if bold else "normal", linespacing=1.35)


def flecha(ax, x1, y1, x2, y2, text=None, fs=8, color=INK, tx=0, ty=0):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.1))
    if text:
        ax.text((x1 + x2) / 2 + tx, (y1 + y2) / 2 + ty, text, fontsize=fs, color=GRIS,
                ha="center", va="center", bbox=dict(fc="white", ec="none", pad=0.6))


def bloques(ax, rng, x0, x1, y0, y1, n, color, size):
    for _ in range(n):
        x, y = rng.uniform(x0 + size, x1 - size), rng.uniform(y0 + size * 1.2, y1 - size * 1.2)
        a = np.linspace(0, 2 * np.pi, 8, endpoint=False) + rng.uniform(0, 1)
        r = size * rng.uniform(0.6, 1.0, 8)
        ax.add_patch(Polygon(np.c_[x + r * np.cos(a), y + 1.3 * r * np.sin(a)], fc=color, ec=INK, lw=0.5))


def columna(ax, x0, x1, capas, rng):
    for y0, y1, fc, kind in capas:
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=fc, ec=INK, lw=0.8))
        if kind == "nucleos":
            bloques(ax, rng, x0, x1, y0, y1, 14, ROCA, 1.7)
        elif kind == "diaclasas":
            for x in np.linspace(x0 + 3, x1 - 3, 5):
                ax.plot([x, x + 2], [y0, y1], color=INK, lw=0.7)
            for y in np.linspace(y0 + 4, y1 - 3, 3):
                ax.plot([x0, x1], [y, y + 1.5], color=INK, lw=0.7)
        elif kind == "estructura":
            for y in np.arange(y0 + 2, y1 - 2, 3):
                ax.plot([x0 + 1, x1 - 1], [y, y + 2], color="#8c6035", lw=0.6, ls=(0, (6, 3)))
        elif kind == "puntos":
            ax.scatter(rng.uniform(x0 + 1, x1 - 1, 90), rng.uniform(y0 + 1, y1 - 1, 90), s=3, c=INK, alpha=0.45)


def perfil_regolito():
    fig, ax = lienzo(9, 6.6); rng = np.random.default_rng(1)
    capas = [(4, 26, ROCA, "diaclasas"), (26, 42, "#c2b4a3", "nucleos"), (42, 68, SAPR, "estructura"),
             (68, 84, RES, "puntos"), (84, 92, SOL, "puntos"), (92, 95, ORG, None)]
    columna(ax, 22, 50, capas, rng)
    for y, t in [(93.5, "O"), (88, "A"), (76, "B (suelo residual)"), (55, "C: saprolito"),
                 (34, "Roca parcialmente\nmeteorizada (saprock)"), (15, "Roca fresca fracturada")]:
        ax.plot([50, 54], [y, y], color=GRIS, lw=0.8)
        ax.text(55, y, t, va="center", fontsize=9.5)
    for x, y0, y1, t in [(18, 68, 95, "Solum /\nsuelo residual"), (12, 26, 95, "Regolito"),
                         (6, 4, 42, "Zona de frente\nde meteorización")]:
        ax.plot([x, x], [y0 + .5, y1 - .5], color=INK, lw=1.4)
        ax.text(x - 1.2, (y0 + y1) / 2, t, rotation=90, va="center", ha="right", fontsize=9)
    flecha(ax, 84, 90, 84, 12)
    ax.text(82, 51, "La alteración disminuye con la profundidad", rotation=90, ha="center", va="center", fontsize=9, color=GRIS)
    flecha(ax, 91, 12, 91, 90)
    ax.text(94, 51, "Arcilla, sesquióxidos y CIA aumentan hacia arriba", rotation=90, ha="center", va="center", fontsize=9, color=GRIS)
    save(fig, "perfil_regolito")


def insitu_transportado():
    fig, ax = lienzo(10, 4.6)
    x = np.linspace(2, 98, 300)
    top = np.interp(x, [2, 20, 45, 62, 75, 98], [88, 84, 55, 34, 27, 26])
    base = np.interp(x, [2, 20, 45, 62, 75, 98], [55, 58, 40, 10, 6, 6])
    ax.fill_between(x, 0, base, color=ROCA)
    ax.fill_between(x, base, top, color=SAPR)
    col = (x > 45) & (x < 74); al = x >= 72
    ax.fill_between(x[col], (top - 12)[col], top[col], color="#a9745a")
    ax.fill_between(x[al], (top - 14)[al], top[al], color="#e8d9a8")
    rng = np.random.default_rng(3)
    for xx in rng.uniform(47, 72, 30):
        ax.add_patch(Circle((xx, np.interp(xx, x, top) - rng.uniform(2, 10)), rng.uniform(.3, .9), fc=ROCA, ec=INK, lw=.4))
    ax.plot(x, top, color=VE, lw=2.5)
    for xx, yy, t in [(14, 72, "Suelo residual y saprolito\n(in situ)"), (20, 24, "Roca madre"),
                      (61, 66, "Depósito de vertiente\n(transportado por gravedad)"), (87, 46, "Aluvión\n(transportado por agua)")]:
        ax.text(xx, yy, t, ha="center", va="center", fontsize=9.5,
                bbox=dict(fc="white", ec=GRIS, boxstyle="round", alpha=.92))
    flecha(ax, 61, 58, 60, 38); flecha(ax, 87, 39, 86, 21)
    save(fig, "insitu_transportado")


def procesos_pedogeneticos():
    fig, ax = lienzo(10, 5.6)
    caja(ax, 28, 29, 44, 42, "CUERPO DE SUELO\n(sistema abierto)\n\nTranslocaciones:\narcilla, humus, Fe, Al, sales\n\nTransformaciones:\nminerales primarios → arcillas\nhojarasca → humus", fc="#f3e9df", fs=9)
    caja(ax, 32, 82, 36, 13, "ADICIONES\nlluvia, polvo, cenizas,\nmateria orgánica, solutos", fc="#e3f0e3")
    caja(ax, 32, 5, 36, 13, "PÉRDIDAS\nlixiviación de Si y bases,\nerosión, gases (CO₂, N₂)", fc="#f7e3df")
    flecha(ax, 50, 81, 50, 73); flecha(ax, 50, 27, 50, 20)
    caja(ax, 2, 29, 20, 42, "FACTORES\nclima (cl)\norganismos (o)\nrelieve (r)\nmaterial\nparental (p)\ntiempo (t)", fc="#e6ecf7")
    flecha(ax, 23, 50, 27, 50)
    caja(ax, 78, 29, 20, 42, "PERFIL\nhorizontes\nO, A, E, B, C\n\npropiedades:\ncolor, textura,\nestructura, pH, CIC", fc="#eef2f6")
    flecha(ax, 73, 50, 77, 50)
    save(fig, "procesos_pedogeneticos")


def horizontes():
    fig, ax = lienzo(9, 6.4); rng = np.random.default_rng(5)
    hs = [(91, 97, ORG, "O", "Orgánico: hojarasca y humus", None),
          (78, 91, "#6b4a35", "A", "Mineral con humus; máxima actividad biológica", "puntos"),
          (66, 78, "#d8cdb8", "E", "Eluvial: pérdida de arcilla, Fe, Al (color claro)", None),
          (40, 66, RES, "B", "Iluvial o de alteración: Bt, Bs, Bo, Bw, Bk, Bg", "puntos"),
          (14, 40, SAPR, "C", "Material parental alterado sin pedogénesis (saprolito)", "estructura"),
          (3, 14, ROCA, "R", "Roca consolidada", "diaclasas")]
    for y0, y1, fc, h, d, k in hs:
        columna(ax, 8, 34, [(y0, y1, fc, k)], rng)
        ax.text(38, (y0 + y1) / 2, h, fontsize=15, fontweight="bold", va="center")
        ax.text(44, (y0 + y1) / 2, d, fontsize=9.5, va="center")
    ax.plot([5, 5], [40.5, 90.5], color=INK, lw=1.4)
    ax.text(3.6, 65, "Solum (A + E + B)", rotation=90, va="center", ha="right")
    save(fig, "horizontes")


def dearman_deere():
    fig, ax = lienzo(10, 6.8); rng = np.random.default_rng(7)
    capas = [(4, 18, ROCA, "diaclasas"), (18, 32, "#b7b0a5", "diaclasas"), (32, 46, "#c8b59c", "nucleos"),
             (46, 60, "#d6aa76", "nucleos"), (60, 76, SAPR, "estructura"), (76, 92, RES, "puntos")]
    columna(ax, 30, 60, capas, rng)
    for y0, y1, g, t in [(4, 18, "I", "Fresca"), (18, 32, "II", "Ligeramente"), (32, 46, "III", "Moderadamente\n(< 50 % suelo)"),
                         (46, 60, "IV", "Altamente\n(> 50 % suelo)"), (60, 76, "V", "Completamente"), (76, 92, "VI", "Suelo residual")]:
        ax.text(27, (y0 + y1) / 2, f"{g}  {t}", ha="right", va="center", fontsize=9.5)
        ax.plot([28, 30], [y1, y1], color=INK, lw=.6)
    for y0, y1, t in [(4, 18, "III  Roca no meteorizada"), (18, 46, "IIB  Roca parcialmente\nmeteorizada"),
                      (46, 60, "IIA  Transición"), (60, 76, "IC  Saprolito"), (76, 84, "IB  Horizonte B"), (84, 92, "IA  Horizonte A")]:
        ax.add_patch(Rectangle((62, y0), 30, y1 - y0, fc="#eef2f6", ec=INK, lw=.8))
        ax.text(77, (y0 + y1) / 2, t, ha="center", va="center", fontsize=9)
    ax.text(15, 96, "Dearman (grados)", ha="center", fontweight="bold")
    ax.text(77, 96, "Deere y Patton (zonas)", ha="center", fontweight="bold")
    ax.text(45, 96, "Macizo", ha="center", fontweight="bold")
    save(fig, "dearman_deere")


def dearman_talud():
    """Corte de talud con los seis grados de meteorización de Dearman y su comportamiento."""
    fig, ax = lienzo(11, 6.6); rng = np.random.default_rng(11)
    x = np.linspace(8, 52, 200)
    base = [4, 20, 36, 50, 64, 80, 94]
    cols = [ROCA, "#b7b0a5", "#c8b59c", "#d6aa76", SAPR, RES]
    kinds = ["diaclasas", "diaclasas", "nucleos", "nucleos", "estructura", "puntos"]
    def borde(k):
        return base[k] + 2.2 * np.sin(x / 5.5 + k * 1.3) + (k > 0) * 0
    for k in range(6):
        lo = borde(k) if k > 0 else np.full_like(x, base[0]); hi = borde(k + 1) if k < 5 else np.full_like(x, base[6])
        ax.fill_between(x, lo, hi, color=cols[k], ec="none", zorder=1)
        ax.plot(x, hi, color=INK, lw=.9, zorder=3)
        ym = (lo.mean() + hi.mean()) / 2
        if kinds[k] == "diaclasas":
            for xx in np.linspace(11, 49, 7):
                ax.plot([xx, xx + 1.5], [lo[np.abs(x - xx).argmin()] + .3, hi[np.abs(x - xx).argmin()] - .3], color=INK, lw=.6, zorder=2)
            for f in (.35, .7):
                ax.plot(x, lo + f * (hi - lo), color=INK, lw=.6, zorder=2)
        elif kinds[k] == "nucleos":
            n = 9 if k == 2 else 6
            for _ in range(n):
                xx = rng.uniform(11, 49); i = np.abs(x - xx).argmin(); yy = lo[i] + rng.uniform(.3, .7) * (hi[i] - lo[i])
                a = np.linspace(0, 2 * np.pi, 8, endpoint=False) + rng.uniform(0, 1); r = (2.3 if k == 2 else 1.7) * rng.uniform(.6, 1, 8)
                ax.add_patch(Polygon(np.c_[xx + r * np.cos(a), yy + .9 * r * np.sin(a)], fc=ROCA, ec=INK, lw=.5, zorder=2))
        elif kinds[k] == "estructura":
            for f in (.2, .4, .6, .8):
                ax.plot(x, lo + f * (hi - lo), color="#8a5a3b", lw=.7, ls="--", zorder=2)
        else:
            for _ in range(70):
                xx = rng.uniform(9, 51); i = np.abs(x - xx).argmin()
                ax.plot(xx, rng.uniform(lo[i] + .5, hi[i] - .5), ".", color="#4a2a1a", ms=2, zorder=2)
    datos = [("I", "Fresca", "Sin decoloración; martillo rebota", "Roca"),
             ("II", "Ligeramente", "Decoloración de la roca y de las juntas", "Roca"),
             ("III", "Moderadamente", "< 50 % descompuesto; núcleos en armazón continuo", "Roca con suelo"),
             ("IV", "Altamente", "> 50 % descompuesto; núcleos aislados en matriz", "Suelo con bloques"),
             ("V", "Completamente", "Todo suelo; fábrica del macizo intacta", "Suelo con fábrica"),
             ("VI", "Suelo residual", "Fábrica destruida; suelo homogéneo", "Suelo")]
    ax.text(30, 98.5, "Corte de talud (esquema)", ha="center", fontweight="bold")
    ax.text(56, 98.5, "Grado", ha="left", fontweight="bold"); ax.text(66, 98.5, "Descripción", ha="left", fontweight="bold")
    for k, (g, n, d, c) in enumerate(datos):
        ym = (base[k] + base[k + 1]) / 2
        ax.plot([52, 55], [ym, ym], color=INK, lw=.7)
        ax.text(56, ym, f"{g}", ha="left", va="center", fontsize=11, fontweight="bold")
        ax.text(60, ym + 2.3, n, ha="left", va="center", fontsize=9.5, fontweight="bold")
        ax.text(60, ym - 2, d, ha="left", va="center", fontsize=8.3, color=GRIS)
    ax.annotate("", xy=(5, 92), xytext=(5, 6), arrowprops=dict(arrowstyle="->", color=INK, lw=1.1))
    ax.text(3.2, 49, "aumenta la meteorización", rotation=90, ha="center", va="center", fontsize=9, color=GRIS)
    ax.text(30, 1, "Basado en la graduación de Dearman (1976); los límites reales son graduales e irregulares.", ha="center", fontsize=8, color=GRIS)
    save(fig, "dearman_talud")


def superficie_especifica():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 3.6), gridspec_kw={"width_ratios": [1.3, 1]})
    a.axis("off"); a.set_xlim(0, 30); a.set_ylim(0, 10)
    for i, n in enumerate([1, 2, 4]):
        s = 7 / n
        for j in range(n):
            for k in range(n):
                a.add_patch(Rectangle((i * 10 + j * (s + .25), 1.5 + k * (s + .25)), s, s, fc=ROCA, ec=INK))
        a.text(i * 10 + 3.7, .4, f"{n**3} cubo(s)\n{6*n} m²", ha="center", va="center", fontsize=8.5)
    d = np.logspace(-6, 0, 100)
    b.loglog(d, 6 / d, color=AZ, lw=2)
    b.set_xlabel("Arista de la partícula (m)"); b.set_ylabel("Área por volumen (m²/m³)")
    for x, t in [(2e-3, "arena 2 mm"), (2e-6, "arcilla 2 µm")]:
        b.plot(x, 6 / x, "o", color=RO); b.annotate(t, (x, 6 / x), xytext=(5, 5), textcoords="offset points", fontsize=8.5)
    save(fig, "superficie_especifica")


def meteorizacion_fisica():
    fig, ax = lienzo(10, 4.8); rng = np.random.default_rng(2)
    titulos = ["Descompresión\n(lajamiento)", "Gelifracción", "Haloclastia", "Bioturbación\ny raíces", "Fractura por\noxidación de biotita"]
    for i, t in enumerate(titulos):
        x = 2 + i * 19.8
        ax.add_patch(Rectangle((x, 15), 17, 55, fc=ROCA, ec=INK))
        ax.text(x + 8.5, 6, t, ha="center", va="center", fontsize=9)
    for k in range(5):
        xx = np.linspace(2, 19, 40); yy = 65 - 7 * k - 0.09 * (xx - 10.5) ** 2 * (1 - k / 7)
        ax.plot(xx, yy, color=INK, lw=1)
    for k in range(3):
        flecha(ax, 6 + k * 5, 71, 6 + k * 5, 88, color=AZ)
    ax.add_patch(Polygon([[26.5, 70], [33, 70], [30.3, 32]], fc="#cfe7f5", ec=AZ))
    flecha(ax, 30, 58, 23.5, 58, color=RO); flecha(ax, 30, 58, 37.5, 58, color=RO)
    ax.add_patch(Polygon([[46, 70], [53, 70], [50.3, 32]], fc="white", ec=INK))
    for _ in range(35):
        y = rng.uniform(42, 69); ax.add_patch(Rectangle((50 + rng.uniform(-1.7, 1.7), y), .8, 1.3, fc="#f4f4f4", ec=AM, lw=.7))
    for dx in [-1, 1.5, 0]:
        ax.plot([70, 69.5 + dx, 70 + 3 * dx], [88, 55, 25 + abs(dx) * 8], color=ORG, lw=2.5 - abs(dx))
    ax.add_patch(Circle((70, 89), 4, fc=VE))
    for _ in range(9):
        x, y = rng.uniform(83, 95), rng.uniform(22, 64)
        ax.add_patch(Rectangle((x, y), 3.6, 2.6, fc=ORG))
        for s in (-1, 1):
            ax.plot([x + 1.8, x + 1.8 + s * 4], [y + 1.3, y + 1.3 + rng.uniform(-4, 4)], color=INK, lw=.7)
    save(fig, "meteorizacion_fisica")


def eh_ph():
    F, R, T = 96485.0, 8.314, 298.15
    k = R * T * np.log(10) / F
    c = 1e-6
    pH = np.linspace(0, 14, 600)
    fig, ax = plt.subplots(figsize=(7.5, 5.6))
    # Fe3+/Fe2+ E0=0.771; Fe(OH)3 amorfo pKsp ~ 38.5; Fe(OH)2 pKsp ~ 15.1
    E32 = 0.771 + 0 * pH
    pH3 = (3.5 - np.log10(c)) / 3
    E_sol = 0.771 + k * (3.5 - 3 * pH - np.log10(c))     # Fe(OH)3 / Fe2+
    pH2 = (28 - 15.1 - np.log10(c)) / 2                  # Fe2+ / Fe(OH)2
    E22 = 0.771 + k * (3.5 - 3 * pH2 - np.log10(c)) - k * (pH - pH2)  # Fe(OH)3 / Fe(OH)2
    top, bot = 1.229 - k * pH, -k * pH
    ax.plot(pH[pH < pH3], E32[pH < pH3], color=INK)
    m = (pH >= pH3) & (pH <= pH2); ax.plot(pH[m], E_sol[m], color=INK)
    ax.plot(pH[pH > pH2], E22[pH > pH2], color=INK)
    ax.plot([pH3, pH3], [0.771, 1.229 - k * pH3], color=INK)
    y2 = np.interp(pH2, pH, E_sol); ax.plot([pH2, pH2], [-k * pH2 - .0, y2], color=INK)
    ax.plot(pH, top, "--", color=AZ); ax.plot(pH, bot, "--", color=AZ)
    for x, y, t in [(1.2, .95, "Fe³⁺"), (2.5, .25, "Fe²⁺ (soluble)"), (8.5, .45, "Fe(OH)₃\nferrihidrita → goethita,\nhematita"), (11.8, -.62, "Fe(OH)₂")]:
        ax.text(x, y, t, fontsize=10, ha="center")
    ax.text(5, 1.0, "O₂ / H₂O", color=AZ, rotation=-18, fontsize=9)
    ax.text(3, -.27, "H₂O / H₂", color=AZ, rotation=-18, fontsize=9)
    ax.axvspan(4, 8, color=AM, alpha=.10); ax.text(6, -.78, "intervalo común\nen suelos", ha="center", fontsize=8.5, color=GRIS)
    ax.set_xlim(0, 14); ax.set_ylim(-.9, 1.25); ax.set_xlabel("pH"); ax.set_ylabel("Eh (V)")
    save(fig, "eh_ph_hierro")


def solubilidad():
    pH = np.linspace(2, 11, 500); H = 10.0 ** -pH; OH = 1e-14 / H
    # Gibbsita (log K* = 8.11 y complejos hidroxo), Fe(OH)3, sílice amorfa
    al3 = 10 ** 8.11 * H ** 3
    Al = al3 * (1 + 10 ** -4.95 / H + 10 ** -10.1 / H ** 2 + 10 ** -16.8 / H ** 3 + 10 ** -22.7 / H ** 4)
    fe3 = 10 ** 3.5 * H ** 3
    Fe = fe3 * (1 + 10 ** -2.19 / H + 10 ** -5.67 / H ** 2 + 10 ** -12.56 / H ** 3 + 10 ** -21.6 / H ** 4)
    Si = 10 ** -2.71 * (1 + 10 ** -9.83 / H)
    Q = 10 ** -3.98 * (1 + 10 ** -9.83 / H)
    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    for y, t, c, ls in [(Al, "Al (gibbsita)", AM, "-"), (Fe, "Fe³⁺ (Fe(OH)₃ amorfo)", RO, "-"), (Si, "Si (sílice amorfa)", AZ, "-"), (Q, "Si (cuarzo)", AZ, "--")]:
        ax.semilogy(pH, y, color=c, lw=2, ls=ls, label=t)
    ax.set_ylim(1e-12, 1e1); ax.set_xlabel("pH"); ax.set_ylabel("Concentración total disuelta en equilibrio (mol/L)")
    ax.axvspan(4.5, 8, color=GRIS, alpha=.08); ax.legend(frameon=False, fontsize=9)
    save(fig, "solubilidad_ph")


def goldich():
    fig, ax = lienzo(9, 6)
    izq = ["Olivino", "Augita (piroxeno)", "Hornblenda (anfíbol)", "Biotita"]
    der = ["Plagioclasa cálcica", "Plagioclasa cálcico-sódica", "Plagioclasa sódico-cálcica", "Plagioclasa sódica"]
    ys = [84, 71, 58, 45]
    for y, a, b in zip(ys, izq, der):
        caja(ax, 12, y, 30, 8, a, fc="#e3efe3"); caja(ax, 55, y, 30, 8, b, fc="#e6ecf7")
    for y in ys[:-1]:
        flecha(ax, 27, y - .8, 27, y - 4.6); flecha(ax, 70, y - .8, 70, y - 4.6)
    for y, t in [(31, "Feldespato potásico"), (18, "Moscovita"), (5, "Cuarzo")]:
        caja(ax, 34, y, 30, 8, t, fc="#f3eee2")
    flecha(ax, 27, 44, 40, 40); flecha(ax, 70, 44, 58, 40); flecha(ax, 49, 30, 49, 27); flecha(ax, 49, 17, 49, 14)
    flecha(ax, 95, 10, 95, 90, "Mayor resistencia →", fs=9)
    flecha(ax, 4, 90, 4, 10, "Mayor temperatura de cristalización → menor estabilidad", fs=9)
    for t in ax.texts[-2:]:
        t.set_rotation(90)
    save(fig, "goldich")


def rutas_arcillas():
    fig, ax = lienzo(11, 5.6)
    caja(ax, 1, 40, 17, 20, "Silicatos primarios\nolivino, piroxeno,\nanfíbol, micas,\nfeldespatos, vidrio", fc="#e3e7ec")
    cols = [(26, "BISIALITIZACIÓN\nesmectita, vermiculita\nSi/Al ≈ 2", "#e6ecf7"),
            (51, "MONOSIALITIZACIÓN\ncaolinita, halloysita\nSi/Al ≈ 1", "#f3e9df"),
            (76, "ALITIZACIÓN /\nFERRALITIZACIÓN\ngibbsita, goethita,\nhematita  (Si/Al → 0)", "#f7e3df")]
    for x, t, c in cols:
        caja(ax, x, 40, 22, 20, t, fc=c)
    for x1, x2 in [(19, 25), (49, 50.2), (74, 75.2)]:
        flecha(ax, x1, 50, x2, 50)
    for x, t in [(37, "drenaje lento\npH 6,5–8\nMg, Ca, Si retenidos"), (62, "drenaje libre\npH 4,5–6\nbases lavadas"), (87, "lavado extremo\nH₄SiO₄ muy baja\nSi exportado")]:
        caja(ax, x - 10, 70, 20, 17, t, fc="white", ec=GRIS, fs=8.5)
        flecha(ax, x, 69, x, 61, color=GRIS)
    ax.annotate("", xy=(98, 30), xytext=(26, 30), arrowprops=dict(arrowstyle="-|>", lw=2, color=RO))
    ax.text(72, 24, "aumentan la lixiviación, el drenaje y el tiempo de exposición", ha="center", color=RO, fontsize=9.5)
    ax.plot([9, 9, 62], [39, 9, 9], color=GRIS, lw=1.1)
    flecha(ax, 62, 9, 62, 39, color=GRIS)
    ax.text(30, 14, "neoformación directa en drenaje rápido", ha="center", color=GRIS, fontsize=9)
    save(fig, "rutas_arcillas")


def estabilidad_feldk():
    ls = np.linspace(-6, -2, 400)  # log a(H4SiO4)
    q, am, gk = -4.0, -2.7, -4.8
    fig, ax = plt.subplots(figsize=(7.5, 5))
    # K-fel = caolinita: log(K/H) = 0.5*logK1 - 2 logSi ; microclina-caolinita
    A = -3.6  # límite esquemático: log(K+/H+) = 4,4 en saturación de cuarzo
    y_fk = lambda s: A - 2 * s
    y_gk = y_fk(gk)
    y_fg = lambda s: y_gk - 3 * (s - gk)
    m = ls >= gk
    ax.plot(ls[m], y_fk(ls[m]), color=INK); ax.plot(ls[~m], y_fg(ls[~m]), color=INK)
    ax.plot([gk, gk], [0, y_gk], color=INK)
    for x, t in [(q, "saturación en cuarzo"), (am, "sílice amorfa")]:
        ax.axvline(x, ls="--", color=GRIS, lw=1); ax.text(x + .04, .25, t, rotation=90, fontsize=8.5, color=GRIS)
    for x, y, t in [(-5.45, 2.5, "Gibbsita"), (-3.6, 2.5, "Caolinita"), (-3.6, 8.3, "Feldespato potásico")]:
        ax.text(x, y, t, fontsize=12, ha="center")
    flecha(ax, -3.2, 4.8, -5.3, 1.3, color=RO)
    ax.text(-4.35, 3.6, "lavado creciente", color=RO, rotation=31, fontsize=9)
    ax.set_xlim(-6, -2); ax.set_ylim(0, 10)
    ax.set_xlabel("log a(H₄SiO₄)"); ax.set_ylabel("log [a(K⁺)/a(H⁺)]")
    save(fig, "estabilidad_feldespato")


def micas():
    fig, ax = lienzo(11, 3.6)
    t = [("Biotita\n2:1, K⁺ fijo\nd = 10 Å", "#d8d3cc"), ("Interestratificado\nbiotita–vermiculita\n(hidrobiotita)\n≈ 12 Å", "#e6e0d4"),
         ("Vermiculita\nK⁺ → Mg²⁺ hidratado\nd = 14 Å", "#e6ecf7"), ("Caolinita\n1:1\nd = 7 Å\n+ goethita", "#f3e9df")]
    for i, (s, c) in enumerate(t):
        caja(ax, 1 + i * 25.8, 30, 20, 45, s, fc=c)
    for i, s in enumerate(["pierde K⁺\nFe²⁺ → Fe³⁺", "continúa la\nextracción de K⁺", "disolución de la\ncapa, lavado de Mg y Si"]):
        flecha(ax, 22 + i * 25.8, 52, 26 + i * 25.8, 52)
        ax.text(24 + i * 25.8, 17, s, ha="center", fontsize=8.5, color=GRIS)
    save(fig, "biotita")


def laminas(ax, x, y, tipo, w=20):
    def T(y0, up=True):
        for i in range(int(w // 4)):
            xx = x + 4 * i
            pts = [[xx, y0], [xx + 4, y0], [xx + 2, y0 + 5]] if up else [[xx, y0 + 5], [xx + 4, y0 + 5], [xx + 2, y0]]
            ax.add_patch(Polygon(pts, fc="#8fb8de", ec=INK, lw=.7))
    def O(y0, fc="#f0c36d"):
        for i in range(int(w // 4)):
            xx = x + 4 * i
            ax.add_patch(Polygon([[xx, y0 + 2.5], [xx + 1.2, y0], [xx + 2.8, y0], [xx + 4, y0 + 2.5], [xx + 2.8, y0 + 5], [xx + 1.2, y0 + 5]], fc=fc, ec=INK, lw=.7))
    if tipo == "1:1":
        T(y, True); O(y + 5); T(y + 17, True); O(y + 22)
    else:
        for y0 in (y, y + 22):
            T(y0, True); O(y0 + 5); T(y0 + 10, False)
        if tipo == "2:1:1":
            O(y + 16, "#c9e3b1")


def estructuras():
    fig, ax = lienzo(11, 6)
    laminas(ax, 3, 38, "1:1"); laminas(ax, 28, 38, "2:1"); laminas(ax, 53, 38, "2:1"); laminas(ax, 78, 38, "2:1:1")
    for x, t in [(13, "1:1 (T–O)\nCaolinita, d ≈ 7 Å\nenlaces H; no expande"), (38, "2:1 con K⁺ (ilita, micas)\nd ≈ 10 Å\nK⁺ fijo; no expande"),
                 (63, "2:1 expansible\n(esmectita, vermiculita)\nd ≈ 12–18 Å"), (88, "2:1:1 (clorita)\nd ≈ 14 Å\nlámina hidroxílica")]:
        ax.text(x, 20, t, ha="center", va="center", fontsize=9)
    for i in range(5):
        ax.add_patch(Circle((30 + 4 * i, 56.5), 1.1, fc=MO, ec=INK))
        ax.add_patch(Circle((55 + 4 * i, 56.5), 1.1, fc=VE, ec=INK))
        for dx, dy in [(-1.4, 1.2), (1.5, -1)]:
            ax.add_patch(Circle((55 + 4 * i + dx, 56.5 + dy), .6, fc="#bfe0f2", ec=AZ, lw=.5))
    for x, c, t in [(8, "#8fb8de", "lámina tetraédrica (Si, Al)"), (42, "#f0c36d", "lámina octaédrica (Al, Mg, Fe)"), (78, "#c9e3b1", "hidróxido interlaminar")]:
        ax.add_patch(Rectangle((x, 90), 3, 4, fc=c, ec=INK)); ax.text(x + 4, 92, t, va="center", fontsize=9)
    save(fig, "estructuras_arcillas")


def cic():
    d = [("Gibbsita, goethita, hematita", 0, 5), ("Caolinita", 3, 15), ("Halloysita", 5, 50), ("Ilita", 10, 40), ("Clorita", 10, 40),
         ("Esmectita", 80, 150), ("Vermiculita", 100, 200), ("Alófana (según pH)", 10, 150), ("Materia orgánica (humus)", 150, 300)]
    fig, ax = plt.subplots(figsize=(8, 4.4))
    for i, (n, a, b) in enumerate(d):
        ax.barh(i, b - a, left=a, color=AZ if i < 7 else VE, height=.6)
        ax.text(b + 4, i, f"{a}–{b}", va="center", fontsize=8.5)
    ax.set_yticks(range(len(d)), [x[0] for x in d]); ax.invert_yaxis()
    ax.set_xlabel("Capacidad de intercambio catiónico (cmol₍c₎/kg), intervalos orientativos"); ax.set_xlim(0, 340)
    save(fig, "cic_minerales")


def carga_ph():
    pH = np.linspace(3, 9, 200)
    fig, ax = plt.subplots(figsize=(7, 4.2))
    for y, t, c in [(-100 - 0 * pH, "Carga permanente (esmectita)", AZ),
                    (-3 - 5 / (1 + 10 ** (6.5 - pH)) + 1.5 / (1 + 10 ** (pH - 5)), "Caolinita", AM),
                    (8 / (1 + 10 ** ((pH - 7) / 1.6)) * 2 - 8, "Óxidos de Fe y Al (PCC ≈ 7–9)", RO),
                    (-25 * (pH - 3), "Materia orgánica", VE)]:
        ax.plot(pH, y, label=t, color=c, lw=2)
    ax.axhline(0, color=INK, lw=.8); ax.set_xlabel("pH"); ax.set_ylabel("Carga superficial neta (cmol₍c₎/kg), esquemática")
    ax.legend(frameon=False, fontsize=8.5, loc="center left", bbox_to_anchor=(1, .5))
    save(fig, "carga_ph")


def amortiguacion():
    fig, ax = plt.subplots(figsize=(9, 2.8))
    for x0, x1, t, c in [(2.8, 3.8, "Óxidos\nde Fe", RO), (3.8, 4.2, "Al", "#c9672f"), (4.2, 5.0, "Intercambio\ncatiónico", AM),
                         (5.0, 6.2, "Silicatos\n(hidrólisis)", VE), (6.2, 8.6, "Carbonatos", AZ)]:
        ax.add_patch(Rectangle((x0, 0), x1 - x0, 1, fc=c, ec="white", alpha=.85))
        ax.text((x0 + x1) / 2, .5, t, ha="center", va="center", color="white", fontsize=8.5, fontweight="bold")
    ax.set_xlim(2.8, 8.6); ax.set_ylim(0, 1); ax.set_yticks([]); ax.spines["left"].set_visible(False)
    ax.set_xlabel("pH del suelo: sistema amortiguador dominante")
    save(fig, "amortiguadores_ph")


# ---------- índices con los datos de Aristizábal et al. (2005) ----------
M = dict(SiO2=60.08, Al2O3=101.96, Fe2O3=159.69, MgO=40.30, CaO=56.08, Na2O=61.98, K2O=94.2, P2O5=141.94)
FUENTES = [("granitoide", "Granitoide", RO), ("volcanosedimentaria", "Volcano-sedimentaria", AZ),
           ("ofiolitica", "Ofiolítica", VE), ("metamorfica", "Metamórfica", MO)]
TIPOS = {"R": ("s", "roca"), "S": ("^", "saprolito"), "B": ("D", "bloque en depósito"), "M": ("o", "matriz de depósito")}


def datos():
    rows = list(csv.DictReader(open("aburra_tabla1.csv", encoding="utf-8")))
    for r in rows:
        m = {k: float(r[k]) / v for k, v in M.items()}
        m["CaO"] = max(m["CaO"] - 10 / 3 * m["P2O5"], 0)
        r["m"] = m
    return rows


def xy(a, b, c):
    s = a + b + c
    return (c + 0.5 * a) / s, a / s * np.sqrt(3) / 2


def triangulo(ax, top, left, right):
    ax.plot([0, .5, 1, 0], [0, np.sqrt(3) / 2, 0, 0], color=INK, lw=1)
    ax.text(.5, .89, top, ha="center", va="bottom"); ax.text(-.01, -.03, left, ha="right", va="top"); ax.text(1.01, -.03, right, ha="left", va="top")
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-.17, 1.17); ax.set_ylim(-.09, .96)


def leyenda(ax):
    for _, n, c in FUENTES:
        ax.plot([], [], "o", color=c, label=n)
    for m, n in TIPOS.values():
        ax.plot([], [], m, color=GRIS, label=n)
    ax.legend(frameon=False, fontsize=8, loc="center left", bbox_to_anchor=(.98, .6))


def ternarios():
    rows = datos()
    fig, ax = plt.subplots(figsize=(9, 6.4)); triangulo(ax, "A = Al₂O₃", "CN = CaO* + Na₂O", "K = K₂O")
    for v in (40, 50, 60, 70, 80, 90):
        x0 = v / 200; ax.plot([x0, 1 - x0], [v / 100 * np.sqrt(3) / 2] * 2, color=GRIS, lw=.4, ls=":")
        ax.text(x0 - .012, v / 100 * np.sqrt(3) / 2, str(v), ha="right", va="center", fontsize=7.5, color=GRIS)
    ax.text(.04, .74, "CIA", color=GRIS)
    for x, y, t in [xy(1, 1, 0) + ("Pl",), xy(1, 0, 1) + ("Kfs",), xy(3, 0, 1) + ("Ms/Ilt",), xy(1, 0, 0) + ("Kln, Gbs",)]:
        ax.plot(x, y, "x", color=INK); ax.text(x + .015, y, t, fontsize=8.5)
    for r in rows:
        m = r["m"]; c = dict((f, col) for f, _, col in FUENTES)[r["fuente"]]
        ax.plot(*xy(m["Al2O3"], m["CaO"] + m["Na2O"], m["K2O"]), TIPOS[r["tipo"]][0], color=c, ms=5.5, alpha=.8, mec="white", mew=.4)
    leyenda(ax); save(fig, "acnk_aburra")
    fig, ax = plt.subplots(figsize=(9, 6.4)); triangulo(ax, "A = Al₂O₃", "CNK = CaO* + Na₂O + K₂O", "FM = FeO(t) + MgO")
    for r in rows:
        m = r["m"]; c = dict((f, col) for f, _, col in FUENTES)[r["fuente"]]
        ax.plot(*xy(m["Al2O3"], m["CaO"] + m["Na2O"] + m["K2O"], 2 * m["Fe2O3"] + m["MgO"]), TIPOS[r["tipo"]][0], color=c, ms=5.5, alpha=.8, mec="white", mew=.4)
    leyenda(ax); save(fig, "acnkfm_aburra")
    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    for r in rows:
        c = dict((f, col) for f, _, col in FUENTES)[r["fuente"]]
        ax.plot(float(r["CIA"]), float(r["LOI"]), TIPOS[r["tipo"]][0], color=c, ms=5.5, alpha=.8, mec="white", mew=.4)
    ax.set_xlim(0, 103); ax.set_xlabel("CIA publicado"); ax.set_ylabel("Pérdidas por ignición, LOI (% en peso)")
    leyenda(ax); save(fig, "cia_loi_aburra")


def tau():
    z = np.linspace(0, 10, 200)
    s = lambda z0, w: 1 / (1 + np.exp((z - z0) / w))
    fig, ax = plt.subplots(figsize=(6.6, 5.2))
    for y, t, c in [(-0.98 * s(7, .45), "Na: pérdida total, frente profundo", AZ), (-0.85 * s(5, .8), "Si: pérdida parcial", GRIS),
                    (-0.75 * s(3, .9), "K: retenido más arriba", MO),
                    (-0.25 * s(6, .7) + .55 * np.exp(-((z - 2) / 1.1) ** 2), "Fe: acumulación iluvial", RO),
                    (0.7 * np.exp(-z / .5), "Ca: aporte superficial (polvo, ciclado)", VE)]:
        ax.plot(y, z, label=t, color=c, lw=2)
    ax.axvline(0, color=INK, lw=1); ax.invert_yaxis(); ax.set_xlim(-1.1, 1)
    ax.set_xlabel("τ respecto a Zr  (τ = −1: pérdida total; 0: sin cambio)"); ax.set_ylabel("Profundidad (m)")
    ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(1, 1))
    save(fig, "tau_perfil")


def perfil_capas(nombre, capas, titulo_der="", h=6.2):
    fig, ax = lienzo(11, h); rng = np.random.default_rng(11)
    total = sum(c[0] for c in capas); y = 97
    for alto, color, kind, nom, desc in capas:
        dy = alto / total * 93
        columna(ax, 3, 24, [(y - dy, y, color, kind)], rng)
        ax.text(27, y - dy / 2, nom, va="center", fontsize=9.3, fontweight="bold")
        ax.text(56, y - dy / 2, desc, va="center", fontsize=9)
        ax.plot([26, 99], [y - dy, y - dy], color="#d1d5db", lw=.7)
        y -= dy
    save(fig, nombre)


def perfiles():
    perfil_capas("perfil_granito", [
        (1, SOL, "puntos", "A–B", "arcillo-arenoso, caolinita + goethita"),
        (3, RES, "puntos", "Suelo residual", "cuarzo en matriz de caolinita; sin estructura"),
        (7, SAPR, "estructura", "Saprolito", "textura granítica conservada; halloysita, caolinita"),
        (4, "#c8b59c", "nucleos", "Núcleos de roca (corestones)", "bloques redondeados en grus arenoso"),
        (3, ROCA, "diaclasas", "Granito / tonalita", "oxidación incipiente de biotita y diaclasas")])
    perfil_capas("perfil_ultramafico", [
        (1.5, "#7d2e1e", "nucleos", "Coraza ferruginosa", "hematita, goethita; Cr residual"),
        (3, RES, "puntos", "Limonita roja", "goethita + hematita; τ(Mg), τ(Si) ≈ −1"),
        (3, AM, "puntos", "Limonita amarilla", "goethita con Ni adsorbido o incorporado"),
        (2.5, "#8da35a", "estructura", "Saprolito", "esmectita, serpentina, talco; Ni en silicatos"),
        (3, "#7f9186", "diaclasas", "Peridotita serpentinizada", "venas de magnesita, sílice; cizallas")])
    perfil_capas("perfil_laterita", [
        (1, SOL, "puntos", "Suelo suelto superficial", "gravas ferruginosas, materia orgánica"),
        (2.5, "#7d2e1e", "nucleos", "Coraza (ferricreta)", "Fe₂O₃ cementante; muy resistente"),
        (3, RES, "puntos", "Zona moteada", "manchas rojas y grises: Fe redistribuido"),
        (2.5, "#e4d3c0", "puntos", "Zona pálida", "caolinita; Fe removido en ambiente reductor"),
        (3, SAPR, "estructura", "Saprolito", "estructura heredada, caolinita ± esmectita"),
        (2, ROCA, "diaclasas", "Roca madre", "frente de meteorización")])


def secuencia_cenizas():
    fig, ax = lienzo(11, 3.8)
    t = [("Vidrio volcánico\n+ plagioclasa", "#d9dce1"), ("Alófana,\nimogolita,\nferrihidrita\n(Andosol)", "#e6ecf7"), ("Halloysita\n(7 y 10 Å)", "#f3e9df"),
         ("Caolinita", "#f1ddc9"), ("Gibbsita +\nóxidos de Fe", "#f7e3df")]
    for i, (s, c) in enumerate(t):
        caja(ax, 1 + i * 20.3, 38, 15, 42, s, fc=c)
        if i < 4:
            flecha(ax, 16.8 + i * 20.3, 59, 20.6 + i * 20.3, 59)
    ax.annotate("", xy=(98, 24), xytext=(2, 24), arrowprops=dict(arrowstyle="-|>", lw=1.8, color=RO))
    ax.text(50, 13, "tiempo, lavado y pérdida de Si (la ruta depende de la actividad de H₄SiO₄, del humus y del régimen de humedad)", ha="center", color=RO, fontsize=9)
    save(fig, "secuencia_cenizas")


def serpentinizacion():
    fig, ax = lienzo(11, 5.4)
    caja(ax, 1, 64, 24, 24, "Manto\nharzburgita\nolivino + ortopiroxeno\n+ espinela cromífera", fc="#dfe8d8")
    caja(ax, 37, 64, 25, 24, "Metamorfismo (≈ 600 °C)\nhidratación plena\nolivino + tremolita + talco", fc="#e6ecf7")
    caja(ax, 74, 64, 25, 24, "Serpentinización tardía\n(< 400–500 °C)\nlizardita, crisotilo,\nbrucita, magnetita, H₂", fc="#e3f0e3")
    flecha(ax, 26, 76, 36, 76); flecha(ax, 63, 76, 73, 76)
    caja(ax, 74, 14, 25, 26, "Exhumación y agua\nmeteórica (≈ 22 °C)\nO₂ + CO₂: disolución,\noxidación", fc="#f3e9df")
    caja(ax, 37, 14, 25, 26, "Saprolito\nesmectita férrica,\nvermiculita, sílice,\nmagnesita", fc="#f3eee2")
    caja(ax, 1, 14, 24, 26, "Laterita\ngoethita, hematita,\nespinela residual\n(± gibbsita, caolinita)", fc="#f7e3df")
    flecha(ax, 86, 63, 86, 41); flecha(ax, 73, 27, 63, 27); flecha(ax, 36, 27, 26, 27)
    ax.text(50, 52, "Ambiente endógeno: sistema casi cerrado, reductor", ha="center", color=GRIS)
    ax.text(50, 4, "Ambiente exógeno: sistema abierto, oxidante, con lavado", ha="center", color=GRIS)
    save(fig, "serpentinizacion")


def catena():
    fig, ax = lienzo(11, 5.4)
    x = np.linspace(2, 98, 400)
    xs, ys = [2, 14, 28, 42, 55, 68, 80, 98], [88, 86, 76, 52, 40, 30, 27, 26]
    top = np.interp(x, xs, ys); k = np.ones(21) / 21
    top = np.convolve(np.pad(top, 10, mode="edge"), k, "valid")
    esp = np.interp(x, xs, [20, 18, 12, 9, 17, 22, 20, 20])
    ax.fill_between(x, 0, top - esp, color=ROCA)
    for a, b, c in [(2, 24, RES), (24, 50, "#c98b4f"), (50, 72, "#d9b36a"), (72, 98, "#8c96a3")]:
        m = (x >= a) & (x <= b); ax.fill_between(x[m], (top - esp)[m], top[m], color=c)
    ax.plot(x, top, color=VE, lw=2.5)
    ax.plot(x, np.interp(x, [2, 40, 70, 98], [48, 34, 25, 22]), "--", color=AZ, lw=1.3)
    ax.text(33, 33, "nivel freático", color=AZ, rotation=-12, fontsize=9)
    for xx, t in [(11, "Cima\nrojo (hematita)\ncaolinita, bien drenado"), (36, "Ladera media\ndelgado, erosión\ny transporte"),
                  (60, "Pie de ladera\ncoluvial, amarillo\n(goethita)"), (86, "Fondo de valle\ngris, gley\nesmectita")]:
        ax.text(xx, 97, t, ha="center", va="center", fontsize=9)
        ax.plot([xx, xx], [91, np.interp(xx, x, top) + 2], color=GRIS, lw=.6, ls=":")
    flecha(ax, 40, 66, 74, 40, "Si, Ca, Mg, Fe²⁺ en solución; coloides", color=AZ, tx=4, ty=7)
    save(fig, "catena")


def erosion_meteorizacion():
    E = np.logspace(0, 4, 300)
    W = 0.25 * E / np.sqrt(1 + (E / 150) ** 1.4)
    fig, ax = plt.subplots(figsize=(7.4, 4.6))
    ax.loglog(E, W, color=INK, lw=2.4, label="Flujo de meteorización química")
    ax.loglog(E, .25 * E, "--", color=VE, label="Límite por suministro (transporte)")
    ax.loglog(E[E > 40], 26 * (E[E > 40] / 150) ** 0.3, "--", color=RO, label="Límite cinético (clima, hidrología)")
    ax.set_ylim(.2, 300); ax.set_xlabel("Tasa de erosión física (t km⁻² año⁻¹)"); ax.set_ylabel("Tasa de meteorización química (relativa)")
    ax.legend(frameon=False, fontsize=8.5)
    ax.text(2.5, 3, "regolito grueso\nminerales agotados", fontsize=8.5, color=GRIS)
    ax.text(900, 4, "regolito delgado\nminerales frescos,\ntiempo de residencia corto", fontsize=8.5, color=GRIS)
    save(fig, "erosion_meteorizacion")


def produccion_suelo():
    h = np.linspace(0, 2.5, 200)
    fig, ax = plt.subplots(figsize=(6.8, 4.2))
    ax.plot(h, 100 * np.exp(-h / .5), color=INK, lw=2, label="Exponencial (Heimsath et al., 1997)")
    ax.plot(h, 130 * np.exp(-h / .5) - 80 * np.exp(-h / .15), "--", color=RO, lw=2, label="«Jorobada»")
    ax.axhline(30, color=AZ, lw=1); ax.text(2.45, 33, "tasa de erosión", color=AZ, ha="right", fontsize=9)
    xe = .5 * np.log(100 / 30); ax.plot(xe, 30, "o", color=AZ); ax.annotate("espesor estacionario", (xe, 30), xytext=(10, 20), textcoords="offset points", fontsize=9)
    ax.set_xlabel("Espesor de suelo móvil (m)"); ax.set_ylabel("Tasa de producción de suelo (relativa)"); ax.legend(frameon=False, fontsize=9)
    save(fig, "produccion_suelo")


def carbono():
    fig, ax = lienzo(11, 5.6)
    caja(ax, 36, 82, 28, 13, "ATMÓSFERA\nCO₂", fc="#e6ecf7", bold=True)
    caja(ax, 2, 46, 30, 18, "CONTINENTE\nCaSiO₃ + 2 CO₂ + H₂O\n→ Ca²⁺ + 2 HCO₃⁻ + SiO₂", fc="#f3e9df")
    caja(ax, 68, 46, 30, 18, "OCÉANO\nCa²⁺ + 2 HCO₃⁻\n→ CaCO₃ + CO₂ + H₂O", fc="#dcecf5")
    caja(ax, 36, 4, 28, 18, "LITOSFERA\nsubducción y metamorfismo\nCaCO₃ + SiO₂ → CaSiO₃ + CO₂", fc="#e3e7ec")
    flecha(ax, 36, 86, 17, 66, "consume 2 CO₂")
    flecha(ax, 33, 58, 67, 58, "ríos", ty=4)
    flecha(ax, 83, 65, 64, 86, "devuelve 1 CO₂")
    flecha(ax, 83, 44, 65, 16, "1 C sepultado")
    flecha(ax, 50, 23, 50, 80, "desgasificación\nvolcánica", ty=-12)
    ax.text(17, 24, "Balance neto:\nCaSiO₃ + CO₂ → CaCO₃ + SiO₂\nescala ≥ 10⁵–10⁶ años", ha="center", fontsize=9.5, color=RO)
    save(fig, "ciclo_carbono")


def logo():
    fig, ax = lienzo(3, 3)
    for y0, y1, c in [(6, 30, ROCA), (30, 58, SAPR), (58, 80, RES), (80, 90, SOL), (90, 95, VE)]:
        ax.add_patch(Rectangle((10, y0), 80, y1 - y0, fc=c, ec="white", lw=1.5))
    bloques(ax, np.random.default_rng(4), 10, 90, 30, 56, 9, ROCA, 4)
    save(fig, "logo")


for f in [dearman_talud, perfil_regolito, insitu_transportado, procesos_pedogeneticos, horizontes, dearman_deere, superficie_especifica,
          meteorizacion_fisica, eh_ph, solubilidad, goldich, rutas_arcillas, estabilidad_feldk, micas, estructuras, cic,
          carga_ph, amortiguacion, ternarios, tau, perfiles, secuencia_cenizas, serpentinizacion, catena,
          erosion_meteorizacion, produccion_suelo, carbono, logo]:
    f()
    print("ok", f.__name__)
