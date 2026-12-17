# Ideas estilo JDaniel · Hecho por Topete (Pana Topete)
Sitio estático: abre `index.html` o publícalo con GitHub Pages (Settings → Pages → Branch main → /root).

## Cómo aportan Codex y Gemini
1. Pega `PROMPT_PARA_IAS.md` en Codex o en Gemini y pide un lote de ideas en JSON.
2. Pega el arreglo dentro de `window.APORTES = [ … ];` en `ideas_aportadas.js` (o pide a la IA que edite ese archivo).
3. Haz commit: las ideas salen en el sitio con la etiqueta «Aporte de Codex/Gemini» (filtro «Aportes de Codex/Gemini») y se pueden calificar igual.
Las calificaciones se guardan en el navegador de cada persona (no en el repositorio).

## 🧠 Cerebro
`CEREBRO.md` guarda lo que vamos aprendiendo del estilo de JDaniel (patrones, preferencias de Topete, vistas diarias). Se actualiza con `python3 actualizar_cerebro.py [mis_calificaciones.json]` y con propuestas de Codex, Gemini o Claude. Todas las IAs lo leen antes de proponer ideas.
