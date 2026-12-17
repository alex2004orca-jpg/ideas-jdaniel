#!/usr/bin/env python3
"""Actualiza CEREBRO.md: sección 8 (vistas de stats.js) y, si se da un JSON exportado del sitio, sección 7 (preferencias).
Uso: python3 actualizar_cerebro.py [mis_calificaciones.json]"""
import re, json, re, sys, os, datetime, collections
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
    PN = ["Promesa corta","Escala visible","De poco a mucho","Lugar conocido","Contraste extremo","Reloj o tope","Dilema","Participa la gente","Cameo","Nostalgia mexicana","Curiosidad abierta","Emoción compartible"]
    for i in I:
        i["palancas"] = [PN[int(m.group(1)) - 1] if (m := re.match(r"P(\d+)", p)) and 0 < int(m.group(1)) <= 12 else p for p in i.get("palancas", [])]
    PREF = {"Codex": "T", "Gemini": "G", "Claude": "C", "Topete": "P", "Daniel": "D"}; cont = {"Claude": 200}
    try:
        for a in cargar_js("ideas_aportadas.js", "APORTES"):   # mismos ids que asigna el sitio (autor + contador)
            cont[a["autor"]] = cont.get(a["autor"], 0) + 1
            I.append({"id": PREF.get(a["autor"], "X") + str(cont[a["autor"]]).zfill(3), "titulo": a["titulo"], "tipo": a["tipo"], "palancas": a.get("palancas", []) if isinstance(a.get("palancas"), list) else [], "estado": "Aporte", "costo_max": None})
    except Exception as e:
        print("sin aportes:", e)
    por = {i["id"]: i for i in I}; L = collections.Counter(); D = collections.Counter(); nl = nd = nq = 0; gu = []; no = []; qz = []; notas = []
    PESO_QUIZA = 0.4   # «tal vez me gusta»: cuenta como un 👍 débil
    def rasgos(i):
        c = i.get("costo_max"); b = "?" if c is None else "bajo (≤$3,000)" if c <= 3000 else "medio (≤$8,000)" if c <= 8000 else "alto"
        return [f"Enseñanza: {i['tipo']}", f"Costo {b}"] + [f"Palanca: {p}" for p in i.get("palancas", [])]
    for k, r in R.items():
        i = por.get(k); v_ = r.get("v") if isinstance(r, dict) else None
        if not i or v_ not in ("bueno", "malo", "quiza"): continue
        if r.get("nota"): notas.append(f"«{i['titulo']}»: {r['nota'][:160]}")
        w = PESO_QUIZA if v_ == "quiza" else 1
        for f in rasgos(i): (D if v_ == "malo" else L)[f] += w
        if v_ == "bueno": nl += 1; gu.append(i["titulo"])
        elif v_ == "malo": nd += 1; no.append(i["titulo"])
        else: nq += 1; qz.append(i["titulo"])
    if nl + nd + nq == 0:
        print('sin calificaciones todavía; preferencias sin cambios'); open('CEREBRO.md','w',encoding='utf8').write(txt); sys.exit(0)
    todos = sorted(set(L) | set(D), key=lambda f: -(L[f] - D[f]))
    filas = "\n".join(f"| {f} | {L[f]:.1f} a favor / {D[f]:.1f} en contra |" for f in todos if L[f] + D[f] >= 2)
    gustan = [f for f in todos if L[f] - D[f] >= 2][:6]; nogus = [f for f in reversed(todos) if D[f] - L[f] >= 2][:6]
    ej = lambda xs: "; ".join(f"«{x}»" for x in xs[:6]) or "—"
    bloque = (f"Actualizado {hoy} con {nl} ideas que SÍ le gustan, {nd} que NO y {nq} «tal vez» (cuentan como un 👍 débil, peso {PESO_QUIZA}) [TOPETE].\n\n"
              f"- **Le gusta:** {', '.join(gustan) or 'aún sin patrón claro'}\n- **No le gusta:** {', '.join(nogus) or 'aún sin patrón claro'}\n"
              f"- **Ejemplos que le gustaron:** {ej(gu)}\n- **Ejemplos que NO le gustaron (evitar parecidas):** {ej(no)}\n- **Dudó:** {ej(qz)}\n"
              + ("- **Sus notas:** " + " · ".join(notas[:8]) + "\n" if notas else "")
              + f"\n| Rasgo (≥2 casos) | Balance |\n|---|---|\n{filas or '| — | — |'}\n\n**Instrucción para las IAs:** al generar ideas, favorece los rasgos de «Le gusta», evita los de «No le gusta» y no repitas parecidas a los ejemplos rechazados.")
    txt = reemplazar(txt, "<!-- PREFERENCIAS_INICIO -->", "<!-- PREFERENCIAS_FIN -->", bloque)
    txt = txt.replace("|---|---|---|---|\n", f"|---|---|---|---|\n| {hoy} | Preferencias de Topete actualizadas: {nl} sí, {nd} no, {nq} tal vez. | [TOPETE] | Calificaciones exportadas del sitio |\n", 1)
open("CEREBRO.md", "w", encoding="utf8").write(txt); print("CEREBRO.md actualizado")
