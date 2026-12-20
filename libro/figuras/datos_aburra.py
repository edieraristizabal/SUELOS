"""Extrae la Tabla 1 de Aristizabal et al. (2005) y verifica el CIA. Uso: python datos_aburra.py articulo.pdf"""
import re, sys, csv, pymupdf
t = ' '.join(p.get_text() for p in pymupdf.open(sys.argv[1]))
t = re.sub(r'\s+', ' ', t)
pat = re.compile(r'\b(M\d+[A-Z]?) ([RSBM]) ([A-Z][A-Za-z\- \.]{3,30}?) ((?:-?\d*\.?\d+ ){13}\d*\.?\d+)')
ox = ['SiO2','TiO2','Al2O3','Fe2O3','MnO','MgO','CaO','Na2O','K2O','P2O5','Total','CIA','LOI','Imob']
src, rows, seen = 'granitoide', [], set()
for sa, tipo, lit, nums in pat.findall(t):
    if sa == 'M42': src = 'volcanosedimentaria'
    if sa == 'M56B': src = 'ofiolitica'
    if sa == 'M60': src = 'metamorfica'
    if sa in seen: continue
    seen.add(sa)
    rows.append(dict(muestra=sa, tipo=tipo, fuente=src, **dict(zip(ox, map(float, nums.split())))))
with open('aburra_tabla1.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
M = dict(Al2O3=101.96, CaO=56.08, Na2O=61.98, K2O=94.2, P2O5=141.94)
dif = []
for r in rows:
    a, c, n, k, p = (r[x]/M[x] for x in ('Al2O3','CaO','Na2O','K2O','P2O5'))
    cs = max(c - 10/3*p, 0)  # CaO total menos el de la apatita
    dif.append((abs(100*a/(a+cs+n+k) - r['CIA']), r['muestra']))
dif.sort(reverse=True)
print(len(rows), 'muestras; dif. mediana', round(dif[len(dif)//2][0], 2), '; >3 puntos:', [(m, round(d,1)) for d, m in dif if d > 3])
