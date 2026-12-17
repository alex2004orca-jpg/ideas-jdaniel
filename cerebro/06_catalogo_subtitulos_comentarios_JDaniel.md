# 06 — Catálogo, subtítulos y comentarios de JDaniel (investigación pública)

Fecha: 2026-12-17. Canal: JDaniel (UCcrwHnSlK1pwESr6hknupIA). Fuente: solo datos públicos vía yt-dlp, sin cookies, sin descargar video, 37 llamadas (1 listado + 22 fechas + 14 videos con subtítulos/comentarios). YouTube no bloqueó ni pidió sesión. Crudo en `sitio_ideas/investigacion_jdaniel/raw/` (`videos.json`, `catalogo.csv`, `fechas.json`, `vid/` con subtítulos .vtt, .txt limpios e info.json con comentarios).

Etiquetas: [OBS] = observado directo en datos; [INF] = inferencia razonable; [HIP] = hipótesis por probar. Con n pequeño no se afirma causa.

---

## 0. Advertencias que condicionan todo

1. Las vistas de la lista vienen redondeadas a 2 cifras significativas (p. ej. 1.4M). Los ratios son aproximados. [OBS]
2. Las vistas dependen de la antigüedad y de la época del canal. Los videos con mayor ratio bruto son casi todos cortos y viejos (2019-2022): 11 de los 15 «outliers» están en la mitad más antigua de la lista. Por eso reporto dos ratios: bruto (vs mediana global) y «local» (vs mediana de los ±40 videos vecinos en la lista, que corrige parcialmente la época). [OBS/INF]
3. Fechas: no pude fechar los 40 más recientes uno por uno sin pasar el tope de llamadas. Fechas exactas de 15 anclas repartidas en la lista (posiciones 0, 9, 19, 29, 39, 60, 100, 200, 300, 400, 500, 600, 700, 800, 859) y de los 15 con más vistas + los videos de subtítulos. Las demás son por posición en la lista (la lista viene ordenada de más reciente a más antiguo). Anclas: pos 0 = 2026-12-12; pos 39 = 2026-05-14; pos 100 = 2025-08; pos 200 = 2024-11; pos 400 = 2023-03; pos 600 = 2021-10; pos 800 = 2020-03; pos 859 = 2013-07. Los 40 más recientes cubren aprox. mayo a diciembre de 2026. [OBS]
4. Sin retención, CTR, ni ingresos. Un video con muchas vistas no demuestra que retuvo bien. [OBS]
5. Los rasgos de título se detectaron con reglas de texto (regex) sobre títulos; puede haber errores de clasificación de algunas decenas de títulos. Los temas se solapan (un video puede ser negocios + infiltración). [OBS]

---

## PARTE 1 — Catálogo

### 1.1 Tamaño y medianas
- Entradas en /videos: 860; con vistas: **n = 855** (5 sin dato). Shorts excluidos; no se consultó /streams. [OBS]
- Mediana de vistas: **1,000,000** (el canal es de videos con alto rendimiento medio). Máximo 11,000,000; mínimo 807. [OBS]
- Mediana de duración: 714 s (11 min 54 s). Rango 30 s a ~46 min. [OBS]
- Cambio de formato por época (por posición en lista) [OBS]:

| Tramo (aprox. fechas) | n | Mediana de vistas | Mediana de duración |
|---|---|---|---|
| pos 0-59 (may-dic 2026) | 60 | 483,500 | 22 min |
| pos 60-149 (2025-26) | 90 | 660,000 | 22 min 25 s |
| pos 150-299 (2024-25) | 150 | 908,500 | 19 min |
| pos 300-449 (2023-24) | 150 | 1,000,000 | 13 min 52 s |
| pos 450-599 (2022-23) | 150 | 1,500,000 | 6 min 3 s |
| pos 600-749 (2021-22) | 150 | 1,100,000 | 4 min |
| pos 750-859 (2019-21 y antes) | 105 | 884,000 | 4 min |

Lectura [INF]: el canal pasó de videos de 3-6 min con premisa de una frase (2019-2022) a videos de 15-30 min (2023-2026). Los recientes aún acumulan vistas (la mediana de 2026 es menor, pero hay videos recientes de 1-4M).

### 1.2 Los 15 «outliers» altos (ratio bruto vs mediana 1.0M)

| # | id | Vistas | Dur. | Ratio | Fecha | Título |
|---|---|---|---|---|---|---|
| 1 | puOQAX2kOE4 | 11.0M | 3:34 | 11.0 | 2019-04-25 | Entré a la tienda Gucci usando ropa falsa y pasó esto |
| 2 | fPH6vWVhKcA | 9.6M | 5:27 | 9.6 | 2020-03-09 | Finjo encontrar un iPhone 12 para ver cuántos mentirosos lo reclaman y los reúno en persona |
| 3 | QkE7z5x8ECE | 8.9M | 4:25 | 8.9 | 2019-05-12 | Comprando un chicle y dando $5,000 de propina |
| 4 | jd_991uwiCY | 8.4M | 9:40 | 8.4 | 2022-07-20 | Comiendo últimas cenas de prisioneros sentenciados a pena de muerte |
| 5 | kCSiJO53nvQ | 8.4M | 3:48 | 8.4 | 2020-03-21 | Le puse alarmas a la misma hora a todos los iPhones de Apple |
| 6 | UVrpBixgYrQ | 7.8M | 7:14 | 7.8 | 2022-08-15 | Comiendo las últimas cenas de famosos antes de morir |
| 7 | D2x_Pzs9pW4 | 7.7M | 5:33 | 7.7 | 2021-09-18 | Llevando un iPhone falso a garantía a Apple |
| 8 | OYiRwkgdLbk | 7.6M | 2:56 | 7.6 | 2019-07-13 | Le compré a una niña de la calle todo lo que pudo agarrar en 5 minutos |
| 9 | o0uEjZDdAyQ | 7.4M | 3:46 | 7.4 | 2020-03-01 | Comprando un chicle y pagando con un billete de $1,000 |
| 10 | J4ryrC4xuRE | 7.1M | 3:12 | 7.1 | 2019-09-21 | Comprando el iPhone 11 solo con monedas |
| 11 | ICeP5KMOy3c | 6.9M | 22:03 | 6.9 | 2023-12-13 | Crucé Latinoamérica con $1 peso |
| 12 | c2QNhyS9qhk | 6.4M | 11:27 | 6.4 | 2022-07-27 | Comprando lo primero que me aparezca en Mercado Libre |
| 13 | -KHgLi3e-TI | 6.2M | 19:48 | 6.2 | 2024-12-14 | Haciéndole bromas a un depravado por 24 horas |
| 14 | sBR22nP2H2M | 5.8M | 17:26 | 5.8 | 2024-07-03 | Junté a 2 pervertidos en el mismo lugar |
| 15 | _-gYKx05W2A | 5.8M | 13:30 | 5.8 | 2023-03-05 | Comiendo las últimas cenas de youtubers antes de morir |

Con ratio local (corrige época), los más fuertes son los mismos de 2019-2020 más tres recientes: **«Llevé 100 clientes a negocios al borde de la quiebra» (V5wsTwEhUGI, 4.4M, 2026-08-17, ratio local 8.2)**, «Crucé Latinoamérica con $1 peso» (6.9) y «Intenté volver con mi ex» (LkJ_N42kZWM, 1.4M, 2026-12-12, local 3.3; sigue acumulando). [OBS]

### 1.3 Los 10 más bajos (ratio bruto)
Todos son de la etapa temprana (pos 831-857, 2013-2016 aprox.), cortos (30 s a 8 min), sin formato de reto: «Tacos y frío en Querétaro» (807 vistas), «Cómo derrotar al sensei de fuego Club Penguin», «xd», «Reto: tomando el jugo de 5 limones», «Cómo encontrar diamantes fácil» (Minecraft), «Reto 11 limones + salsa + sal», «Cómo comer pizza sin engordar», «Mundy Park Coquitlam 2016», «Cómo descargar un mapa Minecraft 1.6.4» y «¿Qué cosas raras vendía Gucci antes de ser una marca conocida?». [OBS] Son contenido anterior al formato actual; no sirven como contraste de estilo. Como contraste útil usé los más bajos del formato moderno (sección 1.4).

### 1.4 Los más bajos del formato moderno (ratio local, pos < 500)
Series «Pasé de gordo a musculoso» Día 2 y 3 (local 0.25), «Conseguir 10M de suscriptores en 30 días – Parte 2» (0.27), «Pasé 6 horas atrapado en una cueva» (0.28), «Sobreviví con el salario mínimo más bajo» (0.35), «Tratando de encontrar un fantasma para ver si son falsos» (0.36), «Crucé Latinoamérica con un sticker del Mundial – Día 8» (0.39), «Sobreviví al entrenamiento de fuerzas especiales» (0.41), «Me infiltré en un hotel embrujado» (0.42), «Regalando $5000 por cada gol de Cristiano» (0.41). [OBS]
Patrón visible [OBS/INF]: **episodios de continuación (Día N, Parte 2)** rinden claramente menos que el episodio inicial (p. ej. el primero de «Sticker del Mundial» 267k vs inicial en otro título 776k; Día 3-9 entre 212k y 295k). Los retos de supervivencia/aguante prolongado sin un giro humano claro también quedan bajos.

### 1.5 Rasgos de título (conteos exactos sobre n = 855; mediana del ratio con rasgo / sin rasgo)

Ratio local (corrige época), con el ratio bruto entre paréntesis:

| Rasgo | n con rasgo (%) | Mediana ratio local con / sin | Bruto con / sin |
|---|---|---|---|
| Primera persona en pasado (Compré, Crucé, Pasé, Llevé…) | 329 (38.5%) | 1.07 / 0.92 | 1.00 / 0.98 |
| Gerundio al inicio (Comprando, Comiendo…) | 321 (37.5%) | 0.95 / 1.00 | 1.00 / 1.00 |
| Contiene cifra | 391 (45.7%) | 0.90 / 1.07 | 0.99 / 1.00 |
| Dinero (peso, $, moneda, barato, gratis…) | 288 (33.7%) | 0.92 / 1.04 | 1.00 / 1.00 |
| Lugar nombrado (hotel, Oxxo, Gucci, país…) | 242 (28.3%) | 0.94 / 1.00 | 0.88 / 1.00 |
| «Sin que nadie supiera» / infiltrarse / fingir / en secreto | 66 (7.7%) | **1.49** / 0.96 | 1.40 / 0.98 |
| Superlativo / «solo» / «todo» / «último» | 186 (21.8%) | 1.16 / 0.95 | 1.20 / 0.99 |
| Pobre/rico/lujo/naco/barato-caro | 56 (6.5%) | 1.05 / 0.99 | 1.00 / 1.00 |
| Negocios/clientes/vender/puestos | 85 (9.9%) | **1.33** / 0.96 | 1.10 / 0.99 |
| Pregunta con «?» | 16 (1.9%) | 0.74 / 1.00 | 0.76 / 1.00 |
| MAYÚSCULAS casi total | 21 (2.5%) | 0.79 / 1.00 | 0.79 / 1.00 |

Solo época reciente (pos < 400, aprox. mar 2023-dic 2026, n = 400) [OBS]: 1.ª persona en pasado 216 títulos (54%), ratio local 1.09 vs 0.81 sin él; negocios 43 títulos (11%), 1.60 vs 0.93; infiltración/secreto 36 (9%), 1.40; **cifra 206 (52%), 0.82 vs 1.13 sin cifra; dinero 136 (34%), 0.80 vs 1.07**. Lectura [INF/HIP]: en la época larga, los títulos con cifras y dinero no superan a los que dependen de una situación humana o una infiltración; en la época corta (2019-22) la cifra era frecuente en los grandes éxitos (5,000, 1,000, monedas, $1). No es causa; puede reflejar qué temas llevan cifras (retos de aguante).

Notas de forma [OBS]: la voz pasó del gerundio («Comprando…», dominante en 2019-22, 50% de los títulos en pos ≥ 400) a la primera persona en pasado («Llevé…», «Intenté…», 54% en 2023-26). Mayúsculas totales y preguntas retóricas rinden peor. Los éxitos recientes tienen título corto y sin cifra tipo «Intenté volver con mi ex».

### 1.6 Duración y ratio
- Correlación de Spearman duración~ratio bruto: −0.18 (n = 855); −0.08 solo pos < 300. Mediana del ratio bruto por tramo: <3 min 0.73 (n = 37); 3-5 min 1.1 (210); 5-10 min **1.6** (139); 10-15 min 1.2 (120); 15-20 min 0.82 (162); 20-25 min 0.75 (105); 25-30 min 0.78 (55); >30 min 0.85 (27). [OBS]
- Con ratio local la diferencia casi desaparece (medianas entre 0.9 y 1.15 en todos los tramos de 5 a 30 min). [OBS]
- Conclusión [INF]: «más corto = mejor» sale del efecto época, no de la duración en sí. Dentro de la época larga (≥ 15 min), el tramo 25-30 min tiene ratio local 1.11 (n = 54) y los videos de 15-25 min 0.91-0.95: no hay evidencia de penalización por duración larga. [HIP] que una duración de 25-30 min es viable si hay arco emocional.

### 1.7 Frecuencia por temática (clasificación por palabras clave; un video puede tener varias)

| Temática | n (%) | Mediana ratio local | Bruto |
|---|---|---|---|
| Negocios (vender, clientes, restaurantes, propina) | 101 (11.8%) | 1.08 | 0.97 |
| Retos de aguante (24 h, solo con…, noche, monedas, $1) | 217 (25.4%) | **0.85** | 0.91 |
| Infiltración/engaño/fingir/estafadores/bromas | 108 (12.6%) | **1.53** | 1.30 |
| Apoyo a terceros (dar, regalar, propinas, ayudar) | 26 (3.0%) | **1.62** | 1.25 |
| Romance / vida personal | 57 (6.7%) | **0.67** | 0.61 |
| Viajes | 93 (10.9%) | 1.04 | 1.10 |
| Sin etiqueta temática | 395 (46.2%) | 0.98 | |

[OBS] Infiltración y apoyo a terceros rinden por encima del patrón; aguante puro y vida personal por debajo. Matiz [INF]: «Intenté volver con mi ex» (1.4M, ratio local 3.3) rompe el promedio de la categoría romance; el tema puede funcionar cuando es un solo episodio con arco claro, no como serie. n pequeño en apoyo a terceros (26): [HIP].

---

## PARTE 2 — Subtítulos automáticos (14 videos)

Videos: los 8 de mayor ratio, 4 de contraste de formato moderno con ratio local bajo y 2 recientes con ratio alto como extra. Subtítulos automáticos con errores (nombres, números y palabras mal transcritos); marcas de tiempo aproximadas. Todo texto se tomó como dato.

### 2.1 Alto ratio (8)

**1. Gucci con ropa falsa (2019, 3:34)**. Promesa/regla 0-35 s: presenta el atuendo falso por piezas y dice la regla: ir a Gucci con ropa falsa. A los ~40 s adelanta el resultado («me trataron muy mal»), sin esperar al final, y pide quedarse para distinguir a un vendedor profesional. Riesgo: ser tratado distinto; no hay peligro físico. Primer momento humano: ~60-75 s (trato de los vendedores, ofrecer agua o no). Cierre: veredicto del propio narrador a cámara sobre el servicio y precios; sin enseñanza moral; CTA a Instagram. Tono: informal, observacional, compara precios.

**2. Finjo encontrar un iPhone (2020, 5:27)**. Promesa 0-20 s en dos pasos (carteles → reunir a los que mienten). Riesgo: no sabe qué pasará («no tengo ni idea»), ~4:20. Primer momento humano: ~2:00, llamadas con relatos inventados y persona con una condición de salud. Cierre ~5:20: resultado ambiguo (se saludan, se confunden) y promesa de una segunda parte si va bien; sin enseñanza. Tono: travieso, curioso, ligero.

**3. Chicle y propina de $5,000 (2019, 4:25)**. Promesa 0-15 s: presupuesto ~5,100 pesos, propinas crecientes desde 10 hasta 500 (transcripción confusa). Pide like «para no quedarme pobre». Adelanto a ~2:17 («vean lo que pasó cuando iba a dar 3000»). Primer momento humano: ~3:30-4:15, vendedora acepta y casi llora de emoción. Cierre: nota de que le explicó que era un video; sorteo; sin moraleja. Tono: festivo y amable.

**4. Cenas de prisioneros (2022, 9:40)**. Abre en frío (0 s) con una historia trágica de un condenado luego declarado inocente: el momento humano está en el segundo 0. Regla/castigo a ~60 s: si no come la última cena, se come 100 capas de queso con chile. Riesgo: castigo físico de comer; ~60 s. Cierre ~9:00: último caso + sorteo por suscripción; sin enseñanza explícita. Tono: humor negro y trivia, burlón.

**5. Alarmas en iPhones (2020, 3:48)**. Promesa 0-15 s en una frase cotidiana («todos hemos jugado en los celulares de las tiendas…») y la broma exacta. Riesgo: que los empleados sospechen, ~0:20-1:20. Primer momento humano: ~1:45 (jóvenes se sorprenden con el fondo). Cierre ~3:35: pospone el desenlace a Instagram («vayan a ver qué pasó con el guardia»). Sin enseñanza. Tono: travieso, cómplice con la cámara.

**6. Últimas cenas de famosos (2022, 7:14)**. Abre con dato curioso de un famoso (0 s). A ~40-60 s plantea una apuesta con un objeto propio de gran valor (tenis de lujo) que sacrificará si no come lo que toca. Riesgo: comida asquerosa y perder los tenis. Primer momento humano: dato personal del famoso desde el segundo ~10. Cierre ~7:00: cumple la apuesta (los tira a la alberca) y pide suscripción. Sin enseñanza. Tono: autoburla.

**7. iPhone falso a Apple (2021, 5:33)**. Promesa 0-20 s como pregunta («cómo reaccionarían los empleados…»). Costo del teléfono falso (~2,500) a ~40 s. Riesgo: que se burlen; explícito. Primer momento humano: ~2:00-2:20, técnicos revisan y se dan cuenta, y una tienda lo trata con simpatía. Cierre ~5:20: Apple confirma que no es original; CTA a Instagram. Sin enseñanza. Tono: sarcástico y ligero.

**8. Niña de la calle y juguetes (2019, 2:56)**. Promesa 0-30 s: elegir a una niña que trabaja, preguntar a los padres, darle un minuto para tomar lo que quiera. Riesgo/costo: «estos videos no son baratos» (~0:30). Primer momento humano: ~1:00-1:30 (timidez, nunca había tenido un juguete nuevo; sueño de ser veterinaria). Cierre ~2:30: agradece a la audiencia («sin ustedes no podría hacer videos así») y pide apoyo para seguir; la enseñanza queda implícita, nadie la dice. Tono: sobrio, tierno, sin bromas.

### 2.2 Recientes con ratio local alto (extra, 2)

**9. Clientes a negocios al borde de la quiebra (2026-08, ~26 min)**. Promesa 0-25 s con mecanismo completo: pidió recomendaciones a la audiencia, llega fingiendo ser youtuber de comida, atrae clientes y les compra. Riesgo: que sospechen y que no llegue gente (~0:30-0:50). Primer momento humano: ~0:25, mensaje real de un negocio («tres amigos arriesgaron todo»). Cierre ~25:00: resultado en cifra (gasto total 525 pesos en un local), compromiso de volver a apoyar y pregunta a la audiencia por más negocios. La frase motivadora la repiten los comentarios más votados; en la transcripción final la enseñanza es resultado y compromiso, no sermón. Tono: cálido, cercano, humor ligero («pana»).

**10. Intenté volver con mi ex (2026-12, ~25 min)**. Abre confesando una ruptura y contando la historia (0-60 s). Promesa implícita y emocional. Primer momento humano: segundo 0. Cierre ~24:30: conversación breve, y la enseñanza se dice a cámara en primera persona («hagan lo que sientan, no dejen que opinen los demás»), seguida de «Continuará». Tono: confesional, vulnerable, con cliffhanger.

### 2.3 Contraste, ratio local bajo (4)

**11. Hotel embrujado (2025-08, 23:30; local 0.42)**. Promesa 0-10 s con descargo legal y riesgo explícito (si nos cachan nos metemos en problemas). Compañero de reparto desde ~0:20; primer momento humano ~0:20-0:40 (nervios compartidos). Cierre: advertencia a cámara («jamás intenten esto») y agradece. Tono: nervioso y bromista. Hipótesis [HIP]: el arco es largo con poca oferta de desenlace nuevo; los comentarios celebran chistes de compañeros (no el reto).

**12. Hotel todo incluido (2026-07, 21:45; local 0.54)**. Promesa 0-20 s: costó 10,000 y se medirá todo lo que le dan a cambio. Riesgo: ninguno; es contabilidad. Primer momento humano: casi ausente (~0:40, spa). Cierre: «me ahorré 8,100» y consejo turístico a cámara («disfruten sin lamentar el gasto»). Tono: ligero, tipo consumo. Patrón [HIP]: cuenta de precios sin personas ni obstáculo.

**13. Cruzar Latinoamérica con sticker, Día 8 (2026-06, 19:50; local 0.39)**. Abre como diario de continuación: estado de salud y problemas de la serie, sin promesa autónoma en los primeros 60 s. Primer momento humano: ~0:15 (enfermo), pero sin conflicto humano con terceros. Cierre: despedida afectuosa; sin enseñanza. Patrón [OBS]: episodio de serie sin giro propio.

**14. Mejor lugar para ver el Mundial siendo pobre (2026-06, 19:20; local 0.54)**. Promesa 0-35 s con contraste de precio (estadio ~40,000) y lista de opciones. Primer momento humano: tarde. Cierre ~18:40: moraleja a cámara dicha por JDaniel («disfruten con quien quieren, valen más que un boleto»). Patrón [OBS]: tener moraleja clara a cámara no le dio ratio alto en este caso (n = 1); la enseñanza sola no basta [INF].

### 2.4 Patrones medidos en los 14 videos [OBS salvo indicación]
- **Promesa en los primeros 30 s**: 14 de 14. En 9 de 14 se dice el resultado o se promete (adelanto) antes del minuto 1.
- **Regla explícita** (presupuesto, castigo, condición): en los 8 de alto ratio de 2019-22, una regla o castigo en 0-60 s; en 3 de 4 de contraste, la regla es débil o el video continúa una serie.
- **Obstáculo anunciado**: sí en 11 de 14 (sospecha, burla, castigo, descubrimiento). En los dos videos de contraste «contables» (hotel todo incluido, Mundial pobre) no hay riesgo anunciado.
- **Primer momento humano**: entre el segundo 0 y 2:00 en los de alto ratio; en los de contraste tiende a aparecer después de 1:30 o a faltar.
- **Enseñanza dicha a cámara**: solo en 3 de 14 (Intenté volver con mi ex, Mundial pobre, hotel todo incluido); en los 8 de mayor ratio, 0 de 8 dicen una moraleja. La enseñanza implícita aparece como momento ajeno (vendedora emocionada, niña con juguete). [OBS]
- **Cierre**: en los 8 de alto ratio el cierre es CTA (Instagram, suscripción, sorteo, segunda parte) o resultado, no sermón. En los recientes se cierra con resultado numérico, compromiso y pregunta («qué negocio sigue»), o confesión + cliffhanger.
- **Tono**: coloquial, apelativo («amigos», luego «panas»), autoburla, humor negro en lo mórbido, ternura sin chiste cuando hay un niño; 0 sarcasmo hacia personas vulnerables.

### 2.5 Plantillas de redacción (para otras IAs; no copian el guion)

**Apertura (0-30 s)**
- A. Promesa + regla: «[Acción en primera persona] [con restricción] en [lugar concreto], y si [condición], [castigo/pérdida].»
- B. Adelanto del resultado: «Estoy grabando esta intro después de [haber hecho X] y [resultado sorprendente en adjetivo]; quédate hasta [momento] para [beneficio].»
- C. Mecanismo en dos pasos: «Hoy voy a [paso 1 para provocar a la gente] y luego [paso 2 para reunir/revelar], y veremos cuántos [reacción].»
- D. Pregunta de reacción: «Cómo reaccionarían [personas concretas] si llego con [objeto/disfraz] y les pido [petición inofensiva].»
- E. Historia en frío: «[Dato humano doloroso o curioso]. [Giro]. Esto es [qué comeremos/haremos] y la regla es [castigo].»
- F. Confesión: «Hace [tiempo] [hecho personal]. Antes de contarles eso, déjenme decirles [origen en 3 frases].»
- G. Petición de la audiencia: «Les pedí que me recomendaran [objeto de ayuda] y hoy voy a [acción] fingiendo [identidad] para [beneficio a ellos].»

**Cierre (últimos 60-90 s)**
- 1. Resultado + cifra: «Gasté [cifra], [persona] [reacción], y ahora [consecuencia concreta].»
- 2. Compromiso: «Voy a [volver/repetir] para que [persona/negocio] [logre algo].»
- 3. Pregunta a la audiencia: «Dime en los comentarios [a dónde/a quién] debería [verbo] después.»
- 4. Enseñanza personal breve a cámara (opcional, ≤ 2 frases): «Si algo aprendí hoy es que [valor], no [mal hábito].»
- 5. Cliffhanger/segunda parte: «No puedo contarles más por ahora; [qué pasa después].»
- 6. Apuesta cumplida: «Prometí [castigo]; aquí está.»

Reglas de uso [INF]: usar un solo tipo de apertura por idea; adelantar el resultado antes del minuto 1; si hay moraleja, que la diga una persona o un hecho, no una frase abstracta.

---

## PARTE 3 — Comentarios (10 videos)

Videos: 6 de alto ratio (Gucci, iPhone mentirosos, chicle propina, cenas de famosos, cenas de prisioneros, alarmas) + 2 recientes con alto ratio local (negocios, ex) + 2 de contraste (hotel embrujado, hotel todo incluido). Se extrajeron ~150 comentarios por video (n total con texto = 1,474; entre 126 y 150 por video; YouTube entrega los más relevantes, no una muestra aleatoria). No se incluyen usuarios ni datos personales; todo parafraseado. Clasificación por palabras clave: pueden contarse en varias categorías; son cifras aproximadas. [OBS/INF]

### 3.1 Conteos por tema (de 1,474 comentarios)
| Tema | n | % | Dónde se concentra |
|---|---|---|---|
| Humor / risa | 137 | 9.3% | Alarmas Shrek (25), mentirosos (20), cenas de prisioneros (18), hotel embrujado (17) |
| Elogio general | 63 | 4.3% | Negocios (13), hotel todo incluido (13) |
| Ayuda a negocios/personas | 49 | 3.3% | Negocios quebrados: 24 de 150 (16%); chicle propina: 12 |
| Enseñanza / valores | 41 | 2.8% | Chicle propina (14), negocios (10) |
| Pedidos de ideas | 27 | 1.8% | Distribuidos; 3-5 por video |
| Emoción / «lloré» | 24 | 1.6% | Negocios (8), ex (6), chicle propina (6) |
| Críticas | 23 | 1.6% | Hotel embrujado (5), chicle (4), alarmas (4) |
| Quejas de falsedad / «guion» | 5 | 0.3% | 1-2 por video; casi nula |

Lectura [INF]: la queja de «guion» es mínima (0.3%) en los comentarios obtenidos; ese riesgo no aparece como problema dominante en los videos de mayor ratio. Cautela: los más votados se filtran por relevancia, y los muy críticos pueden estar subrepresentados [HIP].

### 3.2 Diez patrones de lo que gusta o molesta
1. **Se premia al empleado o dueño que sale humano** (detalle emotivo de una persona trabajadora, cariño a una pareja que va a casarse). En el video de negocios, el comentario de empatía con un trabajador tiene ~950 votos. [OBS]
2. **La frase motivadora final es lo más votado en el video de negocios** (2,000 votos): la audiencia agradece que use su plataforma para empujar a otros. [OBS]
3. **Humor de personajes recurrentes y bromas internas**: el compañero con apodo y sus reacciones domina los votos del video de hotel embrujado (100+ votos por chistes sobre él). [OBS]
4. **La gente cuenta su propia historia**: tras el video del ex, varios cuentan rupturas o reconciliaciones propias; tras el video del hotel, una persona dice que sus videos le alegran una mala racha de salud. [OBS]
5. **Marcas de tiempo como ritual**: muchos comentarios citan un minuto exacto («24:40») para una reacción; señal de escenas memorables localizables. [OBS]
6. **Pedidos de ideas concretos y cómicos** (perder una mascota con carteles, regalar un país, llevar a un amigo a un viaje), usualmente variantes de reto + engaño o + viaje. [OBS]
7. **Pregunta por la autenticidad de los números**: en el hotel todo incluido, un comentario con ~86 votos dice que los precios de bebidas estaban demasiado bajos. Credibilidad de la cifra importa. [OBS]
8. **Reclamo de ritmo de publicación en positivo/negativo**: «ya lo vi, sube otro» (308 votos) y «estás subiendo más rápido de lo normal»; hay apetito por frecuencia. [OBS]
9. **Nostalgia de equipo y época**: piden que regrese el compañero de los viejos videos, comparan con «cuando grababa en Mérida». Videos viejos reciben comentarios «¿alguien en 2024/2025?». [OBS]
10. **Críticas escasas y específicas**: ritmo largo, trato al compañero, patrocinio; casi ninguna sobre falsedad. Comentarios de patrocinio (código de descuento) son visibles y no recibieron rechazo claro en la muestra. [OBS/INF]

Además [OBS]: en videos viejos el comentario más votado es del propio creador (promoción a Instagram, 5,000 votos; pregunta por qué video quieren, 952 votos). Pedir ideas en un comentario fijado es un hábito del canal.

---

## SÍNTESIS — Cómo suena una idea de JDaniel

### Reglas nuevas o ajustes para el generador de ideas (10)

1. **Promesa en una frase con situación humana, no con cifra.** Los 3 títulos recientes más fuertes («Llevé 100 clientes…», «Intenté volver con mi ex», «Crucé Latinoamérica con $1») mezclan primera persona + situación; en época reciente los títulos con cifra rinden 0.82 vs 1.13 sin cifra (ratio local). [OBS, n = 400; no causa]
2. **Voz verbal: primera persona en pasado** («Llevé», «Pasé», «Me infiltré»), no gerundio, para ideas actuales. 54% de los títulos recientes; ratio local 1.09 vs 0.81. [OBS]
3. **Preferir infiltración/engaño con consecuencia a «retos de aguante» puros.** Infiltración/fingir: n = 108, ratio local 1.53; aguante: n = 217, 0.85. [OBS]
4. **Incluir a un tercero con quien se pueda ayudar o ser ayudado** (negocio, vendedora, niño). Apoyo a terceros n = 26, ratio local 1.62; negocios en época reciente 1.60. [OBS; n pequeño]
5. **Regla o castigo en el primer minuto** (apuesta, presupuesto, condición). 8 de 8 de los más altos la tienen. [OBS, subtítulos]
6. **Adelantar el resultado o la tensión antes del minuto 1** («me trataron muy mal»). 9 de 14 videos lo hacen. [OBS]
7. **El primer momento humano debe aparecer antes de 2:00.** En los 8 de alto ratio ocurre entre 0:00 y 2:00; en los de contraste, después o no ocurre. [OBS; n = 14, no causa]
8. **El cierre muestra un resultado concreto, no un sermón.** 0 de 8 de los mayores ratios dicen moraleja a cámara; sí hay CTA, resultado o segunda parte. Si se agrega enseñanza, 1-2 frases, personal. [OBS/INF]
9. **No hacer episodios de continuación (Día N, Parte 2) como idea independiente.** Día 3-9 del sticker: 212k-295k vs 776k del inicial; «Parte 2» de suscriptores local 0.27. Cada idea debe tener su propia promesa. [OBS]
10. **Evitar el formato «cuenta de precios» sin personas ni obstáculo** (hotel todo incluido, Mundial pobre). Local 0.54 los dos. [OBS; n = 2, no causa]; si se usa, que las cifras sean verosímiles (comentario de crítica por precios bajos). [HIP]

### Anti-patrones (lo que le funcionó peor)
1. Episodio de serie sin giro propio (Día 8, Parte 2). [OBS]
2. Aguante/supervivencia prolongada sin persona con quien conectar («6 horas en una cueva», «entrenamiento de fuerzas especiales»). Local 0.28-0.41. [OBS]
3. Cuenta de precios o comparación sin conflicto (hotel todo incluido, Mundial pobre). [OBS; n pequeño]
4. Temas de vida personal en serie (romance/vida: n = 57, ratio local 0.67); funciona mejor un solo episodio con arco (ex, 3.3). [OBS/INF]
5. Títulos en preguntas o en MAYÚSCULAS totales (n = 16 y 21; ratio 0.74 y 0.79). [OBS; n pequeño]

### 8 títulos de ejemplo (EJEMPLOS de formato, no ideas finales)
1. Vendí en el Lugar Donde Nadie Compraba y Esto Me Dijeron *(ejemplo)*
2. Fingí Ser Cliente Nuevo en 5 Negocios Que Cerraban Mañana *(ejemplo)*
3. Me Colé a la Fiesta de un Desconocido Sin Que Nadie Supiera *(ejemplo)*
4. Le Pedí Consejos de Negocio al Dueño Más Humilde de [Ciudad] *(ejemplo)*
5. Le Hice un Trato Imposible a un Vendedor de la Calle *(ejemplo)*
6. Llegué Como Turista Perdido a [Lugar] Para Ver Quién Me Ayudaba *(ejemplo)*
7. Compré Todo el Puesto de un Señor Que Llevaba 30 Años Vendiendo *(ejemplo)*
8. Intenté Pagar Un Favor a la Persona Que Menos Esperaba *(ejemplo)*

Estructura común: primera persona en pasado + situación concreta + tercero humano o riesgo de ser descubierto, sin cifra obligatoria y sin signos de pregunta.

### Limitaciones
- Sin retención, CTR ni demografía; solo vistas totales redondeadas. [OBS]
- Vistas dependen de edad y de cambios de formato; el ratio local solo corrige parcialmente. [OBS]
- n pequeño en subtítulos (14) y comentarios (10 videos, 1,474 comentarios); no hay causalidad. Los 8 de mayor ratio son de 2019-2022, formato corto y con voz en off; sus lecciones aplican con cautela a videos largos de 2026.
- Subtítulos automáticos con errores (nombres, números, palabras mal oídas); marcas de tiempo aproximadas ±10 s.
- Clasificación de títulos y comentarios por palabras clave; margen de error de algunas decenas de casos; los temas se solapan.
- Fechas del catálogo: exactas para ~40 videos (anclas, top 15 y videos analizados); el resto por posición en lista.
- Los comentarios entregados por YouTube son los más relevantes, con posible sesgo hacia votos altos.
