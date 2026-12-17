# Fichas de los 9 videos analizados
> Observado en los videos largos de JDaniel (9 analizados). No se incluyen transcripciones completas ni material de los videos. Etiquetas: [OBS] observado · [INF] inferido · [PEND] no verificado. Nadie escuchó el audio: lo sonoro es indirecto.



---
# Video 01_gkzCMS9UX9o

## ficha

# Ficha de análisis: 01_gkzCMS9UX9o

## 1. Encabezado

- **Título:** "Llevé a 100 Clientes a Negocios a Punto de Quebrar"
- **Enlace:** https://www.youtube.com/watch?v=gkzCMS9UX9o
- **Duración:** 30:01 (1800,5 s; contenido hasta 29:54,1 y luego 6,4 s en negro con cola de audio)
- **Publicado:** 2026-11-17 (en 15:48 dice que se grabó el 29 de octubre, antes de Día de Muertos)
- **Fuente:** copia local 720p (1280x720, 23,976 fps), `evidencia/01_gkzCMS9UX9o/video.mp4`
- **Registro base (verificado, no copiado):** [tomas.md](tomas.md), [graficos.md](graficos.md), [roto.md](roto.md), [sonido.md](sonido.md), [resumen_registro.md](resumen_registro.md)
- **Cobertura real:**
  - Vi las 4 hojas `gancho_*` (0–30 s a 4 fps) y las hojas por minuto `min_000`, `004`, `008`, `009`, `014`, `018`, `021`, `022`, `023`, `025` y `029` (1 fps), además de `espectro_00`.
  - **No vi** `min_001–003`, `005–007`, `010–013`, `015–017`, `019–020`, `024`, `026–028`, ni los espectrogramas 01–06. Para esos tramos me apoyo en el registro, en `metricas.json` y en la transcripción, y lo marco **[PEND]** cuando importa.
  - **No escuché el audio.** Todo lo sonoro sale de `loudness.tsv`, `golpes.tsv`, el espectrograma y Whisper.
  - **Transcripción:** uso la versión rehecha `audio/voz.json|srt`, ya sin el bucle de alucinación. La primera versión, que se atascaba en "¡Uy!" entre 9:04 y 11:10 y en "Ya" desde 27:45, quedó en `audio/whisper_v1/`.

Marcas: **[OBS]** visto o medido · **[INF]** inferido · **[PEND]** sin verificar. Lo de retención son **hipótesis**: no hay datos de YouTube Studio.

---

## 2. Números

### 2.1 Cifra principal (v2) y margen

| tramo | v1 cortes duros (umbral 0,30) | **v2 = v1 + graduales a 5 fps** | corrección por cortes ocultos que se ven en las hojas |
|---|---|---|---|
| Total de tomas | 439 | **457** (18 graduales nuevos) | ≈ 500 planos (ver abajo) |
| Mediana de toma | 2,67 s | **2,59 s** | ≈ 2,4 s [INF] |
| Gancho 0–30 s | 16 tomas · 30 cortes/min · mediana 1,52 s | **igual: 30/min** | +4 ocultos (0:04.4, 0:07.0, 0:09.9, 0:27.85) → **≈ 38 cortes/min** [OBS en gancho_1–4] |
| Gancho 30–60 s | 13 · 26/min · 1,63 s | **26/min** | sin ocultos vistos |
| Desarrollo 1:00–28:00 | 381 · 14,1/min · 2,79 s | **398 · 14,7/min · 2,67 s** | +≈44 → ≈ 16,4/min |
| Cierre (últimos 2 min) | 29 · 14,5/min · 2,29 s | **30 · 15,0/min · 2,36 s** | +4 (28:09, 28:17, 28:18, 29:52.4) → ≈ 17/min |
| Global | 14,6 cortes/min | **15,2 cortes/min** | ≈ 16,5–16,9 cortes/min |

**Cómo se calcula el margen:**
- Hay que quitar a v2 dos falsos positivos (T373 y T374, del glitch de 21:38) y el negro final. Quedan **454 planos detectados**.
- El registrador listó **56 cortes ocultos** que se ven en las hojas (el resumen dice "~55"). De ellos, v2 recuperó solo **4**: 1:04.4, 6:18.2, 24:03.0 y 24:12.2 (≈24:11). Faltan **≈52**.
- 454 + 52 ≈ **506**. Es una **cota baja**, porque las hojas van a 1 fps y solo se revisaron algunos tramos.
- De los 14 graduales de v2 que el registrador no tenía, verifiqué en las hojas que son cortes reales 4:21.0 y 14:21.2, 14:25.8, 14:27.8 y 14:28.8 [OBS min_004, min_014]. Hay otros 9 sin verificar (6:19, 11:35, 12:25.8, 13:04.8, 18:55, 20:12.6, 24:55.4, 26:51.6, 28:00.8), que la nota de v2 advierte que pueden ser zooms o gráficos.
- **Rango honesto: 495–510 planos o más.** Uso v2 (457) como cifra citable y "≈ 500" como lectura real.

**Por qué falla el detector [OBS]:** el editor tapa muchos cortes con un barrido desenfocado (whip con blur), por ejemplo 0:27.75 en gancho_4, o con un flash blanco que se funde. Pasa también en el metraje de mano de Miauw Cakes (24:00–26:40). Por eso la "toma de 49 s" T395/T411 (25:25–26:14) es un **artefacto**: en min_025 se ven cortes a 25:29.5, 25:32 y 25:58.

### 2.2 Minutos más rápidos y más lentos (`v2_graduales → por_minuto`)

| | minuto | cortes/min v2 | qué pasa |
|---|---|---|---|
| Rápido 1 | 0:00–1:00 | 28 | Gancho de montaje y llegada al puesto vacío. Es motion graphics más A-cámara [OBS gancho, min_000] |
| Rápido 2 | 4:00–5:00 | 27 | **Llega la fila a la lonchería.** Mano, reacciones de chavos con subtítulo amarillo, dueño cocinando; termina en "primera vez" (4:58) [OBS min_004] |
| Rápido 3 (empate) | 5:00, 9:00, 11:00 | 24 | 5: sigue la fila y el "chisme" del novio. 9: cuenta y pago (9:10 "935 pesos", 9:13 "1200 pesitos"), abrazo (9:22), entrada a La Única (9:40), clip de archivo con REC (9:50) y tarjeta 2 (9:57) [OBS min_009]. 11: degustación de aguas con gente [PEND, hoja no vista] |
| Lento 1 | 25:00–26:00 | 4 (corregido ≈ 7+) | Miauw Cakes: menú y entrevista fija a la dueña sobre las horas de pie y la baja de ventas. 25:36–25:57 es un plano casi fijo de unos 21 s [OBS min_025] |
| Lento 2 | 22:00–23:00 | 5 (corregido ≈ 9) | **Revelación de la estafa.** Monólogo en croma de 22:01 a 22:35 con un solo inserto (calculadora 5,055, 22:06–22:11), luego B-roll del puesto [OBS min_022] |
| Lento 3 | 26:00–27:00 | 6 (corregido ≈ 13) | Selfie de Daniel con la dueña y cómo nació el negocio. Corregido deja de ser de los lentos. En su lugar entra **23:00–24:00** (7, corregido ≈ 8): croma "no quiero pensar mal" (23:13–23:27) y tarjeta 4 (23:44.7) [OBS min_023] |

### 2.3 Cuándo acelera y cuándo deja respirar [INF, apoyado en los TC]

- **Acelera cuando la tesis se cumple delante de la cámara:** gente que llega, filas, cosas que se agotan. Ejemplos: 3:26–5:30 (lonchería), 11:00–12:00 y 14:00–14:30 (aguas), 18:40–19:00 (alfeñiques). En esos tramos el ritmo es la prueba: cada corte es "otra persona más".
- **Frena cuando lo que importa es la información o la emoción**, que requiere oír frases completas:
  - el dueño emocionado y los precios del menú (8:00–8:45, min 8 = 10 cortes);
  - la explicación de la estafa en croma (22:01–22:35);
  - la dueña de Miauw explicando la baja de ventas (25:36–25:57).
- **El croma es el freno:** cuando aparece Daniel con fondo verde sin keyar, el corte baja a 1 plano cada 3–7 s y la voz manda.

---

## 3. Primeros 30 s, segundo a segundo

Fuente: gancho_1–4 a 0,25 s [OBS] y palabras de `voz.json`. El nivel es el momentáneo máximo/mínimo en LUFS de `loudness.tsv`; los SFX son [INF] porque no se escuchó el audio.

| s | imagen | texto/gráfico | sonido | función |
|---|---|---|---|---|
| 0 | Selfie contrapicado, Daniel bajo el cielo; marco REC "CAM 01 – PLATFORM A" a 0.25 | sub. "en este vídeo" | Entra el audio a 0.3–0.4 s desde silencio digital (golpe +112 LU); −7 LUFS | promesa |
| 1 | Flash blanco 0.79 → sticker 3D de torta sobre fachada rosa pixelada | "vamos a apoyar" | −7/−14; pop por sticker [INF] | promesa |
| 2 | 1.46 pastel 3D sobre "Pastelería y cafetería"; 2.13 calavera de azúcar sobre arcos | "a negocios" / "que están a punto" | −14/−18 | promesa: 3 íconos = 3 de los negocios del video (lonchería, Miauw, alfeñiques) [INF] |
| 3 | "A PUNTO" 3D (2.45–3.0); "DE" en B/N (3.0); flash (3.25); "QUEBRAR" rojo con billetes y grietas (3.5) | palabra 3D sincronizada con la voz ("punto" 2.62, "de" 2.90, "quebrar" 3.08; QUEBRAR entra +0,35 s) | −12/−16; hueco de voz 3.4–4.1 rellenado con efectos [INF] | promesa (palabra clave hecha imagen) |
| 4 | Vidrio que se rompe (4.0–4.4) → 4.4 Daniel PP con camisa negra sobre collage de capturas de IG | "y es que" | golpe 4.7 (+9,1 LU, −8,6 LUFS) | prueba (de dónde salen los negocios) |
| 5 | Daniel sobre collage IG | "puse en mi instagram" | −8/−14 | prueba |
| 6 | Avatares de IG que aparecen en secuencia | "que me recomendaran negocios" | −11/−14 | prueba |
| 7 | 6.9 iris blanco → mapa con 3 tarjetas glitch: NUEVA DEPORTIVA, LA ÚNICA, MIAUW CAKES | "que estén" / "a punto de quebrar" | −11/−16 | curiosidad (el plan; el 4º negocio no sale) |
| 8 | Las tarjetas salen con zoom y blur (8.5); **8.63 corte en "Para"** a croma verde PP con zoom-in | "para que llegue yo" | −9/−16 | curiosidad |
| 9 | Croma, Daniel se señala; desenfoque 9.75 → 9.9 captura de YouTube | "yo fingiendo" | −9/−12 | curiosidad (el engaño) |
| 10 | Captura del canal falso "Tragando y comiendo con JDaniel", Daniel de cocinero, halo cálido | "ser un youtuber" | −13/−15 | curiosidad / humor |
| 11 | ídem, zoom lento | "que hace videos de comida" | −8/−14 | curiosidad |
| 12 | 12.51 flash → niño y hombre haciendo la V en la calle | "y que de la nada" | −8/−13 | promesa |
| 13 | ídem | "empiecen a llegar" | −8/−13 | promesa |
| 14 | 14.01 flash → puesto de alfeñiques con caras pixeladas | "muchísimos subscriptores" | −8/−11 | prueba (gente) |
| 15 | 15.56 flash → chavo con playera LIFT LOCAL + contador verde $100 | "y le compremos" | −7/−14 | promesa (cifra) |
| 16 | El contador sube ($3211 → $6606) | "muchas cosas" | −8/−12 | promesa |
| 17 | 17.02 estallido "$10,000" con billetes verdes | "a los dueños" | −8/−13 | promesa |
| 18 | "$10,000" sobre la vitrina de gatos (Miauw) | "de este negocio" | −7/−10 (lo más alto del gancho) | promesa |
| 19 | 18.77 B/N + REC: Daniel abraza a la dueña en la cocina | "para darles" | −10/−16 | prueba emocional |
| 20 | ídem, B/N | "un pequeño empujoncito" | −9/−16 | prueba emocional |
| 21 | **20.98 corte en "Pero"**: croma PP, cara de pena | "pero lamentablemente" | −8/−16 | **giro** |
| 22 | 22.11 fachada con arcos y la franja del negocio pixelada; flecha amarilla que se dibuja | "un negocio" | −13/−16 | curiosidad abierta |
| 23 | La flecha rebota 3 veces | "nos quiso estafar" | −14/−19 | curiosidad abierta |
| 24 | 24.07 calculadora con los dígitos **pixelados** | "ya lo verán más adelante..." | golpe 24.4 (+9,6 LU) | curiosidad: la prueba está escondida |
| 25 | Calculadora → 25.65 Daniel PP ante persiana amarilla (camisa azul, en sitio) | "estamos llegando al primer puesto" | −13/−16 | paso a la acción |
| 26 | 26.61 flash → carpa rosa rasgada | (sigue la frase) | −11/−12 | situación |
| 27 | Carpa; 27.75 barrido con desenfoque → Daniel (corte oculto) | "pero" | −10/−13 | micro-giro |
| 28 | Daniel PP | "tenemos un problema" | −11/−16 | curiosidad nueva |
| 29 | Daniel PP | "habíamos invitado obviamente a muchos" | −11/−14 | preparación |

**Patrón de corte [OBS]:** casi todos los cortes del gancho caen en la **primera palabra de cada frase**, con ±0,1 s de diferencia: 8.63/"Para" 8.62, 15.56/"Y" 15.52, 18.77/"Para" 18.78, 20.98/"Pero" 20.98, 22.11/"un" 22.08, 24.07/"Ya" 24.06. Entre 0 y 3 s cortan cada ~0,67 s, al ritmo de las sílabas tónicas. El nivel nunca baja de −19 LUFS en 0–30 s: es una pared de sonido continua.

**Qué promete:** que su público, haciéndose pasar por clientes, salvará negocios a punto de quebrar comprándoles mucho ("$10,000", 0:17.0).
- **Lo demuestra por primera vez en 3:26–4:58**: llegan clientes, se hace fila y el dueño dice que es la "primera vez" (4:58).
- **El primer pago se ve en 9:10–9:14** (cuenta de 935, le da 1200).
- La cifra de $10,000 nunca se suma en pantalla [INF]. Las cantidades que se mencionan suman unos 6,2 mil: 1200 (9:13) + 1200 (15:10) + 2000 (22:33) + 804 (29:33) + 1000 de propina (29:37).
- El "100 clientes" del título nunca se cuenta en pantalla [PEND].

**Curiosidades que deja abiertas y cuándo se cierran:**
1. **"Un negocio nos quiso estafar"** (20.98–25.6, con la calculadora pixelada). Se cierra en **20:54–22:35**: "5,000 pesos" (21:05), cámara oculta (21:32–22:00), **la misma calculadora, ahora legible: 5,055 (22:06)** y "error de dedo", pagó 2 mil (22:33). La espera es de unos **21 min**. La fachada con arcos de 0:22 y la calavera de 0:02 son los alfeñiques [INF por los arcos del portal en min_018].
2. **"Tenemos un problema / no llegó nadie"** (0:28–0:38, con pausa casi muda en 0:35.2–0:37.0). Se cierra en **0:45–0:48** ("están todos ahí": los suscriptores escondidos saludan).
3. **El youtuber falso** (0:09.9). Se paga en 2:06 con el logo "TRAGANDO Y COMIENDO" y en 4:00 ("hasta vino este youtuber… ese güey es bien famoso").

---

## 4. Mapa narrativo (30 s – final)

| TC | beat | tipo | recurso de edición | hipótesis de retención |
|---|---|---|---|---|
| 0:30–0:38 | Puesto vacío, "no llegó nadie" | escalada | PP en mano, punch-in a 0:33.45, micro-silencios 0:35.2 y 0:36.5 | La pausa es el único hueco de sonido en el primer minuto: contraste fuerte |
| 0:38–0:48 | Camina al puesto con REC → "¡están todos ahí!" | recompensa | Marco REC (cámara "de seguridad"), flashes en cada corte | Cierra en ~10 s la micro-curiosidad abierta |
| 0:51–1:04 | "DUEÑO" + tarjeta de reseña 1 | reenganche | Rótulo + flecha roja; tarjeta ANÓNIMO de 7,5 s sin subtítulo, con fondo desenfocado | Pone lo que está en juego (familia que perdió el local) |
| 1:04–1:17 | Reflexión "a mí me ha pasado" | respiro | A-cámara con 4 cortes de salto (1:14–1:17) | **Riesgo bajo-medio:** opinión sin imagen nueva |
| 1:17–2:06 | Llegada a la lonchería, menú, dueño cocinando | escalada suave | REC al llegar, inserto de menú, mano | Se sostiene por la incógnita: ¿llegará gente? |
| 2:06–2:09 | Logo "TRAGANDO Y COMIENDO" + cara-sticker | recompensa (gag) | Logo 3D, cara recortada, hamburguesa gigante como cortinilla | Paga el gag del 0:09.9 |
| 2:15–3:26 | Plática sobre milanesas, precios y ubicación | respiro | Mano, reacciones; 17 cortes/min | **Riesgo medio:** ~70 s de información antes de que llegue la gente |
| 3:26–5:00 | Llegan los "clientes", fila, "primera vez" | **escalada → recompensa** | Lo más rápido del desarrollo (27/min), subtítulos amarillos de terceros, sin efectos | Primera demostración de la promesa del gancho |
| 5:29–6:30 | "Chisme": el novio desplazado | reenganche | B/N + glitch puntual (6:06, 6:30), subtítulos censurados | Subtrama humana para romper la repetición |
| 7:46–7:51 | "Hay gente que está abusando, dos tortas" | siembra | Frase de Daniel | [INF] siembra el tema del exceso que estalla en 18:40 |
| 8:00–8:45 | Dueño "no, alegre", precios | respiro emocional | Planos largos del dueño, inserto de menú | Respiro bien puesto tras la fila |
| 8:45–9:22 | Porra "¡Grande jefazo!", cuenta 935 → 1200, abrazo | recompensa / cierre de bloque | Cortes de grupo, abrazo | Cierre emocional del negocio 1 |
| 9:40–9:57 | La Única: "un negocio de mi amigo Uriel" (9:45), "nunca me cobró ni un peso" | reenganche | Logo del negocio como inserto al decir el nombre (9:41); B/N (9:47); **el clip de archivo del mimo con REC (9:50–9:54) ilustra "una vez salió pintado" (9:45–9:51)** | Arranque de bloque con la misma plantilla y un vínculo personal nuevo [OBS min_009 + voz] |
| 9:57–10:11 | Tarjeta 2 | reenganche | Entra en 9:57.0, cuando la voz empieza a leer "…un hermano" (9:56.9–9:57.4). Sale con desenfoque en 10:11.1–10:11.4, en "bueno panas" (10:11.0), con golpe a 10:11.1 y corte oculto a 10:11.4 | La voz lee la tarjeta palabra por palabra |
| 10:11–10:45 | "Vamos a sorprender a mi amigo… no tiene ni idea"; llegada; "que no sea muy obvio, él sabe que hago videos" (10:22) | curiosidad nueva (micro) | REC en la llegada (10:19–10:27); golpes al saludar (10:19.2, 10:26.5) | Nueva tensión: ¿lo descubre el amigo? [INF] |
| 10:45–11:10 | Uriel: "aquí desde las 8 de la mañana"; "tiempo de frío… temporada baja" (10:58–11:08) | establece lo que está en juego | Mano; REC 10:39–10:42 | Pone en cifras el problema antes de que llegue la gente |
| 11:10–13:30 | Aguas, fila, se acaban los sabores | escalada | Mano, 24/min en min 11 | [PEND] hojas 10–13 sin ver |
| 13:31–13:39 | "También invitamos a gente random" | giro menor (confesión) | A-cámara en sitio | Honestidad que hace creíble lo demás [INF] |
| 14:05–15:14 | "Nos echamos a correr" (broma), "acosador", pago 1200 | recompensa | 4 cortes en 3 s (14:25–14:29), golpe 14:21.2 | Humor y pago |
| 15:25–15:42 | La "patrocinadora" Alejandra | respiro | — | **Riesgo medio:** beat lateral |
| 15:42–16:20 | Alfeñiques: contexto (Día de Muertos), tarjeta 3, croma "tal vez no era solo porque no era un buen año" | **reenganche + curiosidad nueva** | Tarjeta, croma narrador | [INF] guiño que reactiva el "nos quiso estafar" sin decirlo |
| 16:20–18:40 | Probar dulces, niños, sandía, regla de "dos cositas" (18:00) | escalada | Mosaicos sobre menores, REC 16:16–16:32 | La regla (18:00) prepara la ruptura |
| 18:40–19:50 | "Se salieron de control": bolsas grandes, gente random | **escalada máxima** | Narración retrospectiva sobre REC; rótulos amarillos *BOLSA NORMAL/GRANDE* (18:48–18:53) y nota de los niños (19:38.8) en lugar de subtítulo | Es la prueba visual de la acusación posterior |
| 20:13–20:31 | "Se llevaron como 10 cosas", "¡5,000!" | giro | Mano, golpe 20:13.5 | Prepara el clímax |
| 20:54–21:32 | Croma: "5,000 pesos de figuras… imposible" | giro | Croma alternado con B-roll de figuras (21:08–21:24) en cortes de 1,5–3 s | El narrador del futuro se encarga de la tensión |
| 21:32–22:00 | "Mi equipo logró grabar estas tomas": cámara oculta | **clímax** | Plano de pies, REC, imagen partida en franjas verticales, 28 s seguidos, subtítulos mixtos | [INF] la imagen "fea" da autenticidad; 28 s es mucho, pero la curiosidad de 21 min sostiene |
| 22:01–22:35 | Croma: "error de dedo", 5,055, "pagué los 2 mil" | **recompensa (cierra el gancho)** | Monólogo casi sin cortes; calculadora legible 22:06 | Respiro deliberado: aquí manda la información |
| 22:35–23:11 | Despedida cordial del puesto, porra | cierre de bloque | B-roll de figuras, grupo | — |
| 23:12–23:28 | Croma: "no quiero pensar mal… muy buenas personas" | respiro moral | Croma | Baja la acusación (protege a las vendedoras) |
| 23:28–23:36 | Señora: "está muy guapo" | alivio cómico | Selfie PP 23:32 | Limpia el ambiente |
| 23:36–24:05 | Camino a Miauw + tarjeta 4 | reenganche | Tarjeta ANÓNIMO de 18 s | **Riesgo alto:** el gancho ya se cerró y no se abre ninguna incógnita nueva [INF] |
| 24:05–26:40 | Miauw: vitrina, menú, entrevista ("se bajaron mucho las ventas" 25:48) | respiro largo | Mano; entrevista fija 25:36–25:57; ritmo detectado 4–7/min (real ≈ 7–13) | **Zona de mayor riesgo:** el tramo más lento, después del clímax |
| 26:40–27:45 | "Llegaban muchos clientes de la nada", "¿no eres Michael?" | reenganche | Chavos, humor | Último repunte |
| 27:45–28:12 | Porra de chavos "por el canal" (27:50–27:53); "¿ya llevan muchos pasteles?… ¿cómo se sienten?" (28:04–28:10) | recompensa | Mano; golpes 27:47.6, 28:00.2, 28:03.4 | Repite el patrón de pago emocional de los otros negocios |
| 28:17–28:31 | "¡Una porra!", "¡bravos!" | recompensa colectiva | Golpe 28:19.8 (−6 LUFS, de lo más fuerte del cierre) | Pico sonoro del final |
| 28:44–29:01 | Agradece a Miau; la dueña habla de que reconozcan su trabajo y de los "pequeños emprendedores" (28:53–29:00) | respiro emocional | Planos de la dueña con subtítulo amarillo | Cierra el tema del video en boca de la beneficiada |
| 29:01–29:24 | Ubicación y planes (planta alta, talleres, películas, juegos de mesa); Daniel: "que esto no sea solo de una vez… díganle a un amigo" (29:14.5–29:20) | cierre / llamado a la acción | Subtítulos amarillos y blancos alternados | El único CTA del video, a favor del negocio |
| 29:25–29:48 | La cuenta: "unos mil" (29:25.3), "la mitad la paga Johnny" (29:29), "804" (29:33.2), propina de "mil pesitos" (29:36.9), "¡aplausos!" (29:46.3); Daniel celebra con los brazos arriba (29:48) | **cierre / recompensa** | Mano, plano abierto 29:45; golpes 29:28.8–29:31.6 | Última recompensa: misma fórmula que en 9:10 (cuenta → propina mayor) |
| 29:47–30:00 | Sin voz desde 29:47; barrido a un hombre en la calle con las manos juntas (29:52.4) → negro (29:54.1) | cierre seco | Whip; negro sin pantalla final | Sin CTA de canal ni de suscripción [OBS min_029 + voz] |

**Dónde podría perderse la atención [hipótesis]:**
1. **23:36–26:40.** La curiosidad principal se cerró en 22:35 y quedan 7,5 min con el negocio "más tierno", tarjeta de 18 s y una entrevista fija.
2. **2:15–3:26.** Información antes del primer pico.
3. **1:04–1:17.** Opinión a cámara.
4. **21:32–22:00.** 28 s de imagen ilegible a propósito; funciona solo porque la incógnita pesa.

---

## 5. Edición

### 5.1 Patrones de corte (con TC)

- **Corte en la primera palabra de la frase** (gancho; ver §3): 8.63, 15.56, 18.77, 20.98, 22.11, 24.07 [OBS].
- **Flash blanco como transición por defecto** en momentos de energía. T2–T9 del gancho, la llegada al puesto (0:39–0:48) y 26.61 [OBS gancho]. La heurística marca 66–68 tomas; puede haber falsos positivos en escenas claras.
- **Barrido con desenfoque (whip/blur) que oculta el corte:** 0:27.75, 1:04.4, 29:52.4 [OBS]. Por eso el detector se los salta.
- **Cortes de salto en A-cámara:** 1:14.4, 1:15.9, 1:16.8 y 1:17.7 (tomas de 0,8–1,5 s del mismo encuadre) [registro].
- **Zoom digital / punch-in en vez de corte:** 0:08.6–0:09.9 (zoom-in en croma), 0:33.45 [registro + OBS].
- **Inserto de prueba:** calculadora (0:24, 22:06), menú (1:34, 8:28–8:33, 25:10–25:20), logo del negocio (9:41) [OBS].
- **Reacciones de terceros** con subtítulo amarillo para la celebración colectiva: 4:00–5:00, 14:00–14:30 [OBS].
- **Croma verde sin keyar** como capa de narrador retrospectivo, con otra ropa (camisa negra y gorra al revés; en sitio, camisa azul): 0:08.6, 0:20.98, 16:13, 20:54–21:32, 22:01–22:35, 23:12–23:28 [OBS].
- **Insertos de archivo con REC:** 9:50–9:54 (mimo), 21:32–22:00 (cámara oculta) [OBS].
- **Cortinilla con objeto:** hamburguesa 3D gigante (2:09.0–2:09.3) [registro].

### 5.2 Tomas por rol y encuadre (de `tomas.md`, v1 = 439 filas; la tabla completa está en [tomas.md](tomas.md))

| rol | tomas | segundos | nota |
|---|---|---|---|
| reacción | 137 | 531 | dueños, clientes, chavos |
| acción | 133 | 639 | cocinar, servir, pagar |
| B-roll | 108 | 339 | calle, puestos, detalles |
| A-cámara (Daniel) | 41 + 1 mixto | ~175 | incluye unos 17 planos de croma |
| gráfico | 13 | 90 | gancho, tarjetas, logo |
| inserto | 6 | 26 | menú, calculadora |

| encuadre | tomas |
|---|---|
| PM | 254 |
| PMC | 59 |
| PP | 47 |
| detalle | 38 |
| PG | 31 |
| gráfico completo | 9 |

Es un video de **plano medio de mano**: la cámara está en la conversación, no observa desde lejos.

---

## 6. Gráficos

### 6.1 Sistema visual [OBS en las hojas vistas]

- **Jerarquía:**
  1. Palabras 3D gigantes y stickers 3D, solo en el gancho.
  2. Tarjetas de reseña a pantalla completa, una al inicio de cada negocio.
  3. Rótulos amarillos con asteriscos, puntuales.
  4. Subtítulos.
- **Tipografía:**
  - Sans redondeada y gruesa en subtítulos y rótulos (tipo Baloo/Fredoka).
  - Sans 3D con bisel en "A PUNTO DE QUEBRAR" y en el logo.
  - Pixel/arcade 3D en el contador.
  - Monoespaciada fina en el marco REC.
- **Color:**
  - **Blanco** = Daniel.
  - **Amarillo** = otras personas en los subtítulos (desde ~1:57) y frases clave en las tarjetas.
  - **Rojo** = peligro (QUEBRAR, "ANÓNIMO", flecha de DUEÑO).
  - **Verde neón** = dinero (contador).
- **Contorno:** contorno negro fino con sombra en subtítulos; contorno negro grueso en los rótulos amarillos; glow de color en los 3D.
- **Posición:** subtítulos abajo al centro (88–92 % del alto), 2–5 palabras por bloque, cambio seco. Los rótulos especiales van arriba al centro.

### 6.2 Los 10 gráficos clave

| # | TC | gráfico | sincronía |
|---|---|---|---|
| 1 | 0:00.8–0:02.85 | 3 stickers 3D (torta, pastel, calavera) sobre fachadas pixeladas | Un sticker por bloque de voz; entra con flash en el corte (0.79/1.46/2.13), ~0,1 s antes de la palabra |
| 2 | 0:02.45–0:04.4 | "A PUNTO DE QUEBRAR" 3D, palabra a palabra | "punto" 2.62 → 2.75; "de" 2.90 → 3.0; "quebrar" 3.08 → 3.5 tras el flash; se rompe como vidrio y revela la A-cámara en 4.4 (golpe 4.7) |
| 3 | 0:07.25–0:08.55 | Mapa con 3 tarjetas glitch de negocios | Entra con iris blanco en "que" 7.32; sale con zoom-blur justo antes del corte de 8.63 |
| 4 | 0:09.95–0:12.5 | Captura de YouTube del canal falso | Entra en "fingiendo" (9.62) tras desenfocar el croma |
| 5 | 0:15.6–0:18.75 | Contador $100 → $10,000 con billetes | Arranca en el corte y en "Y" (15.52); estalla en 17.0 en el corte y en "a los dueños" |
| 6 | 0:22.25–0:24.0 + 0:24.07 | Flecha amarilla y pixelado de fachada; calculadora pixelada | Flecha en "negocio" (22.34); calculadora en "Ya" (24.06); golpe 24.4 |
| 7 | 0:51.2–0:53.0 | Rótulo "DUEÑO" con flecha roja | En el corte T27 y en "cómo" (0:51.1) |
| 8 | 0:56.75 / 9:57.0 / 15:59.9 / 23:44.7 | Tarjeta de reseña "Usuario: ANÓNIMO", título del negocio, texto que se arma letra a letra, frases en amarillo, 3 de 5 estrellas que se llenan | La voz lee la reseña; **no hay subtítulo mientras dura**. Dura de 7,5 s a 18 s; sale con desenfoque [OBS min_000, 009, 023] |
| 9 | 2:05.9–2:09.3 | Logo 3D "TRAGANDO Y COMIENDO" + cara de Daniel + hamburguesa como cortinilla | En "aquí en Tragando y comiendo" (2:04.9–2:06.7) |
| 10 | 18:48.4–18:53.3 y 19:38.8–19:44.8 | Rótulos amarillos "*BOLSA NORMAL*" → "*BOLSA GRANDE*" y nota "*AQUI LOS NIÑOS…*" | Cambian a GRANDE en "bolsas muy grandes" (18:50.2–18:51.1); sustituyen al subtítulo [OBS min_018] |

**Recurrente:** el marco REC "CAM 01 – PLATFORM A" aparece unas 12 veces (0:00, 0:18.8, 0:38–0:50, 7:46, 9:50, 10:19, 11:35, 16:16, 18:48, 19:39, 21:32–22:00, 24:06–25:02). **No hay** tarjeta de suscripción, ni pantalla final, ni lower-thirds con nombres. Detalle completo en [graficos.md](graficos.md).

---

## 7. Rotoscopía y máscaras

| TC | efecto | delante / detrás | entrada / salida | dur. | por qué ahí | OBS / INF |
|---|---|---|---|---|---|---|
| 0:04.4–0:06.9 | Daniel recortado sobre collage de capturas de IG | Daniel (con esquirlas hasta 4.8) / collage desenfocado | Entra al romperse el vidrio; sale con iris blanco 6.9 | 2,5 s | Ilustra "puse en mi Instagram" | [OBS] borde limpio sin verde; [INF] key sobre el mismo croma que se ve a 0:08.6 |
| 0:02.45–0:04.4 | Capas 2.5D: texto, billetes, grietas, fachada | Texto y billetes / fachada pixelada desaturada | Flash 3.25–3.4 | ~2 s | Palabra clave | [OBS] capas con distinto desenfoque; sin recorte de persona |
| 2:07.5–2:09.0 | Cara de Daniel recortada (sticker) sobre el logo | Cara (las hamburguesas pasan por delante) / logo y dueño | Pop con zoom; sale a la derecha | 1,5 s | Remate del gag del youtuber falso | [registro] recorte de foto o fotograma [INF] |
| 0:14.0–0:15.6, 0:22.0–0:25.65, 15:54–23:36 (muchos) | Mosaico sobre caras de menores y vendedoras, fachada y dígitos | Mosaico / escena | Todo el plano; sigue las caras | variable | Privacidad y, en el gancho, **esconder la prueba** | [OBS] en gancho y min_018/022; [INF] tracking |
| 0:56.75–1:04.25 (y las otras 3 tarjetas) | Fondo de B-roll muy desenfocado y oscurecido | Tarjeta / B-roll | Letras que se arman; salida con desenfoque | 7,5–18 s | Legibilidad | [OBS] desenfoque global, no selectivo |
| 0:18.77–0:20.95; 6:06; 6:30; 9:47; 20:32 | B/N global (a veces con glitch) | — | Corte con flash o temblor | 2–3 s | Énfasis emocional o "momento" | [OBS 0:18.8, 9:47] |
| 21:32–22:00 | Imagen partida en franjas verticales + REC | — | Corte desde el croma | 28 s | Material de "cámara oculta" | **Corrijo al registro:** no lo leo como "glitch" decorativo. Es el plano de pies de una cámara bajada a escondidas, y las franjas son [INF] un relleno o desplazamiento del metraje vertical/oculto para que se lea como "evidencia". [OBS min_021] |
| 22:06–22:11 | Ventana dentro de la pantalla de la calculadora | — | — | 5 s | — | [PEND] parece una imagen dentro de la pantalla (¿reflejo o máscara?) [OBS min_022: recuadro de paisaje sobre las teclas] |

No hay recortes de persona delante de texto gigante ni pantallas divididas en lo que vi. La ausencia no se puede garantizar en los minutos sin hoja revisada.

---

## 8. Sonido (sin escucha; nivel, espectro, golpes y texto)

- **Global [OBS]:** −12,7 LUFS integrado, LRA 9,6 LU, **pico +3,2 dBFS** (por encima de 0: posible recorte). `silencios.txt` está vacío: no hay silencios ≥ 0,4 s.
- **Gancho como pared de sonido [OBS]:** de 0 a 30 s el momentáneo nunca baja de −19 LUFS. El hueco de voz entre 3.4 y 4.1 (vidrio roto) mantiene −12/−16, así que lo llenan efectos [INF].
- **Primer silencio dramático [OBS]:** 0:35.2 (−34) y 0:36.5 (−39) dentro de "no llegó nadie / no hay absolutamente nadie". Lo siguen golpes de nivel a 0:35.8 y 0:37.0. Es la primera vez que el video "calla", y lo hace para vender el vacío.
- **Cambio de mezcla hacia 1:17–1:20 [INF, `espectro_00`]:**
  - De 0 a ~78 s la energía baja es densa y continua, con poco por encima de ~3 kHz: voz de estudio y croma, probablemente con cama musical.
  - Desde ~78 s ("en el vlog del día de hoy", 1:17.4) el espectro pasa a sonido directo de calle, con más medios-altos y transitorios.
  - No puedo afirmar si hay música debajo del vlog [PEND].
- **Golpes:**
  - Hay 217, pero **solo 8 coinciden con un corte** (≤ 0,15 s). La mayoría son risas, gritos y aplausos, no SFX de transición [INF].
  - Hay golpes que marcan remates: 2:56.4 (+14,5 LU, con destello amplio en el espectro), 5:25.9 ("déjame un abrazo"), 14:21.2 ("¡ese güey está grabando!", y además hay corte), 21:39.4 (+15 LU, dentro de la cámara oculta).
- **Nivel por secciones [OBS]:** los minutos 16–19 y 24–27 están 4–5 LU más bajos (−17 a −19 LUFS) que los 0–15 (−12 a −15). [INF] Coincide con alfeñiques y Miauw; puede deberse al nivel de grabación más que a una decisión de mezcla. La bajada coincide con las zonas de riesgo de Miauw.
- **Voz en off frente a voz directa:** el croma (16:13, 20:54–23:28) es comentario grabado aparte, en tono retrospectivo [registro + OBS].
- **Final [OBS]:** el audio cae de −21 a −37 LUFS entre 29:54.3 y 30:00 sobre negro, una cola de ~6 s sin música de cierre aparente [INF].
- **Ducking y SFX concretos:** [PEND]. No se pueden afirmar sin escuchar.

---

## 9. Color y contraste

- **Look [OBS]:**
  - Clave alta, saturación alta y blancos quemados a propósito: los flashes blancos del gancho y la calle sobreexpuesta de 0:12.5 y 0:14.0.
  - En sitio dominan el rosa y el rojo (lonchería, alfeñiques); Miauw es rosa pastel.
  - El croma verde se deja saturado, sin keyar: es una marca visual.
- **Rojo:** solo en elementos de peligro o urgencia (QUEBRAR, ANÓNIMO, flecha de DUEÑO). **Verde neón:** solo dinero. **Amarillo:** "lee esto" (otros hablantes, frases clave, rótulos, flecha).
- **B/N:** reservado para momentos emocionales o de evidencia (abrazo 0:18.8, 9:47, 20:32), muchas veces con REC.
- **Contraste de gráficos [OBS]:** sobre metraje claro, los gráficos llevan glow o contorno (verde sobre fondo claro a 0:15–0:18, contorno negro en los subtítulos). Las tarjetas oscurecen y desenfocan el fondo, así que siempre se leen.
- **Tramos que funcionan sin efectos (TC y por qué):**
  - **4:00–5:00:** solo cortes de mano, reacciones y subtítulos de dos colores. El contenido (la fila que crece) es el espectáculo.
  - **8:00–8:27:** el dueño emocionado con planos largos. El gesto alcanza.
  - **22:01–22:35:** monólogo en croma con un solo inserto. Es información pura y cualquier efecto estorbaría.
  - **25:36–25:57:** entrevista fija. Funciona por honestidad, pero es justo donde peligra la atención.

---

## 10. Técnicas transferibles a Pana Topete

1. **Pixelar en el gancho la prueba que se revela al final** → cuando el video tiene un giro o un dato fuerte (cifra, cuenta, mensaje).
   - **Cómo:** en el gancho, enseñar el objeto real (calculadora, ticket, chat) con el dato pixelado y decir "ya lo verán más adelante". En el clímax, mostrar **el mismo plano** legible.
   - Ref.: 0:24.07 (pixelado) → 22:06 (5,055 legible).
2. **Narrador desde el futuro en croma sin keyar** → cuando hay que saltar tiempo, explicar lo que no se grabó o tomar postura.
   - **Cómo:** grabar después y aparte, con otra ropa, y alternar con el metraje en bloques de 3–7 s. El cambio de ropa y fondo le dice al público que es "otro momento".
   - Ref.: 0:20.98, 20:54–22:35, 23:12.
3. **Cortar en la primera palabra de cada frase durante el gancho** → los primeros 30 s de cualquier video.
   - **Cómo:** una imagen nueva por frase de guion; el corte entra ±0,1 s sobre la primera sílaba. Cuando la frase es la tesis, cortar por sílaba tónica (~0,7 s).
   - Ref.: 0:00.79–0:03.29 y 8.63/15.56/18.77/20.98.
4. **Tarjeta-plantilla al inicio de cada bloque** → videos con varios casos, lugares o retos.
   - **Cómo:** el mensaje del seguidor (o el reto o el dato) en tarjeta a pantalla completa, con fondo del lugar desenfocado, texto que se arma, frases clave en amarillo y sin subtítulo encima. Tiene que ser siempre la misma plantilla para que el público reconozca que empieza un capítulo.
   - Ref.: 0:56.75, 9:57, 15:59.9, 23:44.7.
5. **Código de color de subtítulos por hablante** → cualquier video con terceros.
   - **Cómo:** blanco para el creador, amarillo para los demás. Así se entienden las voces cruzadas sin lower-thirds.
   - Ref.: desde 1:57; 4:42–4:49 y 14:36–14:47.
6. **Acelerar cuando se cumple la promesa y frenar cuando hay información o emoción** → la estructura de todo el video.
   - **Cómo:** en el clímax de acción, 25–30 cortes por minuto con reacciones. En la explicación o la emoción, 5–10 por minuto y planos completos.
   - Ref.: 4:00–5:00 (27/min) frente a 8:00–8:45 y 22:01–22:35.
7. **Rótulo amarillo con asteriscos en lugar del subtítulo para "anotar" la imagen** → cuando el detalle visual es la prueba.
   - **Cómo:** arriba al centro, mayúsculas, contorno negro grueso, 2–6 s, sin animación. El subtítulo se oculta para no competir.
   - Ref.: 18:48.4 *BOLSA NORMAL* → 18:50.5 *BOLSA GRANDE*; 19:38.8.
8. **Lo que hay que evitar: cerrar la gran incógnita con mucho video por delante** → en la planificación del guion.
   - **Cómo:** si el giro se resuelve antes del último 25 %, abrir otra pregunta en la misma escena de resolución ("y lo que pasó en el último negocio fue aún peor…"), o reordenar los bloques.
   - Ref.: la estafa se cierra en 22:35 y siguen 7,5 min de Miauw sin incógnita (zona de riesgo 23:36–26:40) [hipótesis].

---

## 11. Pendiente / dudas

- **Número de planos:** v2 = 457 es la cifra citable; la real ronda **495–510+**.
  - 9 graduales de v2 sin verificar: 6:19, 11:35, 12:25.8, 13:04.8, 18:55, 20:12.6, 24:55.4, 26:51.6, 28:00.8.
  - Los ~590 candidatos suaves no se revisaron.
  - Hace falta una pasada con umbral de desenfoque (por ejemplo, caída de nitidez más cambio de histograma) en 24:00–28:30, donde se concentran los cortes ocultos.
- **Hojas no vistas por mí:** min 1–3, 5–7, 10–13, 15–17, 19–20, 24, 26–28. Los beats de esos tramos vienen del registro y la transcripción.
- **Música:** no se puede afirmar si hay cama musical en el vlog. Faltan los espectrogramas 01–06 y escuchar el audio. Tampoco se puede afirmar nada sobre ducking ni whooshes.
- **21:32–22:00:** ¿las franjas verticales son relleno de metraje vertical o un efecto añadido? Y **22:06–22:11:** ¿la ventana en la pantalla es máscara o reflejo?
- **"100 clientes" y "$10,000":** no se cuentan ni se suman en pantalla. Las cantidades que se mencionan suman unos 6,2 mil [INF]; en la transcripción nueva no se dice ningún total.
- **Pico +3,2 dBFS:** localizar dónde recorta.


---
# Video 02_dt8-vlr2lyg

## ficha

# Ficha de análisis: 02_dt8-vlr2lyg

## 1. Encabezado

- **Título:** "Pasé Una Noche SOLO en la Ciudad Más Peligrosa del Mundo"
- **Enlace:** https://www.youtube.com/watch?v=dt8-vlr2lyg
- **Duración:** 23:00 (1379,9 s; termina en plano de estudio 22:57–22:59.9, sin pantalla final ni tarjeta de suscripción)
- **Publicado:** 2026-11-04
- **Fuente:** copia local 720p (1280x720, 59,94 fps), `evidencia/02_dt8-vlr2lyg/video.mp4`
- **Registro base (verificado, no copiado):** [tomas.md](tomas.md), [graficos.md](graficos.md), [roto.md](roto.md), [sonido.md](sonido.md), [resumen_registro.md](resumen_registro.md)
- **Cobertura real:**
  - Vi las 4 hojas `gancho_*` (0–30 s a 4 fps) y las hojas por minuto `min_001` (misión y HUD, infografía), `min_003` (patrocinio), `min_012` (pérdida en el casino), `min_017` y `min_018` (clímax en el Soriana) y `min_022` (cierre), todas a 1 fps.
  - **No vi** `min_000`, `002`, `004–011`, `013–016`, `019–021`, ni las hojas `tomas_*`, los fotogramas `extra/` ni los espectrogramas. En esos tramos me apoyo en el registro, en `metricas.json` y en la transcripción (`audio/voz.tsv`), y pongo **[PEND]** cuando importa.
  - **No escuché el audio.** Todo lo sonoro sale de `loudness.tsv`, `golpes.tsv`, `silencios.txt` y Whisper (que transcribe mal el audio de los noticieros de 0:13–0:25).

Marcas: **[OBS]** visto o medido · **[INF]** inferido · **[PEND]** sin verificar. Lo de retención son **hipótesis de retención**: no hay datos de YouTube Studio.

---

## 2. Números

### 2.1 Cifra principal y margen

Base: `tomas_v2.csv` (322 filas = 313 cortes duros de v1 + 9 graduales). Corrección del registro: −11 falsos positivos (T2, T105, T193, T254, T277–T283) y +3 cortes añadidos (negro 0:25.20, periódico 1:58.0, campo de fútbol 2:02.0). Recalculé todo con esas correcciones.

| tramo | v1 (metricas.json) | v2 (v2_graduales) | **v2 corregida (FP y añadidos)** |
|---|---|---|---|
| Total de tomas | 313 | 322 | **314** |
| Mediana / media de toma | 2,99 / 4,41 s | 2,95 s | **2,94 / 4,39 s** |
| Gancho 0–30 s | 33 · 64/min · med. 0,38 s | 34 · 66/min | **34 tomas · 66 cortes/min · med. 0,38 s** (T2 sale, 33b entra) |
| Gancho 30–60 s | 7 · 14/min · 5,12 s | igual | **7 · 14/min · 5,12 s** |
| Desarrollo 1:00–21:00 | 242 · 12,1/min · 3,29 s | 250 · 12,5/min · 3,23 s | **242 · 12,1/min · 3,23 s** (−9 FP, +2 añadidos) |
| Cierre (últimos 2 min) | 31 · 15,5/min · 2,76 s | igual | **31 · 15,5/min · 2,76 s** |
| Toma más larga | 71,4 s (18:38–19:50) | — | **132,6 s, 17:37.27–19:49.89** (Soriana; 7 FP dentro) |

**Margen: 314 tomas, rango plausible ≈ 311–318.** Por qué:
- **Hacia abajo (−3):** 16:16.91, 16:30.94 y 16:40.48 se contaron como saltos con cambio de escala dentro del selfie del sillón; a 1 fps no se distingue un corte de un zoom digital o un reencuadre [PEND].
- **Hacia arriba (+1 a +4):** el registro no revisó a más de 1 fps el interior de los selfies largos (10:08–10:35, 16:16–16:45) ni el estudio 1:07–1:50, y solo verificó ~20 de 502 candidatos suaves. Los 3 cortes añadidos estaban todos en gráficos a pantalla completa; puede haber otros parecidos [INF].
- **T277 (17:53.62):** el registro lo verificó solo a 1 fps. En `min_017` lo vi y confirmo: plano continuo con subtítulos encadenados 17:53–17:59, sin salto de encuadre [OBS]. Lo cuento como FP.
- La mediana casi no cambia (2,94 frente a 2,95 s), así que el margen afecta poco al ritmo. Lo que sí cambia es la toma más larga: es un plano de 2 min 13 s, no de 71 s.

### 2.2 Minutos más rápidos y más lentos (cortes dentro de cada minuto, corregidos)

Cortes por minuto corregidos, del min 0 al 22: 40, 14, 24, 20, 12, 17, 15, 18, 21, 19, 11, 10, 9, 9, 17, 5, 8, 5, **0**, 2, 6, 10, 21.

| | min | cortes | qué pasa |
|---|---|---|---|
| Rápido 1 | 0 (0:00–1:00) | 40 | Avance del clímax y luego un montaje de 28 recortes de noticiero en 10,4 s (0:14.85–0:25.20), con tomas de 0,15–0,8 s [OBS gancho_3/4] |
| Rápido 2 | 2 (2:00–3:00) | 24 | Infografía, periódico, campo con X rojas y 7 capturas de notas en 11,7 s (2:06–2:17.7): pruebas de peligro con cifras |
| Rápido 3 | 8 y 22 (empate) | 21 | min 8: inserciones con whip (8:18–8:26) y fichas de desaparecidos; min 22: montaje de B-roll con música (22:10–22:40, tomas de 0,6–3,7 s) [OBS min_022] |
| Lento 1 | 18 (18:00–19:00) | **0** | Un solo plano del Soriana: la persecución y el «¿eres Daniel?» (18:43) sin un corte [OBS min_018] |
| Lento 2 | 19 | 2 | El mismo plano continúa con la cámara contra el pantalón; el diálogo con los seguidores va solo en subtítulos |
| Lento 3 | 15 y 17 (empate) | 5 | min 15: baño de Cinépolis, un plano de 31,8 s (15:35–16:07); min 17: caminata nocturna (15 s) y entrada al plano largo del Soriana (17:37) |

**Cuándo acelera y cuándo deja respirar [INF]:** acelera cuando el material es **prueba externa** (noticieros, notas, infografías, B-roll de la ciudad bella) y cuando hay que **resumir** (montaje final). Frena cuando el material es **vivencia en tiempo real con tensión** (baño, Soriana, plaza sola): no corta para que el espectador sienta que no hay manipulación. El ritmo baja de forma sostenida entre los min 10 y 13 (9–11 cortes) y del 15 al 20 (0–8 cortes): la segunda mitad confía en la historia, no en el montaje.

---

## 3. Primeros 30 s, segundo a segundo

Fuente: `gancho_1–4` (4 fps) [OBS], `voz.tsv` [TEXTO], `loudness/golpes` [INDIRECTO].

| s | imagen | texto/gráfico | sonido | función |
|---|---|---|---|---|
| 0 | Selfie nocturno contrapicado, movido y sobreexpuesto. Es la caminata de 17:01 [OBS min_017] | — | Voz en off arranca en 0.0: «Este soy yo siendo perseguido por tres extraños…»; −7,2 LUFS en 0.4 con cama grave | promesa (persecución) |
| 1 | Barrido morado (~1.0–1.12) y mesa de plaza con galletas; 3 chicos al fondo | Flecha roja neón que se dibuja desde 1.5 | Voz en off | promesa → prueba |
| 2 | Misma toma | Contorno rojo en los 3 chicos y «3 extraños» letra a letra con rebote, 2.25–2.75 | «tres» 2.04 y «extraños» 2.28: el texto cae sobre la palabra | prueba |
| 3 | Corte 3.32: Daniel contrapicado en el Soriana, techo de lámparas | Reloj LED «9:59 PM» arriba a la derecha (3.25) | «…a la mitad de la noche» | curiosidad abierta (¿quiénes son?) |
| 4 | Misma toma | Reloj pasa a «10:00 PM» (3.75–4.0); subtítulo «creo que si me estan siguiendo» desde 3.5 | Voz directa 4.18 «Creo que sí me están siguiendo, panas» | curiosidad (amenaza) |
| 5 | Misma toma; globos de colores en el borde | Subtítulo amarillo «Ey» desde 5.5 | Voz de la escena | curiosidad |
| 6 | Misma toma | «\*corre\*» amarillo 6.25–6.75; el reloj vibra con glitch 6.75 | — | curiosidad (peligro inminente) |
| 7 | Misma toma, Daniel gira la cabeza | «Ey» 7.0–7.75 | Voz en off 7.08: premisa del título («…la ciudad más peligrosa de México») | promesa (premisa) |
| 8–11 | La misma toma sigue 4 s sin subtítulos (Daniel mira al techo). La toma dura 8,5 s (3.32–11.81) | Solo el reloj | Voz en off con la premisa | promesa |
| 11.8 | Corte a dron: campanario y cúpula a contraluz | — | «Salamanca, Guanajuato» 11.74: el corte cae 0,07 s después del nombre | ubicación / promesa |
| 12–14 | Dron con destello solar | — | La voz en off termina en ~13.1 y entra el audio de archivo | transición |
| 15 | Noticiero «HOMICIDIOS Y ATAQUE A NEGOCIOS», zoom y glitch (15.72) | Textura de grano, viñeta y aberración cromática, verde azulado, 14.85–25.0 | Audio de noticieros superpuesto | prueba |
| 16 | Patrulla con cinta (15.88), «12 asesinados en 1 hora» (16.05), boca de presentadora (16.20), puente (16.47) | Rótulos originales del noticiero | Archivo | prueba |
| 17 | «CUATRO HOMICIDIOS EN GTO» (16.88), ambulancia (17.27), Guardia Nacional (17.58) | — | Archivo: masacre en un partido de fútbol (17.2) | prueba |
| 18 | Pantalla dividida (18.17); campo con cuerpos cubiertos (18.55) | — | Archivo | prueba |
| 19 | Ropa y vaso en el suelo (18.97); presentadora (19.44) | — | Archivo | prueba |
| 20 | Zoom a la presentadora (20.22); víctima de extorsión pixelada (20.84) | Rótulo «Víctima de extorsión en Salamanca…» | Archivo | prueba |
| 21 | Víctima pixelada (1,3 s, la toma más larga del montaje) | — | Archivo | prueba |
| 22 | Tarjeta «VOZ Extorsionador» (22.14), presentador Milenio (22.52) | Texto palabra a palabra: «usted y su familia van a tener problemas» | Voz del extorsionador | prueba (amenaza directa) |
| 23 | Auto baleado (22.74), agujero de bala (23.07), «5 PERSONAS ASESINADAS» (23.31) | — | Archivo | prueba |
| 24 | Glitch (24.14), «DOS DETENIDOS» (24.32), barrido azul (24.54), flash blanco (24.76) | — | Sin golpe detectado en golpes.tsv | prueba → salida |
| 25 | Hombre de camisa azul (0,45 s) y fundido rápido a negro en 25.20 | — | El nivel baja de −10 a −18 LUFS | pausa |
| 26–27 | **Negro total, 3,5 s** | — | Casi silencio relativo | respiro dramático: deja caer el peso |
| 28 | Negro; corte 28.68 a selfie de día ante pared rosa con grafiti | Reloj «0:00 PM», glitch y «5:00 PM» (28.75–29.25) | Golpe +10,6 LU en 28.1 = «Y bueno, panas» 28.18 sobre negro | arranque de la historia (vuelta atrás en el tiempo) |
| 29 | Daniel gesticula con las manos abiertas, sobreexpuesto | Reloj «5:00 PM» | Voz 30.08 «5 de la tarde…» (el reloj se adelanta ~0,8 s) | arranque / nueva curiosidad |

**Qué promete:** que verá a Daniel solo y de noche en la ciudad más peligrosa, perseguido por «3 extraños» (0:00–0:11). Y que el peligro es real, no un montaje (0:14.85–0:25.2).

**Cuándo lo demuestra:**
- Peligro real: el montaje de noticieros (0:14.85–0:25.2) y luego la infografía, el periódico y las capturas (1:52.8–2:17.7) [OBS].
- Que está solo y sin dinero: «Estoy absolutamente solo» (1:01) y la misión con 300 pesos y el HUD (1:29.45–1:36).
- La persecución: se ve de verdad en 17:37–18:43, en el Soriana, con el reloj ya de noche.

**Qué curiosidad deja abierta:**
1. **¿Quiénes son los 3 extraños y qué pasa?** Se reabre en 14:28 (los chicos lo miran), en 15:07 (mosaico sobre ellos) y en 16:54, donde **reutiliza el plano del gancho con la flecha roja**. Se cierra en **18:43** («¿Oye, eres Daniel?»): son seguidores [OBS min_018].
2. **¿Dormirá en la calle?** El HUD de dinero lleva la cuenta de esta pregunta: $300 → $0 en 12:22–12:41. Se cierra en 21:14–21:25: duerme en la casa del seguidor.
3. **Reloj 9:59 → 10:00 PM** (0:03.25–0:04.0): adelanta la hora del clímax. El reloj vuelve a «5:00 PM» en 0:28.75 y el espectador sabe cuánto falta para la escena prometida [INF].

**Verificación del registro:** el gancho mezcla dos momentos del clímax en otro orden. El selfie de 0:00 sale de 17:01–17:16 y los subtítulos «creo que si me estan siguiendo» / «Ey» / «\*corre\*» corresponden a 18:24–18:41 [OBS min_017/018]. No es un plano único del clímax: está remontado. El registro no lo señala.

---

## 4. Mapa narrativo (0:30 – final)

| TC | beat | tipo | recurso de edición usado | hipótesis de retención |
|---|---|---|---|---|
| 0:28.7–1:07 | Llega a Salamanca a las 5 pm, nervioso, frente al hotel | arranque | Reloj LED, selfies, POV, plano fijo a distancia; subtítulos en mayúsculas «MIS MANOS SUDANDO», «¡A LA MAQUINA!» (0:50–1:00) | El tono cambia de golpe del drama al humor; el reloj sostiene la cuenta atrás |
| 1:07.6 | Primera entrada del **estudio** (chaqueta de cuero, paneles rojo/negro) | marco narrativo | Narrador retrospectivo intercalado (1:07.6, 1:11.2) | Le da autoridad al relato: «él sobrevivió y te lo cuenta» |
| 1:22–1:25 | Motociclistas sospechosos | escalada | Flecha roja y mosaico en las caras [OBS min_001] | Prueba visual pequeña de que lo vigilan |
| 1:27–1:36 | **Misión:** sobrevivir con 300 pesos | regla del juego | HUD azul que cuenta $0→$300 encima de la cabeza (1:29.45–1:34) y se va a la esquina (1:34.3); billetes en mano (1:34) | Engancha con una regla medible; el HUD se queda todo el video |
| 1:39–1:52 | «Estuve a punto de no hacer este video» (estudio) | respiro | Estudio, plano de 7,7 s | Momento honesto; riesgo bajo |
| 1:52.8–2:17.7 | Cifras de violencia | escalada | Infografía 3D «34 HORAS», periódico con resaltado amarillo, campo con X rojas una a una, 7 capturas con flashes en negativo | El minuto más rápido después del gancho; renueva la promesa del peligro |
| 2:17–2:33 | 19 personas, memorial, «este vídeo es muy en serio» | escalada / tono | Estudio, B-roll del memorial | Sube lo que está en juego |
| 2:33–3:05 | Paseo: «COMPRO TU CABELLO», botón de pánico | reenganche (curiosidad local) | POV, zoom lento al letrero (2:46–2:50), selfie en B/N (2:44.75) | Detalles raros de la ciudad que pagan la atención |
| 3:06–4:06 | **Patrocinio Revolut (60 s)** | pausa comercial | Anuncio «quédense… giveaway» (3:14), GIVEAWAY 3D con Daniel recortado delante (3:15.8), app, calendario, QR, PS5/GTA VI con confeti, «$300 MXN» (4:03.4) | **Riesgo de abandono alto.** Lo frena con la promesa de un premio y con «$300 MXN», que rima con la misión de $300 |
| 4:06–4:39 | «Más tenebroso sería pasar la noche en la calle»; **OBJETIVO**: duplicar el dinero | reenganche | Tarjeta OBJETIVO con el fondo desenfocado (4:33.45–4:38.95) | Vuelve a fijar la meta tras el anuncio |
| 4:42–5:40 | Mazapán en el piso, tienda, venta de gomitas | recompensa pequeña / humor | Selfies contrapicados contra el cielo, diálogo con subtítulos amarillos; el HUD baja a $270 y sube a $290 | Progreso visible en el HUD |
| 5:40–6:35 | «Camioneta sin placas» | escalada | Negros dobles de 0,4 s (6:19.05 y 6:19.41) antes de saltar al estudio | Amenaza concreta y recurrente |
| 6:36.8–7:18 | Entra a la iglesia; cierra a las 7 | escalada → giro negativo | **Texto amarillo de máquina de escribir sin voz** (6:37–6:41.5), zoom-transición, B-roll de la nave | Cambio de textura; «malas noticias» (7:11) cierra una opción para dormir |
| 7:18–8:16 | La camioneta sigue; policías enmascarados en la publicidad | escalada | B-roll de policía, selfies cortos en cadena (7:48–8:04, 1–5 s) | Ritmo vivo con cortes de salto |
| 8:16–8:56 | Mural de encapuchado, **árbol de desaparecidos** | escalada emocional | Estudio + inserciones con whip (8:18–8:26), fichas en detalle; «ESTAN GRABANDO» en mayúsculas amarillas (8:50) | Pico de tensión real; probablemente de los minutos más fuertes |
| 8:56–9:22 | Dormir junto a la patrulla; «Tengo miedo mamá» | clímax emocional menor | Flecha roja en la patrulla (8:58); zoom digital progresivo hasta el primerísimo plano (9:13–9:22) | Vulnerabilidad: conecta con el personaje |
| 9:22–9:55 | Tamal (−30 pesos) | respiro / recompensa | Flash blanco al plato (9:34.8); el HUD baja a $260 | Alivio con humor |
| 9:55–10:57 | Otro desaparecido, «La Refri», anochecer | re-tensión | B-roll de calle, POV con desenfoque; tramo sin voz 10:29.8–10:33.6 (−24,9 LUFS) | **Posible pérdida:** min 10–13 a 9–11 cortes, caminatas largas |
| 10:57–12:26 | **Casino**: apuesta 200 pesos | escalada | Whip al letrero (10:56), 2.º HUD rojo (11:37), plano en B/N de la puerta (11:51), capa de rodillos de tragamonedas semitransparente (12:05–12:16.5) [OBS min_012] | Apuesta con número visible: el espectador sigue el marcador |
| 12:22–12:36 | **Lo pierde todo** | giro | 2.º HUD cae a $1 (12:22); **filtro B/N dentro del plano ~12:24–12:25** [OBS min_012, no está en el registro]; pantalla «PAGO FINALIZADO»; «ESTAMOS PODRIDOS» con la voz (12:34.9) y negro (12:35.55) | Giro limpio y legible en 14 s |
| 12:36–12:54 | Tacos con sus últimos pesos; el HUD llega a $0 (12:41) | respiro cómico | Plano de 17,7 s solo con subtítulos | Humor negro: «probablemente nos balacen esta noche» |
| 12:55–13:09 | Estudio: asaltaron un negocio y no lo dijo | re-tensión | Negro (12:54.3), flash blanco al regreso | Revelación retrospectiva |
| 13:09–14:26 | Plaza vacía; plan: casino hasta las 3 am | respiro largo | Selfies de 2–13 s, cortes de salto, estudio intercalado (14:05–14:19) | **Posible pérdida:** mucho plan y poca acción (min 12–13: 9 cortes) |
| 14:26–15:13 | «Unos chicos me están viendo» | reenganche (conecta con el gancho) | Mosaico sobre los chicos (14:43, 15:07), flash blanco (14:48.7) | El espectador reconoce el «3 extraños» |
| 15:13–16:07 | El guardia lo corre; se esconde en el baño del cine | giro / respiro | Plano de 31,8 s en el baño (15:35–16:07) | **Posible pérdida** por el plano largo; lo sostiene la tensión de los chicos |
| 16:07–17:01 | «Es momento de huir»; los chicos se sientan cerca | escalada | Negativo de 0,2 s (16:07.35); **reutiliza el plano del gancho con la flecha roja (16:55–16:59.5)** | Callback: aviso de que llega lo prometido |
| 17:01–17:37 | Caminata nocturna; Soriana «todo tranquilo»; estudio: «se me paró el corazón» | falsa calma → anticipación | Selfie nocturno = plano del gancho 0:00; el estudio (17:26–17:37) anticipa el giro | Tensión máxima justo antes del clímax |
| 17:37–18:43 | **Persecución en el Soriana** | clímax | **Un solo plano de 66 s hasta el giro**, sin gráficos salvo el HUD $0 y los subtítulos; silencios relativos 17:45–17:53 y 18:29–18:43 (−22 a −27,8 LUFS) | Cumple la promesa del gancho «en crudo»: la falta de cortes da credibilidad |
| 18:43 | «¿Oye, eres Daniel?» → son seguidores | **giro / recompensa** | Mayor salto de nivel del video, +15,2 LU (18:44.3), con la voz del seguidor | Cierra la curiosidad principal |
| 18:44–19:52 | Charla con los seguidores, con la cámara contra el pantalón | resolución | Cámara contra la ropa 65 s; el diálogo va solo en subtítulos amarillos [OBS min_018] | **Posible pérdida visual**, mitigada porque abre una pregunta nueva: ¿dónde dormirá? |
| 19:53–21:13 | «¿Y si no eran seguidores?»; camioneta; casa del seguidor | re-tensión / giro | Estudio (20 s), negro (20:34.6), mosaico de la calle que se aclara (20:53–20:57) | Mantiene la duda hasta entrar |
| 21:13–21:47 | «No puedo creerlo, panas»: cuarto con setup gamer | recompensa | Negro (21:13.8) → recorrido B-roll | Final feliz visible |
| 21:32–22:05 | Gracias a la comunidad; buenas noches | cierre emocional | Estudio de 15 s, negro (21:47.7), selfie en el cuarto [OBS min_022] | Convierte a los «extraños» en la comunidad: rima con el canal |
| 22:05–22:59 | Reflexión: la ciudad también es bella | cierre | Montaje de B-roll con música (22:10–22:40), dron, pug, comida; moraleja en estudio (22:40); rótulo «la muy bella salamanca» (22:54) | Da la vuelta al título; lo deja con buen sabor |

---

## 5. Edición

**Patrones de corte (con TC):**
- **Narrador retrospectivo de estudio** intercalado con lo vivido: 24 planos y ~149 s (~11 % del video), p. ej. 1:07.6, 1:45, 2:17.7, 6:19.8, 8:16–8:39, 12:55, 14:05–14:19, 17:26, 19:53, 21:32, 22:40. Sirve para contar lo que no se grabó (asalto 12:55–13:09; dudas sobre los seguidores 19:53) y para anticipar giros (17:26) [OBS en min_012/017/022].
- **Cortes de salto en selfies:** 91 tomas de selfie (~466 s). Cadenas de 1–5 s, p. ej. 7:48–8:04 (7 selfies en 17 s) y 13:22–14:02.
- **B-roll como prueba**, no como adorno: fichas de desaparecidos (8:23–8:49, 9:55), letreros (2:46, 2:53), policía (7:30). Va justo después de la frase que lo anuncia.
- **Zoom digital frente a corte real:** empujes lentos dentro de la toma en 3:13–3:26 (patrocinio), 9:13–9:22 («Tengo miedo mamá») y 2:46–2:50 (letrero). Los usa para subir la emoción sin cortar. Los 4–5 «zoom-transición» (3:12.81, 3:26.32, 4:24.08, 6:36.80, 16:54.88) sí son cortes.
- **Transiciones:** 269 secos (~86 %), 13 whips (inserciones de recuerdo 8:18–8:26, casino 10:56), 11 flashes (blancos al volver de estudio a escena: 1:09.6, 3:05.5, 6:22.6, 9:34.8, 12:59.2; negativos en las capturas 2:09.8 y 2:12.9; negativo suelto 16:07.35), **8 negros** como separadores o pausas (0:25.2 de 3,5 s, 6:19 doble, 12:35.6, 12:54.3, 20:34.6, 21:13.8, 21:47.7), 4 glitch (todos en el noticiero del gancho). Sin disolvencias.
- **Filtro B/N** como microrreacción: 2:44.75, 3:10.89 y, dentro del plano, ~12:24–12:25 (al perder) y 11:51 (puerta del casino).
- **Planos largos sin cortar en los momentos de verdad:** baño 31,8 s (15:35), Soriana 132,6 s (17:37–19:49).

**Tomas por rol y encuadre (corregido, 314):**

| rol | tomas | encuadre dominante |
|---|---|---|
| A-cámara (selfie y estudio) | 134 | PP / PM |
| B-roll | 87 | PG / detalle |
| Acción | 37 | PP / PM |
| Clip de noticiero | 28 | PM / PG (todos en 0:14.85–0:25.2) |
| Gráfico a pantalla completa / negro | 15 | — |
| Inserto de captura o pantalla | 12 | pantalla |
| Reacción pura | 1 | PM (9:47) |

Encuadres: PM 101, PP 81, PG 61, detalle 27, pantalla 12, negro/blanco 9, PMC 7, POV 7, gráfico 6, PPP 3. Tabla completa en [tomas.md](tomas.md).

---

## 6. Gráficos

**Sistema visual:**
- **Jerarquía:** (1) HUD de dinero persistente arriba a la derecha; (2) gráficos de cifra o premio a pantalla grande ($300 MXN, GIVEAWAY, 34 HORAS, OBJETIVO); (3) subtítulos abajo al centro; (4) flechas y contornos rojos para señalar personas.
- **Tipografía:** sans redonda gruesa con contorno negro para subtítulos (sin acentos, en minúscula); fuente LED/píxel para el reloj; monoespaciada amarilla tipo máquina de escribir para la narración sin voz (6:37) y el rótulo final (22:54); 3D con bisel para premios.
- **Código de color [OBS/INF]:** azul = dinero propio (HUD); rojo = peligro o pérdida (flechas, contorno, «34 HORAS», X, 2.º HUD del casino); verde = dinero ganado o patrocinio (billetes, «$300 MXN»); amarillo = voces de terceros, efectos «\*corre\*», resaltados de prensa y texto narrativo.

**10 gráficos clave:**

| TC | gráfico | sincronía |
|---|---|---|
| 0:01.5–0:03.3 | Flecha roja + contorno rojo + «3 extraños» | El texto cae sobre «extraños» (2.28) [OBS] |
| 0:03.25–0:44.5 | Reloj LED «9:59→10:00 PM», luego «0:00→5:00 PM» | Cambia de hora con glitch; se adelanta ~0,8 s a «5 de la tarde» |
| 1:29.45–1:34.3 | HUD azul que cuenta $0→$300 y se va a la esquina | Termina en $300 justo con «300 pesitos» (1:31.7–1:34). En `min_001` vi «$60» en 1:31.0, que no cuadra con la secuencia $1/$4/$12 del registro [PEND] |
| 1:53–1:58 | Infografía 3D «34 HORAS» con X | La cifra entra ~0,25 s después de «34» |
| 2:02–2:06 | Campo con X rojas que se dibujan una a una | Las X terminan con «11 personas» (2:04.7) |
| 3:15.8–3:17.6 | «GIVEAWAY» 3D con Daniel recortado delante | Entra 1,2 s después de «giveaway» en la voz (3:14) |
| 3:56–3:59.8 | PS5 + GTA VI con confeti | «playstation 5» 3:57.1; golpe en 3:57.4 |
| 4:03.4–4:04.8 | «$300 MXN» verde con lluvia de billetes, delante de la cara | 0,3 s después de «300»; sin golpe |
| 4:33.45–4:38.95 | Tarjeta OBJETIVO con el fondo desenfocado y oscurecido | Resume la misión tras el anuncio |
| 11:37–12:41 | 2.º HUD rojo (casino) $0→$350→$1; el azul baja a $0 | La caída a $1 (12:22) va 4 s antes de la frase «perdimos todo» (12:26): **la imagen se adelanta a la voz** [OBS min_012] |

Patrón: los gráficos de **datos** entran antes de la palabra (calendario 1,2 s, periódico) y los de **cifra** van justo después (34 HORAS, $300 MXN). Lista completa en [graficos.md](graficos.md).

---

## 7. Rotoscopía y máscaras

| TC | efecto | delante / detrás | entrada / salida | por qué ahí | evidencia |
|---|---|---|---|---|---|
| 0:02.25–0:02.75 | Contorno rojo neón en los 3 chicos | Contorno sobre las siluetas; etiqueta encima | Aparece con la etiqueta y se va con ella (0,5 s) | Señala a «los extraños» en un plano general donde se verían pequeños | [OBS] halo en gancho_1; método (rotoscopia o segmentación con IA) [INF] |
| 3:15.8–3:17.6 | Daniel delante de «GIVEAWAY» | La cabeza tapa «EA»; el texto queda detrás [OBS min_003 a 3:16–3:17] | Entra con desenfoque y confeti; sale con el corte 3:17.65 | Que el premio «envuelva» al presentador sin taparle la cara | [OBS] 1 fps y extra a 20 fps según el registro |
| 3:56–3:59.8 | PS5/GTA VI + confeti | **El confeti va delante de la cara** (3:57–3:59) [OBS min_003]; PS5 y GTA a los lados, sin oclusión | Pop con confeti | Celebrar el premio | Corrige el «NO CONCLUYENTE» del registro: no hay máscara, todo va encima |
| 3:09–3:10.8 | Billetes y cajeros alrededor de la cabeza | No se distingue a 1 fps | Estallan y se dispersan | «me dé más por mi dinero» | [PEND] |
| 4:03.4–4:04.8 | «$300 MXN» | Gráfico delante de Daniel, sin recorte | Motion blur / estela | Golpe visual de la cifra | [OBS registro] |
| 1:23–1:25, 15:07–15:13, 16:55–16:59.5 | Mosaico localizado en caras con seguimiento | Mosaico sobre los sujetos | Entra con la flecha | Privacidad y a la vez señalar | [OBS] mosaico; tracking [INF] |
| 14:43–14:47.5, 20:53–20:57 | Mosaico a cuadro completo que se aclara | — | Pixelado → nítido | Proteger el domicilio y crear suspense | [OBS registro] |
| 12:05–12:16.5 | Capa semitransparente de rodillos | Capa al ~50 % sobre Daniel | Fundido | Meter al espectador en la máquina | [OBS min_012]: mezcla de capas, no recorte |

Conclusión: **solo una máscara real segura (GIVEAWAY)**; el resto son capas encima o mosaicos. La rotoscopia no es un recurso central en este video.

---

## 8. Sonido (sin escucha; nivel, espectro, golpes y texto)

- **Sonoridad:** −14,1 LUFS integrados, LRA 7,9 LU, **pico +2,0 dBFS** (riesgo de recorte). El min 0 es el más fuerte (−11,8 de mediana) y el min 18 el más bajo (−20,4, Soriana). El cierre sube a −13,7 [OBS loudness].
- **Música [INDIRECTO]:** cama grave bajo el gancho (0:00.4–0:25; energía de 20–130 Hz); cae en el negro 0:25.3–0:28.7. En el cuerpo no hay evidencia clara de música: los planos de vivencia se sostienen con sonido ambiente. Vuelve en el **montaje final 22:18.9–22:39.7** (20,8 s sin voz a −12,8 LUFS constantes, pulso rítmico desde 22:22.4).
- **Silencios y pausas:** negro de 3,5 s en 0:25.2 (nivel −18). Silencios relativos de tensión en el clímax: 17:45–17:53.5 (−22), 18:29.2–18:33.6 (−27,8, el más bajo) y 18:34.5–18:43 (−24). También 10:29.8–10:33.6 y 14:38.5–14:42.9. **El clímax se construye bajando el volumen, no con música** [INF].
- **Golpes:** 164 en `golpes.tsv`, casi todos de voz. Sincronías claras: «Y bueno, panas» sobre negro (0:28.1); «¡A la máquina!» (0:58.1); «¡Estamos podridos!» con su subtítulo (12:34.9, +8,7 LU); **seguidor «sí jaja sí soy» (18:44.3, +15,2 LU, el mayor del video)**. Sobre el patrocinio: 3:07.5, 3:12.4 y 3:57.4.
- **Ducking/SFX:** no hay whoosh ni pop verificables. GIVEAWAY, $300 MXN y OBJETIVO entran **sin golpe** detectable [OBS golpes]. Posible whoosh en 10:58–11:00 (barrido de 2–4 kHz en el espectrograma, según el registro) con el whip al casino [INDIRECTO].
- **Ambiente como recurso:** casino a −11,3/−11,6 LUFS (11:51–12:26), reverberación de la iglesia (7:00–7:12); desde 18:40 la cámara va contra la ropa y el piso de ruido cambia.
- **Hueco de voz con texto:** 6:36.9–6:42 se narra solo con texto amarillo.

---

## 9. Color y contraste

- **Look general [OBS]:** exteriores de día saturados y cálidos (fachadas rosa, amarilla y roja contra cielo azul, 1:00–1:41, 22:10–22:53). Selfies con frecuencia sobreexpuestos (0:28.7, 1:10). El **estudio** siempre es igual: paneles rojo/negro y chaqueta negra, piel cálida. Funciona como «casa» visual reconocible al instante.
- **Noticiero del gancho:** tratamiento propio, desaturado verde azulado con grano de papel y aberración (0:14.85–0:25). Separa el «mundo de afuera» del mundo de Daniel.
- **Noche/casino:** magenta y morado saturados con destellos (12:00–12:35). Soriana: luz fluorescente fría y plana (17:17–18:43).
- **Rojo** reservado para peligro (flechas, contorno, X, «34 HORAS», HUD del casino); **blanco** para subtítulos con contorno negro grueso, legibles sobre cielo, techo blanco o tela. El HUD azul brillante destaca sobre cualquier fondo.
- **Tramos que funcionan sin efectos:**
  - **17:37–18:43** (Soriana): solo HUD y subtítulos. Funciona por la promesa del gancho y el silencio.
  - **15:35–16:07** (baño, 31,8 s): monólogo nervioso que se sostiene solo.
  - **12:36–12:54** (tacos, 17,7 s): humor del texto.
  - **22:40–22:50** (moraleja en estudio, 10,5 s).
  - Por qué [INF]: en todos hay una pregunta abierta o un remate en la voz; el efecto sobraría y restaría credibilidad.

---

## 10. Técnicas transferibles a Pana Topete

1. **Gancho remontado desde el clímax:** abre con 8–10 s del momento más tenso, en otro orden y con un rótulo que nombre la amenaza («3 extraños»). Luego un negro y un «Y bueno, panas» para volver al inicio. *Cómo:* elige del metraje propio la escena de mayor tensión, ponle una flecha o contorno y un reloj o fecha que adelante cuándo pasa. Ref.: 0:00–0:11.8 y 0:25.2–0:28.7.
2. **Prueba externa en ráfaga:** 10 s de recortes de 0,2–0,8 s (titulares, capturas, datos) con una textura uniforme que los separe de tu metraje. *Cuándo:* justo después de la promesa, para que no parezca exagerada. *Cómo:* capturas de notas o datos públicos del tema, con un tratamiento de grano o color común. Ref.: 0:14.85–0:25.2; 2:06–2:17.7.
3. **Marcador persistente (HUD) de la meta:** un número fijo en la esquina que cambia con cada avance o pérdida. Puede ser dinero, horas o un contador propio. *Cómo:* que nazca grande en el centro al anunciar la regla y viaje a la esquina; cada cambio, con animación de contador. Ref.: 1:29.45–1:34.3; 12:22–12:41.
4. **Narrador de estudio como bisagra:** graba un set fijo y reconocible para contar lo que no se grabó, anticipar giros y reconocer el miedo. *Cuándo:* antes de un giro (17:26) o para revelar algo omitido (12:55). Máx. ~10 % del tiempo.
5. **No cortar el clímax:** cuando la situación es real y tensa, deja un plano largo con subtítulos y baja el sonido en lugar de meter música. Ref.: 17:37–18:43 (66 s sin corte hasta el giro).
6. **Callback visual del gancho:** reutiliza el mismo plano con la misma flecha poco antes de cumplir la promesa, para que el espectador sepa que llega. Ref.: 16:55–16:59.5.
7. **Patrocinio dentro de la misión:** anuncia el premio antes («quédense… giveaway», 3:14) y cierra el anuncio con una cifra que rime con la regla del video ($300 MXN = misión de $300, 4:03.4). Después, retoma con una tarjeta OBJETIVO (4:33).
8. **Negro como signo de puntuación:** 0,4–3,5 s de negro para separar el antes y el después de un golpe (0:25.2, 12:35.6, 21:13.8). Es barato y no necesita efectos.

---

## 11. Pendiente / dudas

- **Margen de tomas:** 311–318. Faltan revisar a más de 1 fps 16:16.91, 16:30.94 y 16:40.48 (¿saltos o zooms?), los selfies 10:08–10:35 y el estudio 1:07–1:50.
- **HUD en 1:31.0:** `min_001` muestra «$60», y el registro (10 fps) da $1/$4/$12 entre 1:31.4 y 1:31.6. Puede ser un fotograma intermedio del contador; revisar `extra/hud.jpg`.
- **Filtro B/N en 12:24–12:25 y plano B/N en 11:51:** vistos a 1 fps; el registro solo lista 2 filtros B/N. Medir la entrada y la salida exactas.
- **Orden de capas en 3:09–3:10.8** (billetes/cajeros): no concluyente.
- **Método del contorno de «3 extraños»** (rotoscopia, segmentación o trazo manual): no verificado.
- **Música en el cuerpo del video** (1:00–22:18): sin escucha no se puede decir si hay cama baja bajo la voz; solo hay evidencia en el gancho y el cierre.
- **Pico +2,0 dBFS:** localizar dónde ocurre (¿18:44.3?).
- Las hipótesis de retención (patrocinio 3:06–4:06, minutos 10–13, cámara contra la ropa 18:44–19:49) no se pueden contrastar sin YouTube Studio.


---
# Video 03_rRrL1UKjXS8

## ficha

# Ficha — 03_rRrL1UKjXS8 "Compré Una Moto Con $1 Peso"

## 1. Encabezado
- **Título:** Compré Una Moto Con $1 Peso · **Enlace:** https://www.youtube.com/watch?v=rRrL1UKjXS8
- **Duración:** 34:16 (2055,9 s) · **Publicado:** 2026-10-03 · **Fuente:** copia local 720p (1280x720, 29,97 fps).
- **Formato:** reto con cuenta atrás (30 h para pasar de $1 a una moto deportiva, apuesta de raparse). Estructura de "trabajos + comisiones" con contador de dinero en pantalla.
- **Cobertura real de esta ficha:**
  - Vistas por mí: las 4 hojas `gancho_1-4` (0–30 s cada 0,25 s) y las hojas `min_001`, `min_005`, `min_011`, `min_016`, `min_029`, `min_030`, `min_032`, `min_033`, `min_034`.
  - No vistas por mí (dato del registro, ±1 s): `min_002-004`, `006-010`, `012-015`, `017-028`, `031`, las 13 hojas `tomas_*`, los espectros y las hojas `extra/`. Lo que cito de esos tramos viene de `graficos.md`, `sonido.md`, `tomas.md` o de la transcripción, y lo marco así.
  - Audio: nadie lo escuchó. Todo lo sonoro sale de `cama.tsv`, `cama_cambios.tsv`, `golpes.tsv`, `silencios.txt` y `voz.tsv` → **[INDIRECTO]**.
- Etiquetas: **[OBS]** visto/medido · **[INF]** inferido · **[PEND]** no verificado. La retención es siempre **hipótesis**: no hay datos de YouTube Studio.

## 2. Números

### Recuento de tomas y margen
| fuente | tomas | nota |
|---|---|---|
| `metricas.json` (detector duro, umbral 0,30) | 384 | sin fundidos |
| `metricas.json → v2_graduales` / `tomas_v2.csv` | 397 | 383 duros + 13 graduales + inicio |
| registro (`resumen_registro.md`) | **377** | 397 − 22 FP + 2 cortes ocultos (0:15,7 barrido; 15:47 desenfoque) |
| mi verificación | **378–382** | ver abajo |

**Por qué hay margen** [OBS]:
- **+1 seguro:** a 0:10,9 hay un corte real que el detector no separó. La fila T5 (7,71–11,64) junta el HUD rojo (hasta 0:10,75) y el plano de la pared de piedra (0:11,0). El salto que el detector marca a 11,64 es la entrada del filtro B/N de reacción.
- **+0 a +4 por criterio:** el registro quitó 6 filas en 5:11–5:20,8 como "destellos". En `min_005` se ve que dos de esos destellos tapan insertos reales: foto de la Ford Transit (5:12–5:13), vuelta al plano a dos (5:15), foto de la Honda Odyssey (5:16–5:19) y vuelta al plano a dos (5:21). Son 4 cambios de imagen reales hechos con destello blanco. Si se cuentan como tomas, el total pasa a 382.
- **±2 no verificados:** los FP de 3:26, 3:34, 15:22 y 15:49 no los vi yo. Dentro de T10 (0:20,65–26,73) puede haber un cambio de encuadre a 0:22,75/0:23,25 (desenfoque de movimiento y encuadre más cerrado), y el corte de 0:20,65 puede ser solo el teléfono saliendo de cuadro [PEND].
- **Cifra de trabajo: ≈378 tomas (rango 377–382).** La mediana apenas cambia: 3,07 s con cualquiera de las variantes (media 5,4 s).

### Ritmo por sección (corregido: −22 FP, +0:15,7, +15:47, +0:10,9)
| tramo | tomas | mediana toma | cortes/min | v2 sin corregir |
|---|---|---|---|---|
| Gancho 0–30 s | 14 | 1,89 s | **26** | 13 · 1,64 s · 24 |
| Gancho 30–60 s | 8 | 3,47 s | 16 | igual |
| Desarrollo 1:00–32:16 | 332 (336 si se cuentan los insertos de 5:1x) | 3,17 s | 10,6 | 350 · 3,06 s · 11,2 |
| Cierre (últimos 2 min, 32:16–34:16) | 24 | 1,98 s | 12 | 26 · 1,93 s · 13 |

El minuto 34 (34:00–34:16) no está completo: 8 tomas en 16 s, unos 30 cortes/min equivalentes. Es el montaje final de la moto.

### Minutos extremos (por_minuto corregido)
| | minuto | tomas | mediana | qué pasa |
|---|---|---|---|---|
| Rápido 1 | **1:00–2:00** | 32 | 1,31 s | Primer empleo en la tienda de abarrotes: POV de manos en fruta, rótulo PRIMER EMPLEO, mandil "LO BUENO SE VENDE SOLO" (1:35–1:42), revela el mandil por partes, se tira al suelo (1:56). **Música rítmica ON a 1:35** [INDIRECTO]. Montaje tipo vlog de trabajo [OBS min_001]. |
| Rápido 2 | **11:00–12:00** | 25 | 1,73 s | Hace de mesero en la taquería: POV cenital de la mesa, primeros planos de amigos "clientes", subtítulos amarillos de terceros, platos y bebidas a cada corte [OBS min_011]. Comedia de diálogo cortada a la frase. |
| Rápido 3 | **0:00–1:00** | 21 (22) | 2,33 s | Gancho (ver §3). |
| (4.º) | 24:00–25:00 | 20 | 1,80 s | Cierre de la panadería y subida del pill a $51,100 (24:08); empieza el siguiente auto ("comisión… 20 mil", 24:21) [registro + transcripción, no visto]. |
| Lento 1 | **29:00–30:00** | 1 | 77,6 s | **Toma de 77,6 s (29:36,5–30:54,1):** de noche, cámara fija, Topete en una banca habla por teléfono con el comprador, que no logró transferir. El pill baja de $85,970 a **$45,970 a 30:14**. Sale de cuadro (30:36–30:47, plano vacío) y vuelve [OBS min_029/030]. |
| Lento 2 | **28:00–29:00** | 2 | 36,6 s | Celebra con papas; habla de la moto soñada (Kawasaki); captura web CFMOTO 300 a la derecha (28:43–28:53); plano de 58,4 s (28:38) [registro]. |
| Lento 3 | **30:00–31:00** | 2 | 7,5 s | Sigue la toma larga; luego, a 30:53, inserto con subtítulo editorial amarillo y salto a otra noche ("ya me encuentro aquí en el terreno", 30:56) [OBS min_030]. |
| (4.º) | 14:00–15:00 | 4 | 6,1 s | Muestra la camioneta de noche con marco REC (toma de 47,7 s desde 13:49) [registro]. |

**Cuándo acelera y cuándo respira** [INF]:
- **Acelera en los trabajos** (abarrotes 1:00, taquería 11:00, panadería y auto 24:00). Ahí no hay riesgo, el valor es la comedia y el cambio de tarea, y los cortes cada 1,3–1,8 s mantienen el ritmo de un vlog.
- **Respira en los momentos de dinero o de peligro.** En la confesión de la comisión (16:00–16:44) hay 6 tomas en el minuto (mediana 11 s) y los dos únicos cortes van escondidos bajo un destello. En la mala noticia (29:36–30:54) hay una sola toma de 77,6 s. El editor deja de cortar justo cuando la emoción es real: el plano sin cortar sirve de prueba de que no está actuado.
- El **cierre vuelve a acelerar** (24 tomas en 2 min, 34:00–34:15 a ritmo de tráiler) como recompensa.

## 3. Primeros 30 s, segundo a segundo
[OBS gancho_1-4] salvo donde se indique. El sonido es [INDIRECTO] (golpes.tsv, cama.tsv): en 0–30 s la voz es continua, el ritmo bajo (0,05–0,27) y no hay huecos medibles.

| s | imagen | texto/gráfico | sonido | función |
|---|---|---|---|---|
| 0 | ECU borroso de la cara que se abre a selfie PMC; sostiene la moneda de $1 (0:00,25) | sub "tengo que convertir" | **golpe 0:00,4 (+112 LU, −8,9 LUFS)**: arranque a todo volumen | promesa (objeto: $1) |
| 1 | misma selfie; la moneda frente a la lente; a 1,5 barrido/zoom hacia la moneda con lluvia de billetes | "este peso en"; **EN UNA** inclinado (1,5) | voz | promesa |
| 2 | escena 3D: moto tapada con tela roja sobre pedestal, billetes verdes | **MOTO** (1,9) → **DEPORTIVA** (2,3), blanco con contorno negro grueso; TIEMPO 00:00:00 | voz palabra a palabra | promesa (objeto tapado = curiosidad) |
| 3 | 3D; DEPORTIVA cae hacia delante (2,9–3,0) | el contador corre 05:00:18 → 13:00:46 | voz "en menos de 30 horas" | promesa (plazo) |
| 4 | 3D; contador 28:01:40 → **30:00:00 dorado + confeti** (4,0) | sub "en menos de 30 horas" | fin de la frase = fin del contador (4,76) | promesa cuantificada |
| 5 | corte duro a PG en la calle, pared roja, sobreexpuesto al entrar (4,8) | sin sub | "¿y cómo rayos…?" | curiosidad abierta (cómo) |
| 6 | PG a cámara, gesticula, sonríe | sin sub | "ni siquiera yo tengo idea" | curiosidad / tono cómico |
| 7 | igual, sonrisa | sin sub | voz | transición a castigo |
| 8 | **destello blanco (7,75)** → montaje B/N de clips en mosaico de 4 con cruz + **HUD rojo** 27:29 → 23:59:38 y **$0.00** | "si no logro" | **golpes 7,2 y 8,1** | prueba de que hay riesgo (avance de lo que viene) |
| 9 | B/N; cuenta atrás 12:58 → 08:58 → 05:28 | "comprar esta moto" | voz | escalada (el tiempo se agota) |
| 10 | contador en **00:00:00 rojo** con glow (9,75–10,75) | "en las 30 horas" / "que dije" | voz | amenaza |
| 11 | **corte a 10,9** (no detectado): pared de piedra, plano medio; sonríe | sub omitido ("me raparé" 11,6) | voz | castigo dicho a cámara |
| 12 | **reacción B/N con glitch y aberración** (11,75–12,4), plano más abierto | **amarillo**: "no manches" / "es en serio?" (voz del amigo fuera de cuadro) | voz del tercero | prueba social (el amigo no lo sabía) |
| 13 | vuelta a color, PMC sonriendo (12,6) | "sí güey no sabías" | voz | humor |
| 14 | PMC | amarillo "no osea no" / "pero rapar que" | voz del amigo | escalada del castigo |
| 15 | PMC → **barrido lateral (15,7)** que esconde el corte a un plano más cerrado | amarillo "completo?" → blanco "completo wey" | voz | escalada |
| 16 | se toca el pelo; **sticker del niño pelón con marco blanco (16,4)**, tapa el pecho | "pelón güey" | ritmo 0,27 (lo más alto del gancho) | remate visual (cómo quedaría) |
| 17 | el sticker se va con pixelado (17,3); PMC riendo | "rodillezco güey" | voz | remate |
| 18 | **inserto POV del iPhone bloqueado "14:33 Mié sept 23"** (18,3) | **tarjeta calendario INICIO DEL RETO / INICIO 2:33 PM / FIN 10:00 PM** arriba a la izquierda (18,5); desde aquí **no hay subtítulos hasta 26,7** | golpe 18,7 | prueba (hora real = reto auténtico) |
| 19 | iPhone en mano | calendario | voz "son las 2:33…" | prueba |
| 20 | iPhone; baja de cuadro (20,75) | calendario | voz | prueba |
| 21 | entra Topete a cuadro, plano medio movido | calendario | voz "…10 de la noche de mañana" | plazo concreto |
| 22 | PM sonriendo; el calendario se funde (22,5–22,7) | — | voz | plazo |
| 23 | posible punch-in con desenfoque de movimiento (23,25) [PEND si es corte] | — | voz | emoción |
| 24 | PMC cercano | — | "estoy nervioso" | emoción / empatía |
| 25 | PMC | — | "¿vamos a empezar?" | arranque |
| 26 | PMC | — | voz | arranque |
| 27 | **corte (26,7) a otro lugar:** selfie gran angular con el amigo de lentes detrás | "crees que esté" / "pelón güey mañana?" | voz | reenganche (vuelve el castigo) |
| 28 | corte (27,9) a un plano más abierto; el amigo le toca el pelo | amarillo "mañana" / "yo creo que sí" | voz | humor |
| 29 | igual; a 29,4 corte con latigazo (whip) borroso | amarillo "tipo..." / blanco "no" | voz | entrada a la "firma" de la apuesta (38 s) |

**Qué promete** [OBS 0:00–4,8]: convertir $1 en una moto deportiva en menos de 30 h. Lo cuenta con tres elementos visuales: la moneda, la moto tapada y el contador.
**Castigo / riesgo** [OBS 7,7–17,3]: raparse, con prueba social (el amigo, 11,75) y una imagen del castigo (sticker, 16,4).
**Cuándo lo demuestra:**
- La autenticidad: con la hora real en el teléfono (0:18,3) y el calendario.
- El primer dinero: a **3:21,7** (+$200, pill).
- El avance grande: a **16:10,7** (+$50,000 y captura de la transferencia, 16:32,4).
**Curiosidades abiertas y cierre:**
1. ¿Qué moto hay bajo la tela? (0:01,7). Se ve el sitio web de la CFMOTO a 28:43, pero **la moto real solo aparece a 34:12**, a 4 s del final [OBS min_034].
2. ¿Lo raparán? Se firma a 0:38 ("ya, firmado"). Se resuelve cuando lo logra (33:45–33:57, factura y "se logró") [OBS min_033]. El rapado nunca se muestra porque no hace falta.
3. El contador 30:00:00 → 00:00:00 del HUD. Los marcadores de hora (calendario, "tres horas" a 30:51, "una hora" a 32:29) cierran el plazo [OBS].

## 4. Mapa narrativo (0:30 – final)
La mayoría de TC del desarrollo salen del registro y la transcripción; marco [OBS] los que vi en hojas.

| TC | beat | tipo | recurso de edición usado | hipótesis de retención |
|---|---|---|---|---|
| 0:30–0:40 | el amigo exige que se rape; "ya, firmado" (0:38) | escalada | 4 tomas de <1 s (31–34 s), subtítulos amarillos del tercero | la apuesta con testigo sube lo que está en juego |
| 0:40–0:57 | presenta el primer trabajo (abarrotes) | reenganche | **transición en mosaico de píxeles (0:44,9–46,9) + golpe 0:45,5**; sticker gansito 3D (0:53,5) | nuevo escenario cada ~45 s |
| 0:57–1:00 | reacción B/N glitch | respiro cómico | mismo filtro que 0:11,75 (motivo repetido) | |
| 1:00–2:00 | trabajo en la tienda | escalada ligera | 32 tomas, POV de manos, rótulo de empleo, mandil revelado por partes, música rítmica desde 1:35 [OBS min_001] | minuto más rápido: compensa que hay poco en juego |
| 2:05–3:08 | tareas N1–N3 (contar dulces) | escalada/juego | tarjetas TAREA arriba a la derecha que cambian cada ~20 s, marco REC | mini-objetivos dentro del objetivo |
| 3:21,7 | **cobra $200** | recompensa | **nace el pill de dinero** ($0.00 → +$200), destello blanco | primera prueba de progreso; desde aquí el pill está siempre a la vista |
| 3:42–4:30 | explica su "sistema" de vender autos por comisión | giro (estrategia) | rótulos TAQUERO/PANADERO/VENDEDOR (4:00–4:07), tarjetas de autos y casas | contesta la curiosidad del "cómo" de 0:05 |
| 4:31 | precio de la moto **$90,000** | escalada | texto verde neón + billetes + blob (G11) | fija la meta en números |
| 4:37–5:30 | memes; citas canceladas (Ford van, Honda) | obstáculo | fotos de stock entre destellos blancos (5:11–5:20), barras de cine (5:24–5:29) [OBS min_005] | la mala suerte temprana da tensión |
| 5:39–7:55 | apuesta de fútbol con jóvenes | respiro/juego | sticker "Juan" (5:45), marcador arriba a la derecha (6:15–7:50), $200 → $400 → $800 | **posible bajón**: es un desvío de la meta; lo salva el marcador |
| 8:36–12:47 | segundo empleo: mesero en taquería | escalada cómica | rótulo SEGUNDO EMPLEO, etiqueta EL PATRON, BOING (9:19), "*SE VA XD*" B/N (9:47), 25 cortes/min a 11:00 [OBS min_011]; propina +$100 → $900 (12:45) | **tramo largo (4 min) por $100**: riesgo de bajón entre 9:50 y 10:59 (6 tomas, mediana 6 s) |
| 13:21–15:50 | muestra una camioneta de noche | giro (la primera venta grande) | marco REC, etiquetas COMPRADOR/A, tomas largas (47,7 s a 13:49), matrícula pixelada, desenfoque que oculta un corte (15:47) | tensión de "¿la compran?" |
| **16:00–16:44** | **le pagan $50,000 de comisión** | **recompensa** | selfie nocturna continua; **+$50,000 MXN con blob verde y billetes justo en "comisión" (16:10,7)**; pill $900 → $50,900; **$39,990 MXN (16:27,4)** como lo que falta; **captura de la transferencia (16:32,4–16:36,9)** [OBS min_016] | pico a mitad del video; el contador hace de prueba |
| 16:45–17:25 | duerme en una banca con frío | respiro | plano general fijo sin efectos; **silencio de 0,74 s a 17:24,3** | vulnerabilidad; hace creíble el sacrificio |
| 18:00–24:00 | tercer empleo: panadería | respiro largo | rótulo LA PAZ / TERCER EMPLEO (18:28,8; vuelve 22:43), recetas, cama de ritmo intermitente | **zona de mayor riesgo de abandono**: 6 min de un trabajo que solo da $300 (24:08), con el objetivo ya en $39,990 |
| 24:08–27:26 | segunda venta de auto (Jetta) | escalada | ritmo 20 cortes/min a 24:00; tomas largas de negociación a 25:15 | vuelve la meta grande |
| 27:26,6 | **venta cerrada: pill $91,100 con confeti** | recompensa / falso final | golpe 27:26,6; moneda dorada que vuela (27:41,8) | el espectador cree que ya ganó |
| 28:00–29:35 | papas para festejar; Kawasaki vs CFMOTO; adelanto de $5,000 (29:17 → $85,970) | respiro + preparación del giro | tomas de 36–58 s, captura web | la calma antes del giro |
| **29:36,5** | **"panas, lamentablemente estamos en problemas"** | **giro** | corte duro de día a noche (golpe 29:35,8/29:36,8); **toma única de 77,6 s**; subtítulos amarillos del comprador al teléfono; **pill baja a $45,970 (30:14)**; plano vacío (30:36–30:47) [OBS min_029/030] | el mejor giro del video: el contador "pierde" $40,000 frente a ti |
| 30:49–31:08 | "tres horas para lograr el reto"; otro cliente cancela (31:00) | escalada | subtítulo editorial amarillo "*decidí apurarme…*" (30:53); **negro + silencio de 1,15 s (31:08)** | doble golpe; reloj explícito |
| 31:09–32:14 | vende otra camioneta (el último intento) | clímax | montaje REC, matrículas pixeladas, el auto que se va con luces traseras (32:00–32:14) [OBS min_032] | |
| 32:15–32:48 | resumen a cámara: papeles, transferencia; **pill $45,970 → $84,900 (32:26–32:27)**; "a una hora" | recompensa + nueva urgencia | golpe 32:28; selfie nocturna | |
| 32:49 | **negro + silencio de 1,10 s** | transición | corte a negro como signo de puntuación | |
| 32:50–33:44 | agencia: factura, garantía, lotería de regalo | resolución | POV contrapicado, subtítulos amarillos del vendedor, cartas de lotería | baja tensión, pero ya está "comprada" |
| 33:45–33:57 | factura con nombre y TOTAL 89,990; "se logró" | cierre (prueba) | insertos de detalle de documento, sin gráficos [OBS min_033] | prueba final de que es real |
| 33:58–34:15 | **revelado cinematográfico de la moto** | cierre/recompensa | luces neón, casco, tablero CFMOTO, **destello blanco (34:10)**, estela de luz, moto completa (34:12), CTA "suscríbete" (34:12) [OBS min_034]; ritmo ≥0,42 desde 33:55 (música probable) [INDIRECTO] | recompensa visual guardada hasta el final |

**Dónde se puede perder la atención** [INF]:
1. **18:00–24:00 (panadería):** 6 min de contenido sin relación con la meta. Lo sostienen el rótulo y el tono, pero no la tensión.
2. **9:50–11:00 (taquería):** un minuto con 6 tomas y mediana de 6 s antes del pico cómico de 11:00.
3. **5:39–7:55 (fútbol):** un desvío, aunque con mini-marcador.

El video lo compensa poniendo sus dos golpes grandes (16:10 y 29:36) justo **después** de esos valles.

## 5. Edición
**Patrones de corte (con ejemplos):**
- **Cortes de salto en la selfie:**
  - 0:12,6 / 0:13,6 [OBS]: varios planos de la misma toma de pared de piedra.
  - 32:15–32:48 [OBS]: selfie nocturna con cambios de encuadre.
- **Cortes escondidos bajo un efecto** (lo más característico):
  - Barrido a 0:15,7 [OBS].
  - Desenfoque a 15:47 [registro].
  - Los dos cortes de 16:10,7 y 16:27,4 coinciden exactamente con los destellos de +$50,000 y $39,990 (`tomas_v2`: 970,70 y 987,35) [OBS min_016]. El salto queda oculto bajo el gráfico de dinero.
- **Reacciones de terceros:** la voz fuera de cuadro va con subtítulo amarillo (0:11,75; 0:28; 11:06–11:35; 29:45–30:35). Casi no hay plano de reacción de otra persona: la reacción se lee en el texto.
- **Reacción B/N glitch** como motivo repetido para "el amigo/él no lo puede creer": 0:11,75–0:12,4; 0:57,8–1:00,5; 9:47–9:50 ("*SE VA XD*").
- **B-roll:**
  - Fotos de stock entre destellos (5:12–5:19) [OBS].
  - Clips meme (4:37–4:42).
  - Capturas de web/banco a la derecha del encuadre (16:32; 28:43).
  - Montaje B/N con cuadrícula en el gancho (0:07,7).
- **Zoom digital vs corte real:** zoom de entrada al plano de 0:04,8 (registro) y posible punch-in a 0:23,25 [PEND]. El gancho de 0:01,5 es un barrido/zoom hacia la moneda que funciona como transición, no es corte.
- **Transiciones:** destello blanco (0:07,75; 3:21,7; 16:10,7; 34:10), mosaico de píxeles (0:44,9), negro con silencio (31:08; 32:49) y latigazo (0:29,4).
- **Plano largo sin cortes como prueba:** 29:36,5–30:54,1 (77,6 s), 28:38 (58,4 s), 13:49 (47,7 s).

**Tomas por rol/encuadre** (resumen; tabla completa en [`tomas.md`](tomas.md); el encuadre está a nivel de escena, ±1 s):
| rol | dónde domina | encuadre típico |
|---|---|---|
| A-cámara (selfie / PMC a cámara) | gancho, confesiones (16:00, 29:36, 32:15) | PMC/PPP en mano, gran angular |
| Diálogo/acción con terceros | trabajos (1:00, 8:36–12:47, 18–24), ventas | POV en mano, cenital de mesa, PM a dos |
| Inserto/pantalla | 0:18,3 iPhone, 16:32 transferencia, 28:43 web, 33:45 factura | POV de detalle |
| B-roll/gráfico completo | 0:01,4–4,8 (3D), 0:07,7–10,9 (HUD), 4:07–4:14 | pantalla completa |
| Cinematográfico | 33:58–34:15 | planos de detalle con luz baja, neón |

## 6. Gráficos
Inventario completo en [`graficos.md`](graficos.md).

**Sistema visual** [OBS]:
- **Subtítulo base:** blanco, sans redondeada gruesa en minúsculas (tipo Poppins/Montserrat Bold), contorno negro fino, abajo al centro, 3–5 palabras, cambio duro con la palabra.
- **Amarillo** = voz de un tercero o comentario editorial entre asteriscos, con etiqueta de hablante en versalitas (EL JEFE, EL PATRON, COMPRADORA…).
- **Cifras grandes:** verde neón itálica extrabold con "MXN" pequeño, glow verde, blob de "salpicadura" y billetes cayendo, siempre **sobre la cara**.
- **Pill de dinero:** verde-amarillo, arriba a la derecha, persistente de 3:21 a 32:48. Es el "marcador" del reto.
- **Rótulos de lugar/tarea:** placa oscura translúcida + icono, arriba a la izquierda (empleos) o arriba a la derecha (TAREA, LA PAZ).
- **Stickers con pop:** foto con marco blanco, mascotas, monedas.
- Paleta: blanco, verde dinero, amarillo y rojo solo para la amenaza (HUD, tela de la moto).

**10 gráficos clave:**
| # | TC | gráfico | sincronía |
|---|---|---|---|
| 1 | 0:01,5–3,0 | EN UNA / MOTO / DEPORTIVA, 3D con billetes | una palabra por palabra hablada; sale con volteo 3D a 2,9 [OBS] |
| 2 | 0:01,8–4,7 | contador TIEMPO 00:00:00 → 30:00:00 dorado + confeti | el contador acaba cuando acaba la frase (4,76) [OBS] |
| 3 | 0:07,7–10,9 | HUD rojo con cuenta atrás + $0.00 sobre montaje B/N | entra con destello en "si no logro"; golpes 7,2/8,1 [OBS/INDIRECTO] |
| 4 | 0:16,4–17,3 | sticker niño pelón | en la palabra "pelón", sale con pixelado [OBS] |
| 5 | 0:18,5–22,6 | tarjeta calendario INICIO DEL RETO | durante el inserto de la hora real; golpe 18,7 [OBS]. La tarjeta pone "AGOSTO" y el teléfono "sept" [PEND: mirar a 10 fps] |
| 6 | 3:21,7– | pill $0.00 → +$200 | con el billete en cámara y "200 pesitos" [registro] |
| 7 | 4:31,1–32,7 | $90,000 MXN (precio de la moto) | sobre los ojos [registro] |
| 8 | 16:10,7–12,5 | +$50,000 MXN; pill → $50,900 a 16:11,6 | en "comisión" + sonrisa; esconde un corte [OBS min_016] |
| 9 | 16:32,4–36,9 | captura "Transferencia exitosa $50,000.00" deslizando desde la derecha | en "les dejo una captura"; sale con "es 100 real" [OBS] |
| 10 | 30:14 / 32:26 | pill que baja $85,970 → $45,970 y sube → $84,900 | baja en la mala noticia; sube con el golpe 32:28 [OBS min_030/032] |

Extras útiles: pill $91,100 con confeti (27:26) + moneda dorada (27:41,8), y el subtítulo editorial "*decidí apurarme para vender el terreno*" (30:53) como **elipsis narrada por texto**.

## 7. Rotoscopía y máscaras
Detalle en [`roto.md`](roto.md). **No hay rotoscopia de persona** [OBS]: ningún texto pasa por detrás de la cabeza; los gráficos de dinero **tapan** la cara (16:10,7; 4:31,1; 16:27,4).

| TC | efecto | delante / detrás | entra / sale | dur | por qué ahí | O/I |
|---|---|---|---|---|---|---|
| 0:01,7–4,7 | escena 3D moto tapada + texto | el texto pasa delante/detrás del pedestal | barrido/zoom / corte duro | 3,0 s | objeto prometido sin revelar | composición 3D [INF] |
| 0:16,4–17,3 | sticker foto | sticker delante de Topete | pop / pixelado | 0,9 s | remate de "pelón" | [OBS] |
| 0:44,9–46,9 | mosaico que gira en espiral desde la figura | mosaico delante | disolución de bloques | 2,0 s | cambio de lugar | parece recorte de la persona hecho partículas [INF] |
| 16:10,7–12,5 / 16:27,4 | blob verde (alfa de salpicadura) detrás del texto | texto y blob delante de la cara | destello / desenfoque | 1–1,8 s | prueba de dinero + tapa un corte | [OBS] |
| 27:41,8–48,4 | moneda dorada con seguimiento suave del cuerpo | moneda delante, subtítulo siempre encima | entra por la izquierda, encoge | 6,6 s | "llegar a la meta" | [registro] |
| 15:34; 31:17; 31:29; 31:55 | pixelado de matrículas con seguimiento | bloque delante | sigue la placa | 2–4 s | censura | [registro] |

## 8. Sonido
Todo [INDIRECTO]; nadie escuchó el audio.
- **Master:** −13,3 LUFS integrado, LRA 8,8, **pico real +2,1 dBFS** (recorte probable) [registro, loudness]. No hay que copiarlo.
- **Golpes sincronizados con imagen:**
  - 0:00,4 (+112 LU): arranque.
  - 0:07,2/0:08,1: HUD.
  - 0:18,7: calendario.
  - 0:45,5: revelación tras el mosaico.
  - 2:05,7: TAREA N1.
  - 9:20,6: salida de BOING.
  - 27:26,6: pill $91,100.
  - 29:35,8/29:36,8: corte día → noche del giro.
  - 32:28,0: pill $84,900.
  - El patrón: **cada cambio del contador y cada giro lleva un golpe**.
- **Música (cama_cambios):**
  - Ritmo ON a 1:35, intermitente en los trabajos (1:55–3:15; 7:50; 21:55; 25:15).
  - OFF/bajo en las negociaciones (8:30; 15:00; 19:05).
  - En la toma del giro, la cama de los huecos **baja de −24 a −34 dBFS (30:05–30:25) y llega a −46 dBFS a 30:50** ("huecos casi en silencio: sin música"). La música se retira mientras llega la mala noticia.
  - Cierre: ritmo 0,42–0,76 de 33:55 a 34:15 (música probable a ~120 BPM), nivel −2,7 dBFS a 34:10, coincide con el destello final.
- **Silencios:**
  - 17:24,3 (0,74 s, pausa en la banca).
  - **31:08,0 (1,15 s) y 32:49,0 (1,10 s): negro + silencio** como separadores de acto antes del último intento y antes de la agencia [OBS hoja min_032 a 32:49 en negro].
- **Ducking:** en el gancho la voz es continua sobre una cama baja (ritmo ≤0,27) [INDIRECTO]; no hay evidencia de ducking marcado.
- **SFX:** whoosh y confeti en 0:01,5–4,7, 16:10,7 y 34:10. No hay pico medible en golpes.tsv [INF].

## 9. Color y contraste
[OBS en las hojas vistas]
- **Día:** look natural, algo sobreexpuesto (0:04,8 entra quemado; la tienda a 1:00 con blancos fuertes). Los muros rojo y piedra del gancho dan un fondo cálido con textura.
- **Noche:** piel cálida contra fondos negro-verdosos (16:00, 29:36, 32:15), sin corrección para "embellecer". El grano y la baja luz refuerzan que es real.
- **Rojo** reservado a la amenaza y al objeto (tela de la moto, HUD 0:07,7). **Verde** = dinero. **Amarillo** = voz de otros y pill. **B/N** = reacción de incredulidad.
- **Contraste de los gráficos:**
  - El blanco con contorno negro grueso se lee incluso sobre el fondo 3D claro (0:02).
  - Las cifras verdes con glow funcionan sobre la noche (16:11) y pierden algo sobre el fondo claro del destello (16:27).
  - El pill tiene contraste bajo (verde-amarillo pálido) pero va siempre en el mismo sitio, así que se encuentra.
- **Tramos que funcionan sin efectos:**
  - **29:36–30:54** (toma fija nocturna; solo el pill cambia). La crudeza es el efecto.
  - **16:45–17:25** (banca, plano general fijo, silencio a 17:24).
  - **33:45–33:57** (factura en detalle: la prueba no necesita gráfico).
  - **11:00–12:00** (taquería: el humor lo cargan los cortes y los subtítulos amarillos, no los gráficos).

## 10. Técnicas transferibles a Pana Topete
1. **Contador persistente como columna del video** → cuando el video tenga una meta numérica (dinero, días, km, intentos) → un pill fijo arriba a la derecha que cambia con golpe y glow en cada avance, y **que también baje** en los reveses (30:14 $85,970 → $45,970; 32:26 → $84,900).
2. **Promesa en 3 objetos en 5 s** → en el gancho de cualquier reto → objeto pequeño en la mano (moneda), objeto meta **tapado** (moto bajo tela) y plazo animado que corre hasta su cifra justo cuando termina la frase (0:00–4,8). Revelar el objeto solo al final (34:12).
3. **Castigo + testigo + prueba de hora** → retos con apuesta → decir el castigo a cámara, cortar a la reacción del amigo en B/N con subtítulo amarillo, y meter el reloj real del teléfono con una tarjeta de inicio/fin (0:11,75; 0:18,3).
4. **Esconder cortes de salto bajo el gráfico de recompensa** → monólogos selfie largos → poner el destello o la cifra justo en el corte para que el salto no se note (16:10,7 y 16:27,4); también vale un barrido (0:15,7).
5. **No cortar en la mala noticia** → cuando algo sale mal de verdad → una sola toma fija y larga, retirar la música hasta el silencio y que el único movimiento sea el contador bajando (29:36–30:54). Después, negro + 1 s de silencio para pasar de acto (31:08, 32:49).
6. **Subtítulo editorial como elipsis** → para saltar logística aburrida → una línea amarilla entre asteriscos sobre un inserto de 2 s ("*decidí apurarme…*", 30:53) en lugar de explicarlo a cámara.
7. **Acelerar en los trabajos, respirar en el dinero** → videos con tramos de "chamba" → 25–32 cortes/min con POV de manos y rótulo de lugar (1:00, 11:00); 6 tomas/min o menos en confesiones y pagos (16:00).
8. **Falso final antes del giro** → en el último tercio → celebrar la meta (confeti 27:26) y a los ~2 min romperla (29:36). Es la estructura más fuerte del video. No hay que estirar el valle intermedio como en 18:00–24:00.

## 11. Pendiente / dudas
- **Recuento de tomas:** 377 (registro) vs 378–382 (mi lectura). Dudas:
  - Si los insertos con destello de 5:11–5:20 cuentan como tomas.
  - El corte no detectado a 0:10,9.
  - El posible punch-in de 0:23,25.
  - Los FP de 3:26, 3:34, 15:22 y 15:49, que no vi [PEND].
- **¿T359 (77,6 s) es de verdad una sola toma?** A 30:13 → 30:14 cambia la orientación de la cabeza y el fondo, y coincide con la bajada del pill. Hay que mirarlo a 10 fps [PEND].
- **Calendario de 0:18,5:** el icono parece decir AGOSTO y el teléfono "sept 23" [PEND, mirar en extra/g05].
- **Aritmética del pill:** $84,900 a 32:27 frente a la factura de $89,990 (33:49) y el adelanto de $5,000 (29:17) [INF: probablemente $84,900 + $5,000 ≈ total; sin confirmar].
- **Tramos no vistos por mí:** 2:00–5:00, 6:00–11:00, 12:00–16:00, 17:00–29:00 y 31:00–32:00 dependen del registro (±1 s).
- **Música, whoosh y ducking:** sin escucha; todo es indirecto.
- El pico de +2,1 dBFS puede ser un artefacto de la copia local [PEND].


---
# Video 04_rVdb_e2Ew00

## ficha

# Ficha 04_rVdb_e2Ew00 — "Pase La Noche En Los Juegos de Mcdonalds Sin Que Nadie Supiera"

## 1. Encabezado

- **Enlace**: https://www.youtube.com/watch?v=rVdb_e2Ew00 · **Duración**: 17:37 (1057,44 s) · **Publicado**: 2026-09-24
- **Fuente**: copia local 720p (1274x720, 24 fps), audio AAC 44,1 kHz.
- **Cobertura real (lo que vi yo)**: las 4 hojas `gancho_1-4` (0:00-0:30 a 4 fps) y las hojas `min_001`, `min_005`, `min_010`, `min_014`, `min_016` y `min_017` (1 fps). El resto (min_000, 002-004, 006-009, 011-013, 015) **no lo vi yo**: lo que digo de esos minutos viene del registro (`tomas.md`, `graficos.md`, `roto.md`, `sonido.md`), de `voz.tsv` y de `metricas.json`, y lo marco como [OBS-registro] o [INF]. Nadie escuchó el audio: todo lo sonoro sale de nivel, espectro, golpes y transcripción.
- **Personajes (corrección al registro)**: el registro llama "Dani" al amigo de gafas y sudadera "Essentials" que hace de vigía. Por lo que se dice en voz, "Daniel" es el **protagonista** que se mete a los juegos: meme "EL DANIEL NO LO GRABO" 1:42.75; el amigo dice que esperan "que Daniel… ya está ahí arriba" 10:51-10:54 [OBS en min_010]. Aquí uso **PROT** (protagonista en los juegos), **AMI** (amigo vigía, de gafas) y **PRES** (el narrador en el estudio de espuma turquesa). PRES y PROT parecen ser la misma persona narrando después de los hechos (pelo, rasgos: gancho 0:12 frente a 5:00 y 16:00) [INF].

## 2. Números

**Tomas reales: 161** (margen aproximado 158-169). Mediana 4,1 s, media 6,6 s.
- Cómo sale: `tomas_v2.csv` tiene 149 filas (148 cortes). Quité 4 falsos positivos: el arranque a 0:00.20, que es un zoom-blur del mismo plano, y tres cambios de luz o reencuadre sin corte, a 8:43.20, 11:00.40 y 14:52.80. Añadí 16 cortes ocultos del registro (1.15, 2.45, 35.40, 54.25, 59.70, 7:07.4, 8:00.8, 8:19.5, 8:21.15, 8:22.3, 10:10.95, 13:20.7, 13:49.9, 13:55.7, 15:44.0, 16:47.6). Resultado: 148 − 4 + 16 = 160 cortes, o sea 161 tomas. `metricas.json → tomas_total` da 142 porque parte de `tomas.csv` (umbral 0,30), que no ve los cortes graduales; `v2_graduales` da 149 sin depurar.
- **Margen hacia arriba** (+1 a +8): micro jump-cuts con reencuadre de ~5 % en el bloque Revolut (3:32.25, 3:35.75, 3:38.17, 3:38.46), que el registro trata como zoom; un plano breve de un vaso sobre la madera hacia 5:32.0, entre el two-shot y la tarjeta negra, que vi en min_005 y que **no está en la tabla** [OBS]; un posible whip-pan a 9:09.7; los barridos de 17:07-17:16; el reencuadre de 14:50, más cerrado y más bajo en min_014 (punch-in o corte, sin resolver). Además, ~170 candidatos de 6:04-17:00 no se verificaron uno a uno.
- **Margen hacia abajo** (−1 a −3): algunos [AÑADIDO] de las zonas oscuras (8:19.5, 8:21.15) se sacaron de miniaturas de noche y podrían ser movimiento.

| Tramo | Cortes | Cortes/min | Mediana toma |
|---|---|---|---|
| Gancho 0-30 s | 12 | **24** | 2,75 s |
| 30-60 s | 6 | 12 | 3,4 s |
| Desarrollo 1:00-15:37 | 135 | 9,2 | 4,1 s |
| Cierre (últimos 2 min) | 7 | **3,5** | 14,6 s |

(`v2_graduales` sin corregir: 22 / 6 / 8,8 / 2,5 cortes/min.)

**3 minutos más rápidos** (corregido; `por_minuto` v2 coincide):
1. **Min 2 (2:00-3:00), 21 cortes**: memes de reacción de 1,3-1,6 s ("TUS TÍOS" 2:04.29, mono 2:01.00), ticket de $298 a 2:08.5, PRES en estudio con jump y punch-in (2:38.12, 2:39.75), flash naranja a 2:40.3, la hamburguesa y dos memes más (2:47.08, 2:52.79) [OBS-registro].
2. **Min 4 (4:00-5:00), 20 cortes**: final del patrocinio de Revolut: two-shot alternado con tarjetas cada 1-4 s (4:05.08, 4:11.75, 4:14.92), QR de 4:26.0 a 4:34.0, y vuelta al local a 4:35.75 [OBS-registro].
3. **Min 0 y min 3, 18 cortes cada uno**: el gancho y el inicio del patrocinio (3:00-3:11 con jump cuts cada 1-2 s, logo a 3:11.65).

**3 más lentos**:
1. **Min 15 (15:00-16:00), 2 cortes** (v2 da 1): la llamada de AMI sigue en una sola toma hasta 15:29.46. Es **la toma más larga del video: 14:21.67-15:29.46 (67,8 s)**, y le siguen PROT riendo y PRES en estudio 25,7 s (15:44-16:09).
2. **Min 11 (11:00-12:00), 3 cortes**: AMI en la barra (11:00-11:20) y la captura vertical del Live de TikTok, 26,1 s estática (11:20.17-11:46.25).
3. **Min 9, 12, 14 y 16, 4 cortes cada uno**: AMI esperando o hablando por teléfono, con tomas de 15-21 s (9:04-10:00, 12:11-13:14) y el POV de la salida (16:24-17:17, con tomas de 22,8 y 29,8 s).

**Cuándo acelera y cuándo respira.** Corta rápido donde **no hay tensión propia**: la presentación y el contexto (0-1:00), la comedia de mesa con memes (1:22-2:55) y, sobre todo, el **patrocinio** (2:55-4:35, ~19 cortes/min), donde el ritmo sostiene un contenido que el público no eligió. En cuanto PROT entra a los juegos (5:42) el ritmo **cae a 3-8 cortes/min y no vuelve a subir**: la tensión de "que no lo descubran" la sostiene la toma larga en tiempo real (llamada de 67,8 s, POV de salida de 29,8 s). Es coherente con el formato encubierto, porque cortar mucho rompería la sensación de "esto está pasando ahora". El problema es que el ritmo se desploma justo en la segunda mitad.

## 3. Primeros 30 s segundo a segundo

Las imágenes y los textos los vi en `gancho_1-4`; los tiempos de voz vienen de `voz.tsv`; el sonido es [INDIRECTO].

| s | imagen | texto/gráfico | sonido | función |
|---|---|---|---|---|
| 0 | arranque con zoom-blur sobre la cara de PROT; a 0.25 ya está nítido: PROT en exterior nocturno, micro de solapa en la mano | sin subtítulos (no hay hasta 4.08) | empieza la voz "En este video vamos a pasar la noche…" (0-4.14) | promesa |
| 1 | a 1.15, slice/glitch rojo, a selfie bajo un tobogán con luz magenta | — | voz sigue | promesa + prueba (ya está dentro) |
| 2 | a 2.45, slice al interior de los juegos (verde/amarillo); a 2.5 entra un círculo con la cara de PROT y borde blanco, más una flecha roja hecha a mano | círculo y flecha | voz | promesa (señala el lugar) |
| 3 | mismo plano | "DE UN" a 3.2; "McDONALDS" amarillo con contorno negro, pop a 3.35-3.9, en sincronía con "McDonald's" @3.50 | voz | promesa (lugar = título) |
| 4 | a 4.08, corte seco: PROT asomado al túnel circular, mano en la boca | arrancan los subtítulos blancos: "un señor" | voz | curiosidad (conflicto) |
| 5 | mismo; la luz pasa de verde a ámbar | "no se veía muy feliz / de que estuviéramos aquí" | voz | curiosidad (amenaza) |
| 6 | a 6.25, whip a selfie dentro del tobogán rojo, movido | "ahí está el empleado" | susurro (por la transcripción) | prueba del riesgo |
| 7 | selfie en el tobogán rojo | "ahí está el empleado" | voz | tensión |
| 8 | idem | "estamos jo**" (censura con asteriscos) | voz | tensión |
| 9 | a 9.17, corte seco a cenital/POV: suelo de goma verde, tobogán turquesa, vaso rojo | "retírense, por favor" en **amarillo** (habla otra persona) | voz del empleado; golpe de nivel +8,8 LU a 9.6 | **curiosidad abierta** (¿los echan?) |
| 10 | mismo POV | "hay otro joven" (amarillo) | voz del empleado | curiosidad |
| 11 | mismo POV | "todavía, allá arriba?" (amarillo) | voz | curiosidad |
| 12 | a 12.04, corte seco: PROT en exterior, sonríe con las manos juntas | "así que vamos a entrar…" | voz | vuelve al inicio (marco) |
| 13 | mismo plano | "…para que les cuente mi plan" | voz | curiosidad (el plan) |
| 14 | a 14.75, fundido a negro | "ah un Rappi" sobre negro | voz | transición |
| 15 | B/N tipo visión nocturna con viñeta (~45 % del cuadro): PROT de espaldas caminando | "se me quedó viendo raro" | voz | ambiente de infiltración |
| 16 | mismo; se ve el letrero del local al fondo | idem | voz | infiltración |
| 17 | mismo | "esperemos no le diga a nadie" | voz | tensión |
| 18 | a 18.08, corte seco: selfie contrapicado, techo naranja | "ok, panas" | voz | prueba (entra) |
| 19 | mismo | "ya estamos entrando al lugar" | voz | prueba |
| 20 | mismo | "grabando lo más disimulado posible" | cama alta sin ritmo 20-30 s (huecos −15,7/−11,8 dBFS) [INDIRECTO] | promesa de formato (encubierto) |
| 21 | la mano barre la lente (21.5-22.1) | idem | voz | movimiento |
| 22 | a 22.25, corte: cara desde abajo, luces de techo | — | "buena gana" | ritmo |
| 23 | flare fuerte | — | — | ritmo |
| 24 | a 24.29, corte: PROT sube una escalera, contrapicado | "que será que será" | voz | ritmo |
| 25 | mismo | "que pedimos caballeros" | voz | ritmo |
| 26 | mismo; sonríe | idem | voz | — |
| 27 | se acerca a la lente (27.3-28.5) | "algo barato para iniciar" | voz | remate |
| 28 | a 28.50, whip borroso a PRES en estudio (espuma turquesa y panel azul), riendo | — | — | cambia la línea temporal (narrador) |
| 29 | a 29.75, corte a captura de YouTube del video de Andy a pantalla completa; zoom-out a tarjeta 29.9-30.6 | título de la captura | "Andy, un gran youtuber" @30.0 | crédito / contexto |

- **Qué promete** (0:00-0:04.08): una noche entera escondido en los juegos de **un McDonald's**, con texto amarillo gigante y flecha. El "sin que nadie supiera" del título lo refuerzan el susurro (6-9 s) y el "lo más disimulado posible" (20 s).
- **Cuándo lo demuestra**: en el gancho ya hay selfies dentro de los toboganes (1.15, 6.25). La entrada real "a escondidas" ocurre **a 5:32.55-5:45** ("panas, estamos dentro" a 5:42), y el primer reloj, "08:25pm", aparece a 5:48.2 [OBS min_005].
- **Promesa rota a medias**: a 1:04-1:16 explica que no lo hicieron en McDonald's sino en un Carl's Jr. La tarjeta "CARLS JR" ya lo adelanta a 0:54.25, y un PIP de los juegos de McDonald's (1:08.45-1:12.65) justifica el cambio [OBS min_001]. A 15:35 admite que el local "ni siquiera es 24 horas" (voz @935.3), y el último reloj dice "12:10am" (10:51.4). La "noche" termina hacia la medianoche [OBS reloj; INF sobre la duración real]. **Hipótesis de retención**: el título y el gráfico de 0:03 prometen algo que el video corrige dos veces; puede costar confianza o comentarios negativos, aunque el giro de 1:04 está bien explicado y llega pronto.
- **Curiosidad que deja abierta**: "retírense, por favor" (0:09.17-0:12.04). **Se cierra a 17:00.3**, con el mismo clip reutilizado: idéntico encuadre y subtítulos "retírense, por favor / hay otro joven / todavía, allá arriba?" [OBS min_017 frente a gancho_2]. Es un **flash-forward del desenlace** que tarda 16:50 en pagarse. La segunda curiosidad, "mi plan" (0:13), se resuelve a 4:45-5:30 (AMI de vigía, avisos por WhatsApp, distraer al mesero).

## 4. Mapa narrativo

| TC | beat | tipo | recurso de edición usado | hipótesis de retención |
|---|---|---|---|---|
| 0:28.58-0:41.4 | PRES en estudio cita a Andy como inspiración; remate "eso sonó raro" | respiro / contexto | whip al estudio; captura de YouTube con halo azul y zoom-out (29.75-35.40); slide vertical a 35.2; jump a **B/N** con punch-in a 0:39.83 para el remate | crédito breve; el jump a B/N convierte una frase en chiste |
| 0:41.4-0:59.7 | pide el vaso de refresco de $55; suben al 2.º piso | reenganche | contrapicado fijo desde el mostrador (10,4 s); tarjeta de foto "CARLS JR" con disolvencia (54.25) | la tarjeta adelanta el giro antes de que se diga |
| 1:04.2-1:22.5 | **no es McDonald's**: los juegos de McDonald's son chicos y se ven desde la caja | **giro** | PIP inferior derecho con foto de los juegos (1:08.45, entra desde abajo con desenfoque); caja de texto tipo cita (1:16.5-1:22.5) [OBS min_001] | justificación rápida; el PIP evita cortar a pantalla completa |
| 1:22.5-2:15 | problemas: hay niños, lo reconocen los del local | escalada cómica | memes de 1-1,6 s sobre fondo blanco (1:29.33 ojos desorbitados, 1:34.21 policía) en sincronía con la palabra clave; meme-clip con su propio audio, 7,4 s (1:42.75) | ritmo alto; el meme largo con diálogo es el más arriesgado |
| 2:15-2:55 | PRES comenta; hamburguesa en la barra | respiro | flash naranja como transición (2:40.3); memes de 0,8-1,2 s (2:47.08, 2:52.79) | sostiene sin avanzar la trama |
| 2:55.5-4:35.7 | **patrocinio de Revolut** (1:40) | pausa comercial | cambio de locación (cocina blanca), jump cuts de 1-4 s, tarjetas blancas de producto, texto legal permanente, QR (4:26-4:34) | **zona de riesgo nº 1**: llega antes de que empiece la misión; el ritmo alto (20 cortes/min) intenta compensarlo. Se enlaza con la historia vía "pagar cada quien" (3:02) |
| 4:35.7-5:32.5 | el plan: AMI vigía; "los dos problemas: que suba el mesero o que los niños…" (5:15) | escalada (se fijan las reglas) | two-shot con luces RGB, PRES intercalado (4:52, 5:00-5:09 con punch-in a 5:05.12), flash naranja a 5:09.2 [OBS min_005] | deja claras las reglas del juego |
| 5:32.55-5:42.4 | **tarjeta negra "CÁMARA PAGADA"** de 9,85 s; los subtítulos siguen ("tardaste, no?", "sí, güey", y en amarillo "va a entrar al baño") | giro / elipsis | pantalla negra con texto blanco centrado, sin animación; golpe +8 LU a 5:33.7 | oculta el momento de colarse y lo deja al oído. Probablemente sea "cámara **apagada**" con errata [INF] |
| 5:42.4-5:55.2 | "panas, estamos dentro"; reloj **08:25pm** | **recompensa** | POV del tobogán verde; reloj tecleado letra a letra (5:48.2-5:49.0) que cruza el corte de 5:50.92 [OBS min_005] | primer pago de la promesa |
| 6:04-7:38 | AMI fuera; empleado limpiando (6:49); reloj 09:30pm (6:49.5) | espera / escalada lenta | tomas de 10-23 s, subtítulos amarillos para AMI, inserto de manos (6:08) [OBS-registro] | **zona de riesgo nº 2**: 6-7 cortes/min y poca acción visible |
| 7:40.8-8:30 | reloj 10:45pm; falsa alarma ("no era nada", golpe +13,4 LU a 7:54.6); "oh no, panas"; **negro con audio** 8:22-8:29 ("ahí viene alguien") | reenganche / suspenso | pantalla negra con subtítulo; PRES en estudio como alivio (8:29.8) | el negro hace imaginar al espectador |
| 8:30-10:17 | "están buscando" (9:16); la señora de limpieza sube las sillas (10:01) | escalada | tomas largas de AMI (15-21 s) [OBS min_010 10:00-10:17] | la tensión está en lo que se dice, no en la imagen |
| 10:17-10:44 | recorrido POV: "túnelcito, avioncito, la casa"; reloj **11:30pm** (10:37.7) | respiro / recompensa | POV rápido por los toboganes de colores; reloj sobre la ventana nocturna [OBS min_010] | enseña el espacio prometido |
| 10:41-10:59 | PROT: "esto no es tan fácil"; AMI se agarra la cabeza; meme "vete alv" (10:49.08); reloj **12:10am** (10:51.4) | reenganche | golpes de +15/+16 LU (10:45.8, 10:53.5, 10:56.9); meme de 1 s [OBS min_010] | pico de emoción a mitad del video |
| 11:00-11:46 | AMI hace un Live de TikTok; captura vertical de 26 s | respiro | captura estática con fondo desenfocado a los lados | **zona de riesgo nº 3**: chiste interno y largo |
| 11:51-13:59 | piden comida por teléfono ("creo que sí me trajeron algo" 13:17; "esperaba algo más sabroso" 13:45) | mini-recompensa | tomas de 14-20 s; POV en la oscuridad; vaso rojo como objeto recurrente | baja energía; sostiene el humor de PROT |
| 14:08-15:29.5 | llamada de AMI: "están subiendo personas" (14:50), "mejor te bajes", "que me corra" (14:57) | escalada | **una sola toma fija de 67,8 s**, con un reencuadre a ~14:50 [OBS min_014] | arriesgado por duración; funciona si importa la llamada |
| 15:29.5-16:09.7 | PRES confiesa: no es 24 h, "nos acusaron", lo tomaron por una persona que vivía ahí (15:53-16:06) | **giro** | PRES en estudio, 25,7 s sin cortes, riendo [OBS min_016 16:00-16:09] | se adelanta el desenlace con humor |
| 16:09.7-17:17 | el empleado los encuentra: "área exclusiva para niños", excusas (calcetín, cátsup); "retírense, por favor" (17:00.3) | **clímax / cierre del gancho** | flash de transición (16:09.67); POV de pies; **negro casi total 16:26-16:33** con subtítulos amarillos; whip a 16:47; reutiliza el clip del gancho [OBS min_016/017] | paga el gancho; la imagen pobre la compensan el audio y los subtítulos |
| 17:17-17:27.6 | PRES: moraleja ("jamás hagan esto si ya están grandes") y gracias | cierre | estudio, 10,2 s | cierre corto |
| 17:27.6-17:37 | pantalla final de cartón con círculo "Suscríbete" y rectángulo rojo | cierre | texto "no importa cuánto tiempo nos tome, lo lograremos" [OBS min_017] | estándar |

**Dónde puede perderse la atención** (hipótesis): (1) el patrocinio de 2:55 a 4:35, antes de que empiece la misión; (2) la espera de 6:04-7:38 con pocos cortes; (3) el Live de TikTok (11:20-11:46) y el pedido de comida (11:51-13:59); (4) la llamada de 67,8 s (14:21-15:29). Los relojes (5:48, 6:49, 7:40, 10:37, 10:51) funcionan como **capítulos de progreso** para reenganchar, pero se concentran antes de 10:55 y desaparecen en el último tercio, justo donde más falta harían.

## 5. Edición

- **Doble línea temporal**: lo vivido en el sitio (selfie, POV, two-shot) más PRES en estudio como narrador o reacción (0:28.58, 2:15.96, 2:22-2:39, 4:52, 5:00-5:09, 6:36, 7:48, 8:29.8, 8:39.9, 15:44-16:09, 17:17). PRES entra siempre con un corte seco o un whip y casi siempre para **reírse o explicar lo que la cámara oculta no pudo grabar**.
- **Jump cut más punch-in digital** en estudio y en el patrocinio: 0:39.83 (además a B/N), 2:39.75, 4:00.21, 5:05.12; micro jump-cuts con reencuadre de ~5 % en 3:32-3:38.
- **Memes de reacción** de 0,8-1,6 s, a pantalla completa sobre fondo blanco, en la palabra exacta: 1:29.33, 1:34.21, 2:01.00, 2:04.29, 2:47.08, 2:52.79, 4:51.12, 10:49.08. Solo uno largo con audio propio: 1:42.75 (7,4 s).
- **Transiciones** (casi todo es corte seco): glitch/slice (1.15, 2.45), whip (6.25, 28.5, 2:15.96, 16:47), fundido a negro (14.75), slide vertical (35.2), disolvencia (54.2), wipe (59.5) y **flash naranja/blanco** como firma (2:40.3, 5:09.1, 12:44.1, 16:09.67). Las transiciones vistosas se concentran en el primer minuto.
- **Negro con audio y subtítulo** como recurso de suspenso: 5:32.55-5:42.4 (tarjeta), 8:22-8:29, 16:26-16:33.
- **Reutilización del clip del desenlace** en el gancho (0:09.17 = 17:00).
- **Variedad que cae**: las tomas de más de 20 s se concentran después de 7:00 (7:15, 9:19, 11:20, 11:51, 14:21, 16:24, 16:47).

| Rol | Tomas | Tiempo aprox. |
|---|---|---|
| A-cámara (PROT/AMI/PRES/patrocinio) | 68 | ~8:00 |
| B-roll / POV | 35 | ~3:30 |
| Acción (selfie en movimiento, comer, entrar) | 25 | ~2:40 |
| Reacción | 11 | ~0:30 |
| Gráfico a pantalla completa (Andy, Carl's Jr, Revolut, tarjeta negra, pantalla final) | 10 | ~0:55 |
| Meme / clip | 9 | ~0:17 |
| Inserto (ticket, captura de TikTok) | 3 | ~0:40 |
| **Total** | **161** | 17:37 |

(Conteo por la última columna de `tomas.md`, sin FP. Tabla completa en [tomas.md](tomas.md).)

## 6. Gráficos

**Sistema visual** (detalle en [graficos.md](graficos.md)):
- **Jerarquía**: (1) título del gancho "McDONALDS" amarillo extra-bold con contorno negro y sombra (0:03.35); (2) relojes blancos centrados, sans geométrica extra-bold, tecleados letra a letra; (3) tarjetas a pantalla completa (Andy, CARLS JR, CÁMARA PAGADA); (4) subtítulos.
- **Subtítulos**: abajo, a ~85-90 % del alto, pequeños (~4 % del alto), sans bold blanca con contorno negro. En **amarillo cuando habla otra persona** (empleado, AMI); censura con asteriscos [OBS gancho_2, min_005, min_016]. **Corrección al registro**: sobre la tarjeta "CÁMARA PAGADA" **sí hay subtítulos** ("tardaste, no?" 5:35, "sí, güey" 5:36, "va a entrar al baño" en amarillo 5:37-5:38) [OBS min_005].
- **Color**: amarillo y rojo reservados para la promesa (gancho) y la pantalla final; el resto en blanco. Los gráficos del patrocinio usan la estética de la marca (blanco/negro, tipografía fina) y se distinguen del resto a propósito.

**10 gráficos clave**:
1. 0:02.50-0:04.08: círculo con la cara y borde blanco, más flecha roja a mano, entra con el slice de 2.45.
2. 0:03.35-0:04.08: "McDONALDS" con pop de escala, **clavado a "McDonald's" @3.50**; sale por corte seco.
3. 0:29.75-0:35.40: captura de YouTube de Andy con halo azul y zoom-out, en la palabra "Andy" @30.0.
4. 0:54.25-0:59.70: tarjeta "CARLS JR" con disolvencia, **antes** de decirlo en voz (giro visual adelantado).
5. 1:08.45-1:12.65: PIP de los juegos de McDonald's, 0,65 s después de la palabra "McDonald's".
6. 3:11.65-4:35.75: texto legal permanente y logo de Revolut con blur-in 0,2 s antes de la palabra.
7. 4:26.0-4:34.0: QR arriba a la izquierda, en sincronía con "link… descarga Revolut".
8. 5:32.55-5:42.4: "CÁMARA PAGADA", entrada en seco con golpe +8 LU a 5:33.7.
9. Relojes tecleados (5:48.2, 6:49.5, 7:40.8, 10:37.7, 10:51.4): entran sobre un plano de espacio, con fundido de 0,5-0,7 s. El de 5:48 cruza un corte (5:50.92) y une dos planos; el de 10:37.7 cae justo en "las 11:30" @637.9.
10. 17:27.55: pantalla final de cartón con "lo lograremos" en rojo.

## 7. Rotoscopía y máscaras

Confirmo el registro ([roto.md](roto.md)): **no hay recorte de persona por delante de texto**. Todo es geométrico:
- 0:02.50-0:04.08: **máscara circular** con la cara de PROT (probablemente del clip de 1.15-2.45 [INF]). Delante: círculo y flecha; detrás: el interior de los juegos. Entra con el slice, sale por corte. Su función es poner cara a "un McDonald's" en 1,6 s [OBS gancho_1].
- 0:03.35: "McDONALDS" **delante** del poste rojo, sin máscara que lo deje pasar por delante [OBS gancho_1].
- 0:14.79-0:18.08: **viñeta ovalada con pluma** más B/N; la imagen queda al ~45 % del cuadro sobre negro, con fundido desde negro. Imita "visión nocturna / cámara oculta" justo en el paseo de entrada [OBS gancho_3].
- 0:29.75-0:35.40 y 0:54.25-0:59.70: tarjetas con esquinas redondeadas y fondo desenfocado o rejilla.
- 1:08.45-1:12.65: PIP con esquinas redondeadas [OBS min_001].
- 11:20.17-11:46.25: captura vertical con copia desenfocada a los lados.
- Memes sobre blanco (1:29, 1:34, 2:47): recorte inferido, no verificable.

## 8. Sonido

**Medido** (`loudness_resumen.txt`): I −13,4 LUFS, **LRA 2,6 LU, pico −4,2 dBFS**. El loudness corto va de −14,8 (p10) a −12,2 (p95) LUFS: apenas 2,6 dB entre las partes bajas y las altas. Los videos 01-03 y 05-08 tienen LRA de 7,9 a 11,1, un p10 en torno a −19/−20 y picos de **+1 a +3,2 dBFS** (sobre 0: sobremodulación o true-peak que recorta al decodificar). El único parecido es el 10_kD4IfloaGi4 (LRA 3,6, pico −3,6), probablemente con la misma cadena de procesado [INF].

**Qué implica** [INF]:
1. **Compresión o nivelado fuerte de toda la mezcla** (o un nivelador automático de voz) con un limitador de techo conservador. Susurros dentro del tobogán (0:06-0:09) y gritos (10:45, 15:11) suenan casi al mismo nivel. Para un formato de **cámara oculta con susurros** es una ventaja: todo se entiende sin subir el volumen.
2. **Precio**: no hay contraste dinámico. `silencios.txt` está vacío (ningún silencio de 0,4 s o más) y no hay caídas para que un remate respire. **El suspenso lo hace la imagen** (negros a 5:32, 8:22 y 16:26; relojes), no el sonido.
3. **Técnicamente más limpio** que los otros: sin picos sobre 0 dBFS, no hay distorsión al decodificar. YouTube lo bajará ~0,6 dB hacia −14 LUFS; en los otros la normalización baja más y los picos ya llegan recortados.
4. **La evidencia indirecta pierde fiabilidad**. Con la compresión, el ruido y el ambiente de los huecos suben a −10/−20 dBFS, así que las 78 ventanas de "cama alta sin ritmo" de `cama.tsv` **pueden ser ambiente del local levantado por el compresor, no música**. Solo hay **una** ventana con ritmo probable (14:05, ~120 bpm, score 0,38, durante el barrido de 14:04.6). De forma parecida, los 64 golpes de +8 LU son sobre todo arranques de frase tras micro-pausas, no SFX.

**Línea de sonido** [INDIRECTO]:
- 0:00-0:30: voz casi continua; empleado en amarillo a 0:09.4 con golpe +8,8 LU.
- 1:43: el meme trae su propio diálogo ("¿tú eres…?", según la transcripción).
- 5:33.7-5:42: golpe +8 LU sobre la tarjeta negra; graves sostenidos a 5:40-5:50 (`espectro_01`); voces de fondo poco claras ("Agri, Rupet…" es un error de Whisper).
- 5:50/5:55: `cama_cambios` marca un ritmo justo cuando termina el reloj 08:25pm (posible música de capítulo) [PEND].
- 7:54.6 (+13,4), 10:45.8 (+16,2), 10:53.5 (+15,1), 10:56.9 (+16,2) y 15:11.6 (+16,2): gritos o reacciones de los tramos de pánico; coinciden con el reloj 12:10am y con la llamada, **no con cortes**.
- Golpes que sí caen en un corte (±0,5 s): 7:15.08, 12:11.71, 13:20.7.
- 17:15/17:20: cambio a ritmo con PRES; 17:25-17:37: música de pantalla final probable (líneas tonales a 2-4 kHz en `espectro_03`).
- **Ducking**: no se puede medir con LRA 2,6; todo está aplanado [PEND].

## 9. Color y contraste

- **Look**: no hay gradación unificada; manda la **luz RGB real** del local (magenta, verde, naranja, azul), que cambia dentro de las tomas (5:09-5:31, 14:08-14:22 [OBS min_005/min_014]). Saturación alta, negros profundos y mucho ruido en los POV oscuros (10:18-10:20, 16:25-16:33).
- **Estudio de PRES**: frío y fijo (espuma turquesa y panel azul), muy reconocible. Es un **ancla de color**: cada vez que aparece, el espectador sabe que es "después".
- **Blanco y rojo**: el blanco es el fondo de los memes y de las tarjetas del patrocinio (rompen la oscuridad, efecto "flash"); el rojo, la flecha del gancho y la pantalla final. El amarillo marca promesa y voz ajena.
- **Contraste de gráficos**: relojes blancos con sombra ligera sobre el tobogán turquesa (5:48) o sobre la ventana de noche (10:38): se leen bien por tamaño (~11 % del alto). Los subtítulos pequeños con contorno funcionan incluso sobre negro.
- **Tramos que funcionan sin efectos**:
  - 5:09-5:31: two-shot de la barra donde la luz cambiante da movimiento sin cortar.
  - 14:08-15:29: la llamada de AMI. La tensión está en el texto y la cara; la luz RGB del fondo evita que se vea estática.
  - 15:44-16:09: PRES riendo en una sola toma de 25,7 s; la confesión funciona por actuación.
  - 16:47-17:07: POV de pies; lo sostienen el diálogo con el empleado y el reconocimiento del clip del gancho.

## 10. Técnicas transferibles a Pana Topete

- **Flash-forward del desenlace en el gancho** → en cualquier reto o aventura con riesgo de "que nos descubran o nos echen" → corta 3 s del momento de conflicto real (la frase de la otra persona, con subtítulo de otro color) y ponlo hacia el segundo 9. Págalo al final con **el mismo clip** para que el espectador lo reconozca (0:09.17 = 17:00).
- **Narrador en estudio como segunda línea temporal** → cuando lo grabado en el sitio no alcanza o no se pudo grabar → graba después a cámara fija, con fondo de color reconocible, y úsalo en planos cortos para reírte o aclarar (5:00-5:09, 15:44-16:09). Así puedes saltar huecos sin explicarlos con imagen.
- **Relojes como capítulos de progreso** → en retos de "X horas" o "toda la noche" → hora tecleada letra a letra, blanca, centrada, sobre un plano de espacio, durante 3-7 s (5:48.2, 6:49.5, 7:40.8). **Repártelos hasta el final**: aquí se acaban a 10:51 y el último tercio se queda sin marcador.
- **Negro con audio y subtítulo** → cuando no puedes o no debes enseñar lo que pasa (cámara escondida, permisos) → pantalla negra de 7-10 s con diálogo subtitulado, y una tarjeta seca si quieres remarcarlo (5:32.55, 8:22, 16:26). Revisa la ortografía de la tarjeta ("CÁMARA PAGADA" probablemente quería decir "apagada").
- **Subtítulo de color por persona** → en conversaciones con terceros o audio de cámara oculta → blanco para ti y amarillo para los demás. Con mezcla comprimida se entiende quién habla aunque no se vea (0:09.4, 16:32).
- **Nivelado fuerte solo donde hay susurros** → en tramos de cámara oculta o voz baja, comprime o nivela la voz (LRA ~3-5) para que se entienda. En los videos con remates, guarda dinámica (pausas y caídas) y apunta a −14 LUFS con pico real ≤ −1 dBTP: ni los picos sobre 0 dBFS del resto del corpus ni la mezcla plana de este.
- **Ritmo alto para el patrocinio, ritmo bajo para la tensión real** → ante un patrocinio dentro de un video narrativo → jump cuts cada 1-4 s, tarjetas de producto y QR en la palabra "link" (2:55-4:35). Mejor colócalo **después** de pagar la primera recompensa (aquí entra antes de "estamos dentro", 5:42).
- **Giro adelantado por gráfico** → cuando el lugar o el plan cambian respecto al título → enseña antes la tarjeta del lugar real (0:54.25) y justifícalo con un PIP de 4 s (1:08.45). Así el giro se lee como información, no como trampa.

## 11. Pendiente / dudas

- [PEND] Plano breve del vaso sobre la madera hacia 5:31.5-5:32.5 (visto en min_005 a 5:32.0): no está en `tomas.md`. Verificar a 10 fps y sumarlo (162).
- [PEND] 14:50: reencuadre más cerrado dentro de la llamada. ¿Punch-in digital o corte? Afecta a la toma "más larga" (67,8 s, o 28,9 s + 38,9 s).
- [PEND] Micro jump-cuts de 3:32-3:38, whip de 9:09.7 y barridos de 17:07-17:16 (rango 158-169).
- [PEND] ¿"CÁMARA PAGADA" es errata de "apagada" o un chiste interno?
- [PEND] Música real: con LRA 2,6 la lectura de "cama" no es fiable. Solo 14:05 y la pantalla final apuntan a música. Hace falta escuchar.
- [INF] Identidad: PRES = PROT (Daniel); el amigo vigía no es "Dani". Conviene corregir los nombres en `tomas.md` y `graficos.md`.
- No vistos por mí: min_000, 002-004, 006-009, 011-013 y 015 (los beats de esos minutos vienen del registro y de la transcripción).


---
# Video 05_G0MCyR536E4

## ficha

# Ficha de análisis: 05_G0MCyR536E4, "Vendí Nopales Hasta Comprar un iPhone"

Etiquetas: **[OBS]** visto o medido · **[INF]** inferido · **[PEND]** no verificado. Lo de retención es siempre **hipótesis de retención** (no hay datos de YouTube Studio). El audio no se escuchó: lo sonoro sale de nivel (LUFS), espectro, `golpes.tsv` y transcripción Whisper, y se marca **[INDIRECTO]** o **[TEXTO]**.

---

## 1. Encabezado

| Campo | Valor |
|---|---|
| Título | Vendí Nopales Hasta Comprar un iPhone |
| Enlace | https://www.youtube.com/watch?v=G0MCyR536E4 |
| Duración | 25:24 (1523,67 s) |
| Publicado | 2026-09-20 |
| Fuente | copia local `video.mp4`, 1280×720, 29,97 fps |
| Registro base | `tomas.md`, `graficos.md`, `roto.md`, `sonido.md`, `resumen_registro.md` (de otro agente, verificado aquí por muestreo) |

**Cobertura real de esta ficha**
- Vistas por mí: las 4 hojas `gancho_1–4` (0:00–0:30 a 4 fps) y las hojas `min_000`, `min_007`, `min_010`, `min_012`, `min_015`, `min_019`, `min_022`, `min_023`, `min_024` (1 fps).
- No vistas por mí (dependo del registro): `min_001–006`, `008–009`, `011`, `013–014`, `016–018`, `020–021`, `025`, las hojas `tomas_*`, las tiras `extra/` y los espectrogramas. Lo que cito de esos tramos va con la marca "(registro)".
- Números: `tomas_v2.csv` + `metricas.json → v2_graduales`, corregidos con los 6 falsos positivos y los 24 cortes añadidos del registro. El cálculo lo rehíce yo (script en el scratchpad, no en el proyecto).

---

## 2. Números

### 2.1 Tomas reales y margen

| Medida | v2 bruto | **Corregido** (−6 FP, +24 añadidos) |
|---|---|---|
| Tomas | 323 | **341** |
| Mediana de toma | 2,64 s (2,8 en el registro) | **2,71 s** |
| Media de toma | — | 4,47 s |
| Cortes/min global | 12,7 | **≈ 13,4** |
| Toma más larga | 85,1 s (14:49–16:14, llamada con Jonathan) | igual, pero ver la nota sobre posibles jump-cuts abajo |

**Margen, explicado.** La cifra central es **341 tomas**. El rango probable va de **≈ 329 a ≈ 360**, y está sesgado hacia arriba:
- **−6 FP (fiables).** Son flashes o B/N sobre el mismo plano. Verifiqué el de 10:48.7 en `min_010`: el HUD cambia de X9 a X0 dentro de la misma toma contrapicada [OBS].
- **+24 añadidos (±1 s cada uno).** Salen de hojas a 1 fps y varios tienen TC redondos (13:15, 13:23, 13:25…). En `min_012` confirmo los whips de 12:30, 12:36 y 12:41, y veo además otros en 12:33 y 12:47–12:48 que no se contaron [OBS]. Es decir, el registro **se queda corto**.
- **Jump-cuts sobre encuadre fijo que ni v2 ni el registro cuentan** [OBS a 1 fps]:
  - 19:17→19:18, 19:24→19:25 y 19:26→19:27 (banca, "TAQUERIA 1").
  - 24:01→24:02 y 24:03→24:04 (callejón).
  - Probables: 15:31→15:32 y 15:43→15:44, dentro de la "toma de 85 s" de la llamada [INF: podría ser que él se inclina].
  - Probable: 0:24.5→0:24.75 (selfie → plano seguido de espaldas).
  - Suman entre +5 y +15 tomas.
- **≈ 12 "tomas" son negros o fundidos** (1:01, 4:34, 6:12, 14:48, 16:15, 22:32, 23:44, 23:52…). Si se cuentan como transición y no como toma, el total baja unas 12.
- Cortes de menos de 1 s dentro de tomas son invisibles a 1 fps [PEND].

### 2.2 Ritmo por tramo (corregido; entre paréntesis, v2 bruto)

| Tramo | Tomas | Mediana | Cortes/min |
|---|---|---|---|
| Gancho 0–30 s | 13 (10) | 1,60 s (1,65) | **24** (18) |
| Gancho 30–60 s | 16 (15) | 1,84 s (1,80) | **32** (30) |
| Desarrollo 1:00–23:24 | 284 (270) | 2,87 s (2,80) | 12,7 (12,1) |
| Cierre (últimos 2 min) | 28 (28) | 2,63 s | 13,9 (14) |

### 2.3 Minutos extremos (`por_minuto`)

**Los 3 más rápidos**

| Minuto | Cortes v2 / corr. | Qué pasa |
|---|---|---|
| **0** (0:00–1:00) | 25 / 28 | Gancho gráfico (0:00–0:04), hotbar y REGLAS (0:08–0:16), jump-cuts cortando el nopal con filtro rojo y marco retro (0:42–0:47) [OBS] |
| **7** (7:00–8:00) | 27 / 27 | Noche en la banca alternando PG y PM (7:05–7:28) [OBS], rótulo DÍA 1→2 (7:37), inserto del iPhone (7:45), "UNICAMENTE VENDIENDO" (7:46) y triple flash naranja hacia el parque (7:56.6–7:57.4) |
| **8** (8:00–9:00) | 27 / 27 | Come nopal crudo con twirl (8:17), negro (8:29) y ráfaga de exteriores del mercado (8:32–8:41) (registro) |

El minuto 23 (21 cortes) es el cuarto: es el montaje *letterbox* de recapitulación.

**Los 3 más lentos**

| Minuto | Cortes v2 / corr. | Qué pasa |
|---|---|---|
| **15** | 0 / 0 | Llamada con Jonathan en un solo encuadre nocturno (14:49–16:14). Solo cambian los subtítulos amarillos "JONATHAN" [OBS] |
| **19** | 3 / 3 (+3 jump-cuts no contados) | Llamada a TAQUERIA 1 en plano fijo (19:02–19:28) y *pitch* a cámara "seamos el intermediario" (19:29–19:51) [OBS] |
| **6** | 5 / 7 | Noche y lluvia en Los Arcos: tomas de 15 s, 14,6 s y 11,6 s; nivel −18,8 LUFS (registro) |

**Cuándo acelera y cuándo respira.** [INF]
- **Acelera** en tres situaciones:
  - Al **prometer** (minuto 0).
  - Al **cambiar de día o de lugar**, metiendo un paquete de rótulo, inserto y flash (7:37–7:57).
  - Al **recapitular** (23:15–23:59).
- **Respira** cuando el contenido es **conversación real con stakes**: la llamada de 14:49, la taquería de 19:02 y el monólogo de 22:33. Ahí el corte rápido rompería la verdad de la escena.
- Patrón: **el ritmo lo sube la edición cuando la historia no avanza y lo baja cuando la historia avanza sola.**

---

## 3. Primeros 30 s, segundo a segundo

Fuente: `gancho_1–4` [OBS]; voz de `voz.tsv` [TEXTO]; golpes de `golpes.tsv` [INDIRECTO].

| s | Imagen | Texto/gráfico | Sonido | Función |
|---|---|---|---|---|
| 0 | PPP selfie extremo riendo (0–0.2) → corte a PM sonriendo con mochila | subt. "en este" | arranque +110 LU a 0.4 [INDIRECTO] | promesa (cara y energía) |
| 1 | 0.5: "$" verde y círculo de billetes tapan su torso; 0.75–1.0: "$$$$" 3D, nopal 3D, lluvia de billetes | "video voy a" / "vender nopales" | voz; impacto probable [INDIRECTO] | promesa (nopal = dinero) |
| 2 | 2.0: tienda Apple CGI en B/N con glitch cromático e iPhone en pedestal | "hasta comprarme" | — | promesa (la meta) |
| 3 | 2.75–3.3: lluvia de billetes verde neón sobre la tienda | "un iphone" | — | promesa |
| 4 | 3.7: corte seco a PM en el cerro, saca la mochila | "empezando únicamente" | — | reglas / desventaja |
| 5 | 4.5: mochila translúcida con glow rojo; 5.25: destello en el cuchillo | "con mi mochila" / "y un cuchillo" | — | inventario (prueba de "parto de cero") |
| 6 | 6.0: arranca zoom digital lento | "para cortar" | — | énfasis |
| 7 | sigue el zoom | "nopalitos" | — | énfasis |
| 8 | 8.25: whip/desenfoque → PM más abierto | "nopalitos" | — | reenganche |
| 9 | 8.75–9.75: hotbar tipo videojuego que se llena (mochila, cuchillo, manta, nopal con glow verde) | **sin subtítulo** mientras está el hotbar | voz: menciona la cobija y dormir en la calle | promesa en lenguaje de juego |
| 10 | hotbar completo | sin subtítulo | voz | curiosidad (¿dormir en la calle?) |
| 11 | hotbar | sin subtítulo | voz | — |
| 12 | 12.0: mosaico pixelado → fondo desenfocado y oscuro; 12.25: "REG…" aparece | "REGLAS" amarillo neón | golpe +8 LU a 12.0 | reglas |
| 13 | él sentado, desenfocado | "1.- Empiezo con $0" (aparece por letras) | voz | reglas |
| 14 | — | "2.- Solo puedo ganar dinero vendiendo nopales" | voz | reglas |
| 15 | — | "3.- tengo 5 dias para completar el reto" | voz | **curiosidad abierta (plazo)** |
| 16 | 16.45: corte a PM riendo, brazos abiertos | "así que vamos a empezar" | — | arranque |
| 17 | PM, gesto amplio | "así que vamos a empezar" | — | — |
| 18 | ríe mirando al cielo | "nos vamos a dormir" / "en la calle" | — | stakes |
| 19 | 19.4: twirl (remolino) sobre la cabeza | "y no está tan chido" | — | remate cómico |
| 20 | 20.72: corte a PM con la ciudad de fondo | "pues sí venimos al cerro" | — | ubicación |
| 21 | se pone la mochila | — | — | acción |
| 22 | de espaldas, valle de fondo | "para cortar los nopales" | — | acción |
| 23 | camina cuesta abajo | "y empezar la venta" | — | acción |
| 24 | 24.5→24.75: cambio a plano seguido de espaldas (corte probable, no contado) | "y hoy es el día uno" | golpe +8,9 a 24.4 | marca de tiempo del reto |
| 25 | 25.6: B/N, glitch y viñeta con bordes borrosos | grosería censurada (grillo) | exclamación [TEXTO] | humor / autenticidad |
| 26 | B/N, PM de espaldas | "un grillo" | — | humor |
| 27 | B/N, plano abierto del sendero | "es una meta totalmente" | — | **curiosidad (¿es realista?)** |
| 28 | B/N | "realista verdad" (sarcasmo) | — | curiosidad |
| 29 | 29.23: flash blanco → PG sobreexpuesto, él al fondo del sendero | "primer hallazgo de" | golpe +8,1 a 29.7 | prueba inicial |

**Qué promete** (0:00–0:16): comprar un iPhone empezando con $0, **solo** vendiendo nopales del cerro, en **5 días**. Lo resume en tres capas:
- Imagen CGI: dinero → nopal → iPhone (0:00.5–0:03.7).
- Inventario de juego (0:08.7–0:12).
- Tarjeta de REGLAS (0:12.25–0:16.4).

**Cuándo lo demuestra**
- Primer nopal cortado: 0:37–0:50. El HUD "X0 · $0 · 1/5" aparece a 0:49.65 [OBS].
- Primer dinero real: la venta de 10:48.7 ("+$30", HUD X9→X0) [OBS en `min_010`].
- La meta cumplida: transferencia de $3,000 (24:37) e iPhone en mano (25:04) [OBS en `min_024`, TEXTO].

**Curiosidades que deja abiertas y dónde se cierran**
1. "¿Es realista?" (0:27, sarcasmo) → se cierra a 25:03 (iPhone 11 por $2,000).
2. "5 días" (0:15) → el HUD lleva la cuenta (1/5 a 0:49, 2/5 a 8:51); el día 3 arranca a 16:41. Se cierra hacia el día 4 ("ayer…", 24:03) [TEXTO]. **Nunca se muestra "5/5"**: el plazo se usa como presión, no como estructura.
3. "Dormir en la calle" (0:09–0:18) → se cumple en la banca, 6:59–7:36.
4. "Tácticas planeadas" (1:14, [TEXTO]) → se revelan a 19:28 con el pitch del intermediario.

---

## 4. Mapa narrativo (0:30 → 25:24)

| TC | Beat | Tipo | Recurso de edición | Hipótesis de retención |
|---|---|---|---|---|
| 0:30–0:50 | primer hallazgo y corte del nopal | recompensa | jump-cuts de 0,7–0,8 s, filtro rojo 0:43.1, marco retro 0:44.7, golpes +15/+10 LU [OBS] | sostiene: el minuto más denso refuerza el arranque |
| 0:49.65 | aparece el HUD "X0 · $0 · 1/5" | reenganche | pop de escala arriba a la izquierda [OBS] | da un marcador que invita a quedarse para verlo subir |
| 1:01–1:03 | fundido a negro | respiro | negro de ~1,5 s | primer respiro; es riesgo bajo |
| 1:05–1:10 | clip ajeno de un chico quitando espinas | reenganche | inserto meme con subtítulo amarillo (registro) | humor externo |
| 1:42 | "X10" en el HUD en sincronía con "10" | escalada | HUD sincronizado con la palabra (registro) | micro-recompensa |
| 1:49–2:06 | PM fijo de 16 s: "inversión inicial" | respiro / explicación | toma larga sin efecto (registro) | **posible pérdida**: primera toma larga a cámara |
| 2:36–3:56 | llega Jonathan, parten nopales de noche, Doritos y asco | escalada (compañero) | rótulo "JESXR_" (2:37), B/N (3:06) (registro) | personaje nuevo = reenganche |
| 4:12–4:35 | POV de la mochila | respiro | whips; negro con silencio a 4:34 → golpe +107 LU a 4:35 [INDIRECTO] | el negro y el silencio actúan como "capítulo" |
| 4:37–6:12 | caminata nocturna a Los Arcos vendiendo a $5 sin éxito | escalada (fracaso) | rótulo de ubicación 4:37.9, HUD "$0 · 1/5" fijo durante 77 s (registro) | el HUD en $0 vuelve visible el fracaso |
| 5:25–6:47 | noche, lluvia, tomas de 17,8, 15,2 y 14,6 s | respiro largo | negro y silencio 6:12 → golpe +38 LU (registro) | **zona de riesgo**: imagen oscura, −17 a −19 LUFS, 5–11 cortes/min |
| 6:59–7:36 | duerme en la banca | giro (stakes cumplido) | alterna PG/PM cada 2–5 s; de 7:28 a 7:36, PG en silencio [OBS] | cierra la promesa "dormir en la calle" |
| 7:37–7:57 | DÍA 1→2, inserto iPhone, "UNICAMENTE VENDIENDO" | reenganche | paquete rótulo + inserto 0,6 s + texto palabra a palabra + flash naranja [OBS] | **re-promesa a mitad**: repite el gancho visual |
| 8:00–8:41 | come nopal crudo, va al mercado | escalada | twirl 8:17, ráfaga de exteriores 8:32 (registro) | minuto rápido |
| 8:51–10:11 | vende en el mercado; negociación con la CLIENTA | escalada | HUD 2/5, B/N "carnal güey" 9:34, etiquetas CLIENTA [OBS 10:00–10:11] | tensión de negociación |
| 10:12 | negro de 1 s | respiro | negro [OBS] | — |
| 10:15–10:48 | segunda clienta bajo toldo rojo; HUD crece y pasa arriba a la derecha (X9) | escalada | cambio de posición y tamaño del HUD [OBS] | el HUD grande anuncia que algo va a pasar |
| **10:48.7** | **primera venta: +$30** | **recompensa** | HUD X9→X0, "$30", golpe +11,2 LU, risa sobreexpuesta 10:53, POV del billete 10:58 [OBS] | **pico**: primera prueba real de la promesa (a 10:48, tarde) |
| 11:28–11:52 | llora (B/N), compra tortillas: "−$10" | giro cómico | B/N 11:28, "−$10" con golpe +11,7 (registro) | gasto = tensión |
| 11:54–12:28 | come 17 tortillas; PG con punch-ins a PM | respiro | alterna PG y PM (12:11, 12:15) [OBS] | respiro con humor |
| 12:28–13:39 | noche en el cerro con Jonathan: más nopales | escalada | whips en panorámicas de luces (12:30–12:48) [OBS] | rápido pero con poca historia |
| 13:40–14:44 | hace cuentas, desmotivado, flashback | giro (crisis) | flash de linterna 13:40, mini-flashback 14:40–14:44 (registro) | arma la caída |
| 14:48–16:14 | llamada a Jonathan: confiesa que no ha vendido | giro emocional | **85 s sin corte visible por v2**, subtítulos amarillos "JONATHAN" [OBS `min_015`] | **riesgo alto por ritmo, sostenido por emoción**: es el tramo más "verdadero" |
| 16:15–16:41 | negro de 2 s y silencio → banca → DÍA 2→3 | respiro / reenganche | silencio de 1,96 s, golpe +35 LU, zoom a la manta con pausas de 0,5 s (registro) | cambio de capítulo |
| 16:41–17:33 | despierta y cambia de plan: buscar proveedor y comprador | giro (estrategia) | toma de 27,8 s en PG (registro) | **posible pérdida**: explicación larga en plano general |
| 17:33–19:02 | mercado Pedro Escobedo: cotiza precios ("28 pesos por 100 kilos", [TEXTO]) | escalada | selfies, PP contrapicados (registro) | progreso lento |
| 19:02–19:51 | llama a TAQUERIA 1 y hace el pitch del intermediario | giro (revela la táctica) | plano fijo con jump-cuts; PM con fondo desenfocado [OBS] | cierra la curiosidad de 1:14 |
| 19:52–20:23 | TAQUERIAS 2–8 sin respuesta | escalada (rechazo) | jump-cuts con etiqueta que cambia de número; recap en B/N 20:19 (registro + [OBS] 19:52) | los rechazos en serie funcionan como comedia y tensión |
| 20:23–21:29 | "me llamó un cliente" en CDMX; corre; viaje | giro | stock aéreo 20:30, mapa con sticker de su cara 21:12 (registro) | **pico de esperanza**. Ojo: a 21:03 dice que pidió prestado a su papá [TEXTO], lo que **rompe la regla 2** |
| 21:29–22:26 | en CDMX, nervioso | escalada | selfies (registro), PM a cámara [OBS 22:00–22:13] | anticipación |
| 22:14–22:31 | la taquería lo deja plantado ("okay bueno") | giro (fracaso) | contrapicado bajo paraguas de colores → B/N 22:27 [OBS] | caída |
| 22:32–23:14 | negro y monólogo en off: "hay que saber rendirse… y me rindo" | **falso final** | PG fijo de 42 s con grado naranja y viñeta; él aparece y desaparece del plano (22:45, 22:55–22:57, 23:07–23:08) [OBS, el registro no lo menciona] | punto más bajo: el espectador se queda para ver si es real |
| 23:15–23:57 | recap *letterbox* de todo el reto, negros, él solo de noche | cierre de acto | letterbox 2,35:1, sin subtítulos, ~24 s sin voz (23:35–23:59) [OBS + TEXTO] | cambio de textura = señal de "final" |
| 23:57–24:25 | se levanta en el callejón: "ayer estaba 100% convencido…" | **giro final** | plano fijo con jump-cuts (24:02, 24:04); B/N 24:07–24:11 tapa el paso de un transeúnte [OBS + TEXTO] | resurrección |
| 24:26–24:42 | cierra el trato: $3,000 por 120 kg al mes | recompensa | tarjeta "Transferencia exitosa $3,000.00" 24:37–24:42 [OBS] | prueba documental |
| 24:43–25:14 | compra un iPhone 11 usado por $2,000; cajero; iPhone en mano | recompensa / cierre | POV de manos, ATM, selfie con iPhone (25:04) [OBS + TEXTO] | promesa cumplida |
| 25:15–25:24 | se aleja caminando | cierre | PG fijo, sin subtítulos ni tarjeta final (registro) | salida limpia, sin CTA |

**Dónde podría perderse atención** (hipótesis de retención)
- 1:49–2:06: primer monólogo fijo de 16 s.
- 5:25–6:47: noche y lluvia, el tramo más oscuro y callado.
- 16:41–17:33: explicación del cambio de estrategia en PG de 27,8 s.
- 17:33–19:02: cotizaciones.

La prueba de dinero llega tarde (10:48). Lo que sostiene el vacío son la mini-promesa del HUD ("$0") y la re-promesa de 7:45.

---

## 5. Edición

**Patrones de corte**
- **Jump-cut sobre encuadre fijo** (trípode o cámara apoyada), que el detector no ve: 19:17–19:27, 24:01–24:04, 12:11–12:17 (punch-in PG↔PM) [OBS]. Comprime esperas sin cambiar de plano.
- **Alternar PG y PM del mismo momento** (dos posiciones o recorte digital): banca 7:05, 7:09, 7:15, 7:23 [OBS]. Da ritmo a una escena estática.
- **Whips y desenfoques** en el vlog nocturno: 12:30–12:48 [OBS], 4:37–5:01 y 20:07–20:18 (registro).
- **Inserto gráfico de menos de 1 s** que repite el gancho: 7:45.4–7:46.4 [OBS].
- **Reacciones**: risa sobreexpuesta tras la venta (10:53) [OBS], asco con los Doritos (3:02) (registro).
- **B-roll**: poco y funcional (mercado 8:32–8:41, nopales con tunas 13:03), salvo el montaje *letterbox* de 23:15.
- **Zoom digital vs corte real**: zoom progresivo de 0:06–0:08.3 y de 0:25.6–0:29 [OBS]; zoom a la manta 7:34 y 16:34 (registro). El zoom enfatiza dentro de la frase; el corte cambia de idea.
- **Transiciones**: flash blanco (0:29.2, 10:48.7, 13:40.6), flash naranja (7:56.6), mosaico pixelado (0:12.0) y **negro con silencio como separador de capítulo** (4:34, 6:12, 14:48, 16:15, 22:32, 23:44, 23:52).
- **B/N como "momento malo"**: 0:25.6 grillo, 3:06, 9:34, 11:28 llanto, 20:19 recap de rechazos, 22:27 fracaso, 24:07 [OBS en varias].

**Resumen por rol y encuadre** (341 tomas corregidas; minutos = suma de duraciones)

| Rol | Tomas | Min | | Encuadre | Tomas | Min |
|---|---|---|---|---|---|---|
| A-cámara | 129 | 13,3 | | PM | 117 | 11,1 |
| Acción | 115 | 8,2 | | PG | 113 | 8,8 |
| B-roll | 57 | 2,2 | | PP | 68 | 3,5 |
| Reacción | 23 | 0,8 | | Detalle | 24 | 0,9 |
| Gráfico | 13 | 0,3 | | Gráfico/flash/negro | 12 | 0,3 |
| Inserto | 4 | 0,1 | | POV/stock/PPP | 7 | 0,4 |

Más de la mitad del tiempo es él a cámara. El video es un vlog conducido por la persona; los gráficos son acento, no soporte. La tabla completa está en [`tomas.md`](tomas.md).

---

## 6. Gráficos

**Sistema visual** (detalle en [`graficos.md`](graficos.md))
- **Jerarquía**: el gráfico a pantalla completa solo aparece en el gancho y en el inserto de 7:45. El texto grande (REGLAS, DÍA n, UNICAMENTE/VENDIENDO) marca reglas y cambios de capítulo. El HUD pequeño de juego (arriba a la izquierda, luego arriba a la derecha y más grande) lleva la cuenta. Las etiquetas pequeñas (CLIENTA, JONATHAN, TAQUERIA n) identifican voces.
- **Tipografía**: sans extra-bold condensada para títulos; sans semibold para los subtítulos. Los subtítulos van en bloques de 2–4 palabras, en minúsculas, abajo al centro, blancos con contorno negro [OBS].
- **Color**: verde lima/neón = dinero y nopal ($$$$, HUD, +$30); amarillo neón = reglas y énfasis (REGLAS, VENDIENDO); amarillo en subtítulos = voz ajena [OBS]; rosa/rojo = gasto (−$10).
- **Lenguaje de videojuego** (hotbar, HUD "X#", "1/5"): convierte el reto en una partida con marcador.

**Los 10 gráficos clave**

| TC | Gráfico | Sincronía |
|---|---|---|
| 0:00.5–0:03.7 | "$$$$" 3D + nopal 3D → tienda Apple B/N + billetes [OBS] | cada imagen cae con su palabra ("vender nopales" → $; "comprarme" → tienda; "iphone" → billetes) |
| 0:08.75–0:12.25 | hotbar de 4 casillas [OBS] | cada casilla se llena con el objeto que nombra; **sustituye al subtítulo** |
| 0:12.25–0:16.4 | "REGLAS" + 3 reglas por letras [OBS] | entra con golpe +8 LU y mosaico; las reglas van ~0,9 s una tras otra |
| 0:49.65 | HUD "X0 · $0 · 1/5" [OBS] | pop durante la acción, sin golpe |
| 1:42 | HUD X10 (registro) | cae en la palabra "diez" |
| 7:37.1–7:39.6 | "DIA 1 → DIA 2" gris sobre la pared [OBS] | golpe +19,5 LU; "buenos días panas" |
| 7:45.4–7:48 | inserto iPhone + "UNICAMENTE" → "VENDIENDO" (amarillo, más grande) [OBS] | palabra por palabra con la voz |
| 10:48.7 | HUD X9→X0 + "$30" (+$30 en el registro) [OBS el cambio de HUD] | golpe +11,2 LU, flash y risa |
| 21:12–21:15.7 | mapa Querétaro→CDMX con sticker de su cara (registro) | voz "para viajar a la Ciudad de México" |
| 24:37–24:42 | tarjeta "Transferencia exitosa $3,000.00" [OBS] | entra en "y hablamos"; sale con "nopales mensuales" |

**Correcciones y matices al registro**
- Entre 0:08.75 y 0:11.75 **no hay subtítulo** porque lo reemplaza el hotbar [OBS]. El registro solo lo anota para REGLAS.
- El HUD en 10:15–10:48 está arriba a la derecha y es más grande [OBS], lo que confirma el registro.
- "DÍA 2→3": el registro lo da a 16:38.2 en `graficos.md` y dentro de T238 (16:41) en `tomas.md`; ±3 s [PEND].

---

## 7. Rotoscopía y máscaras

Resultado: **no hay rotoscopía de persona delante de texto** en lo que vi. Coincido con [`roto.md`](roto.md).

| TC | Efecto | Delante / detrás | Entrada / salida | Por qué ahí | Estado |
|---|---|---|---|---|---|
| 0:00.5–0:02 | "$" y círculo de billetes sobre su torso | gráfico encima, él detrás | pop, 0,25 s | funde la persona con la promesa | [OBS]; sin matte [INF] |
| 0:04.5–0:05.9 | mochila translúcida con glow rojo | mochila con efecto, fondo visible a través | fundido de ~0,3 s | "inventario": señala el objeto | [OBS]; máscara con tracking [INF] |
| 0:05.25–0:05.9 | destello en el cuchillo | halo encima | pulso | ídem | [OBS] |
| 0:12.25–0:16.4 | fondo desenfocado y oscuro bajo REGLAS | texto delante, todo el plano detrás (él incluido) | mosaico | legibilidad | [OBS]; capa de ajuste global [INF] |
| 0:25.6–0:29.2 | centro nítido, bordes borrosos, B/N | — | corte con glitch, sale con flash | "momento malo" cómico | [OBS] |
| 0:35.9 | glow verde sobre el nopal | — | pulso de 0,5 s | "objeto recogible" de juego | registro |
| 21:12–21:15.7 | **sticker recortado de su cara** sobre el mapa | cara delante, ruta roja detrás | pop de zoom y desplazamiento por la ruta | personaliza un trayecto aburrido | registro: recorte real |
| 22:45–23:08 | él aparece y desaparece en el PG fijo del parque | — | fundidos de ~1 s | visualiza duda e intermitencia durante "rendirse" | [OBS], **no está en el registro**; superposición de tomas del mismo trípode [INF] |
| 24:07–24:11 | B/N sobre el callejón | un transeúnte pasa delante (oclusión real) | seco | **disimula una interrupción** del monólogo ("pásale", [TEXTO]) | [OBS] + [INF] |
| 24:37–24:42 | tarjeta bancaria sobre su torso | tarjeta encima | cae con blur | prueba | [OBS]; sin máscara |

---

## 8. Sonido (todo [INDIRECTO] o [TEXTO])

- **Nivel**: −12,8 LUFS integrado, pico +1,1 dBFS (posible clipping). El minuto 0 es el más fuerte (−10,9); m5–m7 (−17 a −19) y m15 (−19,4) son los más bajos. **El volumen acompaña al ritmo de corte**: los minutos lentos son también los más callados.
- **Música**: no se puede confirmar. El espectro tiene energía grave continua y armónicos en 2–4 kHz en 4:04–4:12 y 23:26–23:52, compatible con una cama musical en el montaje final. Whisper no marca música.
- **Silencios como puntuación**: 4:33.96 (0,98 s), 6:11.9 (0,85 s), 16:15 (1,96 s) y 22:31.8, siempre sobre negro. Al volver hay un golpe fuerte: +107,5 LU (4:35.1), +38,2 (6:12.9), +35,3 (16:17.1), +32,6 (22:33.2). **Regla del video: negro + silencio → golpe de entrada = nuevo capítulo.**
- **Pausas dramáticas de 0,5 s** en 16:32.7–16:36 con golpes de +27 a +34 LU (zoom a la manta), y en 22:20.4–22:22.2 ("okay bueno", plantón).
- **Golpes sincronizados con gráfico**: 0:12.0 (REGLAS, +8), 7:37.1 (DÍA, +19,5), 10:48.9 (+$30, +11,2), 11:52.3 (−$10, +11,7). 47 de los 243 golpes coinciden con un corte (±0,25 s).
- **Voz en off**: 22:33–23:35 sobre el PG fijo y el *letterbox*. Después, **24 s sin voz** (23:35–23:59) y 12 s sin voz en el cajero (24:51–25:03).
- **Ducking**: no medible.
- **Voces ajenas**: teléfono (14:49–16:14, 19:02–20:18) marcado en pantalla con subtítulo amarillo y etiqueta [OBS].

---

## 9. Color y contraste

- **Look de día**: verdes saturados y cálidos, tierra roja del cerro, alto contraste (gancho, `min_000`) [OBS]. Los gráficos verde neón destacan porque **el fondo ya es verde pero más apagado**: se separan por luminancia y glow, no por tono.
- **Blanco**: flashes de transición y sobreexposición como "explosión" de alegría (0:29.2, 10:53) [OBS].
- **Rojo**: toldo rojo en la venta (10:32–10:52), la manta en la banca, el filtro rojo de 0:43 [OBS]. Es rojo del lugar, no añadido, salvo el filtro.
- **B/N**: reservado a los reveses (§5). Es un código consistente.
- **Noche** (12:28–16:14, 4:35–6:47): oscura, con poca corrección. Es honesta, pero es la zona de menor energía.
- **Parque 22:33–23:15**: grado naranja con viñeta y aberración en los bordes, el único "look" emocional del video [OBS].
- **Letterbox 23:15–23:59**: indica "esto es un tráiler o resumen" [OBS].
- Los subtítulos blancos con contorno se leen sobre cielo blanco (10:00–10:58) gracias al contorno [OBS].

**Tramos que funcionan sin efectos**
- **14:49–16:14** (llamada): un plano, subtítulos amarillos y nada más [OBS]. Funciona porque la confesión ("no he vendido nada", [OBS] en subtítulo a 15:16) es el contenido.
- **19:29–19:51** (pitch a cámara): PM limpio con fondo desenfocado, gestos de manos [OBS]. Funciona porque revela la táctica.
- **10:00–10:58** (venta): solo HUD y etiquetas. La negociación real da la tensión [OBS].
- **24:00–24:25** (callejón): monólogo con jump-cuts, sin gráficos salvo un B/N que tapa al transeúnte [OBS].

---

## 10. Técnicas transferibles a Pana Topete

1. **Promesa en tres capas en 16 s** → para retos o desafíos. Cómo: (a) 3 s de imagen-símbolo (tu objeto → tu meta), (b) inventario de lo que tienes, (c) tarjeta de REGLAS con 3 líneas que aparecen una por segundo, sin subtítulo encima. Ref. 0:00.5–0:16.4.
2. **Marcador persistente (HUD)** → cuando hay progreso medible (dinero, días, intentos). Cómo: cápsula pequeña en una esquina que solo cambia cuando cambia el estado, con golpe de audio en el cambio. Si el valor se queda en 0 mucho rato, eso cuenta el fracaso por sí solo. Ref. 0:49.65, 4:51–6:09, 10:48.7.
3. **Re-promesa a mitad de video** → cuando cambias de día o de fase, entre el 25 y el 35 % del video. Cómo: rótulo de capítulo + inserto de 0,6 s del gancho + frase de la regla palabra a palabra. Ref. 7:37–7:48.
4. **Negro + silencio + golpe = capítulo** → entre secuencias de distinto lugar o tono. Cómo: 0,8–2 s de negro con audio a cero y entrada con impacto. Ref. 4:34→4:35, 16:15→16:17.
5. **B/N como código de revés** → cada vez que algo sale mal o hay que tapar algo. Cómo: B/N + viñeta de 2–5 s sin cortar el plano; sirve también para disimular interrupciones (transeúnte). Ref. 0:25.6, 22:27, 24:07.
6. **Jump-cut en plano fijo para esperas y llamadas** → llamadas, esperas, rechazos en serie. Cómo: cámara fija, cortar cada intento y cambiar la etiqueta ("intento 2, 3…"). Ref. 19:52–20:18.
7. **Dejar sin cortes lo que es verdad** → confesiones o conversaciones con stakes reales. Cómo: un plano, subtítulo diferenciado por color para la otra voz, cero efectos. Ref. 14:49–16:14.
8. **Falso final con cambio de textura** → antes del giro final. Cómo: voz en off sobre un plano fijo con look propio, luego recap *letterbox* sin subtítulos y negro; después, vuelta a la cámara en mano. Ref. 22:33–23:57 → 24:00. **Cuidado** con romper tus propias reglas en pantalla (préstamo del papá, 21:03): resta credibilidad al reto.

---

## 11. Pendiente / dudas

- [PEND] **Conteo fino**: jump-cuts en planos fijos (15:32, 15:44, 19:17–19:27, 24:02–24:04, 0:24.6) y whips extra (12:33, 12:47). Hace falta una pasada a ≥ 5 fps en esos tramos. Esto podría subir el total a ~350–360.
- [PEND] Minutos no vistos por mí: 1–6, 8–9, 11, 13–14, 16–18, 20–21, 25. Las citas de esos tramos dependen del registro.
- [PEND] Rótulo JESXR_ (2:37.2) y DÍA 2→3 (16:38 vs 16:41): los TC del registro son incoherentes entre `graficos.md` y `tomas.md`.
- [PEND] Música y SFX: sin escucha directa, no se confirma la cama musical ni los whooshes.
- [PEND] El "aparecer y desaparecer" del parque (22:45–23:08): no sé si es un fundido entre tomas o un efecto. Necesita fotogramas a 10 fps.
- [PEND] 25:00–25:24 sin subtítulos ni tarjeta final (registro): confirmar en `min_025`.
- Nota de guion: el plazo de "5 días" nunca llega a 5/5, y la regla "solo vendiendo nopales" se rompe con el préstamo (21:03) [TEXTO]. Es contenido, no edición, pero afecta la confianza en la promesa.


---
# Video 06_ls0cy2qbKfQ

## ficha

# Ficha — 06_ls0cy2qbKfQ · "Me Infiltré en una Batalla de Aura" (J Daniel)

## 1. Encabezado
- **Enlace:** https://www.youtube.com/watch?v=ls0cy2qbKfQ · **Duración:** 17:40 (1059,94 s) · **Publicado:** 2026-08-31
- **Fuente:** copia local 720p (`copias_locales/06_ls0cy2qbKfQ/video.mp4`, 1280×720, 29,97 fps).
- **Cobertura real de esta ficha:**
  - Vistas por mí: hojas `gancho_1..4` (0–30 s a 4 fps) y `min_001`, `min_005`, `min_010`, `min_013`, `min_015`, `min_017` (1 fps).
  - Fotogramas extra que saqué (en `evidencia/06_ls0cy2qbKfQ/extra/`): `aura_1.jpg` (3,7–5,8 s a 6 fps), `aura_2.jpg` (14,9–16,1 s a 8 fps), `vhs.jpg` (15:44–16:56, 1 cada 3 s, ver nota †), `vhs_ritmo.jpg` (16:01,8–16:06,6 a 5 fps), `vhs_957.jpg` (15:57–16:01,8 a 5 fps), `vhs_979_991.jpg` (16:18,9–16:21,3 y 16:30,9–16:33,3 a 5 fps). Más un barrido de `scene score` ≥0,15 en 15:51,4–16:53,7.
  - Datos: `tomas_v2.csv`, `metricas.json → v2_graduales`, `audio/voz.tsv`, `loudness.tsv`, `silencios.txt`, `golpes.tsv`.
  - Registro del otro agente (`tomas.md`, `graficos.md`, `roto.md`, `sonido.md`): lo verifiqué en los puntos que cito; donde no coincide, lo corrijo y lo marco.
- **No visto por mí:** hojas `min_000`, `min_002–004`, `min_006–009`, `min_011`, `min_012`, `min_014`, `min_016` y las `tomas_*`. Lo que cito de esos tramos viene del registro y lleva **[PEND]**. El audio no lo escuché: todo lo sonoro sale de nivel, silencios, golpes y transcripción.
- † En `vhs.jpg` las etiquetas de tiempo van ~3 s adelantadas, por cómo redondea el filtro `fps=1/3`. Para los TC del montaje me guío por el CSV y por las hojas a 5 fps.

## 2. Números

### 2.1 Tomas reales y margen
| fuente | tomas |
|---|---|
| `tomas_v2.csv` (307 cortes duros + 2 graduales + inicio) | 310 |
| Falsos positivos confirmados por el registro | 0 (no encontré ninguno en lo que revisé) |
| Cortes añadidos por el registro (jump cuts en A-cam: 08:31.5, 14:33.0, 14:35.0) | +3 |
| **Cortes no detectados del montaje VHS que verifiqué fotograma a fotograma [OBS]** | **+14** |
| **Total verificado** | **≥ 327** |
| Estimación con margen | **330–360** |

**Por qué hay margen.**
- **Detector corto en el montaje.** En el montaje VHS (15:51,5–16:53,6) los clips duran 0,2–0,5 s y el detector no los separó.
  - En las ventanas que miré a 5 fps (en total 14,4 s de los 62 s del montaje), el CSV tenía 13 cortes y en realidad hay 27.
  - Ejemplos: en 16:01,8–16:06,6 aparecen Nyan Cat → naranja → anime → Angry Birds → stickman → Dumb Ways → Gangnam → anime → Minecraft → PvZ → Minecraft → stickman, pero el CSV solo marca la mitad de esos cortes. Me faltaban 16:02,0, 16:02,5, 16:05,1, 16:05,6 y 16:06,0.
  - En 15:59,6–16:01,6 faltan 6 cortes y en 16:21,1 y 16:32,3–16:32,7 faltan 3 más.
  - El tramo 16:02,9–16:12,6, con cortes regulares cada ~0,43 s, sí está bien detectado.
  - Quedan ~45 s del montaje sin revisar a 5 fps, con ~10 candidatos de `scene score` 0,25–0,30 pendientes.
- **Jump cuts de la A-cam.** Pueden faltar o sobrar algunos dentro de la A-cam (reencuadres digitales PM↔PP). El registro los contó como cortes reales y yo no los contrasté uno a uno **[PEND]**.

### 2.2 Ritmo por tramo
Fuente: v2, corregido con lo anterior.

| tramo | tomas | mediana toma | cortes/min | nota |
|---|---|---|---|---|
| Gancho 0–30 s | 19 | 1,0 s | 36 | sin cambios; además hay ~44 cambios suaves/min (gráficos) |
| Gancho 30–60 s | 8 | 2,2 s | 16 | baja a la mitad: la captura de Instagram se queda 8 s |
| Desarrollo 1:00–15:40 | 222 + 3 = 225 | ~2,9 s | ~15,3 | |
| Cierre (últimos 2 min, 15:40–17:40) | 61 + 14 = **≥ 75** | < 0,87 s (montaje ~0,4) | **≥ 37,5** | montaje VHS + despedida + créditos de 19 s |

### 2.3 Minutos más rápidos y más lentos
Fuente: `v2_graduales.por_minuto`, corregido.

**Los 3 más rápidos:**
1. **Min 16 (16:00–17:00): 44 → ≥ 58 cortes** **[OBS]**. Es el montaje nostálgico dentro del marco VHS: juegos y memes de la infancia (Minecraft, iCarly, Xbox 360, GTA SA, PvZ, Gangnam Style). Los últimos ~8 s vuelven a imágenes de la batalla de aura y cierran con el rótulo "BATALLAS DE AURA 2026" (~16:46). Es la recompensa emocional, sin voz.
2. **Min 0 (0:00–1:00): 26 cortes.** Gancho con palabras gigantes (0:01–0:18), captura de Instagram y calendarios.
3. **Min 1 (1:00–2:00): 25 cortes** **[OBS min_001]**. Vestidor con los amigos (Shrek-Spiderman, máscara de pescado) y "ensayo" con HUD de videojuego VS (1:36–1:48). Recortes neón con calavera en 1:41 y 1:49.
   - Le sigue muy cerca el min 2 (24 cortes): las tomas tilt-shift y la charla con Jonathan **[PEND]**.

**Los 3 más lentos** (sin contar el min 17, que son 40 s con 19 s de créditos):
1. **Min 10 (10:00–11:00): 8 cortes** **[OBS min_010]**. Su baile en la ronda: tomas de 10 s de público y baile casi sin cortar (10:00–10:27). Después, bracket (10:28) y una A-cam de 18,7 s (10:42–11:01) donde cuenta que llegó el municipio.
2. **Min 6 (6:00–7:00): 9 cortes** **[PEND]**. Preparación del día 2: se prueba la máscara (6:13–6:30, 11,5 s) y POV en el coche (6:30–6:49, 12,6 s).
3. **Min 12 (12:00–13:00): 11 cortes** **[PEND]**. Baile del personaje enmascarado visto desde atrás (12:11–12:50, tomas de 6–13 s).

### 2.4 Cuándo acelera y cuándo deja respirar
**[INF]** El ritmo sigue a la **función** del tramo, no a una regla fija.
- **Acelera** en tres sitios: el **gancho** (0–21 s), los **montajes de preparación y anticipación** (min 1–2: vestuario y ensayo) y el **montaje de memoria** (min 16).
- **Deja respirar** donde la acción tiene que leerse entera:
  - el baile propio (10:00–10:27);
  - la batalla nocturna (15:00–15:24, una sola toma de 23,8 s; es la toma más larga del video);
  - la narración de tensión a cámara (10:42–11:01, 18,7 s; 11:09–11:24, 14,6 s).
- En los momentos de pura confesión no corta, o solo hace jump cuts de reencuadre.

**Para retener se apoya en el texto, no en el corte.** En los tramos lentos la novedad viene de lo que cuenta: el dilema de quitarse la máscara (13:10–13:22) o que llegue el municipio (10:35).

## 3. Primeros 30 s segundo a segundo
Imagen y texto: **[OBS]** en `gancho_1..4` y `aura_1/2`. Sonido: **[INDIRECTO]**, sale de `loudness.tsv`, `golpes.tsv` y la transcripción.

| s | imagen | texto/gráfico | sonido | función |
|---|---|---|---|---|
| 0 | PPP de la cara (polo verde) que se abre en zoom-out a PM | subtítulo "en este video me voy a" | arranca de golpe desde silencio digital (+112 LU a 0:00,4; −8,5 LUFS) | promesa |
| 1 | corte con glitch a B-roll de la plaza con multitud y aberración RGB | rótulo "JDANIEL ✓" a la izquierda; subtítulo "infiltrar de incógnito" | voz + base musical | promesa + prueba (la multitud existe) |
| 2 | corte a camisa negra con máscara de pescado | DE → INCOGNIITO (rosa → blanco, pop) | voz | promesa (el disfraz) |
| 3 | flash blanco → sin máscara, fondo blanco; a 3,5 s entra un círculo con clip de la multitud que se expande (iris) | EN UN → CONCURSO; el círculo tapa la "CU" | sube a −9 LUFS | transición a la prueba |
| 4 | plaza: bailarines en el centro, multitud alrededor, flares de color | AURA 3D letra a letra (A 3,9 · AUR 4,0 · AURA 4,2), glow violeta | ~−12 LUFS | prueba / mundo |
| 5 | misma toma; AURA baja con desenfoque y sale (5,5) | — | ~−10 LUFS | cierre de la frase visual |
| 6 | **negro** (5,87–7,21) | — | **caída a −35 LUFS (6,5–7,2)**: hueco sonoro | pausa dramática / reinicio |
| 7 | PP polo verde, ladea la cabeza | "para descubrir" | vuelve la voz con golpe (+17,5 LU a 7,3) | curiosidad abierta |
| 8 | B-roll: señor de blanco bailando, desenfoque de movimiento | "qué rayos es este" | voz en off | prueba (lo raro del evento) |
| 9 | chico encapuchado con las manos en la cabeza, público reaccionando | "desfile de humillación" | voz en off | prueba + humor |
| 10 | chico de hoodie gritando, mano en primer plano | "desfile de humillación" | — | prueba |
| 11 | sigue la toma; celular grabando | "y descubrir qué pasaría" | — | transición |
| 12 | PPP de un ojo que se abre en zoom-out a PM | "y descubrir qué pasaría" | pico −7,7 LUFS (12,1) | dirige la pregunta a quien mira |
| 13 | PM, se señala con el dedo | "si tú un día" | — | **interpela al espectador** |
| 14 | PM sonriendo | "decidieras ir" | — | curiosidad |
| 15 | A-cam con "A U" sobre la cara → corte a la plaza (15,1) | AURA 3D otra vez, **detrás de los bailarines** (rotoscopía, ver §7) | — | refuerzo del mundo |
| 16 | plaza, toma frontal | COMO → SERIA? (pop rosa → blanco) | — | pregunta abierta |
| 17 | plaza de noche, lente gran angular | COMO → SENTIRIAS? (sale con motion blur 18,25) | — | pregunta abierta |
| 18 | batalla nocturna: hombre sin camisa, pistola de agua naranja | — | sube a −8 LUFS (19–21,6): grito/ambiente real | prueba (clímax anticipado) |
| 19–20 | sigue la batalla, flashes de celular, cámara en mano muy movida | — | −8 a −6,5 LUFS | prueba / energía |
| 21 | corte seco a A-cam PM | "vamos a descubrirlo" | baja a −12/−15 | arranque formal del relato |
| 22–27 | A-cam fija, 7,1 s sin cortar | "miren yo me enteré / de este concurso / en mi ciudad / porque en instagram / pusieron una publicación" | voz más calmada, −17 a −20 LUFS | contexto (respiro) |
| 28 | flash blanco (28,25) → captura de Instagram del cartel "Batalla de farmear aura en Querétaro" | "que decía" | — | prueba documental |
| 29–30 | captura con zoom lento; comentarios a la derecha | — | −17 a −21 LUFS | prueba / dato (premio $3,000) |

**Qué promete:** infiltrarse **de incógnito** (con máscara) en un concurso de aura y averiguar "qué pasaría si tú fueras" (0:00–0:14).

**Cuándo lo demuestra:**
- Que el evento existe y es grande: a los 1 s y entre 4 y 11 s (B-roll de la multitud).
- Que va a ir con máscara: a los 2 s (máscara de pescado).
- El clímax nocturno: avance a los 18–21 s, que se paga entre 14:20 y 15:32.
- El cartel oficial: a los 28,3 s.

**Curiosidades que abre y dónde las cierra:**
1. **"¿Lo descubren?"**
   - Abierta de forma implícita a los 2 s ("de incógnito").
   - Se reformula en la tarjeta OBJETIVO (5:45–5:53).
   - Se aplaza a propósito a las 15:33,7 ("antes de contarles si me descubrieron o no", según la transcripción).
   - **Se cierra a las 17:04,8** ("al final sí me descubrieron"), después del montaje. Es el bucle más largo del video.
2. **"¿Cómo se sentiría?"** (0:16–0:18). Se responde con la reflexión de 15:34–15:51 y con el montaje de memoria.
3. **La fecha** (0:38–0:55: ¿sábado 22 o domingo 23?). Se resuelve a las 5:58 ("hoy es el día correcto", sticker 23).

## 4. Mapa narrativo (0:30 → final)
Lo marcado [PEND] lo saqué del registro y la transcripción sin ver la hoja.

| TC | beat | tipo | recurso de edición | hipótesis de retención |
|---|---|---|---|---|
| 0:28–0:36 | cartel de Instagram con premio y reglas | escalada | captura con zoom lento y pan, flash de entrada | el premio ($3,000) da un objetivo concreto |
| 0:40–0:55 | la fecha no existe (sábado 23) | giro pequeño / curiosidad | lupa 3D sobre la fecha (0:40); stickers de calendario 3D que entran de lado (0:45,5 y 0:47,1), sincronizados con "domingo" y "sábado" [OBS en registro, ±0,1 s] | un mini-misterio para enganchar en 30–60 s, cuando el ritmo baja a 16 cortes/min |
| 0:56–1:30 | vestidor: amigos disfrazados (Shrek-Spiderman, pescado) | escalada / humor | cámara en mano, rayos eléctricos sobre la silueta (1:04–1:05), "$3,000MXN" verde 3D (1:18), pantalla encogida en 3D (1:26) [OBS min_001] | presenta el reparto y el tono absurdo |
| 1:30–1:55 | "ensayo" con pasos de TikTok | recompensa (humor) | celular con TikTok (1:30), HUD "00 VS 00" de videojuego (1:36–1:48), contorno neón rojo + calavera (1:41) y verde sobre **congelado** (1:49–1:52) [OBS] | lenguaje de videojuego = juego, no reportaje |
| 1:55–2:15 | "parecía que todo iba a salir mal" | giro | gafas de sol en la A-cam (cambio de "capítulo"), calle con sticker "22", tilt-shift [PEND] | anuncia un problema |
| 2:15–3:20 | con pasamontañas: riesgos y permisos; charla con Jonathan | escalada (riesgo) | subtítulos amarillos para el otro, ilustración de permisos con sello DENEGADO (3:00) [PEND] | sube el riesgo (patrulla); el gráfico explica sin cortar la narración |
| 3:32 | "una llamada que cambió todo" | giro | corte a B-roll de otro concurso (3:37) [PEND] | reengancha a los ~3,5 min |
| 3:44–4:31 | llegan; entrevista al ORGANIZADOR y a chicos | escalada | rótulo ORGANIZADOR, negro de ~2 s (4:11) [PEND] | contacto con el mundo real |
| 4:35–5:17 | entran con máscara al concurso, pierden ("duró como 30 segundos") | recompensa + humor | ráfaga de B-roll, rayos con calavera sobre una bailarina (5:09–5:10) [OBS min_005] | primera participación rápida, con desenlace cómico |
| 5:17–5:43 | se quita la máscara por calor → lo reconocen | **falso final** (misión fallida) | A-cam en PG (5:19), tarjeta vertical "SUSCRIPTOR" sobre fondo desenfocado (5:29–5:39), fotos con fans [OBS] | **posible fuga:** la premisa parece agotada a los 5:30 |
| 5:45–5:53 | tarjeta OBJETIVO: "participar… sin ser descubierto" | **reenganche / reinicio** | título neón amarillo + texto que aparece letra a letra + icono de espía 3D; el fondo se desenfoca y oscurece [OBS] | reinicia la misión a mitad del video: es la respuesta a la fuga anterior |
| 5:58–7:00 | día 2: camisa estampada, máscara de "Thanos" calva, coche | escalada / respiro | sticker "23" (5:58), resplandor verde (6:04), POV largos en el coche [PEND] | **posible fuga:** tomas de 11–13 s sin evento (min 6, 9 cortes) |
| 7:05–7:45 | patrullas y protección civil | escalada (riesgo) | tilt-shift de las patrullas, selfie con máscara a cámara en mano (7:19–7:44) [PEND] | la amenaza de cancelación sostiene la atención |
| 7:54–8:28 | empiezan las rondas | recompensa | B-roll largo de la batalla de baile [PEND] | |
| 8:32–9:12 | "valió queso la misión": sospechan que es él / su turno | giro + escalada | jump cut a gafas (8:31,5), A-cam lateral [PEND] | nueva amenaza para la premisa |
| 9:44–10:27 | **baila él** y gana la ronda | **clímax 1 / recompensa** | tomas largas sin cortar, subtítulo en cursiva entre asteriscos con la regla de los aplausos (10:10–10:19), **congelado + recorte neón azul + fondo B/N + calavera** en el momento de ganar (10:20–10:21) [OBS min_010] | se ve la acción completa; el congelado marca la victoria |
| 10:27–10:34 | "gané" → bracket a pantalla completa → "$3.000MXN" | recompensa | bracket con zoom lento (10:28–10:32), dinero 3D verde (10:32) [OBS] | marca el progreso como en un juego |
| 10:35–11:24 | llega el municipio; creen que él es el organizador | **giro** | A-cam de 18,7 s con reencuadres y gesto de "voltear" (10:46) [OBS], silencio de 0,67 s + depa vacío desaturado (11:13) [PEND imagen; silencio OBS] | tensión contada; el hueco a las 11:13 funciona de puntuación |
| 11:37–12:50 | segunda ronda: baila otra vez, nervios | escalada | B-roll desde atrás de 6–13 s (POV del amigo), silencio de 0,55 s + golpe (12:07) [PEND] | **posible fuga:** min 12 es lento y repite la acción de 9:44–10:27 |
| 12:49–13:33 | vs. chico sin camisa | escalada | tomas largas en mano [OBS min_013 en 13:00–13:09] | |
| 13:10–13:22 | **dilema:** quitarse la máscara para ganar o seguir de incógnito | **giro central** | A-cam con gafas, cuenta con los dedos ("número uno…") [OBS] | vuelve explícita la premisa; tiene costo |
| 13:34–14:07 | "me reconocen en esta ciudad" → decide no quitársela → **pierde** | resolución parcial | selfies con fans (13:39), B/N + aberración de la máscara (14:00–14:06) [PEND], dicho en 14:07 | la integridad de la misión es la recompensa |
| 14:20–15:32 | la final nocturna (el amigo), breakdance, público gritando "¡Oh!" | **clímax 2** | gran angular con viñeta, una toma de 23,8 s (15:00,5–15:24,3) [OBS min_015], nivel −12 a −14 LUFS | paga el avance de 0:18–0:21; plano largo = "estar ahí" |
| 15:33–15:46 | negro → camisa negra: "antes de contarles si me descubrieron…" + comentario de YouTube que critica (15:38) | **respiro / giro temático** | negro de 0,8 s, captura de comentario con desenfoque selectivo, ráfaga de 6 cortes de batalla (15:41–15:46) [OBS] | aplaza la respuesta y cambia de registro (lección) |
| 15:46–15:51 | texto en negro: "Vívelo hoy por que mañana será un recuerdo." | respiro | texto blanco pequeño centrado, 5 s; el audio baja a −22/−23 LUFS (15:48–15:50) [OBS] | silencio relativo antes del montaje |
| 15:51–16:53 | **montaje de memoria en marco VHS** (ver §5 y §8) | **recompensa emocional** | ≥ 58 cortes/min, marco REC, de B/N a color, sin voz, música hasta el fade (16:47–16:50) y 2,7 s de silencio (16:51,0–16:53,7) | la novedad constante sostiene el minuto sin voz |
| 16:54–17:20 | vuelve la A-cam: "sí me descubrieron", gracias, sale de cuadro | **cierre** | golpe de entrada (+39,6 LU a 16:53,8), un B-roll (17:04–17:07), plano vacío (17:18–17:20) [OBS min_017] | cierra el bucle de 0:02 |
| 17:21–17:40 | créditos que rebotan como salvapantallas | cierre | texto pequeño que cambia de posición ~1/s; golpes suaves en cada rebote [OBS] | guiño de "pantalla vieja", en línea con el VHS |

**Dónde podría perderse atención** (hipótesis de retención, sin datos de Studio):
- **5:17–5:43:** fracaso + reconocimiento. Parece final; lo rescata la tarjeta OBJETIVO a las 5:45.
- **6:13–6:49:** preparación larga en tomas de 11–13 s.
- **11:37–12:50:** se repite el "baila otra vez" con tomas largas desde atrás.
- **15:34–15:51:** el tono pasa de la aventura a la lección.

## 5. Edición
**Patrones con ejemplos:**
- **Jump cuts / reencuadres de la A-cam.** La A-cam (polo verde, depa blanco) se edita con saltos PM↔PP↔PG en vez de con tomas distintas:
  - 0:00 y 0:12: zoom-out desde PPP, como arranque de frase;
  - 10:42–11:01: varios reencuadres dentro de una "toma" del CSV;
  - 14:33 y 14:35: añadidos por el registro.
  - El **vestuario de la A-cam marca el capítulo**: verde normal = relato; gafas de sol = "algo va a salir mal / opinión" (1:56, 13:10–13:47); pasamontañas = riesgo (2:15–3:21, 11:26); camisa negra = lección (15:34).
- **Lo que dice → lo que se ve, de inmediato.** Cada vez que menciona algo, en ≤1 s aparece la prueba:
  - "publicación que decía" → flash + captura (0:28);
  - "sábado 23" → lupa (0:40);
  - "3 mil pesitos" → $3,000MXN (1:18);
  - "pasos que vimos en TikTok" → celular (1:30);
  - "permisos" → ilustración (3:00);
  - "gané / siguiente ronda" → bracket (10:28).
- **Reacciones:** casi no hay reacciones del protagonista insertadas en la acción. Las reacciones son del **público** (0:09–0:11, 15:24–15:27, gritos "¡Oh!").
- **B-roll:**
  - de noche, gran angular con viñeta (0:17, 14:20–15:32);
  - de día, tilt-shift y aberración cromática para las tomas "de ambiente" (2:11–2:15, 7:09–7:15, 10:38).
  - Los B-roll de la acción principal se dejan largos (10:00–10:27; 15:00–15:24).
- **Zoom digital vs corte real:**
  - zoom digital en capturas y gráficos (0:28 Instagram, 0:40 lupa, 10:28 bracket) y en la A-cam (0:00, 0:12);
  - corte real para cambiar de lugar o de personaje.
- **Transiciones:**
  - casi todo es corte seco;
  - flash blanco (0:02,8; 0:28,25; 6:49);
  - glitch (0:01; 2:03,9);
  - iris circular (0:03,5);
  - **negros como puntuación**: 0:05,9–0:07,2; 4:11–4:13; 8:00; 15:33; 15:46–15:51; 16:53.
- **Congelado + recorte** para marcar un "momento-trofeo" (1:49–1:52; 10:20–10:21).

**Tomas por rol/encuadre.** Recuento aproximado de las filas de `tomas.md`. La tabla completa está en [tomas.md](tomas.md).

| rol | cuántas (aprox.) | encuadre típico | duración típica | uso |
|---|---|---|---|---|
| A-cam (narración a cámara) | ~85 | PM fija, saltos a PP/PPP/PG | 1–10 s (hasta 18,7 s) | hilo del relato, confesión, chistes |
| B-roll de plaza/batalla (cámara en mano) | ~110 | PG/PM, gran angular o tilt-shift | 2–24 s | prueba, ambiente, clímax |
| Acción/diálogo con amigos y entrevistas | ~45 | PM en mano, subtítulo amarillo | 2–12 s | reparto, organizador |
| Insertos (Instagram, TikTok, comentario de YouTube) | ~8 | pantalla con zoom | 3–10 s | prueba documental |
| Gráfico a pantalla completa (permisos, bracket, créditos) | 3 | — | 5–19 s | explicar sin voz extra |
| Negros | 7 | — | 0,5–5,5 s | puntuación |
| Montaje VHS (clips de archivo) | ≥ 63 (49 en CSV + 14) | dentro del marco | 0,2–2 s | memoria / nostalgia |

## 6. Gráficos
**Sistema visual** [OBS en gancho, min_001, min_005, min_010, min_017]:
- **Palabras gigantes del gancho** (0:01,75–0:18,5):
  - sans ultranegrita redondeada, efecto 3D, contorno negro grueso + sombra;
  - centradas y **por delante** de la persona (tapan la cara: 0:02 DE, 0:03 CONCURSO);
  - patrón de color **rosa pastel → blanco** en dos fotogramas, en cada palabra (0:02,25 INCOGNIITO; 0:16,5 SERIA?; 0:17 COMO);
  - sin tildes (INCOGNIITO con doble I, SERIA?, SENTIRIAS?).
- **AURA:** letras 3D extruidas, blancas con **glow violeta/azul**. Entran letra a letra y salen hacia abajo con desenfoque.
- **Subtítulo base:**
  - sans negrita pequeña, blanca con contorno fino, abajo al centro, 2–4 palabras por bloque;
  - **amarillo** para los interlocutores; un bloque cian (14:14); **cursiva entre asteriscos** para la "regla" (10:10–10:19);
  - **no hay subtítulos** en el montaje VHS, ni en la despedida 17:00–17:20 [OBS min_017; el registro no lo anotó] ni en los créditos.
- **Iconos/objetos 3D estilo iOS:** lupa (0:40), calendarios (0:45; 2:04; 5:58), dinero verde neón $3,000MXN (1:18; 10:32), espía (5:46).
- **Lenguaje de videojuego:** HUD "00 VS 00" con caras de pescado y Shrek (1:36–1:48), contorno neón + **calavera** (1:41 rojo, 1:49 verde, 5:10 azul con rayos, 10:20 azul), bracket de torneo (10:28).
- **Paleta:** rosa/blanco/negro en las palabras; violeta/dorado del cartel del evento (se repite en AURA y en el bracket); verde neón para el dinero; amarillo neón para OBJETIVO.

**10 gráficos clave.** La tabla completa está en [graficos.md](graficos.md).

| # | TC | gráfico | sincronía |
|---|---|---|---|
| 1 | 0:01,75–0:03,75 | DE / INCOGNIITO / EN UN / CONCURSO | palabra a palabra con la voz ("de" 1,74 exacto; INCOGNIITO +0,25 s); cambia en cada corte |
| 2 | 0:03,5 | iris circular con clip de la multitud sobre CONCURSO | **adelanta** el corte a la plaza (3,75) [OBS aura_1] |
| 3 | 0:03,9–0:05,5 y 0:15,0–0:16,1 | AURA 3D con glow | "aura" 3,96; la segunda vez **adelanta** la palabra ~0,6 s y cruza el corte A-cam → plaza (15,1) |
| 4 | 0:16,25–0:18,5 | COMO SERIA? / COMO SENTIRIAS? | una palabra por golpe de voz; sale con motion blur justo al corte de la batalla nocturna |
| 5 | 0:40–0:44 | lupa 3D sobre la fecha | con "sábado… agosto"; entra con transición gradual |
| 6 | 0:45,5 y 0:47,1 | calendarios DOMINGO 23 / SÁBADO 22 | ±0,1 s con "domingo"; el segundo adelanta "sábado" 0,3 s |
| 7 | 1:18,4–1:19,4 | $3,000MXN verde 3D + flash verde | adelanta "mil pesos" 0,3 s; cae y se derrite |
| 8 | 1:36–1:48 | HUD VS | entra en el corte (1:36,1) con golpe (1:36,3) |
| 9 | 5:45,3–5:53 | OBJETIVO + texto + espía | sin palabra hablada: la tarjeta **sustituye** a la voz y a los subtítulos |
| 10 | 10:20–10:21 | congelado neón azul + B/N + calavera | golpe a las 10:18,1; marca el clímax de su baile |

Con mención aparte: el **marco VHS/REC** (15:51–16:53) y los **créditos que rebotan** (17:21–17:40), con golpes suaves en cada cambio de posición.

## 7. Rotoscopía y máscaras
**Duda 1 resuelta: AURA del gancho.**
- **0:03,75–0:05,75: el texto va DELANTE de la multitud, no detrás** [OBS `aura_1.jpg`, 6 fps]. Las letras tapan las cabezas de los bailarines centrales en todos los fotogramas (3,87–5,5). En 3,7 lo que se ve es el **iris circular que se expande** desde la "N" de CONCURSO, no una oclusión.
  - **Corrijo** el registro (`roto.md`), que lo daba como posible rotoscopía.
- **0:15,1–0:16,0: AQUÍ SÍ hay rotoscopía** [OBS `aura_2.jpg`, 8 fps]:
  - entre 15,125 y 15,5, el torso y los brazos del bailarín de pantalón gris quedan **por delante** de la "U" y la "R";
  - entre 15,625 y 16,0, la chica del vestido estampado tapa la base de la "U/R".
  - Se recorta la silueta del bailarín que está en el centro del plano, en cada fotograma (INF: roto por fotograma o segmentación IA), y el texto se mete entre la multitud del fondo y esa persona.
  - Dura ~0,9 s, en dos clips seguidos.
  - **Por qué ahí [INF]:** es la segunda aparición de AURA. La primera fue un texto plano encima. La segunda lo "mete en el mundo" justo antes de la pregunta "¿cómo sería?".
- **0:14,9–0:15,0 (A-cam):** las letras "A U" pasan **por delante** de la cara (la "A" tapa la nariz). No hay recorte.

**Otros efectos:**

| TC | efecto | delante / detrás | entrada/salida | obs/inf |
|---|---|---|---|---|
| 0:03,5–0:03,75 | iris circular con clip | círculo sobre el texto CONCURSO y la A-cam | crece hasta pantalla completa = transición | OBS |
| 1:04–1:05 | rayos eléctricos azules sobre el chico Shrek-Spiderman | rayos delante del cuerpo, fondo de vestidor | aparecen con el corte; salen al corte | OBS; INF: segmentación + glow |
| 1:41–1:42,9 | contorno neón rojo + calavera | contorno y calavera sobre el cuerpo y el HUD | pop | OBS |
| 1:49–1:52,9 | **congelado** de la pose del bailarín de pescado; silueta oscurecida + contorno verde + calavera | silueta sobre el depa, fondo desenfocado y aclarado | pop sobre el golpe | **OBS: pose idéntica en 4 fotogramas = congelado** (confirma la duda 3 del registro) |
| 5:09–5:10 | rayos azules + calavera sobre una bailarina | rayos delante | ~1 s | OBS min_005 |
| 5:29–5:39 | tarjeta vertical sobre el mismo clip ampliado y desenfocado | tarjeta delante | 10 s | OBS |
| 5:45–5:53 | fondo de B-roll desenfocado y oscurecido detrás de OBJETIVO | gráficos delante | progresivo | OBS |
| 6:04–6:06 | resplandor verde alrededor de J Daniel | glow | destello | [PEND] |
| 10:20–10:21 | **congelado** + silueta en neón azul a color + fondo B/N + calavera | sujeto recortado delante del fondo desaturado | corte seco con golpe (10:18,1) | OBS min_010 (2 fotogramas iguales) |
| 14:00–14:06 | B/N + aberración (la máscara) | — | desaturación progresiva | [PEND] |
| 15:38–15:41 | desenfoque selectivo de palabras en la captura de YouTube | máscara de blur | — | OBS min_015 |
| 15:51–16:53 | marco VHS de bordes redondeados con recuadro REC vacío abajo a la izquierda; clips dentro | marco delante, negro alrededor | fijo; termina vacío (16:51–16:53) | OBS |

La duda 2 del registro (máscara en 11:15–11:21) **no la verifiqué** [PEND]. En 13:00–13:59 la máscara del protagonista es una cabeza calva rosada que se ve real y no compuesta [OBS min_013].

## 8. Sonido
Sin escucharlo. Todo es **indirecto**: sale de nivel, silencios, golpes y transcripción.
- **Mezcla:** −14,0 LUFS integrados, LRA 11,1 LU, pico +1,1 dBFS (posible clipping en el arranque).
- **Gancho:**
  - arranque en seco desde el silencio (0:00,4, +112 LU);
  - energía alta (−9 a −12 LUFS en 0:03–0:06);
  - **hueco a −35 LUFS durante el negro (0:06,5–0:07,2)** [OBS en loudness; corrijo `sonido.md`, que no lo dio como hueco sonoro];
  - vuelta con golpe (0:07,3);
  - la batalla nocturna (0:19–0:21,6) es lo más fuerte del gancho (−6,5 a −8,6): **sonido real del público** como prueba;
  - al pasar a la A-cam (0:22–0:30) la mezcla baja a −17/−21: voz calmada.
- **Silencios como puntuación:** 1:25,8 (0,38 s, antes de la pantalla encogida); 11:13,0 (0,67 s, con plano vacío desaturado); 12:06,9 (0,55 s + golpe a 12:07,5); 16:51,0–16:53,7 (**2,69 s**, marco VHS vacío).
- **Golpes sincronizados con gráficos:** HUD a 1:36,3; permisos a 3:00,5; congelado-neón a 10:18,1; bracket y dinero a 10:32,2–10:34,2. Créditos: un golpe suave por rebote (17:21,5; 17:23,2; 17:26,9…).
- **Energía por sección:** el cuerpo del video está en −16/−18 LUFS. **Sube en los min 13–15 (−12,3 / −13,8 / −12,7)**, que son la batalla nocturna con música densa y público.
- **Montaje VHS [OBS nivel + transcripción]:**
  - la voz del narrador **desaparece** de 15:46 a 17:04 (Whisper solo recoge un fragmento de archivo a las 15:57,8);
  - el nivel se mantiene **−12 a −15 LUFS de 15:52 a ~16:28** (música presente, posiblemente con audio de los clips: el clip de un youtuber con "Hola, soy…" en 15:52 sugiere audio original) [INF];
  - baja poco a poco a −18 (16:40–16:46);
  - **fade a −33 (16:47–16:50)** y **silencio total 2,7 s (16:51,0–16:53,7)**.
  - Vuelve con el **mayor golpe del video que no es el arranque: +39,6 LU a las 16:53,8**, que es la voz de la despedida.
- **Ritmo de corte a pulso:** en 16:02,9–16:12,6 los cortes caen cada **~0,43–0,44 s** de forma regular (≈ 138 BPM, o 69 BPM a medio tiempo) [OBS en CSV/scene]. Eso sugiere **corte a tempo de la música** [INF].
- **Ducking:** no se puede medir sin separar pistas. Lo que se ve es que la voz mantiene el nivel y la música sube cuando no hay habla (13:00–16:00) [INF].

Detalle completo en [sonido.md](sonido.md).

## 9. Color y contraste
- **Dos looks claros** [OBS]:
  1. **A-cam:** depa blanco muy luminoso, piel natural, polo verde saturado como único color fuerte. Contraste bajo; el blanco del fondo hace que destaquen la cara y el verde.
  2. **B-roll:**
     - de día: saturado, con tilt-shift/aberración RGB y flares de color en el gancho;
     - de noche: cálido (farolas amarillas), gran angular con viñeta oscura, flashes de celular como puntos de luz.
- **Blanco** como transición (flashes 0:02,8, 0:28,25) y como fondo de "pantalla limpia" (captura de Instagram sobre blanco).
- **Rojo:** casi solo en los calendarios iOS y en el contorno neón (1:41). **Verde neón** para el dinero; **violeta** como color "aura" (glow, cartel, bracket).
- **Contraste de los gráficos sobre la imagen:** todos con contorno negro grueso o glow. Sobre B-roll muy cargado, el texto blanco con extrusión gris sigue leyéndose (0:04–0:05). Cuando el texto es largo (OBJETIVO), **desenfoca y oscurece el fondo** (5:46–5:53) en vez de poner una caja.
- **B/N como marca emocional:** 10:20 (victoria congelada), 11:13 (vacío), 14:00 (máscara), 15:51–15:55 (inicio del montaje en B/N que pasa a color).
- **Tramos que funcionan sin efectos:**
  - **0:21–0:28** (A-cam fija de 7 s): el contenido es la anécdota y la expresión.
  - **10:00–10:27** (su baile): la toma larga y el público reaccionando bastan; el único efecto llega al final (10:20).
  - **10:42–11:01** (18,7 s a cámara): tensión solo con gesto (el giro de hombro a 10:46).
  - **13:10–13:22** (el dilema): gafas, dedos contando y nada más.
  - **15:00–15:24** (breakdance nocturno, 23,8 s): el gran angular y el grito del público son el "efecto".
  - **Por qué funcionan [INF]:** porque hay algo en juego (ganar, que lo descubran, que cancelen) o una acción que hay que ver entera. Los efectos se reservan para las transiciones y los "trofeos".

## 10. Técnicas transferibles a Pana Topete
- **Promesa en palabras gigantes, una por cada golpe de voz →** en los primeros 5 s de un video de reto o experiencia → partir la frase de la premisa en 4–6 palabras con tipografía 3D de contorno grueso, cambiando en cada corte. Cada palabra sobre una prueba visual distinta: tú disfrazado, el lugar, la gente. Ref. 0:01,75–0:05,5.
- **Texto metido "dentro" del lugar con rotoscopía, solo una vez y en la segunda aparición →** cuando la palabra clave del tema se repite → la primera vez plana encima; la segunda, detrás de una persona del B-roll propio (recorte de la silueta ~1 s). Ref. 0:15,1–0:16,0.
- **Negro + hueco de audio de ~1 s después del bloque de promesa →** cerrar el "tráiler" y empezar el relato → negro de 1–1,5 s con la música bajada ~25 dB y volver a cámara con un golpe. Ref. 0:05,9–0:07,3.
- **Tarjeta de OBJETIVO a mitad del video cuando la premisa parece agotada →** después de un fracaso o un "ya se acabó" → título neón + una línea de misión que aparece letra a letra, sobre tu B-roll desenfocado y oscurecido. Así se reinicia la segunda mitad. Ref. 5:45–5:53 (después del fracaso de 5:03–5:28).
- **Aplazar en voz alta la respuesta a la pregunta del gancho →** antes de un cierre emotivo o una lección → "antes de contarles si…", y responder justo después del montaje final. Ref. 15:33,7 → 17:04,8.
- **Congelado + silueta neón + fondo B/N + icono en los momentos-trofeo →** cuando ganas, aciertas o fallas en tu propio material → 1–2 s de congelado con contorno de color y un golpe sonoro. No más de 4–5 veces por video. Ref. 1:49, 10:20.
- **Montaje de memoria en marco de cámara vieja, cortado a tempo, sin voz →** cierre de un video de experiencia → 45–60 s de clips propios (y archivo si los derechos lo permiten) dentro de un marco REC. Al principio cortes cada ~0,43 s; al final, que vuelvan al material del día, rótulo con el año, fade y 2–3 s de silencio antes de despedirte. Ref. 15:51–16:53.
- **Vestuario o accesorio de la cámara principal = capítulo →** en el relato a cámara de un video largo → cambiar gafas, gorra o camiseta según el tono (relato / opinión / riesgo / lección). El espectador nota el cambio de "acto" sin rótulos. Ref. 1:56 (gafas), 2:15 (pasamontañas), 15:34 (camisa negra).

## 11. Pendiente / dudas
- **Total de tomas.** Faltan ~45 s del montaje VHS por revisar a 5 fps. El total verificado es ≥ 327; la estimación es 330–360. Tampoco contrasté uno a uno los jump cuts de la A-cam.
- **Hojas sin ver.** No vi `min_000`, `002–004`, `006–009`, `011`, `012`, `014` ni `016`. Los beats de esos minutos (permisos 3:00, entrevistas, día 2, patrullas, 11:13, 12:07, 14:00) vienen del registro y la transcripción.
- **Duda 2 del registro sin verificar:** la máscara en la A-cam a las 11:15–11:21.
- **Duda 4 (montaje sin voz):** está confirmada la ausencia de narración y que hay audio sostenido. Lo que no se puede decir sin escuchar es si es música, audio original de los clips o ambas cosas. El tempo (~0,43 s) apunta a música con cortes a tempo [INF].
- **Clips de terceros en el montaje** (Minecraft, iCarly, Xbox 360, GTA SA, PvZ, Gangnam Style, Nyan Cat, un youtuber conocido): para replicar la técnica con Pana Topete, usar material propio o con licencia.
- **Retención:** no hay métricas de YouTube Studio. Todo lo de fugas y reenganches es hipótesis.


---
# Video 07_pCmkB6wJzSI

## ficha

# Ficha — 07_pCmkB6wJzSI · "Comí Solo Comida Rápida por un Día pero Mi Presupuesto se Duplica Cada Hora" (J Daniel)

## 1. Encabezado
- **Enlace:** https://www.youtube.com/watch?v=pCmkB6wJzSI · **Duración:** 19:41 (1181,11 s) · **Publicado:** 2026-08-20
- **Fuente:** copia local 720p (`video.mp4`, 1280×720, 29,97 fps).
- **Cobertura real de esta ficha:**
  - Vistas por mí: hojas `gancho_1..4` (0–29,75 s a 4 fps) y `min_004`, `min_008`, `min_011`, `min_013`, `min_015`, `min_019` (1 fps).
  - Datos: `tomas_v2.csv`, `metricas.json → v2_graduales`, `audio/voz.tsv`, `golpes.tsv`, `cama.tsv` (0–35 s).
  - Registro del otro agente (`tomas.md`, `graficos.md`, `roto.md`, `sonido.md`, `resumen_registro.md`): lo verifiqué en los tramos que cito. Donde no coincide, lo corrijo y lo marco **[CORREGIDO]**.
- **No visto por mí:** hojas `min_000–003`, `min_005–007`, `min_009`, `min_010`, `min_012`, `min_014`, `min_016–018`, las `tomas_*` y los fotogramas de `extra/`. Lo que cito de esos tramos viene del registro y lleva **[PEND]**. Tampoco vi 29,75–31,3 s (fuera de `gancho_4`): el texto "EL VIDEO SE ACABA DE INMEDIATO" sale del registro a 10 fps.
- **Audio:** no lo escuché. Todo lo sonoro sale de nivel, espectro, golpes, `cama.tsv` y transcripción.

## 2. Números

### 2.1 Tomas reales y margen
| fuente | tomas |
|---|---|
| `tomas_v2.csv` (205 cortes duros + 7 graduales) | 212 |
| Falsos positivos (registro): T142 (8:53,3, solo cambia la tarjeta verde), T157 y T158 (11:03–11:07, flash + confeti sobre el mismo selfie). Confirmo T157/T158 en `min_011` y T142 en `min_008` [OBS] | −3 |
| Cortes ocultos añadidos por el registro (23, ±1 s; incluye el desenfoque radial de 8:51,3, que veo en `min_008`) | +23 |
| **Total de trabajo** | **232** |
| **Estimación con margen** | **230–240** |

**Por qué hay margen.**
- **Faltan cortes en los tramos lentos [OBS, CORREGIDO].** En `min_015` hay un corte que nadie marcó: de las cajas vacías de KFC a Jonathan sentado (~15:30). La T185, en cambio, va de 15:24,4 a 15:37 como si fuera un solo plano de la cubeta. Además, el inserto de cajas vacías de 15:24–15:29 parece tener 1–2 saltos (cubeta → caja de papas → vaso de puré). Solo en ese minuto faltan entre 1 y 3 cortes.
- **Planos largos a mano.** En 1:00–1:26 y 2:00–2:30 un salto de postura puede pasar inadvertido a 1 fps [PEND, no vi esas hojas].
- **Lo que sí es real.** La toma más larga (T177, 13:11,7–14:04,6, 52,9 s) es de verdad un plano continuo. Sin embargo, el registro la describe mal **[CORREGIDO]**. Dice "cubeta KFC cenital, B-roll", pero en `min_013` se ve un **plano fijo general de los dos en la mesa con las cubetas**, encuadre idéntico de 13:12 a 13:59 y conversación continua. La cubeta cenital es solo 13:02–13:11.
- **Conclusión.** 232 es un mínimo razonable. El error está casi todo del lado de "faltan cortes" en 9:00–19:00, no en el gancho.

### 2.2 Ritmo por tramo (recalculado con las correcciones: −3 FP, +23 añadidos)
| tramo | tomas | mediana toma | cortes/min | `v2_graduales` sin corregir |
|---|---|---|---|---|
| Global | 232 | 3,51 s (media 5,09 s) | 11,8 | 212 · 3,55 s |
| Gancho 0–30 s | 16 | 0,66 s | 30 | igual |
| Gancho 30–60 s | 9 | 2,5 s | 18 | igual |
| Desarrollo 1:00–17:41 | 190 | 3,55 s | 11,4 | 172 · 3,65 s · 10,3 |
| Cierre (últimos 2 min, 17:41–19:41) | 17 | 6,08 s | 8,5 | 15 · 6,08 s · 7,5 |

Los 23 añadidos caen casi todos en el desarrollo. Por eso el gancho no cambia y el desarrollo sube de 10,3 a 11,4 cortes/min.

### 2.3 Minutos extremos (por_minuto corregido)
| | minuto | cortes | mediana | qué pasa |
|---|---|---|---|---|
| Rápido 1 | 0:00–1:00 | 24 | 1,67 s | Flash de 7 productos a 0,3–0,5 s (1,87–4,61), cadena de logos, ruleta, papelitos y reglas, y entrada a McDonald's con POV de mostrador (0:43) [OBS en gancho; 30–60 s del registro] |
| Rápido 2 | 2:00–3:00 | 23 | 1,8 s | Subway: el ticket, el tocino "edulcolorante" (2:26–2:38), la reacción "no, perdón" (golpe +18,2 LU a 2:28,8), el cartel B/N "SE BUSCAN" (2:49) y la llegada a Starbucks (3:00) **[PEND]** |
| Rápido 3 | 1:00–2:00 | 18 | 1,9 s | Charla en McDonald's con jump cuts cortos (0,4–1,3 s, T24–T31), primer "x2" $5→$10 (1:26) y llegada a Subway (1:45) **[PEND]** |
| (empatados) | 4:00 y 8:00 | 17 | 3,6 / 2,7 s | 4:00 tiene ticket, rótulo PRODUCTO, tarjeta REGLAS y recordatorio de la nota [OBS `min_004`]. 8:00 tiene pizza Little Caesars, $320 y +2,000 CAL, y el radial a $320 x2 [OBS `min_008`] |
| Lento 1 | 10:00–11:00 | 3 | 7,2 s | OXXO: comen dulces en la mesa de noche, con tomas de 22,8 s (9:57,8) y 36,9 s (10:23). Hay charla sobre "niños en África" **[PEND, sin hoja]** |
| Lento 2 | 13:00–14:00 | 3 | 7,3 s | KFC: plano fijo general de 52,9 s. Reparten cubetas, hablan de engordar y huelen la ensalada (13:56–14:01) [OBS `min_013`] |
| Lento 3 | 15:00–16:00 | 4 (real 5–7) | 14,7 s | Selfie de 16,8 s "me siento más gordo" con $1,280 (15:16), cubetas vacías como prueba (15:24) y revelación de tacos en una toma de 36,7 s (15:37–16:13) [OBS `min_015`] |

**Cuándo acelera y cuándo respira [INF].**
- **Acelera** cuando hay que *vender la mecánica* (0–1:00) o *cambiar de lugar o de cifra*. Cada cambio de restaurante mete un paquete fijo: papelito → fachada/HUD → tarjeta verde → rótulo PRODUCTO. Los ejemplos son 4:46–4:59 y 11:37–11:53.
- **Respira** a partir de ~9:00, cuando la comida ya es pesada (OXXO, KFC, tacos). El humor sale de la conversación entre los dos y del cansancio real. Ahí el montaje deja correr planos fijos largos (13:12–14:04, 15:37–16:13).
- La bajada de ritmo es **gradual y casi lineal**, de 24 cortes/min en el minuto 0 a 3–6 en los minutos 13–17. Coincide con la noche y con una caída de sonoridad de ~4–6 LU desde 8:00 (registro, `loudness.tsv`). La sensación de "cansancio" del reto se refleja en el ritmo.

## 3. Primeros 30 s segundo a segundo
Fuente: `gancho_1..4` [OBS] + `voz.tsv` + `golpes.tsv`. Subtítulos: blancos, muy pequeños, abajo, desde 4,6 s.

| s | imagen | texto/gráfico | sonido | función |
|---|---|---|---|---|
| 0 | T1 0–0,2: ojo de Daniel en primerísimo plano, desenfocado. Corte a selfie en coche (0,2) | sin subtítulo | voz entra a 0,4 desde silencio (golpe +108 LU) | promesa (formato: "un día solo comida rápida") |
| 1 | Selfie en coche, gesto exagerado | — | voz continua | promesa |
| 2 | 1,87: flash blanco a B-roll de cookie straw en el coche. 2,40: paleta Santa Clara | logos de marca arriba-derecha (Starbucks, Santa Clara) | cada corte cae en una sílaba ("comida", "rápida") | prueba (avance de lo que se va a comer) |
| 3 | 2,67 poppers Carl's Jr · 3,00 pizza Little Caesars · 3,34 dulces OXXO, cada uno quemado en blanco | logos Carl's Jr, Little Caesars, OXXO | voz "por todo" | prueba |
| 4 | 3,70 cubeta KFC · 4,07 tacos · 4,61 corte seco a fondo azul | logo KFC, emoji de taco. Subtítulo arranca 4,6 | "un día" | prueba → promesa |
| 5 | Fondo azul: cadena de logos que aparecen con pop | $20 (McD), $40 (Subway), $80 (Starbucks) en verde lima con "x2" | "pero cada hora" | promesa (la mecánica) |
| 6 | Paneo con desenfoque de movimiento a la derecha | $160 Santa Clara, $320 Carl's Jr, $640 Little Caesars | "nuestro presupuesto" | promesa |
| 7 | OXXO y KFC, y luego signos | **$??? / $????** | "se va a duplicar" | **curiosidad abierta** (¿hasta cuánto?) |
| 8 | 7,77 ruleta de premios en fondo morado, entra con escala y gira | $0, $8,000, $50, $1,000, $5, $300 | "empezando con tan" | curiosidad |
| 9 | Ruleta girando con desenfoque | — | "solo cinco" | curiosidad |
| 10 | 10,25 la ruleta se detiene en **$5** y zoom-in hasta llenar | $5 | "pesitos" (10,44), sin golpe medido | prueba (cifra inicial) |
| 11 | Ruleta en $5 sostenida | — | fin de frase 11,6 | respiro de 0,8 s |
| 12 | 12,38 corte a selfie en terraza agitando un vaso metálico | "a ver vamos a ver" | cama alta sin ritmo en 10–15 s (-9,6 dBFS en huecos) | curiosidad (qué restaurante toca) |
| 13 | Ríe y agita el vaso hacia cámara | "qué restaurante toca" | — | curiosidad |
| 14 | Mete la mano en el vaso | "para iniciar" | — | curiosidad |
| 15 | Saca el papel y lo mira | "empezando por" | — | curiosidad |
| 16 | 16,62 papelito "Mcdonalds" a mano en primer plano con fondo desenfocado | papel cuadriculado, letra roja | "McDonald's" | **cierra la curiosidad 1** |
| 17 | 17,40–17,8 el papelito se funde y vuela sobre la fachada real [OBS, **CORREGIDO**: el registro dice "whip"; es un encadenado papel→letrero] | — | "y es que panas" | prueba (lugar real) |
| 18 | Fachada McDonald's, contrapicado, humo/polvo VFX abajo-izquierda, push-in lento | — | — | prueba |
| 19 | 19,35 selfie con el vaso. 19,5 el vaso se tiñe de verde con un aro de resalte | — | "aquí en esta tacita" | explica la mecánica |
| 20 | El vaso vuelve a gris. 20,6 entra el sticker de Starbucks | stickers con borde blanco | "tengo" | promesa (todas las opciones) |
| 21 | Entran Subway, KFC, Carl's Jr, Santa Clara y McDonald's cae desde arriba | 6 stickers alrededor de la cara | "todos los restaurantes" | promesa |
| 22 | Stickers fijos, gesto de mano | — | "de comida rápida" | promesa |
| 23 | Stickers salen con desenfoque (23,4–23,95) | — | "de mi ciudad", "y una nota" | transición |
| 24 | 24,1 papelito "tu mamá es hombre" entra doblado desde arriba-izquierda y se alisa. Fondo desenfocado y oscurecido | manuscrito azul en hoja rasgada | "que dice" | **curiosidad abierta 2** (la "muerte súbita") |
| 25 | Papel a 60 % de ancho | "tu mamá es hombre" | — | curiosidad |
| 26 | 26,53 corte a Daniel con las manos abiertas | "si sale" | — | promesa de riesgo |
| 27 | Gesto continuo | "esa nota de tu mamá" | golpe 27,0 (+9,1 LU) ~0,5 s tras el corte | promesa de riesgo |
| 28 | Idem | "es hombre" | — | — |
| 29 | 29,30 corte duro a B/N y "EL" en rosa, luego "VIDEO" | palabras gigantes al centro, rosa → blanco | sincronía palabra a palabra (±0,15 s) | **stake**: el video puede terminar |
| 30 | (registro) "SE ACABA / DE / INMEDIATO" hasta 31,3 | — | — | stake |

**Qué promete.** Un día entero de comida rápida con presupuesto que se duplica cada hora, desde $5 (10,25 s) hasta un posible **$10,000** (tarjeta a 0:37,3–0:39,4). Hay dos condiciones de pérdida: la nota "tu mamá es hombre" (24–31 s) y la regla de comer todo, que se añade a 4:19.

**Cuándo lo demuestra.**
- Primer gasto: HUD $5 a 0:40 y pedido en McDonald's a 0:43.
- Primer "x2": $5→$10 a 1:26 **[PEND]**.
- La escalada se ve en tarjetas verdes: $320 x2 (8:53), $640 x2 (11:30) y $1,280 (15:16 y 15:52) [OBS].

**Curiosidades abiertas y cierre.**
- (1) *¿Hasta cuánto llegan?* Abierta con "$????" (7,0 s). Se cierra a **19:08**: se rinden en el nivel $1,280 (tacos). Ya habían mencionado el siguiente, "irnos al de 2,400" (17:58).
- (2) *¿Saldrá la nota?* Se reaviva a 4:51–4:53: el papel aparece a pantalla y el plano se tiñe de rojo con "se acaba el reto" [OBS `min_004`]. Es un recordatorio o falsa alarma, porque a 4:56 sigue con Santa Clara. La nota no vuelve a salir en lo que vi y no se cierra explícitamente **[PEND]**.
- (3) La regla de comer todo (4:19) es la que realmente cierra el video: pierden por no poder terminar los tacos (19:06–19:27).

## 4. Mapa narrativo (desde 0:31)
| TC | beat | tipo | recurso de edición usado | hipótesis de retención |
|---|---|---|---|---|
| 0:33–0:43 | "si siguen saliendo… hasta $10,000" | escalada | papelitos de lugares sobre la cara, tarjeta $10,000 con plano teñido de verde y HUD $5 | Pone el techo absurdo para que el espectador quiera ver cuánto llegan |
| 0:43–1:45 | McDonald's ($5) | recompensa | POV de mostrador, nombres JDANIEL/VENDEDOR, B/N de risa (0:48), "PRODUCTO EDULCOLORANTE", tarjeta $0 | Primer chiste (consiguen algo gratis). Ritmo de jump cuts alto |
| 1:45–3:00 | Subway ($10) | escalada | HUD + cadena de logos, ticket a cámara y "SE BUSCAN" B/N (2:49) **[PEND]** | Minuto más rápido después del gancho |
| 3:00–4:45 | Starbucks ($20) | recompensa | drive-thru, ticket, rótulo COOKIE STRAW (4:05), tarjeta REGLAS (4:19,4) tras whip, $1,000 (4:25), nota 8/10 (4:36), brillo sobre la cara (4:39–4:45) [OBS] | Las REGLAS entran a los 4:19, justo cuando la novedad baja: **reenganche** |
| 4:46–4:56 | Sacan el siguiente papel | giro (falso) | papel "tu mamá es hombre" reutilizado, tinte rojo (4:53) y luego HUD Santa Clara (4:56) [OBS] | Mini-susto que recuerda el riesgo. **Reenganche** a ~5 min |
| 4:56–6:00 | Santa Clara ($40) | recompensa | paleta, meme del gato (5:45), "es chiquita pero la recuerdas" B/N (5:50), tarjetas $40→$1,000 (5:27) **[PEND]** | Humor con memes en el tramo medio |
| 6:00–7:20 | Carl's Jr ($80) | recompensa | papelito, captura de Google Traductor (6:21) y 10/10 (6:52) **[PEND]** | — |
| 7:20–8:50 | Little Caesars ($160) | escalada | Carplay con música diegética (7:28), pizza, $320 (8:14), plano general en terraza al atardecer (8:17) y **+2,000 CAL** (8:41) [OBS] | El contador de calorías añade una segunda escalada (el cuerpo) |
| 8:51–9:05 | "Por fin" → $320 | giro de sección | **desenfoque radial** (8:51) a Daniel sobre negro con $160→$320 x2 (8:52–8:54), y luego Jonathan de noche (8:57) [OBS] | Cambio de día a noche y paso a la segunda mitad. Fuerte reenganche a la mitad del video |
| 9:05–11:30 | OXXO ($320) | respiro | dulces en la mesa, tomas de 22–37 s, cuenta regresiva 3-2-1 (10:58), confeti con flash (11:03), empaques vacíos como prueba (11:07) y B/N "mi abuelo es diabético" (11:20) [OBS 11:00–11:30] | **Riesgo de pérdida de atención 9:57–10:59**: el minuto 10 tiene 3 cortes y no hay cifra nueva. El confeti de 11:03 lo recupera |
| 11:29–11:37 | $160 → $640 x2 | escalada | tarjetas verdes sobre selfie [OBS] | — |
| 11:37–12:10 | Papelito KFC | giro | nuevo escenario oscuro, silencio de 0,85 s (11:43), grito "KFC güey" (11:44,6, +19,8 LU), papel en push-in con la cadena de logos completa abajo (11:48–11:53) [OBS] | Silencio → grito → gráfico: la mejor sincronía sonora del tramo medio |
| 12:10–15:00 | KFC ($640) | respiro | cubeta cenital (13:02–13:11) y **plano fijo de 52,9 s** de los dos en la mesa (13:12–14:04) [OBS] | Funciona por la química: "cada quien su cubeta", "huele a…". **Riesgo** para quien no conecta con los personajes: 1 minuto sin gráficos |
| 15:00–15:37 | "Me siento más gordo" + prueba | respiro → escalada | selfie larga, $1,280 (15:16), inserto de cubetas vacías (15:24–15:29) [OBS] | La prueba de que se lo comieron todo mantiene la credibilidad |
| 15:37–16:13 | Papelito: tacos $1,280 | giro / clímax | una toma de 36,7 s sin cortar. Silencio de 1,06 s (15:48,8), luego "¡No!" con el golpe mayor del video (+30,7 LU, 15:50,2) y $1,280 a las 15:52 [OBS] | **Clímax emocional**. No se corta la reacción y el gráfico llega 2 s después del grito |
| 16:14–18:50 | Taquería y 80 tacos | escalada | POV de mostrador (16:38), charolas, $2,400 deformada (17:59–18:06) y prueba del primer taco (18:23, grito) **[PEND, sin hojas]** | Tomas de 8 s de mediana: **riesgo de caída** 16:30–17:50 |
| 18:50–19:06 | "Cada vez más locas" | reenganche falso | selfie: Daniel promete seguir y Jonathan dice "está pesado" (19:02) [OBS] | Hace creer que siguen |
| 19:06–19:30 | "Hemos perdido el reto" | cierre | inserto de las charolas de tacos sin terminar (19:06–19:12) bajo "lamentablemente", whip borroso (19:13), confesión "100% reales y honestos" (19:15) y charolas apiladas (19:28) [OBS] | Cierre por honestidad: la derrota se presenta como prueba de que el video es real |
| 19:30,65–19:41 | Pantalla final | cierre | tarjeta papel craft, botón Suscríbete y dos espacios rojos para elementos finales [OBS] | Música probable (`cama.tsv`) |

## 5. Edición
**Patrones de corte (con TC).**
- **Flash-montaje de producto con flash blanco** (1,87–4,61): 7 tomas de 0,27–0,53 s. Cada una quemada en blanco con el logo arriba-derecha y cada corte cae en una sílaba de la frase [OBS].
- **Jump cuts en selfie** para quitar aire en las charlas (T24–T31, 0:57–1:13, tomas de 0,4–4,7 s) **[PEND]**.
- **POV de mostrador** al pedir: cámara mirando al techo y al vendedor, con rótulos de nombre (0:43, 16:38) **[PEND]**.
- **Inserto de prueba**: empaques vacíos (11:07–11:14), cubetas vacías (15:24–15:29) y charolas sin terminar (19:06–19:12). Siempre justo después de una afirmación de los dos ("para que vean que no mentimos", 11:10) [OBS].
- **Zoom digital/transición**: el desenfoque radial de 8:51 es el único golpe de transición grande del cuerpo del video. El push-in sobre el papel KFC (11:49) y el punch-in a "+2,000 CAL" (8:41) completan los zooms [OBS].
- **Cortes reales vs zoom**: el video casi no usa zoom digital como sustituto de corte. El ritmo viene de cortes secos y de gráficos que entran sobre el mismo plano (tarjetas verdes). Esos gráficos generan "falsos cortes" para el detector (T142).
- **Planos fijos de trípode** en la segunda mitad: 8:17 terraza, 13:12–14:04 KFC y 14:04–15:00 [OBS 13:12–14:00]. Cambian el lenguaje de selfie a "observacional".

**Tomas por rol/encuadre** (resumen; tabla completa en [`tomas.md`](tomas.md)).
| rol | dónde domina | encuadre típico | nota |
|---|---|---|---|
| A-cámara (selfie de Daniel) | todo; 0:12–0:43, 8:52–9:05, 15:01–16:13, 19:13–19:30 | PMC/PP a mano, gran angular | eje del video |
| Acción (pedir, comer) | McD, Subway, tacos | POV y PM a mano | — |
| Reacción (Jonathan) | 4:23–4:38, 11:15–11:23, 14:38–15:00 | PMC fija o a mano | chistes en B/N (5:40, 11:20) |
| B-roll/inserto | gancho y cada local | detalle de producto, ticket, papelito | papelito = bisagra entre locales |
| Gráfico a pantalla completa | 4,6–12,4 s, 19:30,65–19:41 | — | solo en gancho y pantalla final |

## 6. Gráficos
**Sistema visual** (detalle en [`graficos.md`](graficos.md)).
- **Nivel 1, la cifra.** Tarjeta de dinero verde neón con brillo, "MXN" pequeño y "x2" blanco. Va al centro, tapa a menudo los ojos y **tiñe todo el plano de verde** (4:00, 8:14, 8:52–8:54, 11:29–11:31, 15:16, 15:52) [OBS]. Es el gráfico más repetido (≥35).
- **Nivel 2, el progreso.** HUD con cápsula de color de marca, logo y monto arriba-izquierda, más una cadena de logos con siluetas de lo que falta abajo-izquierda (4:56, 11:48–11:53) [OBS]. Es un "mapa del juego" permanente.
- **Nivel 3, la información.** Rótulo "PRODUCTO" en caja azul (4:05) y nombres JDANIEL/VENDEDOR.
- **Nivel 4, el chiste.** Notas tipo 8/10 (4:36, blanco con contorno), memes (5:45) y frases en B/N con palabras amarillas (5:50).
- **Subtítulos** blancos, muy pequeños (~3 % de alto), de 2–4 palabras, con palabras clave en amarillo desde ~4:15 (4:33 "esta muy bueno", 13:46) [OBS].
- **Tipografías.** Sans redondeada gruesa para las cifras; sans bold para "EL VIDEO SE ACABA"; "REGLAS" en rojo grueso con borde; manuscrito real en los papelitos.

**10 gráficos clave.**
| # | TC | gráfico | sincronía |
|---|---|---|---|
| 1 | 1,87–4,61 | logos de marca sobre flashes de producto | cada logo cambia con el corte, en sílaba [OBS] |
| 2 | 4,61–7,77 | cadena de logos con $20→$???? | cada logo entra con la palabra ("cada" → Subway 4,9; "se va a duplicar" → $???) |
| 3 | 7,77–12,38 | ruleta | se detiene en $5 (10,25) 0,2 s antes de "pesitos" (10,44) [OBS] |
| 4 | 19,5–20,4 | vaso teñido de verde con aro | "tacita" 20,22 |
| 5 | 20,6–23,95 | 6 stickers de logos | uno por palabra de "todos los restaurantes" |
| 6 | 24,1–26,5 | papelito "tu mamá es hombre" | entra con "dice" (24,4) y sale con el corte (26,53) |
| 7 | 29,3–31,3 | "EL VIDEO SE ACABA DE INMEDIATO" sobre B/N | palabra a palabra, ±0,15 s (registro) |
| 8 | 37,3–39,4 | $10,000 MXN | "10 mil pesos" 37,7–38,2 |
| 9 | 4:19,4–4:23,3 | tarjeta REGLAS con iconos de cubiertos que se apagan | "REGLAS" aparece con "es" (259,4) y los iconos se ponen grises con "perdemos" [OBS `min_004`] |
| 10 | 8:51–8:54 | desenfoque radial + $160→$320 x2 | "por fin" (8:50,8) y "320 pesos" (8:51,6) [OBS] |

Extras con función narrativa: el contador de calorías (8:41) y el $1,280 (15:52) sobre el grito.

## 7. Rotoscopía y máscaras
Detalle en [`roto.md`](roto.md). **No hay rotoscopía de persona observable.**
- **0:19,5–0:20,5 vaso recoloreado con aro** [OBS]. Delante va el vaso verde y detrás Daniel. Entra con el aro y sale volviendo a gris. [INF] máscara con tracker sobre el vaso. Señala el "objeto mágico" del formato.
- **0:20,6–0:23,95 stickers** [OBS]. Siempre delante de la persona, sin recorte. Son capas simples con borde blanco y sombra.
- **0:24,1–0:26,5 y 4:51–4:52 papelito con fondo desenfocado y oscurecido** [OBS]. Delante el papel, detrás todo el plano desenfocado. Es un desenfoque global, no una máscara.
- **0:29,3–0:31,3 texto gigante sobre B/N.** El texto va delante y la persona detrás (registro a 10 fps). No hay efecto "persona delante del texto".
- **11:03–11:06 confeti** [OBS en `min_011`: confeti delante de la cara]. Que algunas partículas queden detrás del brazo lo sugiere el registro, pero no lo confirmo a 1 fps **[PEND]**.
- **17:59–18:06 "$2,400" deformado detrás o delante de Jonathan**: no concluyente **[PEND]**.
- Lectura [INF]: el editor gasta el esfuerzo en **gráficos de capa simple y muchos**, no en máscaras. Es barato de producir y replicable.

## 8. Sonido
Todo indirecto (sin escuchar). Detalle en [`sonido.md`](sonido.md).
- **Música.**
  - `cama.tsv` no muestra pulso rítmico bajo la voz en el gancho (ritmo_score 0,10–0,30 en 0–35 s). En 10–15 s la cama es alta sin ritmo (−9,6 dBFS en huecos): ambiente o música suave, no concluyente.
  - Música de edición **probable solo en la pantalla final** (19:30–19:41).
  - El ritmo de 7:35–7:40 es música diegética del Carplay (7:28, la voz lo menciona).
- **Voz en la pantalla final [CORREGIDO].** El registro dice que la voz termina ~19:30, pero Whisper transcribe una frase tipo "YouTube cree que este video te podría interesar" entre 19:32,7 y 19:37,7. Hay voz (o locución de plantilla) sobre la tarjeta final **[PEND: escuchar]**.
- **Silencios**: solo 3 en todo el video. Los dos útiles son dramáticos:
  - 11:43,0 (0,85 s) antes de "KFC güey" (golpe +19,8 LU a 11:44,6).
  - 15:48,8 (1,06 s) al abrir el papel de tacos, antes del golpe mayor del video (+30,7 LU, 15:50,2).
  - **Patrón: silencio corto → grito → tarjeta verde** (15:52).
- **Golpes/reacciones**:
  - 2:28,8 (+18,2, "no, perdón"), 4:19,1 (+11,3, REGLAS), 9:16,6 (+16,7, corte a OXXO), 10:48,3 (+22,1), 16:05,2 (+21,8), 18:23,3 (+15,2, primer taco).
  - En el gancho no hay golpes medibles entre 0,4 y 27,0 s: los flashes van "sobre la voz", sin SFX identificable.
- **Sonoridad**: −14,2 LUFS integrada. Baja de ~−14 LUFS (min 0–3) a −18/−21 LUFS (min 8–18). Coincide con el paso a la noche y a planos de trípode [INF]: otro micro o el ambiente más tranquilo.
- **Ducking**: no demostrable con estos datos.

## 9. Color y contraste
- **Look** [OBS].
  - Primera mitad: luz de día natural, saturación media, tonos fríos (camisa celeste, cielo, concreto).
  - Desde 8:39: noche con luz de tungsteno cálida, más grano y sombras profundas (`min_011`, `min_013`, `min_015`).
  - No hay corrección creativa fuerte. El "color" lo ponen los gráficos.
- **Uso del color como código** [OBS].
  - **Verde** = dinero (la tarjeta tiñe el plano entero).
  - **Rojo** = peligro o pérdida (tinte rojo a 4:53 con "se acaba el reto"; "REGLAS" en rojo; "lo lograremos" en rojo en la tarjeta final).
  - **B/N** = chiste o golpe de remate (0:29, 0:48, 2:49, 5:40, 11:20–11:22).
  - **Blanco quemado** = flash de avance (1,87–4,6 s).
- **Contraste de gráficos**: las tarjetas verdes neón con brillo se leen sobre cualquier fondo porque oscurecen o tiñen el plano. Los subtítulos, en cambio, son pequeños y finos y se pierden en fondos claros (11:07, mesa de madera) [OBS].
- **Tramos que funcionan sin efectos.**
  - **13:12–14:04**: plano fijo de 52,9 s, sin gráficos. La tensión cómica la llevan la comida que se apila y el diálogo.
  - **15:37–16:13**: selfie de 36,7 s. La reacción real a los tacos (15:50) vale más que cualquier corte. Solo se añade la cifra.
  - **19:13–19:27**: confesión a cámara. La honestidad es el contenido.
  - En los tres casos [INF], el editor **no corta porque la emoción es auténtica y continua**: cortarla le restaría credibilidad.

## 10. Técnicas transferibles a Pana Topete
1. **Escalera de cifras visible**:
   - Técnica: un número que se duplica y se muestra siempre igual (tarjeta verde + HUD + cadena con siluetas).
   - Cuándo: en cualquier reto con progresión (dinero, km, horas, calorías).
   - Cómo con material propio: una plantilla de tarjeta con "x2" que tiña el plano 1–2 s cada vez que se dice la cifra (ref. 4,6–7,8 s, 8:52, 11:29, 15:52).
2. **Flash-montaje de avance en los primeros 5 s**:
   - Técnica: 5–7 planos de 0,3–0,5 s de lo que vendrá, quemados en blanco y con un icono de esquina.
   - Cuándo: cuando el video tiene varias "paradas".
   - Cómo con material propio: grabar un detalle de cada parada pensando en el gancho y cortar en las sílabas de la frase de premisa (ref. 1,87–4,61).
3. **Objeto-sorteo físico**:
   - Técnica: un vaso con papelitos manuscritos.
   - Cuándo: cuando el orden de las paradas puede depender del azar.
   - Cómo con material propio: papel real en primer plano con fondo desenfocado, encadenado al lugar real (ref. 16,6–17,8 y 11:48). Da un reenganche gratuito en cada cambio de sección.
4. **Regla de pérdida + recordatorio a mitad**:
   - Técnica: plantear 1–2 maneras de perder y recordar una con un susto falso (tinte rojo).
   - Cuándo: cuando la atención cae, hacia el minuto 4–5.
   - Cómo con material propio: tarjeta "REGLAS" con iconos que se apagan (ref. 4:19,4) y recordatorio en rojo (4:51–4:53).
5. **Silencio corto → grito → gráfico**:
   - Técnica: dejar ~1 s de silencio antes de la revelación, no cortar la reacción y meter la cifra 1–2 s después.
   - Cuándo: en cada revelación importante.
   - Cómo con material propio: no musicalizar ese segundo (ref. 11:43–11:48 y 15:48,8–15:52).
6. **Insertos de prueba**:
   - Técnica: después de cada "lo logramos", 3–6 s de planos de los envases vacíos o de lo que sobró.
   - Cuándo: en retos donde el público duda.
   - Cómo con material propio: grabar siempre el "después" en detalle (ref. 11:07, 15:24, 19:06).
7. **Bajar el ritmo con la historia**:
   - Técnica: de 24 cortes/min al inicio a 3–6 en la parte de cansancio.
   - Cuándo: cuando la gracia está en la reacción, no en la información.
   - Cómo con material propio: un trípode con plano general en la mesa para la segunda mitad (ref. 13:12–14:04). Ojo: necesita una charla con química. Si no la hay, mete insertos cada 10–15 s.
8. **Cierre honesto con pérdida**:
   - Técnica: presentar el fracaso como prueba de autenticidad, con insertos de lo que sobró.
   - Cuándo: si el reto no se completa.
   - Cómo con material propio: pasar directo a la pantalla final sin despedida larga (ref. 19:06–19:30).

## 11. Pendiente / dudas
- **Conteo**: hay cortes no detectados en los tramos lentos (como mínimo ~15:30 y 15:24–15:29). Rango real 230–240. Faltaría revisar 9:00–19:00 a 2–4 fps.
- **T177 mal descrita en `tomas.md`**: no es B-roll de la cubeta, es un plano fijo general de los dos (13:12–14:04). Conviene corregir la fila.
- **T185 mal acotada**: la cubeta vacía es de 15:24 a ~15:30. Después vuelve Jonathan (corte no marcado).
- **Nota "tu mamá es hombre"**: a 4:51–4:53 no queda claro si fue un susto montado o si salió de verdad y lo ignoraron. Necesita escucharse.
- **Voz en la pantalla final** (19:32–19:38): ¿locución de plantilla o de Daniel? ¿Hay música debajo? Necesita escucharse.
- **Música bajo la voz en 0–5 min**: ambigua (cama alta sin ritmo).
- **Pico de +3,0 dBFS** en `loudness_resumen.txt`: posible recorte, sin localizar.
- **Rótulo "PRODUCTO EDULCOLORANTE"** sobre el tocino (2:31–2:38): probable error de plantilla [PEND, sin hoja].
- No vi `min_010`, `min_016–018` ni el tramo 29,75–31,3 s: lo que cito de ahí sale del registro.


---
# Video 08_Z4koWx6BAp4

## ficha

# Ficha — 08_Z4koWx6BAp4 · "Estuve 30 Horas Dentro de un Tinaco"

## 1. Encabezado
- **Enlace**: https://www.youtube.com/watch?v=Z4koWx6BAp4 · **Duración** 21:17 (1276,6 s) · **Publicado** 2026-08-19.
- **Fuente**: copia local 720p (1280×720, 60 fps), `evidencia/08_Z4koWx6BAp4/`.
- **Registro de base**: `tomas.md`, `graficos.md`, `roto.md`, `sonido.md`, `resumen_registro.md` (otro agente). Verificado aquí contra hojas; correcciones marcadas **[CORRIGE]**.
- **Cobertura real de esta ficha**: vistas por mí las 4 hojas `gancho_1-4` (0–30 s a 4 fps) y las hojas `min_002`, `min_003`, `min_007`, `min_009`, `min_012`, `min_013`, `min_014`, `min_020` (1 fps). **No vistas por mí**: `min_000-001`, `004-006`, `008`, `010-011`, `015-019`, `021`, hojas `tomas_*`, espectrogramas y `extra/` → lo que cito de esos tramos viene del registro y lo marco **[REG]**. Nadie escuchó el audio: todo lo sonoro es indirecto (nivel, `cama.tsv`, golpes, Whisper).
- Etiquetas: **[OBS]** visto/medido · **[INF]** inferido · **[PEND]** no verificado · **[REG]** tomado del registro sin re-verificar.

## 2. Números

### Tomas reales y margen
- `tomas_v2.csv`: 216 tomas. Menos **6 falsos positivos** (subcortes de 0,17 s dentro de un mismo barrido: 0:20,02; 0:29,67; 5:10,08/5:10,25/5:10,42; 10:15,45) = 210. Más **25 cortes ocultos** añadidos por el registro (insertos y cambios de encuadre dentro de tomas largas) = **235 tomas** [OBS: recalculado sobre los TC; media 5,4 s, mediana 3,1 s].
- **Margen ≈ 232–245.** Hacia arriba: (a) 4 insertos añadidos (8:40,85–8:43,4; 10:42,6–10:44,7; 10:53,8–10:55,8; 19:32,9–19:35,9) implican un corte de regreso que no siempre se contó (+2 a +4); (b) en tomas "largas" hay **saltos de encuadre cada 5–10 s** que yo veo en las hojas (2:07–2:10, 7:19–7:26, 13:08, 13:45–13:48, 14:39–14:48) y que pueden ser cortes de salto con reencuadre no detectados o punch-ins digitales sobre una misma toma — a 1 fps no se distingue [INF] (+0 a +8). Hacia abajo: los 5 cortes "graduales" de v2 pueden ser zooms rápidos o gráficos a pantalla completa (−0 a −3). Los TC de los añadidos son ±1 s.
- **[CORRIGE]** La toma más larga no es la de 14:38–14:57 (19 s) como dice el registro: tras la partición quedan **13:53,6–14:38,0 (44,4 s)** —llamada a la pizzería con subtítulos— y **12:58,4–13:40,0 (41,6 s)** —primera llamada—. En ambas hay reencuadres internos visibles (min_013 a 13:08; min_014 a 14:39–14:41) [OBS].

### Ritmo por sección (recalculado con las 235)
| sección | tomas | mediana | cortes/min |
|---|---|---|---|
| Gancho 0–30 s | 11 | 2,2 s | 20 |
| Gancho 30–60 s | 13 | 2,4 s | 26 |
| Desarrollo 1:00–19:17 | 197 | 3,1 s | 10,8 |
| Cierre 19:17–21:17 | 14 | 7,3 s | 7 |

(Sin corregir, `metricas.json → v2_graduales`: 20 / 24 / 10 / 5,5. La corrección sube sobre todo 30–60 s y el cierre por los insertos de @retojorjais.)

### Minutos extremos (por minuto, corregido)
| minuto | cortes | qué pasa | por qué |
|---|---|---|---|
| **0:00–1:00** (más rápido, 23) | 23 | Promesa + montaje de preparativos: triple pantalla, B-roll de agua, asador, whips, presentación de Dalí | vender el reto y el tono en el primer minuto [OBS gancho_1-4] |
| **12:00–13:00** (23) | 23 | Dalí tira el bolillo al tinaco y se lo come mojado: montaje cruzado POV dentro del agua (bolillo, piernas, ojo de buey 12:14, 12:24) ↔ Dalí fuera riéndose ↔ plano a dos | clímax de comedia física; cada reacción es un corte [OBS min_012] |
| **3:00–4:00** (21) | 21 | Primera hora dentro: selfie dentro del tinaco, ojo de buey con Dalí (3:06), lluvia B-roll (3:24–3:27), reloj del teléfono "1:19" (3:29), cubetas de agua caliente POV (3:42–3:58) | multicámara para compensar un espacio único y aburrido [OBS min_003] |
| **14:00–15:00** (más lento, 3) | 3 | Llamada telefónica completa a la pizzería; subtítulos todo el tiempo; cronómetro del celular 14:49–14:53 | el diálogo con el vendedor ES el chiste: se deja correr; el subtítulo + reencuadres cargan el ritmo [OBS min_014] |
| **9:00–10:00** (5) | 5 | Plano general fijo del tinaco + captura de WhatsApp de vecinos (9:04,5), luego Dalí a cámara explicando la broma de la alerta sísmica (9:35–9:59, subtitulado) | exposición / preparación de la broma: respiro deliberado antes del susto 10:08 [OBS min_009] |
| **13:00–14:00** (5) | 5 | Primera llamada (13:10–13:41), CENSURADO 13:36,6, cara dramática desaturada 13:39,9, remate a cámara | igual que min 14: toma larga con subtítulos y un golpe gráfico al final [OBS min_013] |

**Cuándo acelera y cuándo respira.** Acelera cuando hay **acción física o reacción de un segundo personaje** (preparativos 0:00–1:00, entrar al agua 3:00–4:00, bolillo 12:00–13:00, salida 20:05–20:44). Deja respirar en **conversación con un interlocutor** (llamadas 13:00–14:57, Dalí explicando 9:35–9:59) y en **confesiones a cámara** (cierre 19:17–21:06). En los tramos lentos no hay planos estáticos de verdad: subtítulos continuos + reencuadres cada 5–10 s + un gag gráfico (CENSURADO, cara dramática, cronómetro) sostienen la atención [INF].

## 3. Primeros 30 s segundo a segundo
Sin subtítulos en 0–30 s [OBS]. Voz = Whisper `voz.tsv`.

| s | imagen | texto/gráfico | sonido | función |
|---|---|---|---|---|
| 0–1 | Selfie PM, Daniel junto al tinaco negro lleno de agua verde, manguera naranja | — | voz arranca a 0,0 (golpe +108,7 LU = salida de silencio digital a 0,4); `cama` ritmo 0,49 a ~120 bpm | promesa: "sobrevivir dentro de este tinaco" |
| 1–2 | igual; señala el tinaco con la mano (2,0) | — | voz continua | promesa |
| 2–3 | **Triple pantalla vertical pixelada** (Daniel comiendo pizza / Daniel dentro del tinaco / vaso de sopa), filetes blancos | mosaico de censura | ritmo 0,61 → música probable [INF] | curiosidad: adelanto de momentos futuros sin revelarlos |
| 3–4 | el mosaico se suaviza a desenfoque | — | idem | curiosidad |
| 4–5 | desenfoque fuerte | **"+24 HORAS"** gigante verde con bisel, contorno blanco+negro, entra 4,4 | "por más de 24 horas" (cae 4,4–5,5) | promesa (cifra) |
| 5–6 | barrido/empuje vertical 5,5 → tinaco | "+24 HORAS" sale ≈5,7 | — | transición |
| 6–8 | empuje continuo hasta dentro del agua verde, manguera | — | "experiencia de vivir dentro de un tinaco" | prueba del escenario |
| 8–9,8 | dentro del tinaco, fondo blanco circular | — | — | prueba |
| 9,8–12 | Selfie de nuevo, sonríe | — | "romper el récord mundial de…" | promesa (récord) |
| 12–15 | gira la cabeza al tinaco 12,7, apoya la mano 13,0 | — | "más tiempo estando en un tinaco" | promesa |
| 15–17 | selfie, gesticula | — | "No va a ser nada fácil" | riesgo |
| 17–18 | zoom digital rápido a la cara 17,5 → corte 17,77 | — | "Estamos listos…" | transición |
| 18–19,8 | Asador con 5 hamburguesas y humo | caja meme Bee (boca abierta) 18,1–19,5 abajo-izq. | "hasta con hamburguesas, un asador" | prueba (preparativos) / humor |
| 19,8–21,4 | whip lateral por mesa roja → tinaco forrado en plástico | — | 0:20 `cama` ritmo→sin ritmo | transición |
| 21,4–24,5 | empuje a etiqueta "YAFED 1200 L" | — | "todo preparado…" | prueba (tamaño real) |
| 24,5–25 | pared blanca, manguera que baja al tinaco | sticker Bob Esponja entra deslizándose 24,7 | "¡Estamos robándole el agua a mi vecino!" | giro cómico |
| 25–27 | panorámica vertical por la manguera | Bob Esponja deriva y sale 26,4–26,7 | huecos −8,8 dBFS (cama alta) | humor |
| 27–29 | sigue la manguera hasta la boca del tinaco | — | — | prueba (de dónde sale el agua) |
| 29–30 | whip al patio → Dalí (cubrebocas amarillo) y otro chico | — | "¡Claro que sí!" 28,6 | presentación del cómplice |

- **Qué promete**: más de 24 h dentro de un tinaco de 1200 L, romper un récord ajeno (0:00–0:15). El título sube la apuesta a "30 horas".
- **Cuándo lo demuestra**: escenario 0:06–0:10 y 0:21–0:29; entra al tinaco ≈1:24–1:35 [REG]; contador REC arranca ≈2:08 [OBS min_002, entrada exacta PEND] tras decir que ya lleva 15 min (2:09,5); relojes del teléfono como prueba de tiempo: 12:43 (2:00), 1:19 (3:29) [OBS].
- **Curiosidad abierta**: ¿cuántas horas aguanta? y los 3 paneles pixelados (pizza, cara en el tinaco, sopa) de 0:02,2. **Se cierran**: sopa ≈7:00–7:15 [OBS min_007], pizza 15:34–16:20 [REG], noche 18:05 [REG], cifra final **20:05:00** a 20:50,0 [OBS min_020]. **Ojo**: el resultado (≈20 h) queda por debajo de "+24 HORAS" y de "30 Horas" del título; el video lo resuelve con honestidad y humor (20:48–20:56: no cuenta las horas en voz y pide al editor que las ponga) [OBS/TEXTO]. Riesgo de percepción de clickbait **[INF]**.

## 4. Mapa narrativo (resto)
| TC | beat | tipo | recurso de edición | hipótesis de retención |
|---|---|---|---|---|
| 0:30–0:53 | Dalí presentado; chiste pulmonía/sífilis | reenganche | "A POCO SI?" 0:40,7, flash B/N 0:50,3, meme perro 0:52,8 [REG] | humor de cómplice desde el minuto 1 |
| 0:54–1:24 | Tour del tinaco, "huele a patas", sube | escalada | memes 1:16, Bob Esponja 1:24 en el golpe 1:24,1 [REG] | — |
| 1:24–1:54 | Se mete y se llena de agua; **30 s sin voz transcrita** | prueba | golpes 1:24–1:32, texto meme 1:33 [REG] | **posible fuga**: medio minuto sin diálogo si no hay música/SFX [PEND audio] |
| 2:00–2:29 | Teléfono 12:43; "empezamos de esta hora"; arranca REC | promesa reafirmada | viñeta oscura del teléfono 2:00, reencuadres, REC rojo arriba-izq. [OBS] | el reloj visible convierte todo el video en cuenta |
| 2:26–2:29 | "moriré congelado como el del Titanic" | remate | overlay Titanic azul + nieve 2:26,3 [OBS] | gag visual a 2 s de la palabra |
| 2:30–2:50 | Apuesta con Dalí (dos horas) | reenganche | plano a dos, "OH/OTRA VEZ" 2:48, glitch "HHHH" 2:49 [OBS] | pregunta abierta "¿cuánto aguanta?" |
| 2:50–4:00 | Agua sube, fría; cubetas de agua caliente; lluvia; hora 1:19 | escalada | multicámara POV/ojo de buey/cenital, subtítulos [OBS min_003] | el ritmo más alto del desarrollo |
| 4:00–4:40 | Lluvia, Dalí "que engorde de nuevo" | respiro | rótulos pegados a la tapa 4:34,9–4:36,4 [REG] | — |
| 4:40–6:30 | Dalí va al mercado por comida picante | giro de escenario | coche + mercado, whip 5:10, "DANIEL NORTEÑO"+Shrek 6:01 [REG] | aire libre rompe la monotonía del tinaco |
| 7:00–7:40 | Come sopa y bolillo dentro del tinaco | recompensa (cierra panel 3 del gancho) | REC visible, tinte rosa 7:18, reencuadres 7:19–7:26, mosaico en la boca 7:37 [OBS min_007] | — |
| 7:41–7:59 | Se sumerge; **tinaco vacío con memes en cadena** | remate | Dwayne 7:41, subtítulos como texto de meme, perro/ardilla/terror/minion/Kevin Hart 7:51–7:58; golpes +49,7 y +53,4 LU 7:52,3/7:54,6; huecos −67 dBFS a 7:50 [OBS] | pico de densidad de gags; plano fijo hace de lienzo |
| 8:00–8:50 | Picante; "este se llama Dalí" | respiro | — [REG] | tramo de baja densidad (min 8: 9 cortes) |
| 8:50–9:20 | **Reportados en el grupo vecinal** | giro (externo) | WhatsApp desliza 9:04,5, ampliado 9:07 [OBS min_009] | prueba social: "esto es real" |
| 9:35–10:00 | Dalí explica la broma de la alerta sísmica | preparación | entrevista a cámara con subtítulos [OBS min_009] | el espectador sabe algo que Daniel no → suspense |
| 10:00–10:21 | Alerta suena; susto | recompensa | live vertical con fondo difuminado 10:01, PiP 10:11; golpes 9:57,6, 10:08,7 [REG] | — |
| 10:21–11:55 | Live, hoyo, falta de aire, película | respiro | "*C VA*" 11:38 [REG] | **posible fuga** (≈1,5 min sin evento fuerte) |
| 11:55–12:57 | Bolillo al agua; Dalí se lo come | clímax de comedia | explosión stock 11:57; montaje cruzado dentro/fuera [OBS min_012] | minuto más rápido |
| 12:58–14:57 | Dos llamadas a pizzerías | respiro con chiste largo | toma larga + subtítulos, CENSURADO 13:36,6, cara dramática 13:39,9, cronómetro 14:49 [OBS min_013-014] | **riesgo** por duración (2 min en un plano); lo salva el subtítulo y el remate |
| 15:00–16:36 | Dalí le pone la tapa; llega la pizza | escalada → recompensa (cierra panel 1) | golpe +33,9 LU 15:00,7; pizza 15:34 [REG] | — |
| 17:20–18:36 | Malas noticias: frío, toalla, "neumonía", noche | escalada | lámpara LED, rótulos "neumonía/CENSURADO" 17:51 [REG] | cambio de luz = nuevo acto |
| 18:52–19:53 | Mañana: no siente piernas, respeto al creador original | respiro emocional | @retojorjais en tarjeta 19:32,9, grade frío 19:39 [REG] | vulnerabilidad = empatía |
| 20:00–20:44 | Sale del tinaco | clímax final | POV de pies y cielo, cortes rápidos, golpes 20:14,4 (+36 LU) [OBS min_020] | pago físico |
| 20:45–21:06 | Resultado | cierre | REC desaparece al salir (20:44,8); cronómetro **20:05:00** sube con rebote 20:50,0 [OBS] | pago numérico |
| 21:06–21:17 | Tarjeta final kraft + Suscríbete | cierre | música de cierre probable 21:06,7 [REG] | — |

## 5. Edición
- **Selfie de vlog como columna vertebral**: A-cámara = 61 tomas, ≈47 % del tiempo [OBS conteo de roles]. El plano "cabeza saliendo del tinaco" (2:01–2:29, 9:19–9:34, 13:00–14:56) es el plano base; el efecto es real, no hay rotoscopía [REG roto].
- **Cortes de salto con reencuadre** dentro de monólogos: 2:07 (más cerca) → 2:10 (vuelve), 7:19 → 7:22 → 7:26, 13:08, 13:45–13:48, 14:39–14:41 [OBS]. Funcionan como zoom digital punteando chistes.
- **Zoom digital rápido como transición**: 0:17,5 a la cara antes de cortar al asador [OBS]; 13:39,9 zoom + desaturado como "cara dramática" de remate [OBS].
- **Whips / barridos**: 0:19,85, 0:28,6–0:29,8, 5:10 (registrado como 4 subcortes = un solo whip) [OBS/REG].
- **Empuje vertical como transición del gancho**: la triple pantalla sale hacia arriba 5,5 y entra el tinaco [OBS gancho_1].
- **Multicámara dentro/fuera**: POV cenital dentro del agua, ojo de buey desde abajo, selfie dentro, cámara de Dalí fuera (3:00–3:58, 12:00–12:57) [OBS].
- **Insertos de "prueba"**: relojes del teléfono 2:00 y 3:29, captura WhatsApp 9:04,5, cronómetro 14:49, live 10:01 [OBS].
- **Plano vacío como lienzo de gags**: 7:42–7:59 el tinaco solo, Daniel sumergido, y la edición pone memes + texto [OBS min_007].

| rol | tomas | encuadre dominante |
|---|---|---|
| A-cámara (selfie / cabeza en el tinaco) | 61 | PM |
| acción (POV agua, comer, salir) | 61 | POV / PM |
| reacción (Dalí, otros) | 50 | PM / PP |
| B-roll (tinaco, patio, lluvia, agua) | 47 | PG / detalle |
| meme/clip | 12 | inserto |
| gráfico / inserto completo | 4 | pantalla completa |
| **total** | **235** | PM 119 · PG 38 · POV 36 · detalle 17 · PP 15 |

Las duraciones por rol no se suman (los añadidos `T<n>b` se solapan con su toma madre). Tabla completa: [`tomas.md`](tomas.md).

## 6. Gráficos
**Sistema** [OBS + REG]: tres capas.
1. **Subtítulos**: sans bold pequeña blanca con contorno negro fino, abajo-centro, 2–4 palabras, sin colores de resalte. **No hay subtítulos en el gancho (0–46 s)**, en 2:00–2:49, en 7:00–7:45 ni en 20:00–20:59 [OBS]; sí en conversación (13:11–14:36) y en explicaciones (9:37–9:59). En 7:46–7:58 se reutilizan como texto de meme ("mmm", "Hijo de…").
2. **HUD del reto**: contador REC rojo 7 segmentos, arriba-izquierda, visible desde ≈2:08 [OBS min_002] y en todos los planos "en el tinaco"; desaparece cuando sale (20:44,8) [OBS min_020]. Lo remata el cronómetro grande 20:05:00.
3. **Memes y rótulos de reacción**: cajas cuadradas con borde fino o stickers con contorno blanco grueso, entrada pop/fade 0,1–0,2 s, casi siempre abajo-izquierda; rótulos blancos con contorno negro, inclinados.
- Colores: blanco/negro para texto; **rojo** reservado al tiempo (REC, cronómetro final, "lo lograremos" en la tarjeta); **verde** solo en "+24 HORAS" (eco del agua verde) [OBS].

**10 gráficos clave**
| TC | gráfico | sincronía |
|---|---|---|
| 0:02,2–0:05,6 | triple pantalla pixelada | sobre "sobrevivir… 24 horas"; adelanta 3 momentos [OBS] |
| 0:04,4 | "+24 HORAS" | cae con la palabra "24 horas" (4,4–5,5) [OBS] |
| 0:18,1 | caja Bee | +0,06 s tras "listos" [REG ±0,1] |
| 0:24,7 | sticker Bob Esponja | con "robándole el agua a mi vecino" (24,7) [OBS] |
| ≈2:08 | contador REC | con "vamos a empezar de esa hora" 2:09,5 [OBS; entrada PEND] |
| 2:26,3 | overlay Titanic + nieve | 0,02 s antes de "congelado" [REG ±0,1; OBS visual] |
| 7:51–7:58 | cadena de memes + texto | cada palabra = un meme; golpes 7:52,3/7:54,6 [OBS] |
| 9:04,5 | captura WhatsApp | justo cuando lee el mensaje (9:04,3) [OBS] |
| 13:36,6 | caja CENSURADO con seguimiento | tapa la dirección; remate 13:39,9 [OBS] |
| 20:50,0 | cronómetro 20:05:00 | 0,2 s antes de "número de horas" (20:50,48) [REG; OBS visual] |

Tabla completa: [`graficos.md`](graficos.md).

## 7. Rotoscopía y máscaras
Casi nula; el video no se apoya en roto [OBS + REG].
| TC | efecto | delante / detrás | entrada/salida, duración | por qué ahí | estado |
|---|---|---|---|---|---|
| 0:02,2–0:05,6 | triple pantalla con mosaico → desenfoque | 3 paneles / sin fondo; texto "+24 HORAS" encima | corte a split; pixelado se suaviza 3,5–4,4; sale con empuje vertical 5,5 | ocultar spoilers pero mostrar que hay más | OBS |
| 0:24,7–0:26,7 | sticker Bob Esponja (PNG recortado) | sticker / pared | entra deslizando desde la izquierda, fade 26,4–26,7 | chiste de "robar agua" | OBS (recorte previo, no roto) |
| 4:34,9–4:36,4 | rótulos pegados a la tapa del tinaco | texto / tinaco (Daniel queda por encima) | pop por palabra | sigue perspectiva: tracking probable | REG, INF |
| 7:37–7:38,9 | mosaico sobre la boca masticando | mosaico / cara | seguimiento de cara 1,9 s | "censurar" el bocado: gag | OBS (min_007), técnica INF |
| 13:36,6–13:38,55 | caja CENSURADO que baja con la mano | caja / teléfono y boca | aparece y desaparece de golpe; 1,9 s | tapar dato real (dirección) y hacerlo chiste | OBS (min_013), tracking INF |
| 10:01–10:05 | live vertical sobre copia difuminada | pantalla / fondo desenfocado | corte | rellenar 16:9 con material vertical | REG |
| 19:39–19:43 | grade frío | capa de ajuste / Daniel | gradual | subrayar "frío intenso" | REG |
No hay persona recortada delante de texto ni fondos reemplazados [REG]. Detalle: [`roto.md`](roto.md).

## 8. Sonido (todo indirecto)
- **[CORRIGE] Música en el gancho probable**: el registro dice que no hay música continua salvo el cierre, pero `cama.tsv` da `ritmo_score` 0,49 / 0,61 / 0,55 / 0,36 a ~120 bpm en 0:00–0:20 y `cama_cambios` marca ritmo→sin ritmo a **0:20**, justo cuando entra el B-roll del tinaco [OBS medida] → cama musical bajo la promesa que se corta al pasar al patio [INF]. Igual en **2:00–2:15** (0,43–0,48), el arranque del REC [INF]. Otras ventanas con pulso: 1:20, 3:25, 3:50, 11:35 (película en el teléfono, según texto), 17:50–17:55. **[PEND] escuchar.**
- Fuera de eso, voz directa casi permanente; sin ducking detectable [REG].
- **Silencio usado como pausa de remate**: huecos −67 dBFS a 7:50 (tinaco vacío) y pausas de 0,95 s (7:51,2) y 0,77 s (7:53,7) justo antes de los dos golpes más fuertes del video (+49,7 LU 7:52,3; +53,4 LU 7:54,6) = memes sonoros [OBS medida, contenido INF].
- Otros golpes ligados a giros: 9:57,6 y 10:08,7 (alerta sísmica), 15:00,7 (+33,9, tapa) tras silencio 0,47 s, 20:14,4 (+36,2) en el corte de la salida tras pausa 0,84 s [OBS medida].
- Hueco de 30 s en la transcripción 1:24,6–1:53,6 (Daniel entrando al agua) [OBS]: ¿música, SFX o chapoteo? [PEND].
- Sonoridad: −14,8 LUFS integrada, LRA 8,9, pico +1,0 dBFS (probable clip/true peak) [REG].
- Música de cierre desde 21:06,7 con la tarjeta [REG].
Detalle: [`sonido.md`](sonido.md).

## 9. Color y contraste
- **Look natural, sin grade de estilo** [OBS]: patio blanco, cielo nublado, contraste medio-bajo; el tinaco negro y la manguera naranja son los únicos acentos fuertes; el agua es verde-turquesa. El blanco del patio hace que el negro del tinaco recorte limpio.
- **Gráficos** legibles por contorno negro, no por cajas (salvo CENSURADO, caja negra) [OBS]. Subtítulos blancos sobre pared blanca (13:00–14:36) quedan algo justos: los salva el contorno [OBS min_013-014].
- **Color como gag**: tinte rosa 7:18 [OBS], azul Titanic 2:26 [OBS], desaturado de la "cara dramática" 13:39,9 [OBS], frío 19:39 [REG]. Siempre ≤4 s.
- **Rojo = tiempo** (REC, 20:05:00) [OBS].
- **Tramos que funcionan sin efectos**: 
  - 3:42–3:58 cubetas en POV cenital: el contraste verde/piel y el movimiento del agua bastan [OBS min_003].
  - 12:09–12:24 bolillo flotando y piernas bajo el agua: imagen extraña por sí sola [OBS min_012].
  - 20:14–20:44 salida en POV, pies y cielo: la torpeza física es el contenido [OBS min_020].
  - 14:00–14:36 llamada: solo subtítulo y la cara de Daniel; el chiste es el diálogo [OBS].

## 10. Técnicas transferibles a Pana Topete
1. **Reloj visible del reto** → en cualquier video de "aguantar X tiempo" o de proceso largo → HUD de contador (un solo color, siempre en la misma esquina) que arranca cuando tú lo dices en voz y desaparece cuando terminas; cierra con el número grande en pantalla. Ref. ≈2:08, 20:44,8, 20:50,0.
2. **Adelanto censurado en el gancho** → cuando el video tiene 3+ momentos fuertes → triple pantalla de 3 s con mosaico/desenfoque de esos clips + la cifra prometida gigante encima. Ref. 0:02,2–0:05,7.
3. **Relojes/capturas como prueba** → cada salto de tiempo → muestra el teléfono con la hora o una captura real (mensajes, cronómetro) en vez de un rótulo inventado. Ref. 2:00, 3:29, 9:04,5, 14:49.
4. **Plano vacío como lienzo** → cuando tú sales de cuadro (te escondes, te vas) → deja el plano fijo y llénalo con memes + tu voz como texto, con silencio corto antes de cada golpe. Ref. 7:42–7:59.
5. **Montaje cruzado dentro/fuera** → si hay un cómplice que reacciona → alterna POV tuyo y cámara del amigo cada 1–3 s en el clímax cómico. Ref. 12:00–12:57.
6. **Conversación larga = subtítulo + reencuadre + un gag gráfico al final** → llamadas, entrevistas, discusiones → no cortes el diálogo; subtitula todo, reencuadra cada 5–10 s y remata con un efecto (censura, zoom dramático). Ref. 13:00–14:57.
7. **El cómplice explica la trampa a cámara** → bromas y retos → corta a tu amigo contando el plan antes de ejecutarlo: el público sabe más que tú y espera. Ref. 9:35–10:08.
8. **Cumple la cifra del título** → si no llegas, dilo antes o ajusta título/rótulo; aquí "30 horas"/"+24 HORAS" contra 20:05:00 [INF riesgo de confianza]. Ref. 0:04,4 vs 20:50,0.

## 11. Pendiente / dudas
- Escuchar 0:00–0:20 y 2:00–2:15 para confirmar música bajo el gancho y el arranque del REC (contradice al registro).
- Qué suena en 1:24,6–1:53,6 (30 s sin voz transcrita).
- Entrada exacta del contador REC (antes de 2:08,4).
- Los reencuadres en tomas largas (2:07, 7:19–7:26, 13:08, 13:45, 14:39–14:48): ¿cortes de salto o zoom digital? Cambia el total en hasta +8.
- No vistas por mí: min_000-001, 004-006, 008, 010-011, 015-019, 021; los beats de esos tramos son [REG].
- Sin métricas de YouTube Studio: toda retención es hipótesis.


---
# Video 09_V5wsTwEhUGI

## ficha

# Ficha de análisis: 09_V5wsTwEhUGI

## 1. Encabezado

- **Título:** "Llevé 100 Clientes a Negocios al Borde de la Quiebra"
- **Enlace:** https://www.youtube.com/watch?v=V5wsTwEhUGI
- **Duración:** 25:58 (1557,8 s; contenido hasta ~25:56 y luego negro)
- **Publicado:** 2026-08-17. Es el **primer video del formato**; el 01 (`gkzCMS9UX9o`, 2026-11-17) lo repite tres meses después (ver §12).
- **Fuente:** copia local 720p (1280x720, 29,97 fps), `evidencia/09_V5wsTwEhUGI/video.mp4`
- **Registro base (verificado, no copiado):** [tomas.md](tomas.md), [graficos.md](graficos.md), [roto.md](roto.md), [sonido.md](sonido.md), [resumen_registro.md](resumen_registro.md)
- **Cobertura real:**
  - Vi las 4 hojas `gancho_*` (0–30 s a 4 fps) y las hojas por minuto `min_000`, `min_004`, `min_008`, `min_013`, `min_018` y `min_025` (1 fps).
  - **No vi** `min_001–003`, `005–007`, `009–012`, `014–017`, `019–024`, ni las hojas `tomas_*`, ni los fotogramas `extra/`, ni los espectrogramas. Para esos tramos me apoyo en el registro, en `metricas.json` y en la transcripción (`audio/voz.tsv`, `voz.json`), y lo marco **[PEND]** cuando la conclusión depende de la imagen.
  - **No escuché el audio.** Lo sonoro sale de `loudness.tsv`, `golpes.tsv`, `cama.tsv`/`cama_cambios.tsv` y Whisper.
  - Whisper tiene errores en voces de terceros (p. ej. "viaje treado", "tragando y engordando"); cito solo lo legible y lo contrasto con los subtítulos quemados de las hojas cuando puedo.

Marcas: **[OBS]** visto o medido · **[INF]** inferido · **[PEND]** sin verificar. Lo de retención son **hipótesis**: no hay datos de YouTube Studio.

---

## 2. Números

### 2.1 Cifra principal y margen

| tramo | v1 (`tomas.csv`, cortes duros) | v2 (`v2_graduales`, + graduales a 5 fps) | **corregido** (v2 − 1 FP + 18 ocultos del registro) |
|---|---|---|---|
| Total de tomas | 388 | 399 (11 graduales) | **416** |
| Mediana de toma | 2,99 s | 2,90 s | **2,80 s** (media 3,74 s) |
| Gancho 0–30 s | 13 · 24/min · 1,44 s | 15 · 28/min · 1,0 s | **17 tomas · 32 cortes/min** |
| Gancho 30–60 s | 2 · 4/min · 7,71 s | 2 · 4/min | **6 cortes · 12/min** |
| Desarrollo 1:00–23:58 | 334 · 14,5/min · 3,0 s | 343 · 14,9/min · 2,96 s | **354 cortes · 15,4/min** |
| Cierre (últimos 2 min) | 39 · 19,5/min · 2,64 s | 39 · 19,5/min | **19,5/min** (sin cambios) |
| Global | 14,9/min | 15,4/min | **16,0/min** |

**Cómo se calcula:**
- **Falso positivo (−1):** T8 (0:10.44) es el cierre del iris/lente del gráfico de tarjetas, no un corte. Lo confirmo en gancho_2: a 0:10.25–0:10.50 la lente circular se encoge sobre la cara del mismo selfie [OBS].
- **Cortes añadidos (+18):** el registro marca 19 filas [AÑADIDO]; descarto **T15c** (tarjeta de reseña 0:33.45–0:40.9) porque es un overlay sobre el mismo selfie oscurecido, sin cambio de plano debajo (en min_000 la cara se intuye bajo la tarjeta) [OBS]. Quedan 18: 0:05.0, 0:19.15, 0:21.85, 0:31.8, 0:40.9, 0:52.65, 0:59.33, 1:07, 1:09.2, 1:11, 1:13.2, 2:06, 2:06.9, 2:27, 2:28, 2:30, 2:32 y 2:41.7. 399 − 1 + 18 = **416**.
- Dos de los 18 son discutibles: 0:05.0 (el vidrio roto destapa el selfie; es más bien el final de una transición) y 0:19.15 (cambio del fondo a billetes dentro del contador). Si se quitan, 414.
- Los añadidos de 1:07–1:13 y 2:27–2:32 tienen ±1 s.

**Por qué 416 es una cota baja [OBS + INF]:** el registro solo buscó cortes ocultos en 0:00–2:45. En las hojas que revisé fuera de ese tramo encuentro más:
- **min_004:** el B/N de "Se fue…" vuelve a color entre 4:28 y 4:29 con un cambio de plano (calle con moto) que v2 no tiene; otros cambios de plano entre 4:52 y 4:53 (interior → banqueta) y entre 4:58 y 4:59.
- **min_008:** dentro de la "toma de 27,8 s" T141 (8:15.73–8:43.52) hay B-roll de la pizzería en 8:16–8:18 y luego otro selfie desde ~8:18.5: un corte oculto mínimo.
- **min_013:** inserto del menú (~13:15.5) y paso a la banqueta (~13:40.5) sin corte en v2.
- **min_025:** paso de primer plano a plano general de la entrevista (~25:11.8).
- Son unos 7 cortes en 4 minutos muestreados (~1,5–2 por minuto de vlog en mano). Extrapolado a los ~23 min no revisados, el **rango honesto es 416–455 tomas** [INF]. Uso **416** como cifra citable y "≈ 430" como lectura probable.
- Por qué falla el detector: el editor tapa cortes con flashes blancos y desenfoques (0:00.6, 0:01.4, 0:14.9 [OBS gancho_1, 3]), cortes en "rebanadas" verticales (0:21.8, 0:52.65) y, en la calle, con movimiento de cámara en mano que se parece a un barrido.
- La "toma más larga" (T287, 18:06.25–18:45.16, 38,9 s) es un selfie con la tarjeta de Saboréalo7 encima durante 25 s; puede esconder un corte bajo la tarjeta (el fondo a 18:07 y a 18:33 no es idéntico) [PEND].

### 2.2 Minutos más rápidos y más lentos (`v2_graduales → por_minuto`)

| | minuto | cortes/min v2 (corregido) | qué pasa |
|---|---|---|---|
| Rápido 1 | 1:00–2:00 | 27 (31) | Caminata hacia Sugar Bunker entre fans, bromas con el grupo y el "briefing": "actúen como clientes random", "agarren cosas no tan caras" (1:35–1:44). Montaje de vlog en mano, sin efectos [registro + texto; PEND visual] |
| Rápido 2 | 24:00–25:00 | 22 (22) | Paletería llena: chavos que siguen llegando (24:03), pareja de novios con ramo (24:28), "parece el metro" (24:49). Es la prueba final de la promesa [texto; PEND visual] |
| Rápido 3 (empate) | 13:00–14:00 y 16:00–17:00 | 20 | 13: llegan los clientes a la pizzería, entrada con glitch a 13:36.65, "ya hay hasta fila" (13:50) [OBS min_013]. 16: el youtuber invitado opina, interior vacío y "¿eres policía? se espantaron todos" (16:49) |
| Lento 1 | 18:00–19:00 | 7 | Selfie de llegada a la paletería y **tarjeta de reseña de 25,3 s** (18:07.9–18:33.2), reflexión "así es la vida" (18:33–18:40) [OBS min_018] |
| Lento 2 | 19:00–20:00 | 7 | Marco REC en la paletería (18:56–19:09) y **plano de 27,3 s del congelador** mientras las dueñas explican sabores (T297, 19:21–19:48) [registro] |
| Lento 3 (empate) | 3:00–4:00 y 11:00–12:00 | 10 | 3: plática dentro de Sugar Bunker (PRIME, cómo nació la tienda con Pancha la mapache) con planos de 11–12 s (T58, T62). 11: el dueño de la pizzería en el horno y "hay veces que llego al límite" (11:53) |

En el gancho la corrección importa: el minuto 0 pasa de 16 a 22 cortes y el 1 de 27 a 31. Fuera de 0–2:45 la corrección no se aplicó (ver 2.1).

### 2.3 Cuándo acelera y cuándo deja respirar [INF, apoyado en los TC]

- **Acelera cuando la gente llega:** 4:16–5:30 (primeros clientes en Sugar Bunker), 13:36–14:20 (fila en la pizzería), 23:30–25:05 (paletería llena). Cada corte es "uno más": el ritmo es la prueba del título.
- **Acelera también en la logística con el grupo** (1:00–2:00, 8:44–9:09): planos cortos de fans, instrucciones, chistes. Es el "preparativo del golpe".
- **Frena en tres situaciones:**
  1. **Lectura de la reseña:** las tres tarjetas (7,45 s, 10,9 s, 25,3 s) congelan la imagen; la voz lee.
  2. **Conversación con los dueños antes de que llegue la gente** (3:00–4:00, 9:38–12:35): planos de 5–12 s, información del negocio.
  3. **La historia de la mamá en la paletería** (20:33–21:59): planos fijos de 6–10 s de las dueñas; manda la emoción.
- La progresión del video es: gancho muy rápido → frenazo en 0:30–1:01 → montaje de calle → patrón **lento (dueño) → rápido (clientes) → pago** que se repite tres veces.

---

## 3. Primeros 30 s, segundo a segundo

Fuente: gancho_1–4 a 0,25 s [OBS] y palabras de `voz.json`. Nivel = momentáneo máx/mín en LUFS de `loudness.tsv`. Los SFX son [INF]: no se escuchó el audio.

| s | imagen | texto/gráfico | sonido | función |
|---|---|---|---|---|
| 0 | Selfie riendo en la calle; **0.63 flash + glitch** → fachada morada pixelada con caramelo 3D | sub. "En este vídeo" → "vamos a salvar a negocios"; corte a 0.63 en "vamos" (0.66) | arranque del audio 0.4; −10 LUFS | promesa |
| 1 | Caramelo; **1.44 flash** → pizzería con toldo rojo pixelado + pizza 3D | "vamos a salvar a negocios"; corte 0,24 s antes de "negocios" (1.68) | −13/−16 | promesa (3 íconos = 3 negocios del video) |
| 2 | **2.17** → fachada rosa pixelada + helado 3D que cae a 2.9 | "que están" (2.22) | −15/−22 | promesa |
| 3 | Fondo B/N desenfocado: "A PUNTO" (2.9–3.35), "DE" (3.4); **3.67 flash + vidrio**: "QUEBRAR" rojo con billetes y rayos | **sin subtítulo** (la palabra es el texto); "quebrar" 3.66 = entrada de QUEBRAR 3.70 | **−10** (pico del primer bloque) | promesa: palabra clave hecha imagen |
| 4 | DE QUEBRAR, billetes, grietas; vidrio estalla 4.7 | sin subtítulo | **hueco de voz 4.0–4.6 relleno a −12/−18** [INF: efectos] | promesa / transición |
| 5 | **5.0** fragmentos revelan selfie | "Y es que panas" | −10/−19 | paso a la explicación |
| 6 | iPhone 3D entra por la derecha (5.7), gira y muestra el perfil de IG "jdanielyt" (6.3) | "puse en mi Instagram" | −14/−19 | prueba (de dónde salen los negocios) |
| 7 | iPhone estable | "que me recomendarán" | −15/−17 | prueba |
| 8 | iPhone cae (8.0–8.3); **punto blanco en la mejilla 8.25 → iris a pantalla completa 8.5** | "ustedes negocios"; iris en "que" (8.56) | −13/−19 | curiosidad (¿cuáles?) |
| 9 | Mapa topográfico blanco: entran **3 tarjetas glitch** SUGAR BUNKER, PIZZAS AREZZO, SABORÉALO7 | "que estén" / "a punto de quebrar" | −13/−19 | curiosidad: el plan del video |
| 10 | Lente circular se cierra sobre la cara (10.35–10.65, FP T8); **10.68 flash** + flecha roja neón | "para que yo llegue"; corte en "yo" (10.66) | −11/−16 | curiosidad (el engaño) |
| 11 | Flecha roja apuntando a Daniel | "fingiendo ser un youtuber" | −12/−22 | curiosidad / humor |
| 12 | Flecha sale; logo de YouTube 3D cae (12.65) | en "youtuber" (12.56) | golpe 12.2 (+8,7 LU) | humor |
| 13 | Gorro y chaqueta de chef sobre Daniel (13.05; gris → blanco 13.1) | "que hace videos de comida" | −13/−18 | humor (disfraz de youtuber de comida) |
| 14 | Chef + logo; **14.95 flash** | "comida" (14.44) | −11/−18 | — |
| 15 | Mujer caminando por la calle; **15.78** → fila frente a la pizzería | "y que de la nada" / "empiecen" (15.72) | −14/−18 | promesa |
| 16 | Fila; **16.78** → Sugar Bunker con gente | "muchísimos" (16.70) "suscriptores" | −16/−21 | promesa |
| 17 | Sugar Bunker con fila | "muchísimos suscriptores" | −16/−24 | promesa |
| 18 | **18.22** → chavos comiendo pizza; contador verde aparece en "compremos" (18.44): $52 → $325 → $1814 | "y le compremos muchas cosas" | golpe 18.0 (+8,7 LU) | promesa (cifra) |
| 19 | $9265 → **$10000** (19.2); el fondo pasa a B/N desenfocado y luego a billetes (19.15) | "muchas cosas" | −13/−18 | promesa |
| 20 | "$10000" con billetes que caen | "a los dueños de este negocio" | −11/−20 | promesa |
| 21 | $10000; **21.8 salida en rebanadas verticales**: la cara entra desde arriba | último subtítulo del gancho | −12/−22 | — |
| 22 | Selfie riendo en otro lugar (escaleras) | **sin subtítulos desde aquí** [OBS] | **golpe 22.0 (+10,3 LU), −7 LUFS**: lo más alto del gancho | — |
| 23 | **Corazón 3D** a la izquierda (22.7) | "un empujoncito" (22.92) | −15/−19 | razón emocional |
| 24 | Corazón + **maletín con gráfica verde ascendente** (23.95) | "y dar un poco a conocer" | −8/−17 | promesa (crecimiento) |
| 25 | Corazón + maletín | "su negocio" | −13/−19 | promesa |
| 26 | Salen corazón y maletín (26.3); **26.46 corte + punch-in desenfocado** a otro selfie (árboles) | "Y es que panas" (26.36) | −11/−16 | paso a la acción |
| 27 | Selfie, mueca | "ahorita" | −9/−16 | — |
| 28 | Selfie | "estamos llegando" | −14/−18 | — |
| 29 | Selfie; **29.80** → interior de Sugar Bunker | "al primer negocio"; "un negocio" 30.00 | golpe 30.0 (+8,5 LU) | entrada al primer negocio |

**Patrón de corte [OBS]:** los cortes caen en la **primera palabra de cada frase** (±0,1 s): 0.63/"vamos" 0.66, 2.17/"que" 2.22, 3.70/"quebrar" 3.66, 8.5/"que" 8.56, 10.68/"yo" 10.66, 15.78/"empiecen" 15.72, 16.78/"muchísimos" 16.70, 18.22/"Y" 18.14, 26.46/"Y" 26.36. Cada gráfico entra en la palabra que ilustra: logo en "youtuber", contador en "compremos", corazón en "empujoncito". El nivel momentáneo no baja de −24 LUFS en 0–30 s: pared de sonido continua.

**Corrección al registro [OBS]:** `graficos.md` da a entender que los subtítulos siguen tras 0:05.2. En gancho_4 y min_000 **no hay subtítulos de 0:22 a 0:41** (salvo la tarjeta) **ni de 0:46 a 0:59**; vuelven de forma estable hacia 1:52 con el sistema blanco/amarillo. En min_018 también faltan en 18:00–18:01, 18:33 y 18:41–18:44. Parece descuido del primer video, no decisión [INF].

**Qué promete:** que sus seguidores, fingiendo ser clientes, salvarán tres negocios a punto de quebrar comprándoles mucho ("$10000", 0:19.2) mientras él finge ser un youtuber de comida.
- **Primera demostración:** "primera compra del día" (4:20.9) y "ya empiezan a llegar los clientes" (4:16); la dueña confirma que no les pasa normalmente (5:04–5:07).
- **Primer pago:** $1,640 (8:04).
- **La cifra de $10,000 nunca se alcanza** [INF]: los pagos que dice suman $3,035 (1,640 + 870 en 17:28 + 525 en 25:33). Los "100 clientes" del título tampoco se cuentan [PEND].

**Curiosidades que deja abiertas y cuándo se cierran:**
1. **¿Cuáles son los 3 negocios?** (tarjetas 0:09). Se paga en 0:33 (Sugar Bunker), 8:20 (Pizzas Arezzo) y 18:08 (Saboréalo7), cada uno con su tarjeta.
2. **¿Se lo creerán?** (el youtuber falso, 0:11–0:14). Primer cierre en 5:08–5:13 ("no tenían ni idea"); se repite en 8:09, 14:14 y 17:23 ("se la creyó completita").
3. **Abierta en 0:47–0:56:** "vamos a ir a lugares que necesitan más el apoyo… quédense a ver todo el vídeo". Promete una escalada que se cierra en 17:58 ("al que más podremos ayudar") y en la historia de la mamá (20:49–21:59). Es la **única curiosidad de largo plazo**, y es verbal.
- **No hay giro en el gancho:** todo es promesa más mecánica. El 01 sí lo añade (ver §12).

---

## 4. Mapa narrativo (30 s – final)

| TC | beat | tipo | recurso de edición | hipótesis de retención |
|---|---|---|---|---|
| 0:30–0:41 | Llegada a Sugar Bunker y tarjeta de reseña 1 ("Somos 3 amigos…", 3 de 5 estrellas) | reenganche | Interior (29.8), selfie leyendo (31.8), **tarjeta 7,45 s sin subtítulo** sobre el selfie oscurecido [OBS min_000] | Pone lo que está en juego, pero frena: de 32 a 12 cortes/min |
| 0:41–1:01 | "Voy a llegar de sorpresa"; "quédense a ver todo el vídeo" | curiosidad nueva (verbal) | Selfie con punch-in 0:44.38; fachada rosa con **color selectivo + flecha roja** (0:50.1–0:52.65); dos selfies sin subtítulos | **Riesgo medio:** 20 s de selfie hablado; lo sostiene la promesa explícita de "lugares que necesitan más" |
| 1:01–2:00 | Caminata entre fans, "¿qué pensará la gente?", instrucciones al grupo | escalada (preparación) | **Tag "SUGAR BUNKER" con glitch-in** arriba a la izquierda (1:01.4); vlog en mano, whips; 27–31 cortes/min | El minuto más rápido: energía de grupo, complicidad con el espectador |
| 2:00–2:25 | Llega a la tienda, saluda a la dueña, pide permiso de grabar | escalada (el engaño empieza) | **Marco REC "CTFID CHANNEL 04"** en contrapicado (2:08.46–2:23.3); subtítulo amarillo para la dueña (2:22) | [INF] el REC vende "cámara escondida" |
| 2:25–4:00 | Tour: dulces, Pancha la mapache, PRIME, origen de la tienda | respiro | POV de estantes, planos de 8–12 s (T58, T62) | **Riesgo medio-alto:** ~95 s de tienda antes del primer cliente |
| 4:00–5:13 | "¿Quién va a ser el primero?"; primera compra (4:20.9); "Se fue…" (4:27); Axel: "¿no está muy obvio?"; dueña: "no, la verdad no" (5:07) | **recompensa (1.ª prueba)** | Mano, subtítulos amarillos; **B/N de ~1,5 s con "Se fue…" como gag** (4:27.1–4:28.x) [OBS min_004] | Primera demostración de la promesa |
| 5:13–6:05 | Tienda llena, chavos "lo vimos en TikTok" | escalada | B-roll de la tienda llena, entrevistas rápidas | Se sostiene sola |
| 6:05–7:00 | Llega un youtuber real ("tiene 15 millones", 6:43) | **giro menor / sorpresa** | Planos de su llegada, gradual 6:13; cama con ritmo 6:10–6:20 [INDIRECTO] | [INF] reengancha justo cuando la tienda llena empieza a repetirse |
| 7:00–7:35 | Dueñas felicitan, "Pancha es la gerente" | cierre de bloque emocional | Plano de 17,7 s (T124); tag a 7:09 | Respiro tras el pico |
| 7:35–8:12 | Testimonios de chavos con los dulces; pago **$1,640** (8:04); "se la creyeron completita" (8:09) | recompensa / cierre del negocio 1 | Montaje de reacciones, golpe 7:45.6; cama con ritmo 7:40–7:50 y 8:00–8:05 | Cierra el negocio 1 con cifra |
| 8:12–8:43 | Negocio 2: "pizzería muy, muy chiquita"; tarjeta 2 ("no tengo para comer", 4 estrellas); reflexión "la economía en Latinoamérica" | reenganche + subida de lo que está en juego | B-roll de la pizzería (8:16–8:18) que v2 no detecta; **tarjeta 10,9 s** (8:20.1–8:31.0) con letras que vuelan [OBS min_008] | La reseña es más dura que la 1: sube la necesidad |
| 8:43–9:38 | Briefing a los fans ("actúen como si no me conocen"), llegada con REC al toldo DiDi | escalada (preparación) | Grupo en la calle, tag Pizzas Arezzo (9:09), REC 9:13.7–9:36 | Repite el esquema del negocio 1: el espectador ya sabe qué viene |
| 9:38–12:35 | Pizzas, "no hay clientes de momento" (10:01), el dueño Abraham, horno, calor, "hay veces que llego al límite" (11:53) | respiro largo / lo que está en juego | Vitrina (11 s), entrevistas de 7–12 s; 10–12 cortes/min | **Zona de mayor riesgo del video:** ~3 min sin clientes y con un esquema ya visto. Lo salva el dueño (sincero, cifras de renta) [INF] |
| 12:35–13:36 | Primeros fans piden rebanadas ("vi un video en Facebook", 13:19) | escalada | Golpe 12:35.5, cama con ritmo 12:35–12:40; menú inserto y tag (13:15–13:16) [OBS min_013] | Reengancha con el engaño en acción |
| 13:36–14:20 | "Ya están llegando clientes", fila; VO: "este hombre no tenía ni idea… sudando" (14:14) | **escalada → recompensa** | **Glitch RGB a 13:36.65** marca la llegada de desconocidos; mano rápida; golpe 13:28.9 (+17,3 LU) | Corte de entrada con glitch = "ahora sí empieza" |
| 14:20–15:45 | Refrescos, clientes opinan ("team hawaiana"), **"se acabó la pizza"** (15:22) | **clímax del negocio 2** | Cortes de reacción, cama con ritmo 14:55–15:10 | La prueba más visible del video: el producto se agota |
| 15:45–16:49 | Vuelve el youtuber famoso ("es el youtuber otra vez", 15:54) | reenganche (callback) | Entrevista al youtuber | Callback del 6:43 |
| 16:49–17:12 | "¿Eres policía?", se espantan; Daniel "roba" una rebanada | alivio cómico | POV, golpe 17:06.9 (+18,1 LU, el más fuerte) | Humor antes del pago |
| 17:12–17:58 | Dueño "contento", "se la creyó completita" (17:23), **$870** (17:28), link en la descripción | recompensa / cierre del negocio 2 | Plano de la fila del gancho reutilizado (17:27.2) | Cierra con cifra y CTA al negocio |
| 17:58–18:47 | Negocio 3: "al que más podremos ayudar"; **tarjeta 3 de 25,3 s**; "así es la vida, lamentablemente" | reenganche emocional | Golpe 18:06.5 en "me llegó este mensaje"; tarjeta [OBS min_018] | **Riesgo:** 25 s de lectura; lo sostiene que es "el último y el que más lo necesita" |
| 18:47–20:33 | Fans escondidos, REC en la paletería rosa, sabores, Daniel prueba | escalada suave | REC 18:56–19:09; plano de 27 s del congelador (19:21) | **Riesgo medio:** los minutos más lentos del video (7/min) |
| 20:33–21:59 | La mamá: perdió 2 congeladores, volvió a empezar, llegó sola a Querétaro | **giro emocional / clímax** | Planos fijos de las dueñas, sin efectos; cama con ritmo 21:10–21:20 | [INF] el clímax del video no es de ritmo sino de historia |
| 21:59–22:16 | "Este negocio me llegó al corazón", felicitación a las mamás | cierre moral | Selfie/dueñas | Da sentido al video |
| 22:16–25:05 | Llegan clientes, "parece el metro", novios con ramo | **escalada final → recompensa** | Mano rápida (17–22 cortes/min), cama con ritmo 23:35–23:45, 24:05–24:20, 25:00–25:05 | Repite el pico de los otros negocios, más largo |
| 25:05–25:37 | "Sospecharon un poquillo" (la hija ya había visto los videos); **$525** (25:33) | recompensa / honestidad | Entrevista; tag Saboréalo7 (25:12) [OBS min_025] | La confesión hace más creíble el resto [INF] |
| 25:37–25:52 | "Que no sea de una sola vez"; **CTA: "dejen en los comentarios qué otros negocios"** (25:46) | cierre / llamado a la acción | Selfie con camisa verde sobre fondo oscuro, grabado aparte (25:46.7) [OBS min_025] | CTA que alimenta el siguiente video |
| 25:52–25:58 | Foto grupal "Muchísimas gracias", fundido a negro | cierre | Plano grupal con ligero zoom; negro desde 25:56 | — |

**Dónde podría perderse la atención [hipótesis]:**
1. **9:38–12:35** (pizzería sin clientes): es el segundo negocio, el espectador ya conoce el esquema y no hay ninguna incógnita nueva hasta 13:36.
2. **2:25–4:00** (tour de Sugar Bunker antes del primer cliente).
3. **18:06–20:33** (tarjeta de 25 s + congelador de 27 s): los dos minutos más lentos, aunque los respalda la promesa "el que más lo necesita".
4. **0:30–1:01**: frenazo justo después del gancho (de 32 a 12 cortes/min). El "quédense a ver todo" (0:53) lo intenta compensar.

---

## 5. Edición

### 5.1 Patrones de corte (con TC)

- **Gancho de motion graphics con flash en cada corte** (0:00–0:22): flash blanco + glitch en 0:00.6, 0:01.4, 0:02.2, 0:10.7 y 0:14.9; los gráficos 3D cubren el cambio [OBS gancho_1–3].
- **Transiciones "de autor" solo en el gancho y en el primer minuto:** vidrio roto (4.7–5.1), iris con mapa (8.3–8.5), lente que se cierra (10.35–10.65), **rebanadas verticales** (21.8–22.1 y 52.65–53.0), punch-in desenfocado (26.46). Después del minuto 1 casi todo es corte seco [registro; OBS hasta 1:00].
- **Corte de salto en selfie:** 0:40.9 y 0:44.38 (punch-in digital), 0:59.33; el selfie largo se rompe con zoom digital, no con B-roll [registro + OBS min_000].
- **B-roll de fachada al nombrar el negocio:** 1:04.7 (Sugar Bunker), 8:16 (pizzería), 22:00 (Saboréalo7). Es el equivalente del "establishing shot".
- **REC contrapicado al llegar a cada negocio:** 2:08.46, 9:13.7, 18:56. Es el momento del engaño (Daniel se presenta como youtuber de comida) y se marca como "cámara oculta" [OBS min_018 a 18:58].
- **Glitch como corte de entrada de los clientes:** 13:36.65 [OBS min_013: 13:36 → 13:37 nuevos clientes].
- **Gag con B/N:** "Se fue…" (4:27.1) cuando un niño sale sin comprar. Dura ~1,5 s, no 5,8 s como dice el registro [OBS min_004].
- **Narración posterior sobre la imagen** (no croma): 8:09 "se la creyeron completita", 14:14 "este hombre no tenía ni idea", 17:23, 25:27. Daniel explica después lo que pasó, sobre B-roll del momento [texto + OBS min_025 25:28–25:32].
- **Reutilización del gancho:** la fila de 0:15.78 reaparece en 17:27.2; el B-roll de la pizzería de 0:01.44 (mujer con sombrero) reaparece en 8:16 [OBS min_008]. El gancho se montó con material del cuerpo.
- **Planos largos donde manda la información:** T124 (7:07, 17,7 s), T297 (19:21, 27,3 s); son pocos y siempre con alguien hablando.

### 5.2 Tomas por rol y encuadre

Recuento aproximado sobre las filas de [tomas.md](tomas.md) (muchas filas agrupan varias tomas de v2 con el mismo contenido; los roles fuera del gancho son ±1 bloque):

| rol | tomas (≈) | % tomas | lectura |
|---|---|---|---|
| Acción (Daniel con dueños, fans, clientes) | ~260 | ~63 % | El video es de **interacción**, no de Daniel a cámara |
| B-roll (fachadas, estantes, filas, producto) | ~95 | ~23 % | Sobre todo POV de producto y filas |
| A-cámara (selfie/vlog) | ~50 | ~12 % | Concentrado en el gancho, en las llegadas y en las transiciones entre negocios (8:12, 17:49, 18:00, 25:46) |
| Gráfico a pantalla completa | ~7 | ~2 % | Solo gancho y tarjetas |

Encuadre dominante: **PM en mano** (~70 % de las filas), PG para filas y fachadas, detalle POV para productos, **PM contrapicado** solo con el marco REC.

---

## 6. Gráficos

### 6.1 Sistema visual [OBS en las hojas vistas]

- **Jerarquía:**
  1. Objetos y palabras 3D gigantes (emojis, QUEBRAR, iPhone, logo de YouTube, contador, corazón, maletín): **solo en el gancho** (0:00.65–0:26.3).
  2. **Tarjetas de reseña** a pantalla completa, una por negocio (0:33.45, 8:20.1, 18:07.9).
  3. **Tags de negocio** arriba a la izquierda (placa translúcida, nombre en color del negocio + icono de TikTok), ~10 apariciones de 4–6 s.
  4. Marco REC "CTFID CHANNEL 04" (3 veces).
  5. Subtítulos.
- **Tipografía:**
  - Subtítulos: sans redondeada negrita, una línea, blanco con contorno/sombra negra.
  - Tarjetas: título sans negrita blanco grande; "Usuario: **SECRETO**" en rojo; texto del mensaje en sans fina con interletrado amplio mientras se arma.
  - QUEBRAR: sans extra-gruesa roja con contorno y glow; "A PUNTO"/"DE" en blanco con bisel.
  - Contador: 3D verde neón con brillo interior.
  - REC: monoespaciada fina.
- **Color:**
  - **Blanco** = Daniel; **amarillo** = otras personas (desde ~1:52) [OBS min_004, 013, 025].
  - **Rojo** = peligro/señal (QUEBRAR, flecha neón, SECRETO).
  - **Verde neón** = dinero y crecimiento (contador, gráfica del maletín).
  - Cada negocio tiene su color en tarjetas y tags: **magenta** Sugar Bunker, **rojo** Pizzas Arezzo, **cian** Saboréalo7 [OBS gancho_2].
- **Contornos y glow:** todos los objetos 3D llevan resplandor de su color (corazón rosa, flecha roja, contador verde) para separarse del metraje claro.
- **Posición:** subtítulos abajo al centro; objetos 3D a los lados de la cara (corazón izquierda, maletín derecha, iPhone derecha, flecha izquierda), **nunca encima de la cara**; tags arriba a la izquierda.

### 6.2 Los 10 gráficos clave

| # | TC | gráfico | sincronía |
|---|---|---|---|
| 1 | 0:00.65–0:03.0 | 3 emojis 3D (caramelo, pizza, helado) sobre fachadas pixeladas | Uno por corte con flash (0.63/1.44/2.17), cada uno en la primera palabra del bloque; el helado "cae" en 2.9 para dar paso al título |
| 2 | 0:02.9–0:05.1 | "A PUNTO" → "DE" → **"QUEBRAR"** rojo con billetes, rayos y vidrio | Palabra a palabra con la voz; QUEBRAR a 3.70 sobre "quebrar" 3.66; el vidrio estalla en el hueco de voz 4.0–4.6 y revela el selfie en "Y" |
| 3 | 0:05.7–0:08.25 | iPhone 3D con el perfil de IG | Entra en "Instagram" (6.46 en voz; el teléfono gira y muestra la pantalla a 6.3); cae a la derecha antes del iris |
| 4 | 0:08.3–0:10.65 | Iris blanco con mapa topográfico + **3 tarjetas glitch de los negocios** + lente | Iris en "que estén"; la tercera tarjeta entra en "a punto de quebrar" (9.16–9.92); la lente se cierra sobre la cara en "para que yo" |
| 5 | 0:10.6–0:12.5 | Flecha roja neón hacia Daniel | Entra con flash en "yo" (10.66) |
| 6 | 0:12.65–0:14.85 | Logo de YouTube 3D + gorro y chaqueta de chef sobre Daniel | Logo en "youtuber" (12.56); disfraz en "que hace videos de comida" |
| 7 | 0:18.4–0:21.75 | Contador $ → **$10000** con fondo de billetes | Arranca en "compremos" (18.44); llega a 10000 en "muchas cosas" (19.2); sale en rebanadas |
| 8 | 0:22.7–0:26.3 | Corazón (izq.) y maletín con gráfica ascendente (der.) | Corazón en "empujoncito"; maletín en "dar a conocer"; salen juntos antes del corte de 26.46 |
| 9 | 0:33.45 / 8:20.1 / 18:07.9 | **Tarjetas de reseña** "Usuario: SECRETO", estrellas (3, 4, 4 de 5), texto que se arma | La voz lee la reseña y **no hay subtítulo**; fondo = el selfie oscurecido; letras del título que vuelan y se asientan (8:20, 18:07.6) [OBS min_000, 008, 018] |
| 10 | 0:50.1–0:52.65 | Fachada rosa a color sobre calle en B/N + flecha roja | Ilustra "lugares que necesitan más el apoyo" (0:47–0:52) y siembra el negocio 3 (la paletería rosa) [INF] |

**Recurrentes:** tags de negocio (1:01.4, 2:26, 7:09, 9:09, 9:39, 13:15, 17:39, 19:11, 23:00, 25:12; ±1 s salvo el primero) y REC (2:08.46, 9:13.7, 18:56). No hay lower thirds con nombres, ni tarjeta de suscripción, ni pantalla final. Detalle en [graficos.md](graficos.md).

---

## 7. Rotoscopía y máscaras

| TC | efecto | delante / detrás | entrada / salida | dur. | por qué ahí | OBS / INF |
|---|---|---|---|---|---|---|
| 0:12.65–0:14.85 | Gorro y chaqueta de chef ajustados a Daniel | disfraz / selfie | Aparecen a 13.05 en gris y pasan a blanco (13.1–13.2); salen con flash 14.85 | 2,2 s | Gag visual del "youtuber de comida" | [OBS gancho_2] encaje en cabeza y hombros; [INF] tracking de cabeza |
| 0:08.3–0:10.65 | Máscara circular (iris) con efecto lente | mapa con tarjetas / selfie | Punto blanco en la mejilla (8.25) que se expande; vuelve como lente (10.25–10.5) | 2,35 s | Entrar "dentro" de la idea y volver a la cara | [OBS gancho_2] |
| 0:03.7–0:05.1 | Vidrio roto como máscara de transición | texto y fragmentos / fondo B/N → selfie | Estalla en 3.7, barre en 4.7–5.05 | 1,4 s | Remata la palabra QUEBRAR | [OBS gancho_1] |
| 0:00.65–0:03.0 | Mosaico sobre los rótulos de las fachadas | mosaico / fachada | Fijo en cada toma | 2,35 s | **No revela** qué negocios son hasta las tarjetas (curiosidad) | [OBS gancho_1]; [INF] rectángulo o tracking |
| 0:50.1–0:52.65 | Color selectivo: fachada rosa a color y brillante, resto en gris | fachada + flecha / calle B/N | Fachada ya selectiva al corte; sale con rebanadas | 2,55 s | Señalar "el lugar que más lo necesita" | [OBS min_000]; [INF] máscara de color o roto de la fachada |
| 0:18.4–0:21.75 | Fondo sustituido por billetes bajo el contador | contador / escena → fondo B/N de billetes | Cambio a 19.15 | 3,35 s | Exagerar el dinero | [OBS gancho_3] sin recorte de personas |
| 0:05.7–0:08.25 / 0:22.7–0:26.3 | Objetos 3D sobre el selfie (iPhone, corazón, maletín) | objeto / selfie | Pop de pequeño a grande | 2,5–3,6 s | Ilustrar la palabra | [OBS] sin máscara: van por encima y a un lado de la cara |
| 0:33.45 / 8:20.1 / 18:07.9 | Selfie oscurecido bajo la tarjeta | tarjeta / selfie | Oscurece mientras entran las letras | 7,45 / 10,9 / 25,3 s | Legibilidad | [OBS] capa negra con opacidad, la cara se intuye |
| 4:27.1–~4:28.6 | B/N global | — | Corte seco; vuelve a color con corte | ~1,5 s | Gag "Se fue…" | [OBS min_004]; corrige los 5,8 s del registro |

No hay recortes de persona delante de texto ni pantallas divididas en lo que vi. Las zonas 1:06–1:30 y 2:34–3:15 no se revisaron a fondo [PEND].

---

## 8. Sonido (sin escucha; nivel, espectro, golpes y texto)

- **Global [OBS]:** −12,2 LUFS integrado, LRA 6,5 LU, **pico +2,7 dBFS** (por encima de 0: posible recorte). `silencios.txt` vacío: no hay silencios ≥ 0,4 s en todo el video.
- **Gancho como pared de sonido [OBS]:** en 0–30 s el momentáneo va de −7 a −24 LUFS. El hueco de voz 4.0–4.6 (vidrio) se mantiene a −12/−18, así que hay efectos o música debajo [INF]. El pico (−7, golpe +10,3 LU a 0:22.0) coincide con la salida del contador en rebanadas y la entrada del selfie: el "impacto" del cambio de bloque.
- **Golpes que marcan gráficos en el gancho:** 12.2 (flecha sale / logo de YouTube), 18.0 (antes del contador), 22.0 (rebanadas → selfie), 30.0 (entrada al primer negocio). Coinciden con los cortes ±0,3 s [OBS golpes.tsv].
- **Cama [INDIRECTO, `cama.tsv`/`cama_cambios.tsv`]:** no hay música continua clara. Hay ventanas de 5–15 s con pulso regular, y **casi todas coinciden con montajes de clientes**: 6:10–6:20 (llega el youtuber), 7:40–7:50 (testimonios de dulces), 8:00–8:05 (pago $1,640), 12:35–12:40 (fans piden), 13:35–13:45 (llegan clientes), 14:55–15:10 (clientes opinan), 16:50–17:10 (robo de rebanada / dueño), 24:05–24:20 (paletería llena), 25:00–25:05. [INF] La música entra bajo los montajes de "llega gente" y sale en las conversaciones. Ritmo con huecos a −9 dB en 21:10–21:20 (historia de la mamá): posible música emotiva [PEND].
- **Golpes más fuertes del video** en el clímax de la pizzería: 13:28.9 (+17,3 LU), 16:13.6 (+16,8), 16:34.8 (+17,7), 17:06.9 (+18,1), 17:21.3 (+17,2). [INF] Risas, gritos o SFX de remate; no se distinguen sin escuchar.
- **Nivel por minuto:** sube de forma progresiva unos 4–5 LU (min 4: −16,6 → min 24: −10,3). [INF] El final suena más "lleno" que el principio, en parte porque hay más gente en cuadro.
- **Remate sonoro de la tarjeta 3:** golpe a 18:06.5 en "me llegó este mensaje", 1,4 s antes de que entren las letras.
- **Final:** golpe y bajo en la foto grupal (25:52–25:56) y fundido a silencio sobre negro (25:56–25:57.8).
- **Ducking y SFX concretos:** [PEND]. Para escuchar: 4:30 (caída de cama −19 → −27 dB tras el B/N), 6:10, 14:55, 16:50–17:10, 21:10.

---

## 9. Color y contraste

- **Look [OBS]:** luz de día dura, saturación alta, blancos a menudo quemados (cartel "BOLIS $10" y 25:38–25:41 sobreexpuestos [OBS min_025]). Cada negocio tiene su paleta: morado/verde lima (Sugar Bunker), rojo del toldo (pizzería), **rosa** (paletería, 18:56 en adelante). La llegada a la paletería es en hora dorada (18:00–18:46, tonos cálidos) [OBS min_018].
- **Rojo:** QUEBRAR, flecha neón, "SECRETO". **Verde:** dinero. **Amarillo:** voces de terceros.
- **B/N:** fondo del título (0:03), color selectivo (0:50) y gag "Se fue…" (4:27). Nunca para emoción. El 01 lo usa para emoción (ver §12).
- **Contraste de gráficos [OBS]:** los objetos 3D llevan glow para leerse sobre la calle soleada; las tarjetas oscurecen el fondo casi a negro; los subtítulos tienen contorno negro fino y se leen bien salvo sobre los blancos quemados.
- **Cierre:** la selfie final (25:46.7) es la única toma con fondo oscuro y camisa verde, de otra sesión: separa el CTA del vlog [OBS min_025].
- **Tramos que funcionan sin efectos:**
  - **4:00–5:13:** primer cliente, entrevistas en la calle, dueña sorprendida; solo cortes de mano y subtítulos de dos colores. La situación (el engaño en vivo) basta [OBS min_004].
  - **13:36–14:20:** la fila crece en la pizzería; el único efecto es el glitch de entrada [OBS min_013].
  - **20:33–21:59:** la mamá cuenta la pérdida de los congeladores en planos fijos; cualquier efecto estorbaría [registro + texto; PEND visual].
  - **22:16–25:05:** paletería llena, novios; ritmo y gente.

---

## 10. Técnicas transferibles a Pana Topete

1. **Un gráfico por palabra clave, con la entrada pegada a la palabra** → en los 20 primeros segundos de cualquier video de reto o ayuda → escribir el gancho en 6 frases, elegir el sustantivo fuerte de cada una y hacer un objeto 3D o una palabra gigante que entre ±0,05 s sobre esa palabra (ref. QUEBRAR 0:03.70 / "quebrar" 3.66; contador en "compremos" 0:18.44).
2. **Cortar en la primera palabra de la frase, con flash** → montaje de gancho → cada bloque de voz = un plano; flash blanco de 2–3 fotogramas en el corte (ref. 0:00.63, 0:01.44, 0:10.68, 0:14.95).
3. **Mostrar el plan sin revelarlo** → videos con varias paradas → pixelar los rótulos en el gancho y presentar las paradas como tarjetas en un mapa (ref. 0:00.65–0:03 y 0:08.3–0:10.35); se revelan al llegar a cada una.
4. **La reseña del afectado como tarjeta** → cuando hay que explicar por qué importa → pantalla negra translúcida sobre el propio selfie, nombre grande, "Usuario: SECRETO" en rojo, estrellas que se llenan, texto que se arma mientras se lee; **máx. 10–11 s** (ref. 0:33.45 y 8:20.1; la de 25 s en 18:07.9 es demasiado larga).
5. **Señal visual de "esto es en secreto"** → en el momento del engaño o de la sorpresa → marco REC con aberración cromática y plano contrapicado (ref. 2:08.46, 9:13.7, 18:56).
6. **Glitch como corte de "ahora sí"** → cuando entra lo que el público esperaba → un glitch RGB de 1–2 fotogramas justo en el corte (ref. 13:36.65).
7. **Narración posterior sobre la imagen del momento** → para cerrar cada bloque con la conclusión ("se la creyó completita") y la cifra → voz grabada después, sobre el B-roll, sin croma (ref. 8:04–8:11, 17:23–17:32, 25:27–25:36).
8. **Reutilizar el cuerpo para el gancho** → siempre → montar el gancho al final con los mejores planos del cuerpo (fila de 0:15.78 = 17:27.2).

---

## 11. Pendiente / dudas

- **Cifra de tomas:** 416 es la cota baja. Faltan cortes ocultos fuera de 0:00–2:45 (vi ~7 en 4 minutos muestreados); rango 416–455 [INF]. Revisar sobre todo las tomas largas T124 (7:07), T141 (8:15), T287 (18:06) y T297 (19:21).
- **Subtítulos ausentes** en 0:22–0:41, 0:46–0:59 y en tramos de 18:00–18:44: ¿descuido o decisión? Revisar min_001–003 para ver cuándo se vuelven constantes.
- **Música:** solo indirecta. ¿Hay música bajo los montajes de clientes (pulso en `cama.tsv`) y en la historia de la mamá (21:10)? Escuchar 4:30, 6:10, 14:55, 16:50–17:10 y 21:10.
- **Min 9–12, 14–17 y 19–24 sin hoja vista:** el mapa de esos tramos sale de la transcripción y del registro.
- **"100 clientes" y "$10,000":** ninguno se demuestra en pantalla; los pagos dichos suman $3,035.
- **El youtuber invitado (6:43, 15:54):** no sé si fue planeado o casual; el texto sugiere que es real ("15 millones").

---

## 12. Comparación con 01 (`gkzCMS9UX9o`, publicado 3 meses después)

Fuente del 01: [../01_gkzCMS9UX9o/ficha.md](../01_gkzCMS9UX9o/ficha.md). TC del 09 en la columna izquierda, del 01 en la derecha.

**Qué se mantiene (la plantilla):**

| elemento | 09 (agosto) | 01 (noviembre) |
|---|---|---|
| Guion del gancho | "En este vídeo vamos a **salvar** a negocios…" 0:00; Instagram 0:05.9; youtuber de comida 0:11; "empiecen a llegar" 0:15; "compremos" 0:18.4; "empujoncito" 0:22.9 | Mismas frases en el mismo orden, con "**apoyar**": Instagram 0:05; youtuber 0:09.6; "llegar" 0:12.5; "compremos" 0:15.5; "empujoncito" 0:19 |
| 3 íconos 3D sobre fachadas pixeladas | caramelo/pizza/helado, cortes 0.63/1.44/2.17 | torta/pastel/calavera, cortes 0.79/1.46/2.13 |
| "A PUNTO DE QUEBRAR" + vidrio roto | 2.9–5.1 | 2.45–4.4 |
| Iris blanco → mapa con 3 tarjetas glitch | 8.3–10.65 | 6.9–8.55 |
| Contador verde → $10000 con billetes | 18.4–21.75 | 15.6–18.75 |
| Tarjeta de reseña (usuario oculto, estrellas, sin subtítulo) | "SECRETO", 3 tarjetas de 7,45 / 10,9 / 25,3 s (0:33, 8:20, 18:08) | "ANÓNIMO", 4 tarjetas de 7,5–18 s (0:56.75, 9:57, 15:59.9, 23:44.7) |
| Marco REC en la llegada | "CTFID CHANNEL 04", 3 veces (2:08, 9:13, 18:56) | "CAM 01 – PLATFORM A", ~12 veces (de 0:00 a 25:02) |
| Subtítulos blanco = Daniel / amarillo = otros | desde ~1:52 | desde ~1:57 |
| Corte en la primera palabra de la frase | 10.68/"yo", 18.22/"Y" | 8.63/"Para", 20.98/"Pero" |
| Patrón por negocio | lento (dueño) → rápido (clientes) → pago con cifra | igual (lonchería 3:26–9:22) |
| Pagos menores que lo prometido | $3,035 dichos frente a $10,000 | ~6,2 mil frente a $10,000 |
| Mezcla | −12,2 LUFS, pico +2,7 dBFS, sin silencios ≥ 0,4 s | −12,7 LUFS, pico +3,2 dBFS, sin silencios ≥ 0,4 s |

**Qué cambió del 09 al 01 (lo que aprendieron):**

1. **El gancho gana un giro.** El 09 es solo promesa más mecánica y cierra con corazón y maletín (0:22.7–0:26.3). El 01 corta en "Pero lamentablemente" (0:20.98) y abre "un negocio nos quiso estafar", con la calculadora pixelada (0:24.07), que se cierra 21 min después (22:06). El 09 solo tiene la promesa verbal "quédense… lugares que necesitan más" (0:53).
2. **Más ritmo en 30–60 s.** El 09 cae a 12 cortes/min (tarjeta de 7,45 s y dos selfies sin subtítulos, 0:33–1:01). El 01 mantiene 26/min con la micro-tensión "no llegó nadie" (0:30–0:38), que se resuelve en 0:45–0:48. Gancho 0–30: 09 ≈ 32/min corregido; 01 ≈ 38/min corregido.
3. **Narrador en croma.** El 09 narra sobre la imagen del momento o en selfie (8:09, 14:14, 17:23). El 01 añade un Daniel en croma verde sin keyar como narrador retrospectivo (0:08.63, 20:54–23:28), que frena y explica.
4. **Pruebas "de evidencia".** El 09 usa el REC solo como "cámara oculta" de llegada. El 01 lo convierte en recurso de evidencia: cámara oculta de 28 s (21:32–22:00), calculadora legible y B/N con REC para emoción (0:18.8, 9:47).
5. **Rótulos que sustituyen al subtítulo.** El 01 añade rótulos amarillos con asteriscos (*BOLSA GRANDE*, 18:48) y "DUEÑO" con flecha (0:51). El 09 solo tiene tags de negocio arriba a la izquierda (1:01.4…), que el 01 no conserva como sistema [INF por su ficha].
6. **Cuatro negocios en vez de tres**, y video más largo (30:01 frente a 25:58). El 01 sitúa su riesgo en el tramo posterior al clímax (23:36–26:40); el 09 lo tiene en el medio (9:38–12:35).
7. **Cierre.** El 09 cierra con CTA ("dejen en los comentarios qué otros negocios", 25:46), selfie de estudio y foto grupal (25:52). El 01 cierra seco, sin CTA de canal (29:47–29:54).
8. **Lo que el 01 corrigió del 09:** subtítulos estables desde el gancho (el 09 los pierde en 0:22–0:59), tarjetas no tan largas (máx. 18 s frente a 25,3 s) y una incógnita fuerte que tapa el bache del segundo negocio.

**Lectura para Pana Topete [INF]:** el 09 es el prototipo. El 01 demuestra que la plantilla del gancho (íconos → palabra rota → plan en tarjetas → contador → empujoncito) se reutiliza casi fotograma a fotograma. La mejora que más vale copiar es la de 0:20–0:25 del 01: **un "pero" con la prueba escondida que se paga en el último tercio**.
