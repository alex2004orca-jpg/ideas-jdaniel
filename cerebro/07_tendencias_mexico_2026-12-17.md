# Tendencias YouTube México: retos, experimentos sociales y negocios locales con enseñanza
Fecha del informe: 2026-12-17. Todo basado en datos públicos sin cuenta. Marcas: [OBS] observado, [INF] inferido, [HIP] hipótesis. n pequeño: nada de esto garantiza viralidad.

## 1. Metodología y qué NO se pudo obtener

**Qué se hizo**
- yt-dlp (19 invocaciones válidas, pausas de 1.5-2 s): 10 búsquedas `ytsearch30:` (reto negocios México; pasé 24 horas; compré con 1 peso; ayudé a un negocio; experimento social México; vendí hasta comprar; noche en México; 100 clientes negocios; trading up; regalé a desconocidos) = 289 videos únicos de búsqueda; listado de los últimos 15 videos de 8 canales (JDaniel, MrBeast, Yulay, Lupita Anaya, Juan De Dios Pantoja, Mariano Razo, GONZOK, Beth Cast); y una extracción de metadatos de 71 videos (de ellos 69 con fecha y vistas válidas) para obtener fecha exacta de subida y vistas exactas.
- ViewStats (viewstats.com) con el navegador del panel, sin cuenta: listas públicas Top 100 y páginas públicas de canal/videos de los 8 canales (para contrastar).
- WebSearch/WebFetch: reporte "Lo más popular 2026" de YouTube México (vía Uno TV y Expansión), cuesta de enero y Rosca de Reyes, estrategia de MrBeast.
- Cálculos: vistas/día = vistas / días desde la subida (mínimo 1 día). Ratio = vistas del video / mediana de vistas de los últimos 15 videos del canal (en Juan De Dios Pantoja la mediana usa 11 videos con dato). Las vistas del listado plano de canal vienen redondeadas por YouTube; las del video individual son exactas.

**Qué NO se pudo obtener / límites**
- `ytsearchdate30:` no funcionó en esta versión de yt-dlp (error de esquema); se usó `ytsearch30:`, que ordena por relevancia, NO por fecha. Por eso la búsqueda trajo muchos videos viejos. La tabla principal usa solo videos de ≤150 días, tomados sobre todo de los listados de canal (sesgo: canales que elegí, no un muestreo de todo YouTube México).
- El listado plano de yt-dlp no trae fecha; la fecha salió de la extracción individual. Videos de 1-6 días (marcados con *) tienen vistas/día no comparables (aún acumulan).
- La mediana de 15 videos incluye el propio video evaluado y mezcla formatos (series, en vivo); el ratio es orientativo. Sin Shorts ni en vivo separados.
- Sin retención, CTR, miniaturas ni demografía (son datos privados del canal).
- Los datos de "tendencias del momento" fuera de YouTube (TikTok, memes) no se pudieron verificar para diciembre 2026: la búsqueda no devolvió retos virales de Año Nuevo 2027 (aún no ocurren).

**ViewStats: qué ofrece públicamente (sin cuenta) y qué no**
- Público [OBS]: Top 100 canales (por suscriptores, vistas, ganados ayer/7d/28d/3m/6m/1a) y Top 100 videos (todos/largos/shorts, por periodo), sin filtro de país ni idioma (no se puede aislar México); páginas por canal (`/@canal`) con suscriptores, vistas totales, ranking, vistas y suscriptores de 28 días, estimado de ingresos 28 días, reparto largos/shorts y lista de videos con duración, vistas, "hace cuánto" y un multiplicador "Nx" cuya fórmula no está documentada en lo que vi (no lo uso en cálculos). Ejemplo: JDaniel 6.45 M suscriptores y 1.64 mil M vistas totales; 5.78 M vistas en 28 días (largos 6.3 M, shorts 193 K según su panel, cifras estimadas por ViewStats y no cuadran del todo entre sí).
- Las cifras de "nuevas suscripciones" del Top público aparecen topadas en "+100.000" para muchos canales, así que no sirven para comparar ritmos finos.
- Requiere cuenta/pago [por la página oficial, no lo intenté]: Outlier Videos, Thumbnail Search/análisis de miniaturas, alertas de tendencias, seguimiento de competidores, Research Boards, ideación de títulos. Pro con precio no mostrado; Business desde 249 USD/mes. Extensión de Chrome gratis (no instalada).

## 2. Tabla de videos (51 videos de ≤150 días; canal = referencia o competidor; fuente yt-dlp exacta; datos al 2026-12-17)
`*` = menos de 7 días, vistas/día no comparables. Orden: JDaniel primero, luego por canal y recencia. Tabla completa (incluye 18 videos más antiguos de referencia) en `datos_tendencias.json`.

| # | Título | Canal | Vistas | Días | Vistas/día | Dur (min) | Ratio vs mediana canal |
|---|---|---|---|---|---|---|---|
| 1 | Intenté Volver con Mi Ex | JDaniel | 1,405,072 | 5 * | 281,014 | 25 | 2.24x |
| 2 | Llevé a 100 Clientes a Negocios a Punto de Quebrar | JDaniel | 1,258,191 | 30 | 41,940 | 30 | 2.01x |
| 3 | Pasé Una Noche SOLO en la Ciudad Más Peligrosa del Mundo | JDaniel | 627,051 | 43 | 14,583 | 23 | 1.0x |
| 4 | Compré Una Moto Con $1 Peso | JDaniel | 1,046,244 | 75 | 13,950 | 34 | 1.67x |
| 5 | Pase La Noche En Los Juegos de Mcdonalds Sin Que Nadie Supiera | JDaniel | 339,607 | 84 | 4,043 | 17 | 0.54x |
| 6 | Vendí Nopales Hasta Comprar un iPhone | JDaniel | 693,561 | 88 | 7,881 | 25 | 1.11x |
| 7 | Me Infiltré en una Batalla de Aura | JDaniel | 701,566 | 108 | 6,496 | 17 | 1.12x |
| 8 | Llevé 100 Clientes a Negocios al Borde de la Quiebra | JDaniel | 4,428,219 | 122 | 36,297 | 25 | 7.06x |
| 9 | RENTÉ UNA PISTA DE HIELO / NO DEBÍ HACERLO | Beth Cast | 1,669,365 | 12 | 139,114 | 23 | 0.83x |
| 10 | UN DÍA SIENDO PANADERA / SALE MAL | Beth Cast | 1,605,070 | 18 | 89,171 | 23 | 0.8x |
| 11 | EL PRIMERO EN LLEGAR A LA CIMA GANA CON @ElMariana | Beth Cast | 5,863,120 | 26 | 225,505 | 24 | 2.93x |
| 12 | PROBÉ EL MENÚ SECRETO DE LOS RESTAURANTES / JAMÁS CREÍ COMER ESTO | Beth Cast | 1,918,750 | 33 | 58,144 | 23 | 0.96x |
| 13 | CAJAS MISTERIOSAS DE LA DARK WEB / NO DEBÍ HACERLO | Beth Cast | 3,551,534 | 41 | 86,623 | 25 | 1.78x |
| 14 | 24 HORAS ATRAPADA EN LA ISLA DE LAS MUÑECAS | Beth Cast | 2,229,796 | 53 | 42,072 | 25 | 1.11x |
| 15 | SOBREVIVIENDO A LA CASA DE TERROR MÁS EXTREMA | Beth Cast | 1,137,471 | 61 | 18,647 | 16 | 0.57x |
| 16 | Fui a Moteles de 1 estrella. | GONZOK | 5,013,549 | 11 | 455,777 | 53 | 6.67x |
| 17 | Fui a todos los oxxos del mundo. | GONZOK | 9,078,354 | 54 | 168,118 | 34 | 12.07x |
| 18 | Podré sobrevivir 50 horas en un hotel de payasos? | GONZOK | 6,392,532 | 75 | 85,234 | 46 | 8.5x |
| 19 | Probé Restaurantes a las 3 AM. | GONZOK | 6,615,773 | 110 | 60,143 | 44 | 8.8x |
| 20 | Fui a todos los partidos del mundial. | GONZOK | 2,130,801 | 148 | 14,397 | 55 | 2.83x |
| 21 | Podré llegar a la final del mundial. / La vuelta al mundial en 40 días - #3 | GONZOK | 944,994 | 149 | 6,342 | 51 | 1.26x |
| 22 | El sacrificio. / La vuelta al mundial en 40 días - #38 | GONZOK | 544,190 | 150 | 3,628 | 43 | 0.72x |
| 23 | NAVIDAD DE POBRES VS NAVIDAD DE MILLONARIOS | Juan De Dios Pantoja | 2,480,376 | 1 * | 2,480,376 | 22 | 0.34x |
| 24 | PADRES POBRES VS PADRES RICOS | Juan De Dios Pantoja | 7,376,760 | 3 * | 2,458,920 | 33 | 1.01x |
| 25 | CAJA MISTERIOSA PARA KIMBERLY POR SU CUMPLEAÑOS | Juan De Dios Pantoja | 3,216,580 | 7 | 459,511 | 14 | 0.44x |
| 26 | PRIMER DÍA DE CLASES DE JUANITO | Juan De Dios Pantoja | 9,378,891 | 9 | 1,042,099 | 44 | 1.28x |
| 27 | KIMBERLY ME REGALÓ ESTO EN MI CUMPLEAÑOS | Juan De Dios Pantoja | 5,648,637 | 13 | 434,511 | 42 | 0.77x |
| 28 | VENDI NUESTRA CASA a SOLO $1 Dólar  | Juan De Dios Pantoja | 5,070,669 | 66 | 76,828 | 43 | 0.69x |
| 29 | Regalando un Jeep a un SUSCRIPTOR si logra REPARARLO | Kenyi Nakamura | 5,164,803 | 16 | 322,800 | 35 | no disponible |
| 30 | COMIENDO DE UN COLOR POR 24H EN ORDEN ALFABÉTICO | Mariano Razo | 3,100,649 | 5 * | 620,130 | 34 | 0.91x |
| 31 | VIAJÉ A JAPÓN POR PRIMERA VEZ | Mariano Razo | 929,958 | 10 | 92,996 | 96 | 0.27x |
| 32 | VOLANDO COMO POBRE VS COMO MILLONARIO | Mariano Razo | 3,480,008 | 22 | 158,182 | 10 | 1.02x |
| 33 | 24 HORAS CUMPLIENDO RETOS QUE MI NOVIA ME PONGA | Mariano Razo | 5,027,606 | 31 | 162,181 | 16 | 1.48x |
| 34 | PROBÉ PRODUCTOS ACUÁTICOS RAROS DE INTERNET !! | Mariano Razo | 4,294,102 | 40 | 107,353 | 35 | 1.26x |
| 35 | PASÉ 24 HORAS VIVIENDO DE CABEZA !! | Mariano Razo | 1,214,047 | 50 | 24,281 | 18 | 0.36x |
| 36 | VIAJÉ A ESPAÑA CON MI NOVIA !! | Mariano Razo | 2,433,535 | 61 | 39,894 | 33 | 0.72x |
| 37 | MIS SEGUIDORES CONTROLAN MI VIDA POR 24 HORAS !!  | Mariano Razo | 5,306,572 | 120 | 44,221 | 28 | 1.56x |
| 38 | I Recreated Video Games in Real Life | MrBeast | 32,509,134 | 1 * | 32,509,134 | 23 | 0.24x |
| 39 | Drive Around Earth In Lamborghini, Keep It! | MrBeast | 145,608,082 | 19 | 7,663,583 | 49 | 1.07x |
| 40 | $250,000 Hunger Games In Real Life | MrBeast | 123,629,510 | 33 | 3,746,349 | 33 | 0.91x |
| 41 | Beat Professional Athlete, Win $100,000 | MrBeast | 111,764,682 | 47 | 2,377,972 | 22 | 0.82x |
| 42 | Lose 150 Lbs Together, Win $250,000 | MrBeast | 220,153,736 | 61 | 3,609,078 | 43 | 1.62x |
| 43 | Eat Everything In A Grocery Store, Win $1,000,000 | MrBeast | 387,660,825 | 75 | 5,168,811 | 57 | 2.85x |
| 44 | I Built A City To Save Kids From Illegal Labor | MrBeast | 136,554,999 | 89 | 1,534,326 | 19 | 1.0x |
| 45 | Así viven quienes no pudieron cruzar a ESTADOS UNIDOS 🇺🇸 | Yulay | 530,125 | 1 * | 530,125 | 24 | 0.72x |
| 46 | Entré a las ZONAS PROHIBIDAS de TIJUANA 🇲🇽 | Yulay | 1,600,908 | 1 * | 1,600,908 | 33 | 2.16x |
| 47 | Esta FIESTA MEXICANA es una LOCURA "LA MOJIGANGA" 🇲🇽 | Yulay | 296,953 | 2 * | 148,476 | 15 | 0.4x |
| 48 | ¿TRAICIÓN O ESTRATEGIA? 😈🗡️/ CHEF A PRUEBA - CAPÍTULO 8 | Yulay | 431,802 | 4 * | 107,950 | 45 | 0.58x |
| 49 | ¡CAYÓ LA RATA! Así asaltaba en las calles de Ecatepec | Yulay | 846,650 | 4 * | 211,662 | 11 | 1.14x |
| 50 | YULAY APRENDE HACER TORTILLAS INFLADAS ARTESANALES | Yulay | 606,620 | 5 * | 121,324 | 19 | 0.82x |
| 51 | Préstamos Dinero en el BARRIO DE SANTA FE KLAN 💵😰 | Yulay | 2,208,850 | 6 * | 368,142 | 24 | 2.98x |

Medianas de canal usadas (últimos 15 videos, vistas redondeadas): JDaniel 627 K; Yulay 741 K; GONZOK 752 K; Lupita Anaya 939 K; Beth Cast 2.0 M; Mariano Razo 3.4 M; Juan De Dios Pantoja 7.3 M (n=11); MrBeast 136 M.

## 3. Patrones observados (n = 44 videos de ≤150 días de 7 canales mexicanos, sin MrBeast; ratio = mediana de ratios por grupo)

**Superaron claramente a su propio canal** [OBS]
- GONZOK, 5 videos con ratio 6.7x-12.1x: "Fui a todos los oxxos del mundo." (9.08 M, 12.1x), "Probé Restaurantes a las 3 AM." (8.8x), "Podré sobrevivir 50 horas en un hotel de payasos?" (8.5x), "Fui a Moteles de 1 estrella." (6.7x en 11 días). Formato: una acción absurda + un lugar cotidiano mexicano + un límite (todos, 3 AM, 50 horas, 1 estrella), 34-53 min.
- JDaniel: "Llevé 100 Clientes a Negocios al Borde de la Quiebra" (4.43 M, 7.1x; subido 2026-08-17) es su mejor video reciente. Hay una segunda entrega ("...a Punto de Quebrar", 2026-11-17, 1.26 M, 2.0x) que repite la promesa y rindió menos que la original pero sobre su mediana [OBS]. Otros por encima de 1.5x: "Intenté Volver con Mi Ex" (2.2x, 5 días, aún acumula) y "Compré Una Moto Con $1 Peso" (1.7x).
- Yulay: videos de compras/préstamos a vendedores de calle ("Préstamos Dinero en el Barrio de Santa Fe Klan", 2.0 M+ en 6 días, 3.0x; "Entré a las zonas prohibidas de Tijuana", 2.2x en 1 día).

**Conteos por rasgo de título (n=44; ratio mediano del grupo vs resto)** [OBS, n pequeño]
- Título en primera persona y pasado (Fui/Compré/Vendí/Pasé/Llevé/Probé...): 21 de 44; ratio mediano 1.46x vs 0.82x del resto.
- Título con cifra o número: 15 de 44; 1.48x vs 1.00x.
- Temática negocio/vender/comprar/puesto/tienda/restaurante/Oxxo: 8 de 44; 1.84x vs 1.01x.
- Título TODO EN MAYÚSCULAS: 21 de 44; 0.83x vs 1.84x del resto (Mariano Razo, Juan De Dios Pantoja, Beth Cast, Yulay en parte). [INF] Los canales que ya son enormes usan mayúsculas por costumbre; no implica que las mayúsculas resten.
- "24 horas/N horas/noche": 8 de 44; 1.06x vs 1.11x. Sigue siendo común pero ya no diferencia sola.
- Cifra de dinero ($, pesos, dólar) en título: solo 2 de 44; muestra insuficiente.
- Pobre vs rico: 3 de 44 (Navidad de pobres vs millonarios; Padres pobres vs ricos; Volando como pobre vs millonario); 1.01x vs 1.12x, sin ventaja visible.

**Duración** [OBS]
- ≤20 min: 10 videos, ratio 0.69x; 20-30 min: 14, 1.11x; >30 min: 20, 1.26x. [INF] En esta muestra los videos más largos (30-55 min) rinden más, sobre todo los de GONZOK, pero él no es representativo: con GONZOK fuera la diferencia puede desaparecer. JDaniel promedia 17-34 min en sus últimos videos.
- MrBeast, últimos 7 largos: 19-57 min (no ~13 min como dice un documento filtrado citado en prensa).

**Formatos que se repiten** [OBS]
- Lugar mexicano cotidiano + límite (Oxxo, moteles, 3 AM, hotel): GONZOK.
- Dinero/compra en la calle o préstamos: Yulay.
- Retos de 24 h con pareja o invitado: Mariano Razo, Beth Cast con @ElMariana ("El primero en llegar a la cima gana", 5.86 M, 2.9x).
- Serie por entregas/días: JDaniel "Crucé Latinoamérica con un sticker del Mundial" (ViewStats lista 9+ entregas; no verifiqué cada vista con yt-dlp).
- Fechas: Lupita Anaya "Esto es lo que tiran los gringos después de Navidad" (2025-12-27, 1.76 M, 1.9x) y "...después del Black Friday" (2025-12-02, 2.04 M, 2.2x). Evidencia de que el ángulo estacional funciona en su canal [OBS, n=2].
- Contexto: el reporte de YouTube para México 2026 pone retos del Mundial, retos físicos (Mariano Razo, sube del 8 al 2) y pruebas con dulces/comida (Fer Jalil) entre lo más visto; un reto de GONZOK sobre álbum Panini llegó a 31 M (fuentes: Uno TV, Expansión). Brandcast 2026 cita que 63% de espectadores disfruta ver retos (vía TechRadar). Estas cifras son las reportadas por esos medios, no verificadas por mí.

**Advertencias**
- Los 10 que más superan su mediana vienen de solo 3-4 canales; no son una prueba de que un rasgo cause vistas.
- [HIP] La combinación "primera persona + lugar/negocio reconocible + límite numérico" podría ser el patrón común; haría falta probar en más canales.

## 4. Qué hace MrBeast distinto y qué adaptar a México con presupuesto bajo

**Observado** [OBS]: últimos 7 largos con 22-387 M de vistas; títulos en inglés con estructura "acción + premio" o "acción + condición" ("Beat Professional Athlete, Win $100,000"; "Eat Everything In A Grocery Store, Win $1,000,000", 387.7 M; "Last To Leave Mansion, Keeps It"); duración 19-57 min; un largo cada 2-4 semanas en el canal principal. La prensa (vía Digital Trends y un análisis citado) reporta pruebas A/B de miniatura, título y miniatura concebidos antes del video y foco en los primeros segundos/minuto; un documento interno filtrado (no verificado oficialmente) dice lo mismo. Un análisis citado por una búsqueda indica que los Shorts le suman muchísimas más vistas que los largos en el último mes; no lo pude contrastar con una fuente primaria.

**Diferencias vs el estilo JDaniel/México** [INF]
- Premio/regla clara en el título (ganar, quedarse con algo) vs historia/riesgo social (infiltrarse, engañar).
- Escala de dinero que no se replica; lo replicable es la estructura: reglas simples, progresión, escalada.
- Idea y empaque antes de grabar.

**Adaptaciones con presupuesto bajo** [HIP]
- "Win X" con montos de 500-5,000 pesos aportados por el mismo negocio local o por patrocinio.
- "Keep it" con objetos de segunda mano o reciclados (Lupita Anaya: basura de gringos funciona sin pagar locaciones).
- Poner la cifra y la regla en el título (la cifra en el título solo apareció en 15 de 44 casos).
- Cerrar con enseñanza (lo que ya hace JDaniel) como diferenciador frente al "premio por premio".
- Series de varios días con un límite visible (sticker del Mundial) para rentabilizar una sola producción.

## 5. Doce oportunidades para las próximas 4-6 semanas (17 dic 2026 a ~28 ene 2027)
Fechas: posadas hasta el 24 dic, Navidad, Día de los Santos Inocentes (28 dic), Año Nuevo, Día de Reyes (6 ene), cuesta de enero, regreso a clases, Candelaria (2 feb, fuera de ventana, solo preparación). Contexto citado: 6 de cada 10 mexicanos enfrentan cuesta de enero (Xataka/El Congresista, enero 2026); la rosca costó en promedio 10.8% más en 2026 según Profeco/GCMA (El Financiero); pequeños comerciantes estimaron celebrar Reyes hasta 21% más caro (Yucatán). Estas cifras son de enero 2026; las de 2027 no existen aún.

1. **"Vendí rosca de Reyes hasta pagar mi cuesta de enero"** — palanca: fecha 6 ene + meta de dinero + Año Nuevo; enseñanza: margen y precio de venta vs costo de ingredientes.
2. **"Llevé 100 clientes a panaderías el 5 de enero"** — palanca: continuación de la fórmula de mejor resultado de JDaniel (100 clientes) + temporada alta; enseñanza: qué hace que un negocio aguante la temporada baja de enero.
3. **"Pasé 24 horas en un tianguis de Navidad/posadas"** — palanca: lugar cotidiano + límite (patrón GONZOK); enseñanza: cómo vendedores ganan en 3 días.
4. **"Compré con 1 peso hasta tener la cena de Año Nuevo"** — palanca: trading up (ya usado en la moto) + fecha; enseñanza: valor percibido y negociación.
5. **"Revisé si los puestos de rosca me estafan en el peso"** — palanca: auditoría tipo "Puse a prueba a los negocios"; enseñanza: cómo checar precio por gramo.
6. **"Reto de aguinaldo: 10,000 pesos para cambiar un negocio local"** — palanca: dinero visible en título; enseñanza: qué inversión da retorno a un negocio pequeño.
7. **"Cuánto cuesta en realidad una posada para 100 personas"** — palanca: "cuánto cuesta en realidad" (JDaniel ya lo usó en el hotel todo incluido); enseñanza: presupuesto y proveedores.
8. **"Santos Inocentes: fingí ser inspector y esto pasó"** (con cuidado legal) — palanca: broma del 28 dic; enseñanza: confianza del cliente y honestidad (el formato "experimento social" suma millones de vistas en la búsqueda general, pero sin fecha fiable [OBS]).
9. **"Dormí en [mercado de Reyes/Centro] sin que nadie supiera"** — palanca: "pasé la noche en..." (patrón JDaniel: Mcdonalds, 0.54x, ojo); enseñanza: logística de mercado de madrugada. Riesgo: ese formato rindió menos en su canal.
10. **"Qué tiran las tiendas en México después de Navidad"** — palanca: espejo de Lupita Anaya (2025-12-27, 1.9x); enseñanza: merma y cómo los negocios la reducen.
11. **"Actué como pobre en la cena de Año Nuevo de un restaurante caro"** — palanca: contraste social (JDaniel: "Actuando como pobre en restaurantes caros", ViewStats 466 K); enseñanza: cómo se trata al cliente y quién da buen servicio.
12. **"Mi propósito de Año Nuevo: ayudé a 5 negocios en quiebra a vender más"** — palanca: propósitos de enero + serie por entregas; enseñanza: 3 ajustes simples por negocio.

[HIP] Sin datos aún de diciembre/enero de 2027; priorizar 1, 2 y 10 por tener antecedente de mejor ratio en el mismo canal (100 clientes) o en canal vecino (Lupita Anaya, fechas).

## 6. Fuentes
Datos propios (yt-dlp, 2026-12-17): `raw/q1.json`...`raw/q10.json`, `raw/ch_*.json`, `raw/fechas.tsv`.
- https://www.viewstats.com/ (página principal)
- https://www.viewstats.com/top-list?tab=channels&filterBy=subs&interval=ms_yesterday (Top 100 canales, sin filtro de país)
- https://www.viewstats.com/top-list?tab=videos&filterBy=views&interval=mv (Top 100 videos)
- https://www.viewstats.com/@JDanielYT , /@MrBeast , /@Yulay , /@LupitaAnaya , /@juandediospantojaa , /@mariano_razo , /@Gonzok , /@bethcast1 (páginas públicas con /videos)
- https://www.unotv.com/entretenimiento/youtube-revela-lo-mas-visto-de-2026-en-mexico-quienes-dominaron-el-ano/
- https://expansion.mx/tecnologia/2026/12/01/tendencias-en-youtube-mexico-este-2026
- https://services.google.com/fh/files/misc/youtube_listas_2026_mx.pdf (listado oficial, solo visto en resultados de búsqueda)
- https://global.techradar.com/es-mx/tech/brandcast-2026-youtube-presenta-sus-novedades-para-mexico
- https://www.elfinanciero.com.mx/economia/2026/01/05/cuanto-subio-el-precio-de-la-rosca-de-reyes-en-2026/
- https://www.xataka.com.mx/analisis/6-cada-10-mexicanos-enfrentaran-cuesta-enero-regalos-cenas-navidenas-principal-detonante
- https://www.yucatan.com.mx/mexico/2026/01/02/pequenos-comerciantes-advierten-que-celebrar-dia-de-reyes-costara-hasta-21-mas.html
- https://es.digitaltrends.com/sociales/los-5-pasos-claves-de-mrbeast-para-hacer-un-video-exitoso-en-youtube/
- https://omr.com/de/daily/mrbeast-doc-pdf-leak (documento filtrado, no verificado)
- https://www.xataka.com/magnet/gran-problema-youtube-que-sus-mayores-creadores-no-crean-nada-mrbeast-hace-video-todos-le-copian
