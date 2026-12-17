// Revisa ideas_aportadas.js: formato, campos obligatorios y que no repita títulos. Uso: node validar_ideas.js
const fs = require('fs'), vm = require('vm');
const cargar = f => { const w = {}; vm.runInNewContext(fs.readFileSync(f, 'utf8'), { window: w }); return w; };
const A = cargar('ideas_aportadas.js').APORTES, D = cargar('datos_ideas.js').IDEAS || [];
const TIPOS = ['Apoyar lo local','Familia','Generosidad','Gratitud','Honestidad','Humildad','No juzgar / prejuicio','Perdón','Perseverancia','Ser uno mismo'];
const AUTORES = ['Claude', 'Codex', 'Gemini', 'Topete', 'Daniel'];
const OBLIG = ['autor','titulo','tipo','miniatura','ensenanza','premisa','momento','gancho','permisos','costo','dificultad'];
const norm = s => String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9 ]/g,'').trim();
const vistos = new Set(D.map(i => norm(i.titulo))); const errores = [];
if (!Array.isArray(A)) { console.error('window.APORTES debe ser un arreglo'); process.exit(1); }
A.forEach((a, n) => {
  const id = `Idea ${n + 1} (${a && a.titulo || 'sin título'})`;
  const PAL=['Promesa corta','Escala visible','De poco a mucho','Lugar conocido','Contraste extremo','Reloj o tope','Dilema','Participa la gente','Cameo','Nostalgia mexicana','Curiosidad abierta','Emoción compartible'];
  if (a.fecha && a.fecha >= '2026-12-18') { const p = Array.isArray(a.palancas)?a.palancas:[]; if (p.length<2||p.length>4||p.some(x=>!PAL.includes(x))) errores.push(`${id}: palancas = 2 a 4 de la lista oficial`); if (!a.resumen||a.resumen.length<30||a.resumen.length>280) errores.push(`${id}: resumen de 30 a 280 caracteres`); }
  OBLIG.forEach(k => { if (!a[k] || !String(a[k]).trim()) errores.push(`${id}: falta «${k}»`); });
  if (a.autor && !AUTORES.includes(a.autor)) errores.push(`${id}: autor debe ser ${AUTORES.join('/')}`);
  if (a.tipo && !TIPOS.includes(a.tipo)) errores.push(`${id}: tipo inválido «${a.tipo}»`);
  if (a.titulo && String(a.titulo).length > 110) errores.push(`${id}: título muy largo (máx. 110)`);
  if (a.miniatura && String(a.miniatura).split(/\s+/).length > 6) errores.push(`${id}: miniatura de máx. 5 palabras`);
  if (a.ensenanza && String(a.ensenanza).length < 30) errores.push(`${id}: la enseñanza debe ser una frase completa`);
  if (a.titulo) { const t = norm(a.titulo); if (vistos.has(t)) errores.push(`${id}: título repetido`); vistos.add(t); }
});
if (errores.length) { console.error('✖ ' + errores.length + ' problema(s):\n- ' + errores.join('\n- ')); process.exit(1); }
console.log(`✔ ${A.length} idea(s) aportada(s) con formato correcto`);
