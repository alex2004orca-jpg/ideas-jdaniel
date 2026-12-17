#!/usr/bin/env python3
"""Une aportes/*.json (un arreglo de ideas por IA y día, p. ej. claude_2026-12-18.json) en ideas_aportadas.js.
Valida formato, rechaza repetidos (contra las 200 ideas base y contra lo ya aceptado) y deja el registro en aportes/_rechazadas.log."""
import json, os, re, sys, glob, unicodedata, datetime
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
TIPOS = ['Apoyar lo local','Familia','Generosidad','Gratitud','Honestidad','Humildad','No juzgar / prejuicio','Perdón','Perseverancia','Ser uno mismo']
AUTORES = ['Claude','Codex','Gemini','Topete','Daniel']
OBLIG = ['autor','titulo','tipo','miniatura','ensenanza','premisa','momento','gancho','permisos','costo','dificultad']
def norm(s): return re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", str(s).lower()).encode("ascii", "ignore").decode()).strip()
t = open("datos_ideas.js", encoding="utf8").read(); base = json.loads(t[t.index("=")+1:].split("\nwindow.DOCS")[0].rstrip().rstrip(";"))
vistos = {norm(i["titulo"]) for i in base}; aceptadas = []; log = []
for f in sorted(glob.glob("aportes/*.json")):
    try: data = json.load(open(f, encoding="utf8"))
    except Exception as e: log.append(f"{f}: JSON inválido ({e})"); continue
    if isinstance(data, dict): data = data.get("ideas", [])
    fecha = re.search(r"\d{4}-\d{2}-\d{2}", f); fecha = fecha.group(0) if fecha else ""
    data = data[:50]  # máximo 50 por archivo y día
    for n, a in enumerate(data, 1):
        a = {re.sub(r"\s*\(.*?\)", "", str(k)).strip().lower(): v for k, v in a.items()}  # tolera «costo (MXN)»
        err = [k for k in OBLIG if not str(a.get(k, "")).strip()]
        if err: log.append(f"{f} #{n} «{a.get('titulo','?')}»: faltan {err}"); continue
        if a["autor"] not in AUTORES: log.append(f"{f} #{n}: autor inválido"); continue
        if a["tipo"] not in TIPOS: log.append(f"{f} #{n}: tipo inválido «{a['tipo']}»"); continue
        if len(a["miniatura"].split()) > 6 or len(a["titulo"]) > 110 or len(a["ensenanza"]) < 30: log.append(f"{f} #{n}: longitud fuera de regla"); continue
        k = norm(a["titulo"])
        if k in vistos: log.append(f"{f} #{n}: título repetido «{a['titulo']}»"); continue
        vistos.add(k); a = {x: a[x] for x in OBLIG}; a["fecha"] = fecha; aceptadas.append(a)
open("ideas_aportadas.js", "w", encoding="utf8").write("// Generado por fusionar_aportes.py desde aportes/*.json. No editar a mano.\nwindow.APORTES = " + json.dumps(aceptadas, ensure_ascii=False, indent=1) + ";\n")
if log: open("aportes/_rechazadas.log", "a", encoding="utf8").write(f"# {datetime.datetime.now():%F %H:%M}\n" + "\n".join(log) + "\n")
print(f"{len(aceptadas)} aportes aceptados, {len(log)} rechazados")
