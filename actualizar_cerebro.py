#!/usr/bin/env python3
"""Actualiza CEREBRO.md: sección 8 (vistas de stats.js) y, si se da un JSON exportado del sitio, sección 7 (preferencias).
Uso: python3 actualizar_cerebro.py [mis_calificaciones.json]"""
import json, re, sys, os, datetime, collections
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
def cargar_js(f, var):
    t = open(f, encoding="utf8").read(); i = t.index("=") + 1
    return json.loads(t[i:].rstrip().rstrip(";").split("\nwindow.")[0].rstrip().rstrip(";"))
def reemplazar(txt, ini, fin, nuevo):
    return re.sub(re.escape(ini) + r".*?" + re.escape(fin), ini + "\n" + nuevo + "\n" + fin, txt, flags=re.S)
txt = open("CEREBRO.md", encoding="utf8").read(); hoy = datetime.date.today().isoformat()
try:
    S = cargar_js("stats.js", "STATS"); v = sorted(S["videos"], key=lambda x: -x["vistas"])
    filas = "\n".join(f"| {x['titulo']} | {x['vistas']:,} |" for x in v)
    med = sorted(x["vistas"] for x in v)[len(v)//2]
    top = v[0]["titulo"]
    bloque = (f"Actualizado: {S['actualizado'].replace('T',' ')} · últimos {len(v)} videos · mediana {med:,} vistas · más visto: «{top}» [OBS]\n\n"
              f"| Video | Vistas |\n|---|---|\n{filas}\n\n_Solo vistas públicas: no sabemos retención ni CTR. Las diferencias entre videos son orientativas [HIP]._")
    txt = reemplazar(txt, "<!-- DATOS_VIVOS_INICIO -->", "<!-- DATOS_VIVOS_FIN -->", bloque)
except Exception as e:
    print("sin stats:", e)
if len(sys.argv) > 1:
    R = json.load(open(sys.argv[1])); I = cargar_js("datos_ideas.js", "IDEAS")
    por = {i["id"]: i for i in I}; L = collections.Counter(); D = collections.Counter(); nl = nd = 0
    def rasgos(i):
        c = i.get("costo_max"); b = "?" if c is None else "bajo (≤$3,000)" if c <= 3000 else "medio (≤$8,000)" if c <= 8000 else "alto"
        return [f"Enseñanza: {i['tipo']}", f"Costo {b}", f"Estado: {i['estado']}"] + [f"Palanca: {p}" for p in i.get("palancas", [])]
    for k, r in R.items():
        i = por.get(k); v_ = r.get("v") if isinstance(r, dict) else None
        if not i or v_ not in ("bueno", "malo"): continue
        (L if v_ == "bueno" else D).update(rasgos(i)); nl += v_ == "bueno"; nd += v_ == "malo"
    todos = sorted(set(L) | set(D), key=lambda f: -(L[f] - D[f]))
    filas = "\n".join(f"| {f} | {L[f]} 👍 / {D[f]} 👎 |" for f in todos if L[f] + D[f] >= 2)
    gustan = [f for f in todos if L[f] - D[f] >= 2][:5]; no = [f for f in reversed(todos) if D[f] - L[f] >= 2][:5]
    bloque = (f"Actualizado {hoy} con {nl} ideas buenas y {nd} malas [TOPETE].\n\n"
              f"- **Le gusta:** {', '.join(gustan) or 'aún sin patrón claro'}\n- **No le gusta:** {', '.join(no) or 'aún sin patrón claro'}\n\n"
              f"| Rasgo (≥2 casos) | Buenas / Malas |\n|---|---|\n{filas or '| — | — |'}")
    txt = reemplazar(txt, "<!-- PREFERENCIAS_INICIO -->", "<!-- PREFERENCIAS_FIN -->", bloque)
    txt = txt.replace("|---|---|---|---|\n", f"|---|---|---|---|\n| {hoy} | Se actualizan preferencias de Topete con {nl}👍/{nd}👎 calificaciones. | [TOPETE] | Calificaciones exportadas del sitio |\n", 1)
open("CEREBRO.md", "w", encoding="utf8").write(txt); print("CEREBRO.md actualizado")
