# Inventario y métricas comparativas

# Inventario – 10 videos de JDaniel (lista dada por Topete)

Metadatos leídos el 2026-12-11 con yt-dlp `--skip-download` (solo datos públicos, sin descargar video).
Tamaño = aproximado a 720p (video+audio), según yt-dlp.

| # | ID | Título | Publicado | Duración | Tamaño aprox. 720p | Fuente de copia | Cobertura |
|---|----|--------|-----------|----------|--------------------|-----------------|-----------|
| 1 | gkzCMS9UX9o | Llevé a 100 Clientes a Negocios a Punto de Quebrar | 2026-11-17 | 30:01 | 257 MB | pendiente | 0 % |
| 2 | dt8-vlr2lyg | Pasé Una Noche SOLO en la Ciudad Más Peligrosa del Mundo | 2026-11-04 | 23:00 | 257 MB | pendiente | 0 % |
| 3 | rRrL1UKjXS8 | Compré Una Moto Con $1 Peso | 2026-10-03 | 34:16 | 249 MB | pendiente | 0 % |
| 4 | rVdb_e2Ew00 | Pase La Noche En Los Juegos de Mcdonalds Sin Que Nadie Supiera | 2026-09-24 | 17:37 | 81 MB | pendiente | 0 % |
| 5 | G0MCyR536E4 | Vendí Nopales Hasta Comprar un iPhone | 2026-09-20 | 25:24 | 194 MB | pendiente | 0 % |
| 6 | ls0cy2qbKfQ | Me Infiltré en una Batalla de Aura | 2026-08-31 | 17:40 | 134 MB | pendiente | 0 % |
| 7 | pCmkB6wJzSI | Comí Solo Comida Rápida por un Día pero Mi Presupuesto se Duplica Cada Hora | 2026-08-20 | 19:41 | 143 MB | pendiente | 0 % |
| 8 | Z4koWx6BAp4 | Estuve 30 Horas Dentro de un Tinaco | 2026-08-19 | 21:17 | 169 MB | pendiente | 0 % |
| 9 | V5wsTwEhUGI | Llevé 100 Clientes a Negocios al Borde de la Quiebra | 2026-08-17 | 25:58 | 215 MB | pendiente | 0 % |
| ~~10~~ | kD4IfloaGi4 | Puse a Prueba a los Negocios Para Ver Si Me Estafaban | 2026-08-14 | 21:33 | 123 MB | **excluido por decisión de Topete (2026-12-12)**; archivos enviados a la Papelera | — |

Total: 236 min 27 s (≈3 h 56 min), ≈1,82 GB a 720p. Enlaces: https://www.youtube.com/watch?v=<ID>
Canal: JDaniel. `copias_locales/` estaba vacía al empezar.


# Métricas comparadas (automáticas, antes de correcciones manuales)

Fuente: `evidencia/<NN>/metricas.json → v2_graduales` (cortes duros + graduales) y `audio/loudness_resumen.txt` (EBU R128), `audio/cama.tsv`. Las cifras corregidas a mano (falsos positivos y cortes ocultos) están en cada `analisis/<NN>/ficha.md`.

| Video | min | tomas v2 | mediana s | cortes/min 0–30 s | 30–60 s | desarrollo | cierre (últ. 2 min) | LUFS int. | LRA | pico dBFS | % ventanas con pulso rítmico |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 01_gkzCMS9UX9o | 30.0 | 457 | 2.59 | 30.0 | 26.0 | 14.7 | 15.0 | -12.7 | 9.6 | 3.2 | 10 |
| 02_dt8-vlr2lyg | 23.0 | 322 | 2.95 | 66.0 | 14.0 | 12.5 | 15.5 | -14.1 | 7.9 | 2.0 | 7 |
| 03_rRrL1UKjXS8 | 34.3 | 397 | 2.9 | 24.0 | 16.0 | 11.2 | 13.0 | -13.3 | 8.8 | 2.1 | 5 |
| 04_rVdb_e2Ew00 | 17.6 | 149 | 4.0 | 22.0 | 6.0 | 8.8 | 2.5 | -13.4 | 2.6 | -4.2 | 2 |
| 05_G0MCyR536E4 | 25.4 | 323 | 2.64 | 18.0 | 30.0 | 12.1 | 14.0 | -12.8 | 10.2 | 1.1 | 4 |
| 06_ls0cy2qbKfQ | 17.7 | 310 | 2.25 | 36.0 | 16.0 | 15.1 | 30.5 | -14.0 | 11.1 | 1.1 | 10 |
| 07_pCmkB6wJzSI | 19.7 | 212 | 3.55 | 30.0 | 18.0 | 10.3 | 7.5 | -14.2 | 9.5 | 3.0 | 7 |
| 08_Z4koWx6BAp4 | 21.3 | 216 | 3.08 | 20.0 | 24.0 | 10.0 | 5.5 | -14.8 | 8.9 | 1.0 | 5 |
| 09_V5wsTwEhUGI | 26.0 | 399 | 2.9 | 28.0 | 4.0 | 14.9 | 19.5 | -12.2 | 6.5 | 2.7 | 8 |

Mediana de medianas de toma: 2.925 s · Mediana de cortes/min en 0–30 s: 26.0 · en desarrollo: 11.649999999999999

Nota: el video 10 se excluyó del análisis (decisión de Topete, 2026-12-12). La línea de medianas de arriba se calculó con los 10 videos; ver `patrones_estilo.md` para las cifras de 9.


---
# Qué se aprendió (resumen)

# Edición J Daniel — qué se hizo, qué se vio y qué se aprendió

Fecha: 2026-12-11 al 2026-12-12 · Para: Pana Topete · Canal analizado: JDaniel (9 videos largos)

## 1. Qué se pidió
Entender cómo construye su estilo JDaniel (edición, gráficos, rotoscopía, música, storytelling, retención) para aplicarlo a videos **originales** de Pana Topete. Entregables: skill «Edición J Daniel», plantilla «Edición estilo JDaniel.md» y, después, este archivo y los PDF.

## 2. Dónde está cada cosa (esta carpeta lo guarda todo)
| Ruta | Contenido |
|---|---|
| `SKILL.md` | La skill con el estilo, cifras, recetas por efecto y checklist. Copia instalada y activa en `~/.claude/skills/edicion-j-daniel/` |
| `Edición estilo JDaniel.md` | Plantilla lista para un video nuevo (gancho de 30 s segundo a segundo, bloques, sistema visual, sonido, verificación) |
| `Analisis_estilo_JDaniel.pdf` | Skill + plantilla + inventario + métricas + 9 fichas (107 pág.) |
| `Anexo_registro_JDaniel.pdf` | Tabla de tomas, gráficos, rotoscopía y sonido de cada video (114 pág.) |
| `copias_locales/NN_ID/video.mp4` | Los 9 videos descargados a 720p (1,6 GB) |
| `evidencia/NN_ID/` | `hojas/` (gancho a 4 fps, 1 fps por minuto, primer fotograma de cada toma), `extra/` (fotogramas a 5–20 fps de momentos clave), `tomas.csv` y `tomas_v2.csv` (cortes), `candidatos.csv`, `scores*.tsv`, `metricas.json`, `audio/` (transcripción Whisper, sonoridad, golpes, silencios, espectros, `cama.tsv`) |
| `analisis/NN_ID/` | `ficha.md` (análisis) y `tomas.md`, `graficos.md`, `roto.md`, `sonido.md`, `resumen_registro.md` (registro) |
| `analisis/comparativa_metricas.md` | Tabla comparativa automática |
| `inventario/inventario_videos.md` | Títulos, enlaces, duración, fuente |
| `progreso/` | `ESTADO.md`, bitácora de carriles y la nota del tope de uso |
| `scripts/` | Programas usados (ver §7) y las instrucciones que se dieron a los agentes |
| `prueba_plantilla/` | Prueba con material propio (crudo del room tour) |
| `prueba_voz/` | Prueba de voz local con permiso de JDaniel (según Topete) |

Videos (NN = prefijo de carpeta): 01 gkzCMS9UX9o · 02 dt8-vlr2lyg · 03 rRrL1UKjXS8 · 04 rVdb_e2Ew00 · 05 G0MCyR536E4 · 06 ls0cy2qbKfQ · 07 pCmkB6wJzSI · 08 Z4koWx6BAp4 · 09 V5wsTwEhUGI. Enlace: `https://www.youtube.com/watch?v=<ID>`.
**Video 10** (kD4IfloaGi4) se excluyó por decisión de Topete; sus archivos están en la Papelera de macOS.

## 3. Cómo se trabajó
1. **Descarga** con yt-dlp (ya instalado) a 720p, solo para análisis local; autorizada por Topete. Nada se subió a terceros.
2. **Extracción automática** (`scripts/extraer.py`): cortes por cambio de escena (umbral 0,30), cambios suaves, hojas de contacto con tiempo impreso, sonoridad EBU R128, silencios, golpes, espectrogramas y audio para Whisper.
3. **Segunda pasada** (`scripts/graduales.py`): detecta transiciones con desenfoque o barrido que la primera no veía.
4. **Transcripción** con mlx-whisper (large-v3-turbo). La primera salió con bucles de alucinación («¡Uy!», «Ya»); se rehízo con `--condition-on-previous-text False`. La versión rota está en `evidencia/*/audio/whisper_v1/`.
5. **Cama sonora** (`scripts/cama.py`): mide lo que suena entre palabras y si hay pulso rítmico, para inferir música sin escucharla.
6. **Registro por video** con subagentes Sonnet (tablas de tomas, gráficos, rotoscopía, sonido) y **ficha de análisis** con Opus, verificando el registro contra los fotogramas.
7. Topete pidió ahorrar uso: Sonnet para lo repetitivo, Opus para analizar, y un tope de uso del 30 % (luego 50 %) de la ventana de 5 horas.

## 4. Lo que se vio (resumen; detalle y timecodes en `SKILL.md` y las fichas)
- **Ritmo:** gancho a 20–66 cortes/min (típico 26–32); desarrollo a 10–15; mediana de toma ≈ 2,6–3,1 s. Acelera cuando la historia no avanza (gancho, montajes, patrocinio) y **no corta** en lo real (llamadas, malas noticias): tomas de 1–2 minutos (`02@17:37`, `03@29:36`, `05@14:49`).
- **Gancho:** tráiler de 30 s: premisa en imágenes-símbolo, regla, adelanto del clímax, prueba externa o cifra y una curiosidad abierta que se paga al final con el mismo plano (`01@0:24.07→22:06`, `04@0:09.17=17:00`). Cada corte cae en la primera palabra de la frase.
- **Gráficos:** palabras 3D gigantes (blanco, palabra clave en rojo con glow), objetos 3D tipo emoji, contador (HUD) fijo que sube **y baja**, tarjetas de reglas/objetivo/reseña ≤ 11 s, subtítulos blancos (Daniel) y amarillos (otros), marco REC para lo oculto, pixelado para ocultar pruebas, B/N para reveses, memes como remate.
- **Rotoscopía:** casi no hay. Un acento de ~1 s (`06@0:15.1–16.0`); el resto son capas planas, mosaico, congelados con silueta neón y stickers.
- **Sonido:** mezcla de −12 a −15 LUFS con picos sobre 0 dBFS en 7 de 9; golpes en gráficos y al volver de negros; silencio corto antes del remate (`07@15:48.8`); música fuera en el clímax o la mala noticia; montaje a tempo sin voz (`06@16:02`).
- **Estructura:** regla → intento → revés → re-promesa a mitad → clímax → a veces falso final (`03@27:26→29:36`) → cierre corto casi sin llamado a suscribirse.
- **Qué no copiar:** promesas que no se cumplen (`08` «30 horas» vs 20:05:00; `09` $3,035 vs $10,000), romper la regla del reto, picos > 0 dBFS, erratas.
- **Hallazgos de método:** el detector automático pierde cortes tapados por barridos o destellos (unos 55 en el 01) y sobrecuenta con cámara en mano; las cifras llevan margen.

## 5. Estado de cobertura
- **9 videos analizados completos** (registro + ficha), con las limitaciones anotadas en cada ficha (hojas a 1 fps, minutos que citan el registro, cortes de salto posibles en planos fijos largos).
- **0 videos parciales.** **1 excluido** (el 10).
- **Prueba de la plantilla:** parcial (FFmpeg, 32 s). No se probaron gráficos 3D, HUD, tarjetas, rotoscopía ni mezcla con música; tampoco se abrieron Premiere, After Effects, Final Cut ni CapCut.
- **Comparación automática entre los 9 con Opus:** se detuvo por uso; la síntesis de estilo se armó a mano desde las fichas, por lo que algunos conteos «n/9» pueden subir.

## 6. Lo que NO se pudo verificar
- **El audio nunca se escuchó.** Música, ducking y efectos son inferencias de niveles, espectros y huecos entre palabras (marcadas `[INF]`/`[INDIRECTO]`).
- **Retención:** sin acceso a YouTube Studio; todo es hipótesis de retención, sin porcentajes ni curvas.
- **Conteo fino de tomas** y cortes de menos de 1 s fuera del gancho.
- **Nombres de pistas musicales:** no se identificó ninguna.

## 7. Herramientas
Instaladas (no se instaló nada nuevo): FFmpeg 6.0 + ffprobe + yt-dlp + mlx-whisper + HyperFrames (`Editor de IA/bin/` y `.venv-whisper/`), Premiere Pro 2026/2027, After Effects 2026/2027, Final Cut Pro, CapCut, Blender, Chrome (se usó en modo headless para los PDF). No hay tesseract.
Scripts: `extraer.py`, `graduales.py`, `cama.py`, `todo.sh`, `whisper_pend.sh`, `hacer_pdf.py` (conversor Markdown→PDF propio), `instrucciones_*.md` (lo que se le pidió a cada agente).
Repetir con un video propio: `python3 -I scripts/extraer.py <carpeta_con_video.mp4> <carpeta_salida>`.

## 8. Reglas respetadas
Sin sudo, sin leer .env/credenciales/Llavero, sin instalar ni contratar, sin telemetría, sin subir archivos privados. **No se reutiliza metraje, música, gráficos ni guiones de JDaniel** en los videos de Topete: se copian técnicas, no material.

## 9. Prueba de voz (nota aparte)
Topete pidió clonar la voz de JDaniel y dijo tener su permiso (no verificado por mí). Con el motor local «Voz Local para Claude» se generó `prueba_voz/voz_de_daniel.wav` («Esta es la voz de Daniel», 1,6 s) usando 27 s de referencia del video 01 (20:54–21:21). **No se escuchó el resultado**; si suena mal, lo recomendable es pedirle a JDaniel 2–5 min de su voz sola y limpia. Uso solo con su aprobación; no publicar.

## 10. Cómo usarlo en un video nuevo
Pide «edición estilo JDaniel» (la skill se activa sola), copia `Edición estilo JDaniel.md` al proyecto, llénala antes de editar, monta el cuerpo primero y el gancho al final con los mejores planos del cuerpo, mide con `extraer.py` y revisa el checklist del final de `SKILL.md`.
