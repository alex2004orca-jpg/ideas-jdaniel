---
name: edicion-j-daniel
description: Estilo de edición "JDaniel" medido en 9 videos largos y cómo aplicarlo a videos ORIGINALES de Pana Topete — ritmo de cortes, gancho de 30 s, gráficos, contadores, rotoscopía, sonido, color y estructura de retención, con recetas por efecto (FFmpeg, Premiere, After Effects, Final Cut, CapCut) y checklist. Úsala cuando Topete pida "edición estilo JDaniel", "edición estilo", "edítalo como JDaniel", "estilo J Daniel", un gancho/ritmo/gráficos "como JDaniel", o rellenar la plantilla "Edición estilo JDaniel.md".
---

# Edición J Daniel

**Estado (2026-12-12):** basada en evidencia de **9 videos** (el 10 se excluyó por decisión de Topete). Cada dato lleva etiqueta:
**[OBS]** visto o medido con timecode · **[INF]** inferido · **[PEND]** no verificado.
**Límite importante:** nadie escuchó el audio. Lo sonoro sale de sonoridad EBU R128, espectro, huecos entre palabras y transcripción (Whisper), así que es **[INF]** salvo niveles medidos. Retención = **hipótesis** (no hay datos de YouTube Studio).

Carpeta base: `[ruta local] TOPETE/Edición J Daniel/`. Evidencia completa: `analisis/<NN_ID>/ficha.md` (+ `tomas.md`, `graficos.md`, `roto.md`, `sonido.md`), `evidencia/<NN_ID>/` (hojas de fotogramas, métricas, transcripción), `analisis/comparativa_metricas.md`. Plantilla: `Edición estilo JDaniel.md`.

## Videos de referencia
| NN | Video | Dur. | Enlace (añade `&t=SEGUNDOSs`) |
|---|---|---|---|
| 01 | Llevé a 100 Clientes a Negocios a Punto de Quebrar | 30:01 | https://www.youtube.com/watch?v=gkzCMS9UX9o |
| 02 | Pasé Una Noche SOLO en la Ciudad Más Peligrosa | 23:00 | https://www.youtube.com/watch?v=dt8-vlr2lyg |
| 03 | Compré Una Moto Con $1 Peso | 34:16 | https://www.youtube.com/watch?v=rRrL1UKjXS8 |
| 04 | Pasé la Noche en los Juegos de McDonald's | 17:37 | https://www.youtube.com/watch?v=rVdb_e2Ew00 |
| 05 | Vendí Nopales Hasta Comprar un iPhone | 25:24 | https://www.youtube.com/watch?v=G0MCyR536E4 |
| 06 | Me Infiltré en una Batalla de Aura | 17:40 | https://www.youtube.com/watch?v=ls0cy2qbKfQ |
| 07 | Comida Rápida, Presupuesto x2 Cada Hora | 19:41 | https://www.youtube.com/watch?v=pCmkB6wJzSI |
| 08 | Estuve 30 Horas Dentro de un Tinaco | 21:17 | https://www.youtube.com/watch?v=Z4koWx6BAp4 |
| 09 | Llevé 100 Clientes a Negocios al Borde de la Quiebra | 25:58 | https://www.youtube.com/watch?v=V5wsTwEhUGI |

Notación: `05@10:48.7` = video 05, minuto 10:48.7.

---

## 1. El estilo en una página
1. **Gancho = tráiler de 20–30 s a 20–66 cortes/min** que promete, enseña prueba y deja algo oculto (9/9).
2. **El ritmo baja después del primer minuto** a ~10–15 cortes/min y **se frena del todo en los momentos "verdad"**: llamadas, confesiones, malas noticias, en una sola toma larga (7/9).
3. **Un marcador fijo de la meta** (dinero, horas, días) en una esquina, que sube y **también baja** (6/9).
4. **Gráficos grandes, 3D y saturados** que entran pegados a la palabra que nombran (±0,1 s), sobre todo en el gancho (6/9).
5. **Subtítulos siempre**: blanco para Daniel y **amarillo para los demás**; desaparecen en tarjetas, el cierre emotivo y el montaje final.
6. **Capítulos marcados por un recurso fijo**: negro + silencio + golpe, tarjeta de OBJETIVO/REGLAS, relojes o tarjetas de lugar (8/9).
7. **Una segunda línea de tiempo**: Daniel a cámara en estudio o croma, o voz en off grabada después, para explicar o saltar (4/9).
8. **Rotoscopía casi nula.** Es todo capas planas, mosaico, B/N, congelados y stickers. La roto real aparece en un solo momento corto (1–2/9).
9. **Mezcla fuerte**: −12 a −15 LUFS integrados y picos por encima de 0 dBFS en 7/9. Sin música de fondo dominante, con golpes en gráficos y en la vuelta de los negros.
10. **Estructura de reto**: regla → intento → revés (B/N) → re-promesa a mitad → clímax → a veces falso final → cierre corto, casi nunca con llamado a suscribirse.

## 2. Ritmo de corte (cifras corregidas a mano: falsos positivos fuera, cortes ocultos añadidos)
| NN | Tomas reales (margen) | Mediana toma | Cortes/min 0–30 s | 30–60 s | Desarrollo | Cierre (últ. 2 min) |
|---|---|---|---|---|---|---|
| 01 | ≈454 [OBS] (495–510 con barridos ocultos) | 2,6 s | 30 (~38 con ocultos) | 26 | ~15 | 15 |
| 02 | 314 (311–318) | 2,9 s | **66** | 14 | 12,1 | 15,5 |
| 03 | ≈378 (377–382) | 3,1 s | 26 | 16 | 10,6 | 12 |
| 04 | 161 (158–169) | ~4 s | 24 | 6 | 3–8 desde 5:42 | 2,5 |
| 05 | 341 (329–360) | 2,7 s | 24 | 32 | 12,7 | 13,9 |
| 06 | ≥327 (330–360) | ~2,3 s | 36 | 16 | ~15 | 30 (montaje) |
| 07 | 232 (230–240) | ~3,5 s | 30 | 18 | 11,4 | 8,5 |
| 08 | 235 (232–245) | 3,1 s | 20 | 26 | 10,8 | 7 |
| 09 | ≥416 (416–455) | 2,9 s | 32 | 12 | ~15 | ~19 |

**Lectura [OBS]:** mediana de toma de ~2,6–3,1 s en todo el video. Gancho a 20–66 cortes/min (típico **~26–32**). Desarrollo a **10–15**. Los minutos más rápidos son montajes de trabajo o patrocinio (`03@1:00` 32 tomas/min, `04@2:55–4:35` ~20/min, `06@16:02–16:12` un corte cada 0,43 s). Los más lentos son escenas reales: `02@17:37–19:49` toma de 132 s, `03@29:36` toma de 77,6 s con la mala noticia, `05@14:49–16:14` llamada de 85 s, `04@14:21–15:29` llamada de 67,8 s, `07@13:12–14:04` 53 s fijo.

**Regla del estilo:** acelera cuando la historia **no** avanza (gancho, montajes, logística, patrocinio). **Deja respirar** cuando lo que pasa es real.

**Cortes escondidos [OBS]:** muchos cortes van tapados con barridos desenfocados, whips, flashes o el destello de un gráfico. El detector automático perdió unos 55 en el 01 (`01@24:03`, `01@25:29.5`), y en el 03 los saltos de selfie caen bajo los destellos de recompensa (`03@16:10.7`, `03@16:27.4`).

## 3. El gancho (0–30 s)
**Estructura que se repite [OBS 9/9]:**
| Seg. | Qué pasa | Ejemplos |
|---|---|---|
| 0–5 | **Premisa en imágenes-símbolo**: una por palabra clave, cortando en la sílaba. Palabras 3D gigantes u objetos 3D sobre fachadas o lugares. | `09@0:00.6–3.7` (iconos en fachadas, QUEBRAR a 3.70 cuando dice "quebrar" a 3.66); `01@0:00.8–4.3` igual; `06@0:01.75–5.5`; `03@0:00–4.8` (moneda + moto tapada + contador a 30:00:00); `07@0:01.87–4.61` (flashes de 0,3–0,5 s) |
| 5–10 | **Regla o mecánica**: tarjeta de reglas, mapa de paradas, inventario, reloj de inicio | `05@0:08.75–16.4` (REGLAS 3 líneas), `09@0:08.3` (tarjetas en mapa), `07@0:07–10.25` (logos → "$????" → ruleta) |
| 8–20 | **Adelanto del clímax**, a veces en otro orden, censurado o pixelado | `02@0:00–11.8` (selfie del clímax de 17:01), `04@0:09.17` (= `17:00`), `08@0:02.2–5.7` (pantalla triple pixelada) |
| 15–25 | **Prueba externa o cifra**: contador de dinero, noticiero, capturas | `02@0:14.85–25.2` (ráfaga de noticias), `09@0:18.4` (contador en "compremos") |
| 20–30 | **Curiosidad abierta** que tarda en pagarse, y negro o golpe para cerrar el tráiler | `01@0:20.98` "pero nos quiso estafar" → paga en `22:06`; `01@0:24.07` calculadora pixelada → legible en `22:06`; `06@0:05.9–7.2` negro + hueco de audio |

**Sincronía [OBS]:** en el gancho cada corte cae en la **primera palabra de la frase** (±0,1 s): `01@8.63, 15.56, 18.77, 20.98`. La palabra gigante entra ±0,05 s sobre la palabra dicha (`09@3.66→3.70`). La voz no baja de −19 LUFS en el gancho del 01 y el primer silencio llega en `01@0:35`.

**Dónde se puede perder la atención (hipótesis):** el 09 no deja una curiosidad de largo plazo (solo "quédense", `09@0:53`) y su tramo flojo es `09@9:38–12:35`. El 01, que repite el formato tres meses después, lo corrige con el "pero…" de `01@0:20.98`. El 03 tiene un valle en `18:00–24:00`. El 01 lo tiene en `23:36–26:40`, después de cerrar la incógnita principal.

## 4. Arquitectura narrativa y retención
| Recurso | n/9 | Ejemplos | Cuándo usarlo / evitarlo |
|---|---|---|---|
| **Marcador fijo (HUD) de la meta** | 6 (02,03,05,07,08 + relojes en 04) | `02@1:29.45` nace en $300 al centro y viaja a la esquina; `03@30:14` $85,970→$45,970; `05@0:49.65`; `08@2:08–20:44.8`; `04@5:48` relojes tecleados | Siempre que haya cifra, tiempo o intentos. Evítalo si la meta no es medible. **Mantenlo hasta el final** (en el 04 los relojes se acaban a `10:51`) y **cumple la cifra del título** (`08`: "30 horas" contra 20:05:00 → riesgo de confianza) |
| **Adelanto del final o clímax en el gancho, pagado con el mismo clip** | 5 (02,04,07,08,09) | `04@0:09.17`=`17:00`; `02@16:55` vuelve el plano con flecha justo antes del clímax | Siempre que haya un momento fuerte real. Nunca prometas algo que no pasa |
| **Prueba oculta en el gancho (pixelada o tapada) revelada al final** | 3 (01,03,09) | `01@0:24.07→22:06`; `03` moto tapada → `34:12` | Cuando hay cifra u objeto final. El mismo plano en ambos momentos |
| **Re-promesa o tarjeta OBJETIVO a mitad de video** | 4 (01 tarjetas por bloque, 02,05,06) | `05@7:37–7:48` (capítulo + inserto del gancho + regla); `06@5:45` OBJETIVO tras el fracaso de `5:03`; `02@4:33` | Entre el 25 y el 35 % del video o justo después de un fracaso |
| **Narrador en estudio o croma = segunda línea de tiempo** | 4 (01,02,04 + voz en off en 09) | `01@20:54–22:35` (croma sin keyar, otra ropa); `02@12:55`, `17:26`; `04@5:00` | Para saltar tiempo, explicar o tomar postura. Que no pase de ~10 % del video |
| **Toma larga sin cortes en lo "verdadero"** | 7 (02,03,04,05,07,08,09) | `02@17:37`, `03@29:36`, `05@14:49`, `08@13:00–14:57` (reencuadres + gag final) | Llamadas, confesiones, malas noticias. Subtitular todo y quitar música y efectos |
| **Negro (+silencio) como puntuación entre actos** | 6 (02,03,04,05,06,08) | `05@4:34, 6:12, 16:15, 22:32` (golpe al volver); `03@31:08, 32:49`; `04@5:32` negro con diálogo (cámara oculta) | Cambio de lugar, tono o día. 0,4–3,5 s |
| **B/N = revés o testigo** | 5 (02,03,05,06,09) | `05@0:25.6, 22:27, 24:07`; `03@0:11.75` amigo en B/N; `09` "Se fue…" ~1,5 s | Cada vez que algo sale mal. También sirve para tapar a un transeúnte |
| **Falso final antes del giro** | 2 (03,05) | `03@27:26` confeti → `29:36` mala noticia; `05@22:33–23:57` | En el último tercio, solo si el giro es real |
| **Aplazar la respuesta en voz alta** | 1 (06) | `06@15:33.7→17:04.8` | Antes de la lección o el cierre |
| **Patrocinio dentro de la misión** | 2 (02,04) | `02@4:03.4` "$300 MXN" rima con la misión; `04@2:55–4:35` | Ponlo **después** de pagar la primera recompensa |
| **Cierre corto sin llamado a suscribirse** | mayoría | `01@29:47` corte a negro; `05@25:00`; pantalla final solo en `07@19:30` y `04` | Cierre emotivo o lección, sin subtítulos (`06@17:00`) |

## 5. Sistema gráfico
**Tipografía y color [OBS, ver `graficos.md` de cada video]:**
- **Palabra gigante 3D**: sans muy gruesa y redondeada, blanca con bisel o sombra gris. La palabra clave va en **rojo saturado con glow**, y a veces lleva vidrio roto o billetes volando (`01@0:03–4.3` "DE QUEBRAR"). Va al centro, ocupa 40–70 % del ancho y dura 0,5–1,5 s por palabra.
- **Objetos 3D tipo emoji** (torta, pastel, calavera, iPhone, nopal) con glow rosa o blanco sobre la fachada o el lugar pixelado, 0,7 s cada uno (`01@0:00.75–2.75`, `09@0:00.6–2.2`).
- **Subtítulos**: sans bold blanco con contorno negro, en el tercio inferior, 2–5 palabras por bloque. **Amarillo = otra voz** (`04@0:09.4`, `05`, `01`). Se retiran en tarjetas, reglas y cierres.
- **Tarjetas** (reseña "ANÓNIMO"/"SECRETO", REGLAS, OBJETIVO, lugar): pantalla completa sobre el plano propio desenfocado u oscurecido. El texto se arma letra a letra o línea a línea, con frases clave en amarillo o rojo y estrellas que se llenan. **Duración máxima ~10–11 s** (la de 25 s en `09@18:07.9` es demasiado larga). Ejemplos: `01@0:56.75, 9:57, 15:59.9, 23:44.7`; `05@0:08.75`; `06@5:45`.
- **HUD/contador**: cápsula (pill) pequeña arriba a la derecha, con cifra en blanco o verde, cambio con golpe y glow. Tarjeta verde que tiñe el plano 1–2 s en cada escalada (`07@8:52, 11:29, 15:52`).
- **Marco REC / cámara** (esquinas, "CAM 01", contador), aberración cromática y contrapicado = "esto es en secreto" (`01@0:00.25`, `09@2:08.46, 9:13.7, 18:56`, `08`). Marco VHS para el montaje de recuerdos (`06@15:51–16:53`).
- **Pixelado o mosaico** para ocultar rótulos y pruebas (`01@0:24.07`, `09@0:00.65–3`, `08@0:02.2`) o para censurar (`08@13:36.6` CENSURADO).
- **Flechas y círculos** sobre la amenaza o el detalle (`02@0:00–11.8`, `04` gancho "McDONALDS").
- **Memes y stickers** con cara recortada (`08@7:42–7:59`, `01@2:07.5`, `05@21:12`) como remate, después de una pausa corta.
- **Transiciones**: flash blanco de 2–3 fotogramas en el corte (`09@0:00.63, 1.44, 10.68`), glitch RGB de 1–2 fotogramas cuando entra "lo esperado" (`09@13:36.65`), barrido o desenfoque que esconde el corte (`03@0:15.7`), iris circular (`06@0:03.5`, `09@0:10.44`).

**Color [OBS]:** imagen muy saturada y brillante, blancos quemados en el gancho y gráficos en blanco/rojo/amarillo/verde. El **B/N** es el único cambio de look con significado. El montaje final o el falso final cambia de textura (VHS, letterbox: `05@23:35`). **Funciona sin efectos** en llamadas, confesiones y malas noticias (`05@14:49`, `03@29:36`, `07@13:12`, `02@17:37`): ahí no hay gráficos, solo subtítulo.

## 6. Rotoscopía y máscaras (qué hay de verdad)
- **Roto real, corta y una sola vez [OBS]:** `06@0:15.1–16.0`, la palabra AURA **detrás** del bailarín y una chica (~1 s, en la segunda aparición de la palabra; la primera, `0:03.75–5.75`, va encima). Probables [INF]: `02@3:15.8–17.6` Daniel delante de "GIVEAWAY" y `01@0:04.4–6.9` Daniel recortado sobre el collage de Instagram.
- **No hay** persona recortada delante de texto en 03, 04, 05, 07 y 08 [OBS en `roto.md`].
- **Sí abundan:** congelado + **silueta neón** + fondo B/N + icono en momentos-trofeo (`06@1:49, 10:20`, máximo 4–5 por video), stickers con contorno blanco, mosaico que sigue una cara (`08`), PIP (`04@1:08.45`), pantalla triple (`08@0:02.2`).
- **Conclusión:** la roto es un acento de 1 s, no un sistema. Úsala solo si la palabra clave se repite y hay una persona en primer plano del B-roll propio.

## 7. Sonido [niveles OBS; lo demás INF]
| NN | LUFS int. | LRA | Pico dBFS |
|---|---|---|---|
| 01 | −12,7 | 9,6 | +3,2 |
| 02 | −14,1 | 7,9 | +2,0 |
| 03 | −13,3 | 8,8 | +2,1 |
| 04 | −13,4 | **2,6** | −4,2 |
| 05 | −12,8 | 10,2 | +1,1 |
| 06 | −14,0 | 11,1 | +1,1 |
| 07 | −14,2 | 9,5 | +3,0 |
| 08 | −14,8 | 8,9 | +1,0 |
| 09 | −12,2 | 6,5 | +2,7 |
- **Golpe (impacto/whoosh) en cada gráfico grande y en cada vuelta del negro** (`05@4:35, 16:17`; `03` destellos de recompensa).
- **Silencio corto antes del remate**: `07@15:48.8` 1,06 s de silencio → golpe más fuerte (`15:50.2`) → tarjeta $1,280 (`15:52`), todo dentro de una sola toma. `08@7:52.3` va tras una pausa de 0,95 s.
- **La música se retira en la mala noticia** (`03@29:36–30:54`, hasta −46 dBFS) y en el clímax real no hay música (`02@17:37–18:43`, −22 a −28 LUFS).
- **Música a tempo en montajes sin voz** (`06@16:02–16:12`, un corte cada 0,43 s) y en el cierre (`08@21:06.7`, `07@19:30`).
- **Cama** [INF por `cama.tsv`]: los huecos entre palabras suelen estar a −10/−20 dBFS (cama continua), pero solo el 2–10 % de las ventanas tiene pulso rítmico claro. Es una cama de ambiente o música suave, no una música protagonista.
- **04** está muy comprimido (LRA 2,6), por la cámara oculta y los susurros. Funciona para que se entienda la voz, pero mata el contraste de los remates.
- **Para Pana Topete:** apunta a −14 LUFS con pico real ≤ −1 dBTP. **No copies los picos sobre 0 dBFS** (es recorte).

## 8. Recetas por efecto con material propio
Herramientas verificadas en este Mac: **FFmpeg 6.0 + ffprobe + yt-dlp + mlx-whisper** (`[ruta local] MAGICA/04 Herramientas y automatización/Editor de IA/bin/`), **HyperFrames** (en esa misma carpeta, para gráficos en código), **Premiere Pro 2026/2027, After Effects 2026/2027, Final Cut Pro, CapCut, Blender** (`/Applications`). No hay tesseract.

| Efecto | Premiere / After Effects | Final Cut / CapCut | FFmpeg (maqueta rápida) |
|---|---|---|---|
| **Corte en primera palabra** | Transcribe (Text-Based Editing) → corta en la primera sílaba de cada frase; marcadores `M` sobre el pico de onda | FCP: Transcripción → Blade `B`; CapCut: Subtítulos automáticos → dividir en cada bloque | Whisper con palabras (`--word-timestamps True`) → lista de inicios → `trim` por frase |
| **Punch-in (zoom digital) para variar sin cortar** | Escala 100→115 % en el mismo clip después de un corte de salto | FCP: Transform 115 %; CapCut: zoom de 2 fotogramas | `scale=iw*1.15:-2,crop=iw/1.15:ih/1.15` |
| **Flash blanco 2–3 fotogramas** | Color Matte blanco, 2 fotogramas, modo Screen/Add, sobre el corte | FCP: generador Solid White; CapCut: efecto "Flash" | `fade=t=in:st=0:d=0.1:color=white` al inicio de la toma |
| **Barrido o desenfoque que esconde el corte** | Transición Gaussian Blur + Transform con motion blur, 6–8 fotogramas | FCP: Blur o Zoom & Slide; CapCut: "Desenfoque de zoom" | `xfade=transition=hblur:duration=0.2` |
| **Palabra gigante 3D blanco/rojo** | AE: texto, Bevel Alpha + Drop Shadow + Glow, escala 0→110→100 % en 6 fotogramas; rojo ~#E0141E para la palabra clave | CapCut: texto 3D + animación "Rebote"; FCP: texto 3D | `drawtext` con `borderw` y `shadowx` (sin 3D), solo para maquetar |
| **Objetos 3D tipo emoji** | PNG propio (generado o Blender) con Glow; entrada pop 0,15 s | CapCut: sticker + animación "Pop" | `overlay` con `enable='between(t,a,b)'` |
| **Pixelar la prueba del gancho** | Efecto Mosaic con máscara rastreada | FCP: Pixellate + máscara de forma; CapCut: "Mosaico" + seguimiento | `crop` + `scale=iw/20:-2,scale=iw*20:-2:flags=neighbor` + `overlay` |
| **HUD/contador** | AE: Slider Control + expresión `Math.round(effect("Slider Control")("Slider"))`; pill = capa de forma redondeada; golpe en cada cambio | CapCut: plantilla de contador; FCP: Motion | `drawbox` + `drawtext` con el valor por tramo |
| **Tarjeta OBJETIVO/REGLAS/reseña** | Plano propio desenfocado (Gaussian 40) + oscurecido 40 % + texto con Typewriter, una línea por segundo | CapCut: "Máquina de escribir"; FCP: Typewriter | `gblur=sigma=30,eq=brightness=-0.15` + `drawtext` |
| **B/N de revés** | Lumetri: saturación 0 + viñeta, 2–5 s sin cortar | FCP: Black & White; CapCut: filtro B/N | `hue=s=0` con `enable` |
| **Negro + silencio + golpe** | Black Video 0,8–2 s; audio a 0; SFX de impacto en el primer fotograma de vuelta | Igual | segmento `color=black` + `anullsrc` en el concat |
| **Congelado + silueta neón** | Frame Hold → AE Roto Brush → Stroke/Glow de color; fondo B/N | CapCut: Congelar + "Recorte inteligente" + contorno | No (requiere recorte) |
| **Texto detrás de la persona (roto)** | AE: Roto Brush 2 sobre la persona (~1 s), texto entre el plano y el recorte | CapCut: "Eliminar fondo" en clip duplicado encima del texto | No |
| **Marco REC / cámara oculta** | Capa de esquinas + "REC" + timecode; aberración cromática (canales RGB desplazados 4 px) | CapCut: efecto "Cámara" o "VHS" | `drawbox` + `drawtext` + `rgbashift=rh=4:bh=-4` |
| **Mezcla** | Essential Sound: voz −16 a −14 LUFS; Loudness Radar; Hard Limiter −1 dB | FCP: Loudness + Limiter; CapCut: Normalizar | `loudnorm=I=-14:TP=-1:LRA=9` (dos pasadas) |

Para medir tu montaje con los mismos criterios: `scripts/extraer.py` (cortes, hojas de fotogramas, sonoridad), `scripts/graduales.py` (cortes tapados por barridos), `scripts/cama.py` (cama sonora). Prueba parcial con material propio (FFmpeg, clip de 32 s del room tour): ver `prueba_plantilla/RESULTADO_PRUEBA.md`. Aprendido: con cámara en mano el detector sobrecuenta, y 12 tomas en 30 s no alcanzan los 25 cortes/min; añade `alimiter` tras `loudnorm` para el pico.

## 9. Qué cambiar según el tipo de escena
| Escena | Ritmo | Gráficos | Sonido |
|---|---|---|---|
| Gancho | 25–35 cortes/min, cortar en la primera palabra | Palabra gigante u objeto por idea, flash | Golpe por palabra; sin silencios |
| A cámara explicando | Cortes de salto cada 2–4 s + punch-in | Subtítulo + 1 gráfico por cifra | Cama baja |
| Calle / acción / trabajo | 20–30 cortes/min, POV, rótulo de lugar | Tarjeta de lugar, HUD | Golpes en cambios |
| Conversación o llamada real | **No cortar** (reencuadre cada 5–10 s si es fija) | Solo subtítulo (amarillo para el otro) | Sin música; gag final opcional |
| Mala noticia o clímax emocional | **Una toma** | Solo HUD bajando | Retirar música hasta el silencio |
| Datos o prueba | Ráfaga de 0,2–0,8 s | Capturas o titulares con textura común | Golpes cortos |
| Cambio de acto | Negro 0,8–2 s | Tarjeta OBJETIVO o reloj | Silencio → golpe |
| Cierre | Montaje a tempo o plano largo | Sin subtítulos | Música de cierre |

## 10. Reglas y excepciones
- **Reglas:** cumplir la cifra del título; el HUD vive hasta el final; máximo 10–11 s por tarjeta; máximo ~10 % de narrador en estudio; roto solo como acento de 1 s; cada promesa del gancho se paga con el **mismo plano**.
- **Excepciones observadas:** el 02 abre a 66 cortes/min porque el gancho es una ráfaga de noticias; el 04 baja a 3–8 cortes/min por la cámara oculta; el 06 sube al final por el montaje a tempo.
- **Errores que no hay que copiar:** promesas que no se cumplen (`08`; `09` $3,035 contra $10,000 prometidos; `04` "no es McDonald's" en `1:04`), romper la regla del reto (`05@21:03`), picos sobre 0 dBFS, erratas en tarjetas (`04` "CÁMARA PAGADA").
- **Ética y derechos:** nunca usar metraje, música, gráficos ni guiones de JDaniel. Se copian técnicas, no material.

## 11. Flujo para un video de Pana Topete
1. Copiar `Edición estilo JDaniel.md` junto al proyecto y llenarlo **antes** de editar (gancho segundo a segundo + bloques).
2. Transcribir el crudo con Whisper (palabras) para ubicar las primeras palabras de cada frase y las cifras.
3. Montar el cuerpo primero; montar el gancho **al final** con los mejores planos del cuerpo (`09@0:15.78`=`17:27.2`).
4. Gráficos en Premiere/AE o CapCut según la tabla; maqueta rápida con FFmpeg o HyperFrames.
5. Medir con `scripts/extraer.py` y comparar contra la tabla de ritmo (§2).
6. Mezclar a −14 LUFS / −1 dBTP.

## 12. Checklist final
- [ ] Gancho ≤ 30 s con premisa, mecánica, prueba y curiosidad abierta; corte en la primera palabra de cada frase.
- [ ] Cortes/min: gancho 25–35 · desarrollo 10–15 · tomas largas solo en momentos reales.
- [ ] Cada promesa del gancho se paga con el mismo plano (anotar TC de promesa → pago).
- [ ] HUD de la meta presente hasta el final; cifra final = cifra del título.
- [ ] Re-promesa o tarjeta OBJETIVO entre el 25 y el 35 %.
- [ ] Capítulos marcados (negro + silencio + golpe o tarjeta).
- [ ] Subtítulos blanco (Topete) / amarillo (otros); fuera en tarjetas y cierre.
- [ ] Tarjetas ≤ 11 s, sin erratas.
- [ ] B/N solo para reveses; roto máx. 1–2 acentos de ~1 s.
- [ ] Mezcla −14 LUFS, pico ≤ −1 dBTP, silencio corto antes de cada remate grande.
- [ ] Nada de metraje, música, gráficos ni guiones ajenos.

## 13. Pendiente / no verificado
- **[PEND] Audio:** confirmar música, ducking y SFX escuchando los videos (sobre todo `01@0:00–0:20`, `08@0:00–0:20`, `06@15:51`).
- **[PEND] Conteo fino de tomas:** en planos largos fijos puede haber cortes de salto o zooms que a 1 fps no se distinguen (márgenes en §2). Fuera del gancho, las hojas van a 1 fps, así que pueden faltar gráficos de menos de 1 s.
- **[PEND] Comparación automática de los 9:** la síntesis con Opus se detuvo para ahorrar uso. Este documento se armó con las secciones "técnicas transferibles", las cifras de cada ficha y los registros. Los conteos n/9 son de esas fuentes y pueden subir.
- **Video 10** (`kD4IfloaGi4`) excluido por decisión de Topete.
