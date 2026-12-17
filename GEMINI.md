# Instrucciones para Gemini (Jules y otros agentes) — Ideas estilo JDaniel
Este repositorio es un sitio estático. **Tu única tarea es agregar ideas nuevas** al arreglo `window.APORTES` de `ideas_aportadas.js`, con `"autor":"Gemini"`. No edites ningún otro archivo.

0. **Lee primero `CEREBRO.md` y, de la carpeta `cerebro/`, `08_patron_ideas_y_rubrica.md`, `09_palancas_virales_y_rubrica_v2.md` y `07_tendencias_mexico_*.md` y `06_catalogo_subtitulos_comentarios_JDaniel.md` (las secciones 6b–6e de CEREBRO.md y las marcas [REVISADO] prevalecen)**: es la memoria viva de lo que sabemos del estilo de JDaniel y de lo que le gusta a Topete. Úsala y respétala; si descubres algo nuevo y útil, propónlo como fila nueva (con etiqueta y fuente) en la tabla 9 de `CEREBRO.md` en tu pull request.
1. Lee `PROMPT_PARA_IAS.md`: ahí está el estilo (cada idea deja una **enseñanza emotiva al final**; el reto es solo el vehículo), la fórmula de título, la rúbrica y las exclusiones.
2. Revisa los títulos existentes en `datos_ideas.js` para **no repetir** ni parafrasear.
3. Agrega entre 10 y 20 ideas por pull request, con **todos** estos campos de texto: `autor, titulo, tipo, miniatura (≤5 palabras), ensenanza (1 frase completa), premisa (mecánica y regla), momento (quién detona el momento humano y cuál es), gancho (primeros 5 s), permisos (riesgo y permisos), costo (MXN), dificultad (Baja|Media|Alta)`.
4. `tipo` debe ser exactamente uno de: Apoyar lo local, Familia, Generosidad, Gratitud, Honestidad, Humildad, No juzgar / prejuicio, Perdón, Perseverancia, Ser uno mismo. Reparte los tipos.
5. Reglas duras: nada ilegal ni peligroso, nada con menores sin permiso, no humillar a personas privadas, no estafar, y siempre indica qué permisos se piden. Español de México.
6. Antes de abrir el pull request corre `node validar_ideas.js`; debe decir ✔. No inventes métricas de vistas ni de viralidad.
Un humano (Topete) revisa y acepta el pull request.

## Formato v2 (obligatorio desde 2026-12-18)
Cada idea incluye además: `palancas` (arreglo de 2 a 4 nombres EXACTOS de: Promesa corta, Escala visible, De poco a mucho, Lugar conocido, Contraste extremo, Reloj o tope, Dilema, Participa la gente, Cameo, Nostalgia mexicana, Curiosidad abierta, Emoción compartible) y `resumen` (1–2 frases de 30–280 caracteres, lenguaje simple: qué se hace y qué se aprende). Lee la sección 6f de CEREBRO.md.
