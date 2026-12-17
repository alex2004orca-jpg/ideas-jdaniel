# Registro detallado por video: tomas, gráficos, rotoscopía y sonido
> Observado en los videos largos de JDaniel (9 analizados). No se incluyen transcripciones completas ni material de los videos. Etiquetas: [OBS] observado · [INF] inferido · [PEND] no verificado. Nadie escuchó el audio: lo sonoro es indirecto.



---
# Video 01_gkzCMS9UX9o

## resumen_registro

# Resumen del registro - 01_gkzCMS9UX9o (30:01)

- **Tomas:** `tomas.csv` da 439 (mediana 2,67 s; gancho 0-30 s a 30 cortes/min; 14,1 cortes/min en el desarrollo; 5 cortes/min en 22-26 min). Falsos positivos identificados: 2 (T373, T374, glitch de bandas). Cortes reales ocultos dentro de tomas largas que vi en las hojas: unos 55-57, por lo que el número real de planos es >= ~492. `tomas.csv` no detecta transiciones con desenfoque (p. ej. 1:04.4, 24:03, 21:12.9).
- **Cortes de entrada:** 66 tomas con 'flash blanco' (heurística de luma, con posibles falsos positivos de escenas muy claras); el resto se marca 'seco'. No clasifiqué glitch/whip uno a uno.
- **Gráficos (`graficos.md`):** 30 filas detalladas (gancho: marco REC, 3 stickers 3D, 'A PUNTO DE QUEBRAR', vidrio roto, collage IG, mapa de negocios, captura YouTube, contador $100-$10,000, flecha amarilla); 4 tarjetas de reseña ANÓNIMA (0:56.75, 9:57, 15:59.9, 23:44.7), logo 3D 'TRAGANDO Y COMIENDO' (2:06.0), rótulos '*BOLSA NORMAL/GRANDE*', nota '*AQUI LOS NIÑOS...*', rótulo 'DUEÑO'. Subtítulos: sans redondeada, blanco = Daniel / amarillo = otros, 2-5 palabras por bloque, abajo centrado. Hay 12 apariciones del marco REC, 8 efectos de color/glitch y una lista aproximada de censuras por mosaico. No vi tarjeta de suscripción ni pantalla final.
- **Máscaras (`roto.md`):** 21 filas. Lo único con aspecto de recorte de persona: Daniel sobre collage IG (0:04.4-0:06.9) y la cara-sticker sobre el logo (2:07.5-2:09.0). Todo lo demás son mosaicos de censura, desenfoques de fondo en las tarjetas, B/N global y el glitch de bandas (21:32-22:00).
- **Sonido (`sonido.md`):** -12,7 LUFS integrado, LRA 9,6 LU, pico +3,2 dBFS; `silencios.txt` vacío; 217 golpes y solo 8 coinciden con un corte; 12 micro-silencios (0,3-0,8 s) listados; sin etiquetas de música en la transcripción. Cola de audio bajo negro 29:54-30:00.
- **Tramos no revisados / límites:** hojas por minuto a 1 fps (se pueden escapar gráficos < 1 s entre 1:05 y 29:50); de los 590 candidatos suaves solo confirmé ~14; espectrogramas 01, 02, 04 y 06 no abiertos; fotogramas extra a 4-10 fps solo para 0:00-0:30, 0:55-1:05, 2:05-2:10, 9:56-10:12, 0:02.9-0:04.9 (QUEBRAR) y 0:15.4-0:17.4 (contador) y 18:46-18:54.
- **Dudas:** (1) 22:06-22:11 ventana dentro de la pantalla de la calculadora: no confirmo si es máscara o reflejo; (2) no escuché el audio: no puedo decir si hay música debajo del diálogo; (3) la tarjeta de 23:44.7 y la de 15:59.9 están a ±1 s; (4) si el collage de IG detrás de Daniel (0:04.4) es croma key o recorte con IA es inferencia (se ve el mismo plano con fondo verde a 0:08.6).

## tomas

# Tomas - 01_gkzCMS9UX9o ("Llevé a 100 Clientes a Negocios a Punto de Quebrar", 30:01)

Base: `evidencia/01_gkzCMS9UX9o/tomas.csv` (439 tomas, corte duro = score >= 0,30). Una fila por toma, sin agrupar. Revisé todas las hojas `tomas_001-015`, `min_000-029` y `gancho_1-4`. Las descripciones de contenido son de lo que se ve en el primer fotograma de la toma y en las hojas por minuto; las tomas de B-roll de vlog están descritas en bloques de rango y no con detalle individual.

Cómo leer las columnas:
- Encuadre: PG/PM/PMC/PP/detalle/pantalla/gráfico completo; cuando una toma cambia de encuadre por cortes no detectados lo escribo con flecha.
- Movimiento: casi todo el metraje es de cámara de mano gran angular (tipo cámara de acción) y selfie; la cámara de A-cámara en croma verde es fija.
- Corte de entrada: `seco` por defecto; `flash blanco` cuando el fotograma inicial está quemado (luma media > 195 con bajada > 25 en los 0,4 s siguientes, o > 215), calculado con ffmpeg `signalstats` (no es oído ni visto uno a uno: una escena naturalmente muy blanca, p. ej. T38 el menú blanco, puede dar falso flash). No pude distinguir a ojo glitch/whip/zoom-transición en cada corte, así que no los etiqueto salvo donde las hojas lo muestran (vidrio roto 0:04.4, wipe de hamburguesa 2:09.0, glitch de bandas 21:32).
- FP: falso positivo de `tomas.csv` (no hubo cambio de plano).

| T | inicio | fin | dur s | encuadre | movimiento | corte de entrada | contenido | rol |
|---|---|---|---|---|---|---|---|---|
| T1 | 0:00.00 | 0:00.79 | 0.79 | PM contrapicado | mano (selfie) | inicio | Daniel mirando al cielo, selfie bajo; marco REC 'CAM 01 - PLATFORM A' | A-cámara |
| T2 | 0:00.79 | 0:01.46 | 0.67 | gráfico completo | fija | flash blanco | sticker 3D torta/hamburguesa sobre fachada rosa pixelada; fondo blanco quemado | gráfico |
| T3 | 0:01.46 | 0:02.13 | 0.67 | gráfico completo | fija | flash blanco | sticker 3D pastel sobre fachada 'Pastelería y cafetería' | gráfico |
| T4 | 0:02.13 | 0:03.29 | 1.17 | gráfico completo | fija | flash blanco | sticker 3D calavera de azúcar sobre arcos de fachada | gráfico |
| T5 | 0:03.29 | 0:08.63 | 5.34 | gráfico completo → PMC → pantalla | zoom digital / desconocido | flash blanco | 'A PUNTO DE QUEBRAR' 3D sobre arcos (3.3-4.5); A-cámara con fondo de capturas IG (4.5-6.9); captura IG + mapa con 3 tarjetas de negocio (6.9-8.6). Contiene cortes internos no detectados | gráfico |
| T6 | 0:08.63 | 0:12.51 | 3.88 | PP / pantalla | zoom digital | seco | croma verde 8.6-9.9 (Daniel gesticula, zoom in); captura de YouTube con Daniel disfrazado de cocinero 9.95-12.5 | A-cámara |
| T7 | 0:12.51 | 0:14.01 | 1.50 | PM | mano | flash blanco | entrevista a niño y hombre que hace la V; calle | acción |
| T8 | 0:14.01 | 0:15.56 | 1.54 | PG | mano | flash blanco | puesto de dulces con rostros pixelados (censura) | B-roll |
| T9 | 0:15.56 | 0:17.02 | 1.46 | PMC | mano | flash blanco | chavo con playera LIFT LOCAL; contador $100 empieza | gráfico |
| T10 | 0:17.02 | 0:18.77 | 1.75 | PMC | mano | seco | contador verde $10,000 sobre tienda; billetes cayendo | gráfico |
| T11 | 0:18.77 | 0:20.98 | 2.21 | PM | mano | seco | B&N + marco REC: Daniel abraza a dueña en cocina | acción |
| T12 | 0:20.98 | 0:22.11 | 1.13 | PMC | fija | seco | croma verde: 'pero lamentablemente' | A-cámara |
| T13 | 0:22.11 | 0:24.07 | 1.96 | PG | mano | seco | fachada con arcos pixelada + flecha amarilla animada | gráfico |
| T14 | 0:24.07 | 0:25.65 | 1.58 | detalle | mano | seco | pantalla de calculadora con cifras pixeladas | inserto |
| T15 | 0:25.65 | 0:26.61 | 0.96 | PP | mano | seco | Daniel frente a persiana amarilla | A-cámara |
| T16 | 0:26.61 | 0:32.78 | 6.17 | PG → PP | mano | flash blanco | carpa rosa rasgada (26.6-27.8) y luego Daniel PP 'tenemos un problema' (28.0-32.8); corte interno ~27.85 | B-roll/A-cámara |
| T17 | 0:32.78 | 0:38.25 | 5.46 | PP | mano | seco | Daniel frente a persiana amarilla, 5.5 s | A-cámara |
| T18 | 0:38.25 | 0:39.29 | 1.04 | PG | caminando | seco | calle y puesto de carpa rosa, marco REC | B-roll |
| T19 | 0:39.29 | 0:40.71 | 1.42 | PG | caminando | flash blanco | calle y puesto de carpa rosa, marco REC | B-roll |
| T20 | 0:40.71 | 0:42.54 | 1.83 | PG | caminando | flash blanco | calle y puesto de carpa rosa, marco REC | B-roll |
| T21 | 0:42.54 | 0:45.09 | 2.54 | PM | mano | seco | Daniel señala el puesto | A-cámara |
| T22 | 0:45.09 | 0:45.96 | 0.88 | PM | mano | flash blanco | Daniel (flash) | A-cámara |
| T23 | 0:45.96 | 0:47.13 | 1.17 | PG | mano | flash blanco | calle con coches, REC | B-roll |
| T24 | 0:47.13 | 0:48.17 | 1.04 | PG | mano | flash blanco | grupo de chavos saludando a cámara, REC | reacción |
| T25 | 0:48.17 | 0:49.47 | 1.29 | PP | mano | flash blanco | chavo con playera LIFT LOCAL, REC | reacción |
| T26 | 0:49.47 | 0:51.09 | 1.63 | PP | mano | seco | Daniel | A-cámara |
| T27 | 0:51.09 | 0:53.18 | 2.08 | PM | mano | seco | dueño cocinando; rótulo 'DUEÑO' + flecha | B-roll |
| T28 | 0:53.18 | 0:56.89 | 3.71 | PP | mano | seco | Daniel | A-cámara |
| T29 | 0:56.89 | 1:08.32 | 11.43 | gráfico completo → PMC | fija | seco | tarjeta de reseña 'LA NUEVA DEPORTIVA' 56.9-64.4 sobre B-roll desenfocado; luego Daniel A-cámara 64.4-68.3 (corte no detectado) | gráfico |
| T30 | 1:08.32 | 1:14.37 | 6.05 | PMC / PP | mano | seco | Daniel a cámara frente a persiana, riendo | A-cámara |
| T31 | 1:14.37 | 1:15.87 | 1.50 | PMC / PP | mano | seco | Daniel a cámara frente a persiana, riendo | A-cámara |
| T32 | 1:15.87 | 1:16.83 | 0.96 | PMC / PP | mano | seco | Daniel a cámara frente a persiana, riendo | A-cámara |
| T33 | 1:16.83 | 1:17.66 | 0.83 | PMC / PP | mano | seco | Daniel a cámara frente a persiana, riendo | A-cámara |
| T34 | 1:17.66 | 1:23.17 | 5.50 | PG | caminando | seco | calle hacia el puesto, REC | B-roll |
| T35 | 1:23.17 | 1:26.55 | 3.38 | PP contrapicado | mano (selfie) | seco | Daniel selfie bajo, REC | A-cámara |
| T36 | 1:26.55 | 1:31.47 | 4.92 | PP contrapicado | mano (selfie) | seco | Daniel selfie bajo, REC | A-cámara |
| T37 | 1:31.47 | 1:33.93 | 2.46 | PM | mano | seco | interior lonchería, dueño cocinando | B-roll |
| T38 | 1:33.93 | 1:43.44 | 9.51 | detalle | mano | flash blanco | menú impreso (1:34-1:40) y luego dueño PMC (corte interno ~1:40.4) | inserto |
| T39 | 1:43.44 | 1:47.11 | 3.67 | PM | mano | seco | dueño de espaldas cocinando | acción |
| T40 | 1:47.11 | 1:52.78 | 5.67 | detalle | mano | seco | detalles cocina, desenfocado | B-roll |
| T41 | 1:52.78 | 1:54.28 | 1.50 | detalle | mano | seco | detalles cocina, desenfocado | B-roll |
| T42 | 1:54.28 | 1:56.87 | 2.59 | PM | mano | seco | dueño cocinando milanesa | acción |
| T43 | 1:56.87 | 2:03.83 | 6.96 | PM | mano | seco | dueño cocinando milanesa | acción |
| T44 | 2:03.83 | 2:06.13 | 2.29 | PMC | mano | seco | dueño con cubrebocas responde a cámara | reacción |
| T45 | 2:06.13 | 2:12.42 | 6.30 | PM + gráfico | mano | flash blanco | dueño cocinando con logo 3D 'TRAGANDO Y COMIENDO' y sticker cara de Daniel | gráfico |
| T46 | 2:12.42 | 2:15.09 | 2.67 | PM | mano | seco | dueño cocinando | acción |
| T47 | 2:15.09 | 2:17.09 | 2.00 | PG | mano | seco | carpa rosa con menú | B-roll |
| T48 | 2:17.09 | 2:23.98 | 6.88 | PM | mano | seco | dueño empanizando milanesa | acción |
| T49 | 2:23.98 | 2:27.56 | 3.59 | PM | mano | seco | dueño empanizando milanesa | acción |
| T50 | 2:27.56 | 2:28.81 | 1.25 | PM | mano | seco | empleado cruza el pasillo | acción |
| T51 | 2:28.81 | 2:31.19 | 2.38 | PMC / PP | mano | seco | empleado con gorra, primer día | reacción |
| T52 | 2:31.19 | 2:34.61 | 3.42 | PMC / PP | mano | seco | empleado con gorra, primer día | reacción |
| T53 | 2:34.61 | 2:35.32 | 0.71 | PMC / PP | mano | seco | empleado con gorra, primer día | reacción |
| T54 | 2:35.32 | 2:47.33 | 12.01 | PM → PMC | mano | seco | dueño cocinando y platicando (12 s); cortes internos ~2:38, ~2:43 | acción |
| T55 | 2:47.33 | 2:52.42 | 5.09 | detalle | mano | flash blanco | milanesa empanizada con galleta | inserto |
| T56 | 2:52.42 | 2:53.72 | 1.29 | PM | mano | seco | dueño y milanesa en la plancha | acción |
| T57 | 2:53.72 | 2:57.05 | 3.34 | PM | mano | seco | dueño y milanesa en la plancha | acción |
| T58 | 2:57.05 | 2:57.97 | 0.92 | PM | mano | seco | dueño y milanesa en la plancha | acción |
| T59 | 2:57.97 | 2:59.10 | 1.13 | detalle | mano | seco | milanesa, plato, plato servido | B-roll |
| T60 | 2:59.10 | 3:01.89 | 2.79 | detalle | mano | seco | milanesa, plato, plato servido | B-roll |
| T61 | 3:01.89 | 3:04.64 | 2.75 | detalle | mano | flash blanco | milanesa, plato, plato servido | B-roll |
| T62 | 3:04.64 | 3:08.19 | 3.54 | detalle | mano | seco | milanesa, plato, plato servido | B-roll |
| T63 | 3:08.19 | 3:12.94 | 4.75 | PMC / PP | mano | seco | dueño con cubrebocas responde (nombre, ubicación) | reacción |
| T64 | 3:12.94 | 3:14.11 | 1.17 | PMC / PP | mano | seco | dueño con cubrebocas responde (nombre, ubicación) | reacción |
| T65 | 3:14.11 | 3:17.82 | 3.71 | PMC / PP | mano | seco | dueño con cubrebocas responde (nombre, ubicación) | reacción |
| T66 | 3:17.82 | 3:18.45 | 0.62 | PMC / PP | mano | seco | dueño con cubrebocas responde (nombre, ubicación) | reacción |
| T67 | 3:18.45 | 3:21.37 | 2.92 | PMC / PP | mano | seco | dueño con cubrebocas responde (nombre, ubicación) | reacción |
| T68 | 3:21.37 | 3:23.95 | 2.59 | PMC / PP | mano | seco | dueño con cubrebocas responde (nombre, ubicación) | reacción |
| T69 | 3:23.95 | 3:27.00 | 3.04 | PM | caminando | seco | niño y hombre caminan hacia el puesto | B-roll |
| T70 | 3:27.00 | 3:29.50 | 2.50 | detalle / PM | mano | seco | caja de pagos y niño en mesa | B-roll |
| T71 | 3:29.50 | 3:31.79 | 2.29 | detalle / PM | mano | seco | caja de pagos y niño en mesa | B-roll |
| T72 | 3:31.79 | 3:37.63 | 5.84 | detalle / PMC | mano | seco | Daniel come flautas | acción |
| T73 | 3:37.63 | 3:47.31 | 9.68 | detalle / PMC | mano | seco | Daniel come flautas | acción |
| T74 | 3:47.31 | 3:55.07 | 7.76 | PM | mano | flash blanco | chavo en la calle opina | reacción |
| T75 | 3:55.07 | 3:56.99 | 1.92 | detalle | mano | seco | plato de flautas | inserto |
| T76 | 3:56.99 | 3:58.24 | 1.25 | PMC | mano | seco | chavo con playera México, 'lo vi en TikTok' | reacción |
| T77 | 3:58.24 | 4:02.41 | 4.17 | PMC | mano | seco | chavo con playera México, 'lo vi en TikTok' | reacción |
| T78 | 4:02.41 | 4:03.20 | 0.79 | PM / PG | mano | seco | gente llegando al puesto (flash en T82) | B-roll |
| T79 | 4:03.20 | 4:09.04 | 5.84 | PM / PG | mano | flash blanco | gente llegando al puesto (flash en T82) | B-roll |
| T80 | 4:09.04 | 4:10.62 | 1.58 | PM / PG | mano | seco | gente llegando al puesto (flash en T82) | B-roll |
| T81 | 4:10.62 | 4:12.00 | 1.38 | PM / PG | mano | seco | gente llegando al puesto (flash en T82) | B-roll |
| T82 | 4:12.00 | 4:13.54 | 1.54 | PM / PG | mano | flash blanco | gente llegando al puesto (flash en T82) | B-roll |
| T83 | 4:13.54 | 4:16.46 | 2.92 | PMC | mano | seco | Daniel comiendo | acción |
| T84 | 4:16.46 | 4:23.05 | 6.59 | PG / PM | mano | flash blanco | fila de clientes bajo la carpa | B-roll |
| T85 | 4:23.05 | 4:25.85 | 2.79 | PG / PM | mano | seco | fila de clientes bajo la carpa | B-roll |
| T86 | 4:25.85 | 4:28.31 | 2.46 | PG / PM | mano | seco | fila de clientes bajo la carpa | B-roll |
| T87 | 4:28.31 | 4:29.44 | 1.13 | PG / PM | mano | seco | fila de clientes bajo la carpa | B-roll |
| T88 | 4:29.44 | 4:30.44 | 1.00 | PG / PM | mano | seco | fila de clientes bajo la carpa | B-roll |
| T89 | 4:30.44 | 4:32.52 | 2.08 | PG / PM | mano | seco | fila de clientes bajo la carpa | B-roll |
| T90 | 4:32.52 | 4:33.31 | 0.79 | PG / PM | mano | seco | fila de clientes bajo la carpa | B-roll |
| T91 | 4:33.31 | 4:34.27 | 0.96 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T92 | 4:34.27 | 4:35.94 | 1.67 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T93 | 4:35.94 | 4:36.74 | 0.79 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T94 | 4:36.74 | 4:38.36 | 1.63 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T95 | 4:38.36 | 4:40.61 | 2.25 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T96 | 4:40.61 | 4:41.20 | 0.58 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T97 | 4:41.20 | 4:45.33 | 4.13 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T98 | 4:45.33 | 4:48.70 | 3.38 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T99 | 4:48.70 | 4:51.67 | 2.96 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T100 | 4:51.67 | 4:54.84 | 3.17 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T101 | 4:54.84 | 4:56.46 | 1.63 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T102 | 4:56.46 | 4:58.05 | 1.58 | PM / detalle | mano | flash blanco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T103 | 4:58.05 | 5:00.05 | 2.00 | PM / detalle | mano | flash blanco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T104 | 5:00.05 | 5:02.30 | 2.25 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T105 | 5:02.30 | 5:04.22 | 1.92 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T106 | 5:04.22 | 5:06.06 | 1.83 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T107 | 5:06.06 | 5:09.52 | 3.46 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T108 | 5:09.52 | 5:11.02 | 1.50 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T109 | 5:11.02 | 5:12.48 | 1.46 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T110 | 5:12.48 | 5:14.15 | 1.67 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T111 | 5:14.15 | 5:16.90 | 2.75 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T112 | 5:16.90 | 5:19.07 | 2.17 | PM / detalle | mano | flash blanco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T113 | 5:19.07 | 5:20.53 | 1.46 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T114 | 5:20.53 | 5:22.11 | 1.58 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T115 | 5:22.11 | 5:23.37 | 1.25 | PM / detalle | mano | seco | fila, cocina y dueño preparando tortas; cámara en movimiento | B-roll |
| T116 | 5:23.37 | 5:27.83 | 4.46 | PM | mano | seco | chavo en la calle | reacción |
| T117 | 5:27.83 | 5:29.54 | 1.71 | PM | mano | seco | chavo en la calle | reacción |
| T118 | 5:29.54 | 5:33.42 | 3.88 | PP | mano | seco | Daniel desenfocado, movimiento rápido | A-cámara |
| T119 | 5:33.42 | 5:34.04 | 0.63 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T120 | 5:34.04 | 5:37.71 | 3.67 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T121 | 5:37.71 | 5:39.46 | 1.75 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T122 | 5:39.46 | 5:43.59 | 4.13 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T123 | 5:43.59 | 5:48.72 | 5.13 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T124 | 5:48.72 | 5:50.85 | 2.13 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T125 | 5:50.85 | 5:51.18 | 0.33 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T126 | 5:51.18 | 5:57.27 | 6.09 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T127 | 5:57.27 | 6:00.40 | 3.13 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T128 | 6:00.40 | 6:01.57 | 1.17 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T129 | 6:01.57 | 6:04.28 | 2.71 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T130 | 6:04.28 | 6:05.87 | 1.58 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T131 | 6:05.87 | 6:06.99 | 1.13 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T132 | 6:06.99 | 6:09.12 | 2.13 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T133 | 6:09.12 | 6:11.12 | 2.00 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T134 | 6:11.12 | 6:21.13 | 10.01 | PMC / PM | fija / mano | flash blanco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T135 | 6:21.13 | 6:22.05 | 0.92 | PMC / PM | fija / mano | seco | entrevista a chavo con gorro Stüssy; reencuadres (jump cuts); B&N en T131-133; T134 PG fila 10 s (cortes internos ~6:13, 6:17, 6:18) | reacción |
| T136 | 6:22.05 | 6:23.51 | 1.46 | PM | mano | seco | empleado con playera rosa y chavo | reacción |
| T137 | 6:23.51 | 6:24.59 | 1.08 | PM | mano | seco | empleado con playera rosa y chavo | reacción |
| T138 | 6:24.59 | 6:25.55 | 0.96 | PM | mano | seco | empleado con playera rosa y chavo | reacción |
| T139 | 6:25.55 | 6:31.35 | 5.80 | PM | mano | seco | empleado con playera rosa y chavo | reacción |
| T140 | 6:31.35 | 6:32.81 | 1.46 | PP | mano | seco | chavo del gorro | reacción |
| T141 | 6:32.81 | 6:36.48 | 3.67 | PM | mano | seco | chavo comiendo torta | reacción |
| T142 | 6:36.48 | 6:39.98 | 3.50 | PM | mano | flash blanco | dueño sirve | acción |
| T143 | 6:39.98 | 6:42.32 | 2.34 | PM | mano | seco | dueño sirve | acción |
| T144 | 6:42.32 | 6:44.53 | 2.21 | detalle / PM | mano | seco | torta entregada | B-roll |
| T145 | 6:44.53 | 6:50.49 | 5.96 | detalle / PM | mano | seco | torta entregada | B-roll |
| T146 | 6:50.49 | 6:57.83 | 7.34 | PM | mano | seco | dueño platica con Daniel (otro youtuber, familia) | reacción |
| T147 | 6:57.83 | 7:03.38 | 5.55 | PM | mano | seco | dueño platica con Daniel (otro youtuber, familia) | reacción |
| T148 | 7:03.38 | 7:08.85 | 5.46 | PM | mano | seco | dueño platica con Daniel (otro youtuber, familia) | reacción |
| T149 | 7:08.85 | 7:12.72 | 3.88 | PM | mano | seco | dueño platica con Daniel (otro youtuber, familia) | reacción |
| T150 | 7:12.72 | 7:13.89 | 1.17 | PP | mano | seco | chavo de uniforme escolar | reacción |
| T151 | 7:13.89 | 7:15.02 | 1.13 | PP | mano | seco | chavo de uniforme escolar | reacción |
| T152 | 7:15.02 | 7:25.19 | 10.18 | PM | mano | seco | dueño y tazón (10 s); cortes internos ~7:16, ~7:18 | acción |
| T153 | 7:25.19 | 7:26.11 | 0.92 | PM | mano | flash blanco | dueño, puesto, cocina | B-roll |
| T154 | 7:26.11 | 7:27.15 | 1.04 | PM | mano | seco | dueño, puesto, cocina | B-roll |
| T155 | 7:27.15 | 7:28.91 | 1.75 | PM | mano | seco | dueño, puesto, cocina | B-roll |
| T156 | 7:28.91 | 7:30.57 | 1.67 | detalle | mano | seco | galletas campechanas en bolsa | inserto |
| T157 | 7:30.57 | 7:34.91 | 4.34 | PM / PP | mano | seco | chavos prueban galletas | reacción |
| T158 | 7:34.91 | 7:35.87 | 0.96 | PM / PP | mano | seco | chavos prueban galletas | reacción |
| T159 | 7:35.87 | 7:38.62 | 2.75 | PM / PP | mano | seco | chavos prueban galletas | reacción |
| T160 | 7:38.62 | 7:40.21 | 1.58 | PM / PP | mano | seco | chavos prueban galletas | reacción |
| T161 | 7:40.21 | 7:41.96 | 1.75 | PMC | mano (selfie) | seco | Daniel come galleta | acción |
| T162 | 7:41.96 | 7:45.96 | 4.00 | PM | mano | seco | chavos con galletas | reacción |
| T163 | 7:45.96 | 7:50.55 | 4.59 | detalle | mano | flash blanco | torta (flash) | B-roll |
| T164 | 7:50.55 | 7:53.10 | 2.54 | PM / PMC | mano | seco | chavo con cámara y chavo con torta | reacción |
| T165 | 7:53.10 | 7:54.72 | 1.63 | PM / PMC | mano | seco | chavo con cámara y chavo con torta | reacción |
| T166 | 7:54.72 | 7:58.02 | 3.29 | PM / PG | mano | seco | dueño y gente en el puesto | B-roll |
| T167 | 7:58.02 | 8:07.70 | 9.68 | PM / PG | mano | seco | dueño y gente en el puesto | B-roll |
| T168 | 8:07.70 | 8:16.95 | 9.26 | PMC / PM | mano | seco | dueño explica precios (T168 con cortes internos) | reacción |
| T169 | 8:16.95 | 8:20.33 | 3.38 | PMC / PM | mano | flash blanco | dueño explica precios (T168 con cortes internos) | reacción |
| T170 | 8:20.33 | 8:27.76 | 7.42 | PMC / PM | mano | seco | dueño explica precios (T168 con cortes internos) | reacción |
| T171 | 8:27.76 | 8:33.72 | 5.96 | detalle | mano | seco | menú impreso con precios | inserto |
| T172 | 8:33.72 | 8:37.14 | 3.42 | PM / PMC | mano | seco | dueño y chilaquiles | reacción |
| T173 | 8:37.14 | 8:38.39 | 1.25 | PM / PMC | mano | seco | dueño y chilaquiles | reacción |
| T174 | 8:38.39 | 8:43.23 | 4.84 | PM | mano | seco | Daniel entrevista al dueño | acción |
| T175 | 8:43.23 | 8:44.94 | 1.71 | PM | mano | seco | Daniel entrevista al dueño | acción |
| T176 | 8:44.94 | 8:49.32 | 4.38 | PM | mano | flash blanco | chavos (flash) | B-roll |
| T177 | 8:49.32 | 9:04.00 | 14.68 | PM | mano | seco | dueño baila / agradece (14.7 s); cortes internos ~8:51, 8:52, 8:53, 8:55, 8:56 | reacción |
| T178 | 9:04.00 | 9:07.55 | 3.54 | PP | mano | flash blanco | Daniel | reacción |
| T179 | 9:07.55 | 9:08.59 | 1.04 | PM / PMC | mano | seco | Daniel paga cuenta y propina; empleadas | acción |
| T180 | 9:08.59 | 9:10.09 | 1.50 | PM / PMC | mano | seco | Daniel paga cuenta y propina; empleadas | acción |
| T181 | 9:10.09 | 9:12.05 | 1.96 | PM / PMC | mano | seco | Daniel paga cuenta y propina; empleadas | acción |
| T182 | 9:12.05 | 9:14.26 | 2.21 | PM / PMC | mano | seco | Daniel paga cuenta y propina; empleadas | acción |
| T183 | 9:14.26 | 9:16.10 | 1.83 | PM / PMC | mano | seco | Daniel paga cuenta y propina; empleadas | acción |
| T184 | 9:16.10 | 9:22.39 | 6.30 | PM / PMC | mano | seco | Daniel paga cuenta y propina; empleadas | acción |
| T185 | 9:22.39 | 9:23.94 | 1.54 | PM / PMC | mano | seco | Daniel paga cuenta y propina; empleadas | acción |
| T186 | 9:23.94 | 9:26.57 | 2.63 | PM / PMC | mano | seco | Daniel paga cuenta y propina; empleadas | acción |
| T187 | 9:26.57 | 9:28.90 | 2.34 | PM / PMC | mano | seco | Daniel abraza y se despide del dueño | reacción |
| T188 | 9:28.90 | 9:29.94 | 1.04 | PM / PMC | mano | seco | Daniel abraza y se despide del dueño | reacción |
| T189 | 9:29.94 | 9:32.70 | 2.75 | PM / PMC | mano | seco | Daniel abraza y se despide del dueño | reacción |
| T190 | 9:32.70 | 9:34.49 | 1.79 | PM / PMC | mano | seco | Daniel abraza y se despide del dueño | reacción |
| T191 | 9:34.49 | 9:35.66 | 1.17 | PM / PMC | mano | seco | Daniel abraza y se despide del dueño | reacción |
| T192 | 9:35.66 | 9:37.83 | 2.17 | PM / PMC | mano | seco | Daniel abraza y se despide del dueño | reacción |
| T193 | 9:37.83 | 9:39.83 | 2.00 | PM / PMC | mano | seco | Daniel abraza y se despide del dueño | reacción |
| T194 | 9:39.83 | 9:40.71 | 0.88 | PMC | mano | seco | Daniel presenta La Única | A-cámara |
| T195 | 9:40.71 | 9:43.17 | 2.46 | detalle / PG | mano | flash blanco | logo 'La Única' en vasos (flash) | B-roll |
| T196 | 9:43.17 | 9:46.92 | 3.75 | detalle / PG | mano | flash blanco | logo 'La Única' en vasos (flash) | B-roll |
| T197 | 9:46.92 | 9:49.09 | 2.17 | detalle / PG | mano | flash blanco | logo 'La Única' en vasos (flash) | B-roll |
| T198 | 9:49.09 | 9:50.38 | 1.29 | PMC | mano | seco | Daniel frente al puesto | A-cámara |
| T199 | 9:50.38 | 9:53.72 | 3.34 | PM | mano | seco | clip de archivo Daniel con mimo, REC | acción |
| T200 | 9:53.72 | 9:57.14 | 3.42 | PMC | mano | seco | Daniel | A-cámara |
| T201 | 9:57.14 | 10:15.82 | 18.69 | gráfico completo → PMC | fija | seco | tarjeta de reseña 'LA UNICA' 9:57-10:11.4; luego Daniel PMC (corte no detectado) | gráfico |
| T202 | 10:15.82 | 10:18.83 | 3.00 | PMC | mano | seco | Daniel | A-cámara |
| T203 | 10:18.83 | 10:26.25 | 7.42 | PG / PM | mano | flash blanco | llegada al puesto de aguas, REC | B-roll |
| T204 | 10:26.25 | 10:31.42 | 5.17 | PG / PM | mano | seco | llegada al puesto de aguas, REC | B-roll |
| T205 | 10:31.42 | 10:35.55 | 4.13 | PG / PM | mano | flash blanco | llegada al puesto de aguas, REC | B-roll |
| T206 | 10:35.55 | 10:38.68 | 3.13 | PM / PP | mano | seco | Uriel prepara aguas, plática | reacción |
| T207 | 10:38.68 | 10:45.31 | 6.63 | PM / PP | mano | seco | Uriel prepara aguas, plática | reacción |
| T208 | 10:45.31 | 10:47.65 | 2.34 | PM / PP | mano | seco | Uriel prepara aguas, plática | reacción |
| T209 | 10:47.65 | 10:50.32 | 2.67 | PM / PP | mano | flash blanco | Uriel prepara aguas, plática | reacción |
| T210 | 10:50.32 | 10:53.15 | 2.84 | PM / PP | mano | flash blanco | Uriel prepara aguas, plática | reacción |
| T211 | 10:53.15 | 11:00.41 | 7.26 | detalle / PM | mano | seco | Uriel sirve agua; vasos y jarras | acción |
| T212 | 11:00.41 | 11:01.20 | 0.79 | detalle / PM | mano | seco | Uriel sirve agua; vasos y jarras | acción |
| T213 | 11:01.20 | 11:09.79 | 8.59 | detalle / PM | mano | seco | Uriel sirve agua; vasos y jarras | acción |
| T214 | 11:09.79 | 11:16.84 | 7.05 | detalle / PM | mano | seco | Uriel sirve agua; vasos y jarras | acción |
| T215 | 11:16.84 | 11:20.97 | 4.13 | detalle / PM | mano | flash blanco | Uriel sirve agua; vasos y jarras | acción |
| T216 | 11:20.97 | 11:23.31 | 2.34 | PM / detalle | mano | seco | Daniel prueba agua / Uriel con vaso | acción |
| T217 | 11:23.31 | 11:29.48 | 6.17 | PM / detalle | mano | seco | Daniel prueba agua / Uriel con vaso | acción |
| T218 | 11:29.48 | 11:30.36 | 0.88 | PM / detalle | mano | seco | Daniel prueba agua / Uriel con vaso | acción |
| T219 | 11:30.36 | 11:32.15 | 1.79 | PM / detalle | mano | seco | Daniel prueba agua / Uriel con vaso | acción |
| T220 | 11:32.15 | 11:33.40 | 1.25 | PM / detalle | mano | seco | Daniel prueba agua / Uriel con vaso | acción |
| T221 | 11:33.40 | 11:34.57 | 1.17 | PM / detalle | mano | seco | Daniel prueba agua / Uriel con vaso | acción |
| T222 | 11:34.57 | 11:35.90 | 1.33 | PG | mano | flash blanco | clientes llegando, REC (flash) | B-roll |
| T223 | 11:35.90 | 11:38.49 | 2.58 | PG | mano | flash blanco | clientes llegando, REC (flash) | B-roll |
| T224 | 11:38.49 | 11:42.66 | 4.17 | PM / PP | mano | seco | Uriel y Daniel | reacción |
| T225 | 11:42.66 | 11:44.33 | 1.67 | PM / PP | mano | seco | Uriel y Daniel | reacción |
| T226 | 11:44.33 | 11:45.20 | 0.88 | PM / PP | mano | seco | Uriel y Daniel | reacción |
| T227 | 11:45.20 | 11:47.12 | 1.92 | PM / PP | mano | seco | Uriel y Daniel | reacción |
| T228 | 11:47.12 | 11:49.54 | 2.42 | PG | mano | flash blanco | calle y clientes, REC | B-roll |
| T229 | 11:49.54 | 11:50.29 | 0.75 | PG | mano | seco | calle y clientes, REC | B-roll |
| T230 | 11:50.29 | 11:52.88 | 2.59 | PG | mano | flash blanco | calle y clientes, REC | B-roll |
| T231 | 11:52.88 | 11:56.59 | 3.71 | PM / detalle | mano | seco | Uriel sirve; T234 14.5 s con cortes internos ~12:01, 12:02 | acción |
| T232 | 11:56.59 | 11:57.51 | 0.92 | PM / detalle | mano | seco | Uriel sirve; T234 14.5 s con cortes internos ~12:01, 12:02 | acción |
| T233 | 11:57.51 | 11:59.68 | 2.17 | PM / detalle | mano | seco | Uriel sirve; T234 14.5 s con cortes internos ~12:01, 12:02 | acción |
| T234 | 11:59.68 | 12:14.15 | 14.47 | PM / detalle | mano | seco | Uriel sirve; T234 14.5 s con cortes internos ~12:01, 12:02 | acción |
| T235 | 12:14.15 | 12:18.11 | 3.96 | PP contrapicado | mano (selfie) | flash blanco | Daniel selfie con cielo | A-cámara |
| T236 | 12:18.11 | 12:19.70 | 1.58 | PM / PG | mano | seco | clientes en fila y Uriel sirviendo | B-roll |
| T237 | 12:19.70 | 12:22.95 | 3.25 | PM / PG | mano | flash blanco | clientes en fila y Uriel sirviendo | B-roll |
| T238 | 12:22.95 | 12:24.83 | 1.88 | PM / PG | mano | flash blanco | clientes en fila y Uriel sirviendo | B-roll |
| T239 | 12:24.83 | 12:27.29 | 2.46 | PM / PG | mano | flash blanco | clientes en fila y Uriel sirviendo | B-roll |
| T240 | 12:27.29 | 12:31.21 | 3.92 | PM / PG | mano | seco | clientes en fila y Uriel sirviendo | B-roll |
| T241 | 12:31.21 | 12:33.00 | 1.79 | PM / detalle | mano | seco | servir aguas; fila de clientes | acción |
| T242 | 12:33.00 | 12:34.96 | 1.96 | PM / detalle | mano | seco | servir aguas; fila de clientes | acción |
| T243 | 12:34.96 | 12:36.88 | 1.92 | PM / detalle | mano | seco | servir aguas; fila de clientes | acción |
| T244 | 12:36.88 | 12:43.97 | 7.09 | PM / detalle | mano | seco | servir aguas; fila de clientes | acción |
| T245 | 12:43.97 | 12:46.60 | 2.63 | PM / detalle | mano | seco | servir aguas; fila de clientes | acción |
| T246 | 12:46.60 | 12:49.35 | 2.75 | PM / detalle | mano | seco | servir aguas; fila de clientes | acción |
| T247 | 12:49.35 | 12:53.65 | 4.30 | PP | mano | seco | chavo opina 'mejor que aimep3' | reacción |
| T248 | 12:53.65 | 12:54.69 | 1.04 | PP | mano | seco | chavo opina 'mejor que aimep3' | reacción |
| T249 | 12:54.69 | 12:55.44 | 0.75 | PP | mano | seco | chavo opina 'mejor que aimep3' | reacción |
| T250 | 12:55.44 | 12:59.28 | 3.84 | PM / detalle | mano | seco | Uriel sirve; jarras Maracuyá | acción |
| T251 | 12:59.28 | 13:00.82 | 1.54 | PM / detalle | mano | seco | Uriel sirve; jarras Maracuyá | acción |
| T252 | 13:00.82 | 13:05.78 | 4.96 | PM / detalle | mano | seco | Uriel sirve; jarras Maracuyá | acción |
| T253 | 13:05.78 | 13:08.04 | 2.25 | PM / detalle | mano | seco | Uriel sirve; jarras Maracuyá | acción |
| T254 | 13:08.04 | 13:10.41 | 2.38 | PM / detalle | mano | seco | Uriel sirve; jarras Maracuyá | acción |
| T255 | 13:10.41 | 13:11.96 | 1.54 | PM / detalle | mano | seco | Uriel sirve; jarras Maracuyá | acción |
| T256 | 13:11.96 | 13:14.42 | 2.46 | PM / detalle | mano | seco | Uriel sirve; jarras Maracuyá | acción |
| T257 | 13:14.42 | 13:21.22 | 6.80 | PM / detalle | mano | seco | Uriel sirve; jarras Maracuyá | acción |
| T258 | 13:21.22 | 13:27.26 | 6.05 | PG | mano | flash blanco | calle (flash) | B-roll |
| T259 | 13:27.26 | 13:31.48 | 4.21 | PM / PG | mano | seco | fila y servicio de aguas | acción |
| T260 | 13:31.48 | 13:34.02 | 2.54 | PM / PG | mano | seco | fila y servicio de aguas | acción |
| T261 | 13:34.02 | 13:37.40 | 3.38 | PM / PG | mano | flash blanco | fila y servicio de aguas | acción |
| T262 | 13:37.40 | 13:39.57 | 2.17 | PM / PG | mano | seco | fila y servicio de aguas | acción |
| T263 | 13:39.57 | 13:47.99 | 8.43 | PM / PG | mano | seco | fila y servicio de aguas | acción |
| T264 | 13:47.99 | 13:57.96 | 9.97 | PM / PG | mano | seco | fila y servicio de aguas | acción |
| T265 | 13:57.96 | 14:09.10 | 11.14 | PM | mano | flash blanco | Daniel ayuda a servir; gente con vasos | acción |
| T266 | 14:09.10 | 14:13.81 | 4.71 | PM | mano | seco | Daniel ayuda a servir; gente con vasos | acción |
| T267 | 14:13.81 | 14:17.73 | 3.92 | PM | mano | seco | Daniel ayuda a servir; gente con vasos | acción |
| T268 | 14:17.73 | 14:23.40 | 5.67 | PM | mano | seco | Daniel ayuda a servir; gente con vasos | acción |
| T269 | 14:23.40 | 14:24.82 | 1.42 | PM | mano | seco | Daniel ayuda a servir; gente con vasos | acción |
| T270 | 14:24.82 | 14:29.28 | 4.46 | PM | mano | seco | Daniel ayuda a servir; gente con vasos | acción |
| T271 | 14:29.28 | 14:52.06 | 22.77 | PM | mano | seco | Daniel sirviendo agua (22.8 s, plano continuo) | acción |
| T272 | 14:52.06 | 14:54.85 | 2.79 | PM / PP | mano | seco | clientes y Daniel sonríe | reacción |
| T273 | 14:54.85 | 14:55.69 | 0.83 | PM / PP | mano | seco | clientes y Daniel sonríe | reacción |
| T274 | 14:55.69 | 14:57.31 | 1.63 | PM / PP | mano | seco | clientes y Daniel sonríe | reacción |
| T275 | 14:57.31 | 15:05.24 | 7.92 | PM / PP | mano | seco | clientes y Daniel sonríe | reacción |
| T276 | 15:05.24 | 15:19.92 | 14.68 | PM | mano | seco | Uriel paga y propina (14.7 s) | acción |
| T277 | 15:19.92 | 15:20.63 | 0.71 | PP / detalle | mano | seco | Daniel 'voten por mí' / jarras | A-cámara |
| T278 | 15:20.63 | 15:25.80 | 5.17 | PP / detalle | mano | flash blanco | Daniel 'voten por mí' / jarras | A-cámara |
| T279 | 15:25.80 | 15:42.52 | 16.73 | PM | mano | seco | Daniel con Uriel (16.7 s); cortes internos ~15:29, 15:31, 15:32 | acción |
| T280 | 15:42.52 | 15:43.73 | 1.21 | PG / PM / detalle | mano | flash blanco | llegada al negocio de alfeñiques (flash T280-281) | B-roll |
| T281 | 15:43.73 | 15:45.24 | 1.50 | PG / PM / detalle | mano | flash blanco | llegada al negocio de alfeñiques (flash T280-281) | B-roll |
| T282 | 15:45.24 | 15:53.58 | 8.34 | PG / PM / detalle | mano | seco | llegada al negocio de alfeñiques (flash T280-281) | B-roll |
| T283 | 15:53.58 | 15:57.54 | 3.96 | PG / PM / detalle | mano | flash blanco | llegada al negocio de alfeñiques (flash T280-281) | B-roll |
| T284 | 15:57.54 | 15:59.71 | 2.17 | PG / PM / detalle | mano | seco | llegada al negocio de alfeñiques (flash T280-281) | B-roll |
| T285 | 15:59.71 | 16:13.39 | 13.68 | gráfico completo | fija | seco | tarjeta de reseña 'ALFEÑIQUES' 15:59.9-16:12.5 sobre dulces desenfocados | gráfico |
| T286 | 16:13.39 | 16:15.39 | 2.00 | PMC | fija | seco | croma verde, narra la historia | A-cámara |
| T287 | 16:15.39 | 16:18.64 | 3.25 | PMC | fija | flash blanco | croma verde, narra la historia | A-cámara |
| T288 | 16:18.64 | 16:20.15 | 1.50 | PMC | fija | seco | croma verde, narra la historia | A-cámara |
| T289 | 16:20.15 | 16:23.57 | 3.42 | PP contrapicado | mano (selfie) | seco | Daniel selfie con REC | A-cámara |
| T290 | 16:23.57 | 16:24.27 | 0.71 | detalle | mano | seco | dulces de azúcar, REC | B-roll |
| T291 | 16:24.27 | 16:26.69 | 2.42 | detalle | mano | seco | dulces de azúcar, REC | B-roll |
| T292 | 16:26.69 | 16:27.99 | 1.29 | detalle | mano | flash blanco | dulces de azúcar, REC | B-roll |
| T293 | 16:27.99 | 16:29.91 | 1.92 | detalle | mano | seco | dulces de azúcar, REC | B-roll |
| T294 | 16:29.91 | 16:31.99 | 2.08 | detalle | mano | seco | dulces de azúcar, REC | B-roll |
| T295 | 16:31.99 | 16:37.96 | 5.96 | detalle | mano | seco | dulces de azúcar, REC | B-roll |
| T296 | 16:37.96 | 16:39.50 | 1.54 | detalle | mano | seco | dulces de azúcar, REC | B-roll |
| T297 | 16:39.50 | 16:41.46 | 1.96 | PM / PMC | mano | seco | Daniel recorre el puesto | acción |
| T298 | 16:41.46 | 16:48.42 | 6.96 | PM / PMC | mano | seco | Daniel recorre el puesto | acción |
| T299 | 16:48.42 | 16:50.01 | 1.59 | PM / PMC | mano | seco | Daniel recorre el puesto | acción |
| T300 | 16:50.01 | 16:54.64 | 4.63 | PM / PMC | mano | seco | Daniel recorre el puesto | acción |
| T301 | 16:54.64 | 16:59.73 | 5.09 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T302 | 16:59.73 | 17:01.15 | 1.42 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T303 | 17:01.15 | 17:02.77 | 1.62 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T304 | 17:02.77 | 17:11.24 | 8.47 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T305 | 17:11.24 | 17:12.78 | 1.54 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T306 | 17:12.78 | 17:17.16 | 4.38 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T307 | 17:17.16 | 17:22.92 | 5.76 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T308 | 17:22.92 | 17:24.71 | 1.79 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T309 | 17:24.71 | 17:25.79 | 1.08 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T310 | 17:25.79 | 17:26.55 | 0.76 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T311 | 17:26.55 | 17:28.55 | 2.00 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T312 | 17:28.55 | 17:29.30 | 0.75 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T313 | 17:29.30 | 17:30.63 | 1.33 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T314 | 17:30.63 | 17:31.30 | 0.67 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T315 | 17:31.30 | 17:32.80 | 1.50 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T316 | 17:32.80 | 17:34.09 | 1.29 | PM / PMC | mano | seco | Daniel con niños y la sandía de azúcar; rostros pixelados | acción |
| T317 | 17:34.09 | 17:45.65 | 11.56 | PM | mano | seco | mesa de dulces (11.6 s); cortes internos ~17:37, 17:42 | B-roll |
| T318 | 17:45.65 | 17:52.20 | 6.55 | PM / PMC | mano | flash blanco | vendedora (rostro pixelado) y niños | reacción |
| T319 | 17:52.20 | 17:55.07 | 2.87 | PM / PMC | mano | seco | vendedora (rostro pixelado) y niños | reacción |
| T320 | 17:55.07 | 17:57.03 | 1.96 | PM / PMC | mano | seco | vendedora (rostro pixelado) y niños | reacción |
| T321 | 17:57.03 | 18:00.54 | 3.51 | PM / PMC | mano | flash blanco | vendedora (rostro pixelado) y niños | reacción |
| T322 | 18:00.54 | 18:06.88 | 6.34 | PM / PMC | mano | flash blanco | vendedora (rostro pixelado) y niños | reacción |
| T323 | 18:06.88 | 18:12.51 | 5.63 | PM / PMC | mano | seco | vendedora (rostro pixelado) y niños | reacción |
| T324 | 18:12.51 | 18:16.55 | 4.04 | PM / PMC | mano | seco | vendedora (rostro pixelado) y niños | reacción |
| T325 | 18:16.55 | 18:19.85 | 3.30 | PM / PMC | mano | seco | chavos comen sandía; suscriptores llegan | reacción |
| T326 | 18:19.85 | 18:25.60 | 5.75 | PM / PMC | mano | seco | chavos comen sandía; suscriptores llegan | reacción |
| T327 | 18:25.60 | 18:26.69 | 1.09 | PM / PMC | mano | seco | chavos comen sandía; suscriptores llegan | reacción |
| T328 | 18:26.69 | 18:28.65 | 1.96 | PM / PMC | mano | seco | chavos comen sandía; suscriptores llegan | reacción |
| T329 | 18:28.65 | 18:31.78 | 3.13 | PM / PMC | mano | flash blanco | chavos comen sandía; suscriptores llegan | reacción |
| T330 | 18:31.78 | 18:40.70 | 8.92 | PM / PMC | mano | seco | chavos comen sandía; suscriptores llegan | reacción |
| T331 | 18:40.70 | 18:42.16 | 1.46 | PM / PG | mano | flash blanco | gente se amontona, REC | B-roll |
| T332 | 18:42.16 | 18:43.41 | 1.25 | PM / PG | mano | seco | gente se amontona, REC | B-roll |
| T333 | 18:43.41 | 18:45.08 | 1.67 | PM / PG | mano | seco | gente se amontona, REC | B-roll |
| T334 | 18:45.08 | 18:48.38 | 3.30 | PM / PG | mano | seco | gente se amontona, REC | B-roll |
| T335 | 18:48.38 | 18:50.63 | 2.25 | PM / PG | mano | seco | gente se amontona, REC | B-roll |
| T336 | 18:50.63 | 18:53.55 | 2.92 | PM / PG | mano | seco | gente se amontona, REC | B-roll |
| T337 | 18:53.55 | 19:00.81 | 7.26 | PM / PG | mano | seco | gente se amontona, REC | B-roll |
| T338 | 19:00.81 | 19:05.02 | 4.21 | PM / PMC | mano | seco | Daniel nervioso entre la multitud; rótulos *BOLSA* en T335-336; REC T348 | acción |
| T339 | 19:05.02 | 19:07.44 | 2.42 | PM / PMC | mano | seco | Daniel nervioso entre la multitud; rótulos *BOLSA* en T335-336; REC T348 | acción |
| T340 | 19:07.44 | 19:09.98 | 2.54 | PM / PMC | mano | seco | Daniel nervioso entre la multitud; rótulos *BOLSA* en T335-336; REC T348 | acción |
| T341 | 19:09.98 | 19:12.61 | 2.63 | PM / PMC | mano | seco | Daniel nervioso entre la multitud; rótulos *BOLSA* en T335-336; REC T348 | acción |
| T342 | 19:12.61 | 19:15.28 | 2.67 | PM / PMC | mano | seco | Daniel nervioso entre la multitud; rótulos *BOLSA* en T335-336; REC T348 | acción |
| T343 | 19:15.28 | 19:20.41 | 5.13 | PM / PMC | mano | seco | Daniel nervioso entre la multitud; rótulos *BOLSA* en T335-336; REC T348 | acción |
| T344 | 19:20.41 | 19:25.46 | 5.05 | PM / PMC | mano | seco | Daniel nervioso entre la multitud; rótulos *BOLSA* en T335-336; REC T348 | acción |
| T345 | 19:25.46 | 19:26.92 | 1.46 | PM / PMC | mano | seco | Daniel nervioso entre la multitud; rótulos *BOLSA* en T335-336; REC T348 | acción |
| T346 | 19:26.92 | 19:33.09 | 6.17 | PM / PMC | mano | seco | Daniel nervioso entre la multitud; rótulos *BOLSA* en T335-336; REC T348 | acción |
| T347 | 19:33.09 | 19:38.80 | 5.71 | PM / PMC | mano | seco | Daniel nervioso entre la multitud; rótulos *BOLSA* en T335-336; REC T348 | acción |
| T348 | 19:38.80 | 19:49.44 | 10.64 | PM | mano | seco | clip REC con aviso '*AQUI LOS NIÑOS LLAMARON...*' | B-roll |
| T349 | 19:49.44 | 19:59.74 | 10.30 | PP / PMC | mano | seco | chavo Jonathan (lentes) opina; vendedora | reacción |
| T350 | 19:59.74 | 20:03.62 | 3.88 | PP / PMC | mano | seco | chavo Jonathan (lentes) opina; vendedora | reacción |
| T351 | 20:03.62 | 20:05.12 | 1.50 | PP / PMC | mano | seco | chavo Jonathan (lentes) opina; vendedora | reacción |
| T352 | 20:05.12 | 20:06.12 | 1.00 | PP / PMC | mano | seco | chavo Jonathan (lentes) opina; vendedora | reacción |
| T353 | 20:06.12 | 20:07.25 | 1.13 | PP / PMC | mano | seco | chavo Jonathan (lentes) opina; vendedora | reacción |
| T354 | 20:07.25 | 20:13.38 | 6.13 | PP / PMC | mano | seco | chavo Jonathan (lentes) opina; vendedora | reacción |
| T355 | 20:13.38 | 20:27.60 | 14.22 | PP / PMC | mano | seco | chavo Jonathan (lentes) opina; vendedora | reacción |
| T356 | 20:27.60 | 20:33.02 | 5.42 | PP / PMC | mano | seco | chavo Jonathan (lentes) opina; vendedora | reacción |
| T357 | 20:33.02 | 20:34.27 | 1.25 | PP / PMC | mano | seco | chavo Jonathan (lentes) opina; vendedora | reacción |
| T358 | 20:34.27 | 20:35.78 | 1.51 | PP / PMC | mano | seco | chavo Jonathan (lentes) opina; vendedora | reacción |
| T359 | 20:35.78 | 20:40.11 | 4.33 | PP / PMC | mano | seco | chavo Jonathan (lentes) opina; vendedora | reacción |
| T360 | 20:40.11 | 20:45.08 | 4.97 | PP / PMC | mano | seco | chavo Jonathan (lentes) opina; vendedora | reacción |
| T361 | 20:45.08 | 20:47.96 | 2.88 | PP / PMC | mano | seco | chavo Jonathan (lentes) opina; vendedora | reacción |
| T362 | 20:47.96 | 20:54.17 | 6.21 | PP / PMC | mano | seco | chavo Jonathan (lentes) opina; vendedora | reacción |
| T363 | 20:54.17 | 20:58.72 | 4.55 | PP / PMC / PG | fija / mano | seco | croma verde: presupuesto; B-roll de figuras (T367 con croma interno) | A-cámara |
| T364 | 20:58.72 | 21:00.68 | 1.96 | PP / PMC / PG | fija / mano | flash blanco | croma verde: presupuesto; B-roll de figuras (T367 con croma interno) | A-cámara |
| T365 | 21:00.68 | 21:04.51 | 3.83 | PP / PMC / PG | fija / mano | seco | croma verde: presupuesto; B-roll de figuras (T367 con croma interno) | A-cámara |
| T366 | 21:04.51 | 21:08.23 | 3.72 | PP / PMC / PG | fija / mano | seco | croma verde: presupuesto; B-roll de figuras (T367 con croma interno) | A-cámara |
| T367 | 21:08.23 | 21:18.74 | 10.51 | PP / PMC / PG | fija / mano | flash blanco | croma verde: presupuesto; B-roll de figuras (T367 con croma interno) | A-cámara |
| T368 | 21:18.74 | 21:21.91 | 3.17 | PP / PMC / PG | fija / mano | seco | croma verde: presupuesto; B-roll de figuras (T367 con croma interno) | A-cámara |
| T369 | 21:21.91 | 21:23.57 | 1.66 | PP / PMC / PG | fija / mano | seco | croma verde: presupuesto; B-roll de figuras (T367 con croma interno) | A-cámara |
| T370 | 21:23.57 | 21:25.33 | 1.76 | PP / PMC / PG | fija / mano | seco | croma verde: presupuesto; B-roll de figuras (T367 con croma interno) | A-cámara |
| T371 | 21:25.33 | 21:32.29 | 6.96 | PP / PMC / PG | fija / mano | seco | croma verde: presupuesto; B-roll de figuras (T367 con croma interno) | A-cámara |
| T372 | 21:32.29 | 21:38.38 | 6.09 | detalle | mano | seco | glitch de bandas verticales, pies caminando, REC (T373-T374 falsos positivos) | B-roll |
| T373 | 21:38.38 | 21:39.05 | 0.67 | detalle | mano | FP (efecto glitch de bandas dentro de la misma toma) | glitch de bandas verticales, pies caminando, REC (T373-T374 falsos positivos) | B-roll |
| T374 | 21:39.05 | 21:39.21 | 0.16 | detalle | mano | FP (efecto glitch de bandas dentro de la misma toma) | glitch de bandas verticales, pies caminando, REC (T373-T374 falsos positivos) | B-roll |
| T375 | 21:39.21 | 22:01.49 | 22.28 | detalle | mano | seco | glitch de bandas verticales, pies caminando, REC (T373-T374 falsos positivos) | B-roll |
| T376 | 22:01.49 | 22:05.66 | 4.17 | PP / detalle | fija | seco | croma verde; inserto de calculadora (5,055) | A-cámara |
| T377 | 22:05.66 | 22:11.79 | 6.13 | PP / detalle | fija | seco | croma verde; inserto de calculadora (5,055) | A-cámara |
| T378 | 22:11.79 | 22:35.48 | 23.69 | PP / detalle | fija | seco | croma verde; inserto de calculadora (5,055) | A-cámara |
| T379 | 22:35.48 | 22:38.27 | 2.79 | PM / detalle | mano | flash blanco | puesto y figuras; T380 con cortes internos ~22:40, 22:41, 22:47, 22:55 | B-roll |
| T380 | 22:38.27 | 23:00.21 | 21.94 | PM / detalle | mano | seco | puesto y figuras; T380 con cortes internos ~22:40, 22:41, 22:47, 22:55 | B-roll |
| T381 | 23:00.21 | 23:02.92 | 2.71 | PM / PMC | mano | seco | Daniel se despide y agradece a la vendedora | acción |
| T382 | 23:02.92 | 23:28.12 | 25.20 | PM / PMC | mano | seco | Daniel se despide y agradece a la vendedora | acción |
| T383 | 23:28.12 | 23:31.74 | 3.62 | PM / PMC | mano | seco | Daniel se despide y agradece a la vendedora | acción |
| T384 | 23:31.74 | 23:33.20 | 1.46 | PM / PMC | mano | seco | Daniel se despide y agradece a la vendedora | acción |
| T385 | 23:33.20 | 23:37.21 | 4.01 | PM / PMC | mano | seco | Daniel se despide y agradece a la vendedora | acción |
| T386 | 23:37.21 | 23:44.67 | 7.46 | PM | caminando | seco | Daniel caminando y explicando | A-cámara |
| T387 | 23:44.67 | 24:05.61 | 20.94 | gráfico completo → PM | fija | seco | tarjeta de reseña 'MIAUW CAKES' 23:44.7-24:03; luego Daniel A-cámara en calle (corte no detectado) | gráfico |
| T388 | 24:05.61 | 24:31.55 | 25.94 | PM / detalle | mano | seco | entrada a Miauw Cakes y vitrina de pasteles, REC; cortes internos | acción |
| T389 | 24:31.55 | 24:49.49 | 17.94 | PM / detalle | mano | seco | entrada a Miauw Cakes y vitrina de pasteles, REC; cortes internos | acción |
| T390 | 24:49.49 | 24:54.33 | 4.84 | PM / detalle | mano | seco | dueña Dani y menú | reacción |
| T391 | 24:54.33 | 25:02.33 | 8.00 | PM / detalle | mano | seco | dueña Dani y menú | reacción |
| T392 | 25:02.33 | 25:10.18 | 7.85 | PM / detalle | mano | flash blanco | dueña Dani y menú | reacción |
| T393 | 25:10.18 | 25:21.73 | 11.55 | PM / detalle | mano | seco | dueña Dani y menú | reacción |
| T394 | 25:21.73 | 25:25.19 | 3.46 | PM / detalle | mano | seco | dueña Dani y menú | reacción |
| T395 | 25:25.19 | 26:14.20 | 49.01 | PM / detalle | mano | seco | dueña platica (49 s); cortes internos ~25:30, 25:32, 25:58, 26:00, 26:02 | reacción |
| T396 | 26:14.20 | 26:32.47 | 18.27 | PP / PM | mano (selfie) | seco | Daniel selfie, menú y dueña (18.3 s); cortes internos ~26:18, 26:19, 26:22, 26:25 | A-cámara |
| T397 | 26:32.47 | 26:35.97 | 3.50 | PM / detalle | mano | seco | dueña y menú; chavos llegan | reacción |
| T398 | 26:35.97 | 26:46.73 | 10.76 | PM / detalle | mano | seco | dueña y menú; chavos llegan | reacción |
| T399 | 26:46.73 | 26:51.03 | 4.30 | PM / detalle | mano | seco | dueña y menú; chavos llegan | reacción |
| T400 | 26:51.03 | 27:01.87 | 10.84 | PM / PMC | mano | seco | chavos prueban pasteles y bebidas; T401 'oye no eres Michael?' | acción |
| T401 | 27:01.87 | 27:11.59 | 9.72 | PM / PMC | mano | seco | chavos prueban pasteles y bebidas; T401 'oye no eres Michael?' | acción |
| T402 | 27:11.59 | 27:15.05 | 3.46 | PM / PMC | mano | seco | chavos prueban pasteles y bebidas; T401 'oye no eres Michael?' | acción |
| T403 | 27:15.05 | 27:22.97 | 7.92 | PM / PMC | mano | seco | chavos prueban pasteles y bebidas; T401 'oye no eres Michael?' | acción |
| T404 | 27:22.97 | 27:32.32 | 9.35 | PM / PMC | mano | seco | chavos prueban pasteles y bebidas; T401 'oye no eres Michael?' | acción |
| T405 | 27:32.32 | 27:38.49 | 6.17 | PM / PMC | mano | seco | chavos prueban pasteles y bebidas; T401 'oye no eres Michael?' | acción |
| T406 | 27:38.49 | 27:42.66 | 4.17 | PM / PMC | mano | seco | chavos prueban pasteles y bebidas; T401 'oye no eres Michael?' | acción |
| T407 | 27:42.66 | 27:46.29 | 3.63 | PM / PMC | mano | seco | chavos prueban pasteles y bebidas; T401 'oye no eres Michael?' | acción |
| T408 | 27:46.29 | 27:50.21 | 3.92 | PM / PMC | mano | seco | chavos prueban pasteles y bebidas; T401 'oye no eres Michael?' | acción |
| T409 | 27:50.21 | 27:58.13 | 7.92 | PM / PMC | mano | seco | chavos prueban pasteles y bebidas; T401 'oye no eres Michael?' | acción |
| T410 | 27:58.13 | 28:03.22 | 5.09 | PM / PMC | mano | seco | chavos prueban pasteles y bebidas; T401 'oye no eres Michael?' | acción |
| T411 | 28:03.22 | 28:22.95 | 19.73 | PM | mano | seco | dueña prepara (19.7 s); cortes internos ~28:09, 28:17, 28:18 | acción |
| T412 | 28:22.95 | 28:31.84 | 8.89 | PM / PMC | mano | seco | Daniel con celular, chavos con bebidas | acción |
| T413 | 28:31.84 | 28:37.55 | 5.71 | PM / PMC | mano | seco | Daniel con celular, chavos con bebidas | acción |
| T414 | 28:37.55 | 28:39.76 | 2.21 | PM / PMC | mano | seco | Daniel regala vasos a la dueña | reacción |
| T415 | 28:39.76 | 28:41.39 | 1.63 | PM / PMC | mano | seco | Daniel regala vasos a la dueña | reacción |
| T416 | 28:41.39 | 28:45.81 | 4.42 | PM / PMC | mano | seco | Daniel regala vasos a la dueña | reacción |
| T417 | 28:45.81 | 28:49.27 | 3.46 | PM / PMC | mano | seco | Daniel regala vasos a la dueña | reacción |
| T418 | 28:49.27 | 28:54.02 | 4.75 | PM / PMC | mano | seco | Daniel regala vasos a la dueña | reacción |
| T419 | 28:54.02 | 28:56.07 | 2.05 | PM / PMC | mano | seco | Daniel regala vasos a la dueña | reacción |
| T420 | 28:56.07 | 28:58.36 | 2.29 | PM / PMC | mano | seco | Daniel regala vasos a la dueña | reacción |
| T421 | 28:58.36 | 28:59.74 | 1.38 | PMC / PP | fija | seco | dueña habla a cámara; Daniel pregunta | reacción |
| T422 | 28:59.74 | 29:01.53 | 1.79 | PMC / PP | fija | seco | dueña habla a cámara; Daniel pregunta | reacción |
| T423 | 29:01.53 | 29:03.49 | 1.96 | PMC / PP | fija | seco | dueña habla a cámara; Daniel pregunta | reacción |
| T424 | 29:03.49 | 29:04.83 | 1.34 | PMC / PP | fija | seco | dueña habla a cámara; Daniel pregunta | reacción |
| T425 | 29:04.83 | 29:09.16 | 4.33 | PMC / PP | fija | seco | dueña habla a cámara; Daniel pregunta | reacción |
| T426 | 29:09.16 | 29:10.92 | 1.76 | PMC / PP | fija | seco | dueña habla a cámara; Daniel pregunta | reacción |
| T427 | 29:10.92 | 29:12.88 | 1.96 | PMC / PP | fija | seco | dueña habla a cámara; Daniel pregunta | reacción |
| T428 | 29:12.88 | 29:17.46 | 4.58 | PMC / PP | fija | seco | dueña habla a cámara; Daniel pregunta | reacción |
| T429 | 29:17.46 | 29:24.60 | 7.14 | PMC / PP | fija | seco | dueña habla a cámara; Daniel pregunta | reacción |
| T430 | 29:24.60 | 29:25.68 | 1.08 | PMC / PP | fija | seco | dueña habla a cámara; Daniel pregunta | reacción |
| T431 | 29:25.68 | 29:31.94 | 6.26 | PMC / PP | fija | seco | dueña habla a cámara; Daniel pregunta | reacción |
| T432 | 29:31.94 | 29:33.90 | 1.96 | PM / PG | mano | seco | Daniel entrega propina a dueña (T438 9.3 s, corte interno ~29:52.4) | acción |
| T433 | 29:33.90 | 29:35.77 | 1.87 | PM / PG | mano | seco | Daniel entrega propina a dueña (T438 9.3 s, corte interno ~29:52.4) | acción |
| T434 | 29:35.77 | 29:37.82 | 2.05 | PM / PG | mano | seco | Daniel entrega propina a dueña (T438 9.3 s, corte interno ~29:52.4) | acción |
| T435 | 29:37.82 | 29:40.40 | 2.58 | PM / PG | mano | seco | Daniel entrega propina a dueña (T438 9.3 s, corte interno ~29:52.4) | acción |
| T436 | 29:40.40 | 29:41.95 | 1.55 | PM / PG | mano | seco | Daniel entrega propina a dueña (T438 9.3 s, corte interno ~29:52.4) | acción |
| T437 | 29:41.95 | 29:44.82 | 2.87 | PM / PG | mano | seco | Daniel entrega propina a dueña (T438 9.3 s, corte interno ~29:52.4) | acción |
| T438 | 29:44.82 | 29:54.13 | 9.31 | PM / PG | mano | seco | Daniel entrega propina a dueña (T438 9.3 s, corte interno ~29:52.4) | acción |
| T439 | 29:54.13 | 30:00.52 | 6.39 | negro | fija | seco | negro final con cola de audio; sin tarjeta ni pantalla final | gráfico |

## Cierre del registro de tomas

**Falsos positivos de `tomas.csv`: 2 identificados** (T373 y T374, de 0,7 s y 0,2 s, en 21:38-21:39: parte del glitch de bandas verticales de la misma toma de pies caminando que sigue en T375). No revisé fotograma a fotograma cada corte; puede haber más FP entre 1:05 y 20:00.

**Cortes reales NO detectados por `tomas.csv` (cortes internos que vi en las hojas):** unos 55-57 como mínimo (lista abajo), por lo que el número de planos reales es >= 439 - 2 + ~55 = **~492** (cota inferior; T439 es negro final, no un plano). Cada corte oculto está dentro de la toma indicada: T5 (4.4, 7.0), T6 (9.9), T16 (27.85), T29 (64.4), T38 (1:40.5), T54 (2:38, 2:43), T134 (6:13, 6:17, 6:18), T152 (7:16, 7:18), T168 (8:14), T177 (8:51, 8:52, 8:53, 8:55, 8:56), T201 (10:11.4), T234 (12:01, 12:02), T279 (15:29, 15:31, 15:32), T317 (17:37, 17:42), T367 (21:12.9), T380 (22:40, 22:41, 22:47, 22:55), T382 (23:12.6), T387 (24:03), T388 (24:09, 24:11, 24:24), T389 (24:34, 24:40, 24:42, 24:44), T395 (25:29.5, 25:32, 25:58, 26:00, 26:02.1 y otro cerca de 26:14), T396 (26:18, 26:19, 26:22, 26:25), T398 (26:37.7), T411 (28:09, 28:17, 28:18), T438 (29:52.4). Varios (1:04.4, 27.85, 7.0, 12:xx) ni siquiera aparecen en `candidatos.csv`: las transiciones con desenfoque/blur del editor no suben el score. Ojo: la 'toma más larga' de 49 s (T395) es un artefacto de detección, no un plano continuo.

**Cambios suaves de `candidatos.csv` que confirmé** (de 590 candidatos; solo reviso los que coinciden con algo visible en las hojas):
| TC | qué es |
|---|---|
| 0:04.55-0:04.59 (0,12) | vidrio roto: transición de texto 'DE QUEBRAR' a Daniel A-cámara |
| 0:09.88 (0,24) | cambio gráfico: croma verde a captura de YouTube (dentro de T6) |
| 0:33.45 (0,27) | zoom digital (punch-in) sobre Daniel en T17 |
| 1:40.73 (0,12) | cambio de menú a dueño (dentro de T38) |
| 2:06.17 (0,15) | entra el logo 3D 'TRAGANDO Y COMIENDO' (cambio gráfico, no hay corte de plano) |
| 2:09.30 (0,16) | hamburguesa 3D gigante cruza la pantalla (wipe) |
| 16:12.55-16:13.35 (~0,12) | sale la tarjeta de reseña 'ALFEÑIQUES' (desenfoque) hacia el croma |
| 23:12.60 (0,28) | corte de la señora al croma verde (dentro de T382) |
| 25:29.53 (0,17); 25:58.35 (0,18); 26:02.06 (0,21) | cortes de insertos de pastel/menú dentro de T395 |
| 29:52.29-29:52.46 (0,13) | whip pan al hombre en la calle (dentro de T438) |

El resto de candidatos (alrededor de 575) no los comprobé uno por uno: [NO REVISADO a nivel de candidato].

**Conteo de 'flash blanco' (heurística de luma): 66 tomas.** Primer tramo (gancho, T2-T9) casi todo con flash.

## graficos

# Gráficos y texto en pantalla - 01_gkzCMS9UX9o

Precisión: gancho (0-30 s) ±0,25 s; resto ±1 s, salvo las filas marcadas ±0,1 s (fotogramas extra en `evidencia/01_gkzCMS9UX9o/extra/`). Las palabras sincronizadas salen de `audio/voz.json` (Whisper); golpes de `audio/golpes.tsv`; cortes de `tomas.csv`. Si no hay palabra cercana lo digo.

| entra | sale | dur | precisión | qué es | texto literal | posición | tamaño rel. | tipografía/rasgos | color | contorno/sombra | animación entrada/salida | sincronía (entrada) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0:00.25 | 0:00.80 | 0.6 s | ±0,25 s | marco tipo cámara REC | CAM 01 - PLATFORM A / REC / contador de tiempo | esquinas (marco fino) y arriba derecha | marco ocupa todo el cuadro | monoespaciada fina, mayúsculas | blanco | sin contorno; aberración cromática leve | aparece de golpe; se repite sobre B-roll (ver tabla de recurrencias) | palabra 'este' (0:00.22); golpe 0:00.40 (+112.0 LU); corte T1 (0:00.00) |
| 0:00.80 | 0:01.50 | 0.7 s | ±0,25 s | sticker 3D torta/hamburguesa | (sin texto) | centro | ~25% del alto | ícono 3D brillante | dorado/rojo | brillo/glow rojo | pop con flash blanco; sale con cambio de plano | palabra 'vamos' (0:00.72); corte T2 (0:00.79) |
| 0:01.50 | 0:02.15 | 0.6 s | ±0,25 s | sticker 3D pastel de cumpleaños | (sin texto) | centro | ~35% del alto | ícono 3D | rosa/morado | glow morado | pop con flash blanco | palabra 'a' (0:01.52); corte T3 (0:01.46) |
| 0:02.15 | 0:02.85 | 0.7 s | ±0,25 s | sticker 3D calavera de azúcar | (sin texto) | centro | ~40% del alto | ícono 3D | rosa/naranja/blanco | glow magenta | pop con flash blanco; se disuelve en pixelado rosa | palabra 'están' (0:02.22); corte T4 (0:02.13) |
| 0:02.45 | 0:03.00 | 0.5 s | ±0,1 s | palabras gigantes 3D 'A PUNTO' | A PUNTO | centro | ~45% del ancho | sans gruesa redondeada 3D con bisel | blanco/gris | sombra suave | se revela detrás de la calavera; pixelado en el fondo | palabra 'a' (0:02.44) |
| 0:03.00 | 0:04.40 | 1.4 s | ±0,1 s | palabras gigantes 3D 'DE' y 'QUEBRAR' (DE en B/N 3.0-3.3; flash 3.3-3.4; QUEBRAR entra 3.5) | DE QUEBRAR | centro | ~80% del ancho | sans gruesa redondeada 3D, bisel y brillo | DE blanco; QUEBRAR rojo | sombra/glow rojo | DE en B/N (3.0) y QUEBRAR entra con flash blanco (3.40) con temblor | palabra 'quebrar' (0:03.08) |
| 0:03.50 | 0:04.30 | 0.8 s | ±0,1 s | billetes cayendo + grietas | (sin texto) | todo el cuadro | pantalla completa | ilustración | rojo | - | billetes en caída; grietas aparecen sobre el texto | sin palabra a menos de 0.4 s (cercana 'quebrar' 0:03.08); corte T5 (0:03.29) |
| 0:03.40 | 0:04.80 | 1.4 s | ±0,1 s | vidrio roto/fragmentos (grietas desde 3.4, esquirlas en primer plano 4.0-4.8) | (sin texto) | todo el cuadro | pantalla completa | ilustración | blanco translúcido | - | se rompe y deja ver a Daniel (4.5); fragmentos caen hasta ~5.0 | palabra 'quebrar' (0:03.08); corte T5 (0:03.29) |
| 0:04.40 | 0:06.90 | 2.5 s | ±0,25 s | fondo con collage de capturas de Instagram (detrás de Daniel) | (capturas de publicaciones y perfil) | fondo completo | pantalla completa | capturas UI IG | colores naturales | desenfoque y aberración | Daniel recortado por delante; ver roto.md | palabra 'es' (0:04.62) |
| 0:06.00 | 0:07.10 | 1.1 s | ±0,25 s | capturas de perfil de Instagram: 'Siguiendo', avatares | jdaniel... / Siguiendo / 9 publicaciones | izquierda y centro | avatares ~12% del ancho | UI Instagram | blanco/gris | - | avatares aparecen en secuencia | palabra 'me' (0:06.06) |
| 0:06.90 | 0:07.30 | 0.4 s | ±0,25 s | transición círculo/iris blanco | (sin texto) | centro | crece a pantalla completa | forma geométrica | blanco | - | wipe circular hacia el mapa | palabra 'negocios' (0:06.80) |
| 0:07.25 | 0:08.55 | 1.3 s | ±0,25 s | mapa con tarjetas de negocios (lista tipo glitch) | NUEVA DEPORTIVA / LA ÚNICA / MIAUW CAKES (legibles a medias, texto con glitch) | centro-izquierda, apiladas en vertical | tarjetas ~55% del ancho | neón/pixel con glitch RGB | rojo, cian, magenta sobre mapa claro | glow | las tarjetas entran apiladas con desenfoque; salida con zoom y desenfoque (8.5) | palabra 'que' (0:07.32) |
| 0:09.95 | 0:12.50 | 2.6 s | ±0,25 s | captura de YouTube con Daniel disfrazado de cocinero | Tragando y comiendo con JDaniel | centro, con barra lateral de recomendados | pantalla completa | UI YouTube | naranja/oscuro | viñeta con halo cálido | entra con zoom; viñeta | palabra 'fingiendo' (0:09.62) |
| 0:14.00 | 0:15.60 | 1.6 s | ±0,25 s | censura por pixelado de rostros en puesto | (sin texto) | centro | mosaicos ~10% del ancho | mosaico | - | - | mosaicos siguen a las caras | palabra 'muchísimos' (0:14.12); corte T8 (0:14.01) |
| 0:15.60 | 0:17.00 | 1.4 s | ±0,1 s | contador de dinero $100 → $8,869 | $100, $666, $1514, $2080, $2646, $3494, $4060, $4909, $5474, $6040, $6889, $7454, $8020, $8869 | centro | ~70% del ancho | sans pixel/arcade gruesa, 3D | verde neón | contorno verde claro + glow | el número crece y cuenta hacia arriba, zoom in | palabra 'Y' (0:15.52); corte T9 (0:15.56) |
| 0:17.00 | 0:18.75 | 1.8 s | ±0,1 s | contador final $10,000 con billetes volando | $10,000 | centro | ~85% del ancho | sans pixel/arcade gruesa, 3D | verde neón con blanco interior | glow verde fuerte | estalla con flash y blur en 17.0 y luego se estabiliza; billetes verdes en partículas | palabra 'a' (0:17.10); corte T10 (0:17.02) |
| 0:18.77 | 0:20.95 | 2.2 s | ±0,25 s | efecto B/N + marco REC | CAM 01 - PLATFORM A | marco completo | pantalla completa | monoespaciada | blanco | - | desaturado a B/N; temblor al inicio | palabra 'Para' (0:18.78); corte T11 (0:18.77) |
| 0:22.25 | 0:24.00 | 1.8 s | ±0,25 s | flecha amarilla animada | (sin texto) | arriba centro, apunta al local | ~15% del alto | flecha curva trazada a mano | amarillo | brillo suave | se traza con rebote y luego rebota 3 veces | palabra 'negocio' (0:22.34); corte T13 (0:22.11) |
| 0:22.00 | 0:24.05 | 2.1 s | ±0,25 s | censura por pixelado de la fachada | (sin texto) | centro | franja ~60% del ancho | mosaico | - | - | oculta la identidad del negocio | palabra 'un' (0:22.08); corte T13 (0:22.11) |
| 0:24.07 | 0:25.65 | 1.6 s | ±0,25 s | censura por pixelado en pantalla de calculadora | (sin texto) | arriba de la pantalla | mosaico pequeño | mosaico | - | - | oculta los dígitos | palabra 'Ya' (0:24.06); corte T14 (0:24.07) |
| 0:51.20 | 0:53.00 | 1.8 s | ±1 s | rótulo 'DUEÑO' con flecha roja curva | DUEÑO | centro-derecha | ~15% del ancho | sans gruesa redondeada, mayúsculas | blanco; flecha roja | contorno negro | flecha se traza y aparece el texto | palabra 'cómo' (0:51.12); corte T27 (0:51.09) |
| 0:56.75 | 1:04.25 | 7.5 s | ±0,1 s | tarjeta de reseña ANÓNIMA 1: LA NUEVA DEPORTIVA | Usuario: ANÓNIMO / LA NUEVA DEPORTIVA / Mis tíos son personas trabajadoras y hasta hace unos pocos meses tuvieron que abandonar el local que rentaban, ya que las ventas eran muy bajas. / 3 de 5 estrellas | centro | texto ~80% del ancho | título sans gruesa; cuerpo sans regular | blanco; palabras clave en amarillo (abandonar, local, ventas eran muy bajas); ANÓNIMO en rojo; estrellas amarillas | sombra suave, glow en estrellas | texto se arma con letras que giran/dispersan (56.75-57.2); estrellas se llenan 1-3; sale con desenfoque y zoom (64.0-64.3) | palabra 'Mis' (0:56.66); corte T29 (0:56.89) |
| 2:05.90 | 2:09.30 | 3.4 s | ±0,1 s | logo 3D 'TRAGANDO Y COMIENDO' + emojis hamburguesa 3D | TRAGANDO Y COMIENDO | centro | ~75% del ancho | sans gruesa redondeada 3D, bisel | TRAGANDO amarillo-naranja; COMIENDO rojo; Y blanca | contorno blanco y glow rojo | TRAGANDO cae en 126.0; COMIENDO en 126.25; hamburguesas flotan y una gigante cruza (129.0) como transición | palabra 'aquí' (2:06.10); corte T45 (2:06.13) |
| 2:07.50 | 2:09.00 | 1.5 s | ±0,1 s | sticker cara de Daniel | (sin texto) | centro-izquierda sobre el logo | ~25% del alto | foto recortada | color natural | borde fino blanco | pop con zoom; sale hacia la derecha | palabra 'con' (2:07.66) |
| 9:57.00 | 10:11.40 | 14.4 s | ±0,1 s | tarjeta de reseña ANÓNIMA 2: LA UNICA | Usuario: ANÓNIMO / LA UNICA / ¿Qué onda, hermano? Oye, hay un negocio que se llama Aguas La Única... casi no veo gente comprando. Se nota que le echan muchas ganas. / 3 de 5 estrellas | centro | texto ~80% del ancho | igual a tarjeta 1 | blanco; amarillo en 'casi no veo gente comprando' y 'Se nota que le echan muchas ganas' | sombra suave | texto se arma con letras (596.9-597.4); sale con desenfoque (611.1-611.4) | sin palabra a menos de 0.4 s (cercana '¡Uy!' 9:52.62); corte T201 (9:57.14) |
| 15:59.90 | 16:13.30 | 13.4 s | ±1 s | tarjeta de reseña ANÓNIMA 3: ALFEÑIQUES | Usuario: ANÓNIMO / ALFEÑIQUES / Hola, Daniel, quería recomendarte a una señora que vende alfeñiques en el centro... Además, que están a muy buen precio. / 3 de 5 estrellas | centro | texto ~75% del ancho | igual a tarjeta 1 | blanco; amarillo en frases clave | sombra suave | texto se arma con letras; estrellas se llenan una a una (960-963) | palabra 'Daniel,' (15:59.88); corte T285 (15:59.71) |
| 23:44.70 | 24:02.90 | 18.2 s | ±1 s | tarjeta de reseña ANÓNIMA 4: MIAUW CAKES | Usuario: ANÓNIMO / MIAUW CAKES / Hola, Dani. Quería recomendarte una cafetería que se llama Meow Cakes... Se nota que le ponen mucho amor a todo. Ojalá pudieras visitarla. / 3 de 5 estrellas | centro | texto ~85% del ancho | igual a tarjeta 1 | blanco; amarillo en frases clave | sombra suave | texto se arma con letras (1424.7-1425.3); sale en ~1443 | palabra 'Hola' (23:44.62); corte T387 (23:44.67) |
| 18:48.38 | 18:50.25 | 1.9 s | ±0,1 s | rótulo '*BOLSA NORMAL*' | *BOLSA NORMAL* | arriba centro | ~22% del ancho | sans gruesa, mayúsculas con asteriscos | amarillo | contorno negro grueso | aparece sin animación visible; sustituye al subtítulo | palabra 'y' (18:48.26); corte T335 (18:48.38) |
| 18:50.50 | 18:53.25 | 2.8 s | ±0,1 s | rótulo '*BOLSA GRANDE*' | *BOLSA GRANDE* | arriba centro | ~22% del ancho | igual | amarillo | contorno negro grueso | cambia de NORMAL a GRANDE en 1130.5 (coincide con 'bolsas muy grandes', 1130.18-1131.14) | palabra 'muy' (18:50.66); corte T336 (18:50.63) |
| 19:38.80 | 19:44.80 | 6.0 s | ±1 s | nota en pantalla '*AQUI LOS NIÑOS LLAMARON A SUS AMIGOS Y CADA VES PEDIAN MAS Y MAS*' | *AQUI LOS NIÑOS LLAMARON A SUS AMIGOS Y CADA VES PEDIAN MAS Y MAS* | centro | texto ~45% del ancho, 3 líneas | sans gruesa, mayúsculas | amarillo | contorno negro grueso | aparece de golpe sobre clip REC; sin subtítulo blanco simultáneo | palabra 'Escúchame,' (19:38.72); corte T348 (19:38.80) |

## Subtítulos (estilo descrito una sola vez)
- Fuente: sans redondeada gruesa (tipo Baloo/Fredoka), minúsculas con mayúscula inicial en nombres propios.
- Color y contorno: relleno blanco con contorno negro fino y sombra suave; en otros momentos relleno amarillo con el mismo contorno negro.
- Posición: centrado, parte baja (≈ 88-92 % del alto). Tamaño ≈ 4-5 % del alto.
- Bloques de 2-5 palabras (≈ 0,5-1,5 s por bloque), cambio seco sin animación aparente de entrada/salida; sin palabras resaltadas dentro de un bloque.
- Regla de color observada: **blanco = Daniel** (narración, croma verde y sus intervenciones en sitio) y **amarillo = otras personas** (dueños, clientes, empleados, Uriel, dueña de Miauw Cakes). Se ve desde 1:57 ('tenemos poco' en amarillo = dueño) y se mantiene hasta el final; no verifiqué cada bloque, así que puede haber excepciones.
- Cambios de estilo / desapariciones:
  - 0:00-1:56: todo en blanco (Daniel y primeros planos).
  - 1:57 en adelante: aparece el amarillo para terceros.
  - 0:51-0:53 el subtítulo convive con el rótulo 'DUEÑO'.
  - 0:56.7-1:04.3, 9:57-10:11.4, 15:59.9-16:12.5, 23:44.7-24:02.9: sin subtítulo mientras está la tarjeta de reseña (el texto de la tarjeta es lo que se lee).
  - 18:48.4-18:53.3: sin subtítulo mientras están los rótulos '*BOLSA NORMAL*'/'*BOLSA GRANDE*'.
  - 19:38.8-19:44.8: sin subtítulo mientras está la nota '*AQUI LOS NIÑOS...*'.
  - Censura de groserías con asteriscos: 4:22 'hijo de ***', 5:46 'a ella a *****'.
  - 2:06.0-2:09.3 el subtítulo sigue visible por encima del logo 3D (se ve en la hoja extra).
  - Palabras resaltadas en color dentro de un mismo bloque: no observé; el color es por bloque/hablante.
- No revisé el estilo bloque por bloque: el patrón sale de las 30 hojas por minuto (1 fotograma por segundo).

## Marco REC "CAM 01 - PLATFORM A" (recurrente, ±1 s)
Marco fino con REC y contador, esquina superior derecha, aberración cromática leve al inicio de cada aparición; se pone sobre metraje de mano (B-roll) y funciona como filtro "cámara de seguridad". Apariciones vistas:
- 0:00.25-0:00.8: gancho
- 0:18.8-0:21.0: T11 con efecto B/N
- 0:38-0:50: puesto de carpa rosa
- 1:17.7-1:30: caminata al puesto y selfie
- 7:46-7:53: chavos con tortas
- 9:50-9:54: clip de archivo con mimo
- 10:19-10:27 y 10:39-10:42: llegada a La Única
- 11:35-11:50: fila de chavos
- 16:16-16:32: dulces
- 18:48-18:54 y 19:39-19:45: con rótulos amarillos
- 21:32-22:00: con bandas verticales (glitch)
- 24:06-25:02: Miauw Cakes

## Otros efectos visuales y de color (±1 s)
| entra | sale | qué es | notas |
|---|---|---|---|
| 0:18.8 | 0:21.0 | B/N + REC | desaturación global con temblor |
| 2:56 | 2:57 | B/N puntual | flash de B/N sobre dueño |
| 6:06 | 6:09 | B/N + glitch | chavo del gorro, corte con flash |
| 6:30 | 6:32 | B/N + glitch | idem |
| 9:47 | 9:49 | B/N | jarras del puesto La Única |
| 20:32 | 20:35 | B/N + glitch | chavo Jonathan |
| 21:32 | 22:00 | bandas verticales desplazadas con REC | plano de pies; ~28 s de glitch continuo |
| 22:06 | 22:11 | pantalla de calculadora con 5,055 y ventana interior | cifra visible; sin texto superpuesto |

## Censura por pixelado (mosaico), ±1 s
0:14.0-0:15.6 (puesto), 0:22.0-0:24.05 (fachada), 0:24.07-0:25.65 (calculadora), 15:54-15:58 (puesto), 16:28-16:29 (vendedora), 16:53-17:12 (niño con sandía), 17:23-17:45 (niños), 17:46-17:54 (vendedora), 18:12-18:27, 18:42-18:54, 19:26-19:34, 19:47-19:50, 20:07-20:12, 22:40-22:47 (vendedora), 22:55-23:11, 23:28-23:36. Lista no exhaustiva: hay apariciones breves de mosaico que no inventarié.

## No encontrados
No vi tarjeta de suscripción, botón de 'suscríbete', pantalla final con videos recomendados ni lower-thirds con nombres de personas (solo el rótulo 'DUEÑO' a 0:51-0:53). El final (29:54-30:00) es negro sin texto.

## Tramos no revisados al detalle
Cartela/animaciones que duren menos de 1 s y no coincidan con un fotograma a 1 fps pueden faltar entre 1:05 y 29:50 (las hojas por minuto son 1 fotograma por segundo). Revisé con 4-10 fps solo: 0:00-0:30, 0:55-1:05, 2:05-2:10, 9:56-10:12 y 18:46-18:54.

## roto

# Rotoscopía, máscaras y recortes - 01_gkzCMS9UX9o

Precisión: gancho ±0,25 s (las filas con cristal/logo/tarjetas ±0,1 s con fotogramas extra de `evidencia/01_gkzCMS9UX9o/extra/`); resto ±1 s. Revisadas todas las hojas `tomas_*`, `min_*` y `gancho_*`. No hay máscaras en el resto de tramos que no estén listadas; donde una máscara puede estar escondida en un fotograma que no pude distinguir lo digo.

| entra | sale | dur | qué se recorta | delante | detrás | cómo entra/sale | observado vs inferido |
|---|---|---|---|---|---|---|---|
| 0:04.4 | 0:06.9 | ~2,5 s | Daniel (hombro a cabeza, gorra al revés) | Daniel, con esquirlas de vidrio en primer plano hasta 0:04.8 | collage desenfocado de capturas de Instagram (publicaciones con otras personas) | entra al romperse el vidrio (0:04.4 flash); sale con círculo blanco (0:06.9) | OBSERVADO: borde de Daniel limpio contra el collage, fondo sin croma verde. INFERIDO: grabado en fondo verde (se ve el mismo plano de Daniel con fondo verde en 0:08.6) y sustituido por el collage con key |
| 0:03.5 | 0:04.4 | ~0,9 s | palabras 'DE QUEBRAR' 3D | billetes cayendo y grietas | fachada de arcos pixelada y desaturada | flash blanco (0:03.3-0:03.4) | OBSERVADO: texto delante, billetes/grietas capas distintas con distinto desenfoque. INFERIDO: composición con capas 2.5D de motion graphics, sin recorte de personas |
| 0:00.8 | 0:03.0 | ~2,2 s | stickers 3D (torta, pastel, calavera) | sticker con glow y flash blanco | fachada de local distinta en cada uno | pop con flash | OBSERVADO: sticker con halo luminoso, sin contorno blanco duro. INFERIDO: ícono 3D generado/renderizado y compuesto, no recorte de foto |
| 0:09.95 | 0:12.5 | ~2,5 s | Daniel disfrazado de cocinero dentro de una captura de YouTube | captura con viñeta cálida | (la captura es la capa completa) | entra con zoom | OBSERVADO: no hay recorte de persona; es captura de pantalla de una página de YouTube con halo. INFERIDO: recorte de pantalla/zoom, no rotoscopía |
| 0:08.6 | 0:09.9 | ~1,3 s | Daniel sobre fondo verde sin sustituir | Daniel | fondo verde lleno | corte seco | OBSERVADO: croma verde se deja a la vista (estilo, no máscara) |
| 0:14.0 | 0:15.6 | ~1,6 s | rostros de personas en puesto | mosaico (pixelado) sobre cada cara | puesto de dulces | presente todo el plano | OBSERVADO: mosaicos rectangulares que siguen las caras (cambian de posición entre 0:14.4 y 0:15.2). INFERIDO: máscaras con seguimiento (tracking) |
| 0:22.0 | 0:24.05 | ~2 s | franja de la fachada del negocio | mosaico + flecha amarilla | fachada con arcos | todo el plano | OBSERVADO: banda horizontal pixelada sobre el local, el resto nítido. INFERIDO: máscara rectangular desenfocada/pixelada fija |
| 0:24.07 | 0:25.65 | ~1,6 s | dígitos de la calculadora | mosaico pequeño | pantalla de la calculadora | todo el plano | OBSERVADO: bloque pixelado sobre la parte superior de la pantalla |
| 0:15.6 | 0:18.75 | ~3,1 s | contador de dinero | contador (letras 3D) sobre el chavo con playera LIFT LOCAL | metraje con billetes volando y glow | números cuentan hacia arriba; flash a 0:17.0 | OBSERVADO: texto delante de personas, sin recorte de los chavos por delante del número. INFERIDO: capa de texto simple |
| 0:07.25 | 0:08.55 | ~1,3 s | tarjetas de negocios apiladas | tarjetas con glitch | mapa claro | wipe circular blanco 0:06.9-0:07.3; sale con zoom/desenfoque | OBSERVADO: tarjetas con aberración cromática; fondo mapa sin personas |
| 0:56.75 | 1:04.25 | ~7,5 s | B-roll de empleadas (reflejo/desenfoque) como fondo de la tarjeta | tarjeta de reseña (título, texto, estrellas) | B-roll desenfocado y oscurecido | letras se arman y estrellas se llenan; sale con desenfoque 1:04.0-1:04.3 | OBSERVADO: fondo con desenfoque fuerte y viñeta. INFERIDO: desenfoque global, no selectivo; mismo tratamiento en las tarjetas de 9:57, 15:59.9 y 23:44.7 |
| 2:06.0 | 2:09.3 | ~3,3 s | cara de Daniel (sin cuello, borde recortado) | cara (sticker) con pop y escala | logo 'TRAGANDO Y COMIENDO' y metraje del dueño | entra 2:07.5 con zoom; sale 2:09.0 | OBSERVADO: cabeza recortada con borde definido, flota delante del texto 3D, las hamburguesas 3D pasan delante de ella. INFERIDO: recorte (rotoscopía/IA de foto o fotograma) de Daniel y capa propia |
| 2:06.0 | 2:09.3 | ~3,3 s | hamburguesas 3D y texto | texto 3D delante de dueño | metraje del dueño cocinando (reencuadrado) | una hamburguesa gigante cruza y limpia la pantalla (2:09.0-2:09.3) | OBSERVADO: la hamburguesa enorme sirve de transición/wipe; INFERIDO: wipe por objeto con alfa |
| 0:51.2 | 0:53.0 | ~1,8 s | rótulo 'DUEÑO' | texto + flecha roja | dueño en plano medio | flecha se traza | OBSERVADO: sin recorte; texto flota sobre el plano |
| 0:18.77 | 0:20.95 | ~2,2 s | todo el plano | B/N con marco REC | - | inicio con temblor | OBSERVADO: desaturación global (no selectiva) |
| 1:34 | 1:39 | ~5 s | menú impreso en primer plano | menú | fondo desenfocado | cambia el plano | OBSERVADO: desenfoque por profundidad de campo natural de cámara; no máscara |
| 6:06-6:09, 6:30-6:32, 9:47-9:49, 20:32-20:35 | | ~2-3 s cada | cara y plano de una persona | B/N con destello | - | corte con flash | OBSERVADO: efectos de desaturación global para énfasis; no hay segmentación de fondo |
| 15:54 | 15:58 | ~4 s | puesto de dulces con persona pixelada | mosaicos | puesto | todo el plano | OBSERVADO: mosaico pequeño que sigue una cabeza |
| 16:28-16:29, 16:53-17:12, 17:23-17:45, 18:12-18:27, 18:42-18:54, 19:26-19:34, 19:47-19:50, 20:07-20:12, 22:40-22:47, 22:55-23:11, 23:28-23:36 | | variable | rostros de niños, vendedora y chavos | mosaico/pixelado sobre caras | escena | todo el plano | OBSERVADO: censura por mosaico en rostros de menores y vendedoras (±1 s; la lista de TC es aproximada, hay más apariciones breves no inventariadas). INFERIDO: máscaras con seguimiento |
| 21:32 | 22:00 | ~28 s | plano de pies/cuerpo del vendedor | imagen en 4 bandas verticales desplazadas con marco REC | - | glitch continuo de bandas | OBSERVADO: la imagen se parte en franjas verticales con desplazamiento durante ~28 s; no es máscara de objeto |
| 22:06 | 22:11 | ~5 s | pantalla de calculadora (5,055) | celular | fondo borroso con recuadro de paisaje dentro de la pantalla | corte | OBSERVADO: parece haber una ventana de otra imagen dentro de la pantalla; no pude confirmar si es reflejo o una máscara |

No hay pantallas divididas clásicas, personas recortadas por delante de texto gigante, stickers con contorno blanco ni congelados con recorte en lo que pude ver. Fotogramas no abiertos individualmente a mayor resolución: todo el cuerpo del video salvo los tramos con extra; la ausencia de máscaras no se puede descartar al 100 % entre 1:05-9:30 y 11:00-15:30 [NO REVISADO a resolución completa; solo mosaico 1 fps].

## sonido

# Sonido - 01_gkzCMS9UX9o

No se escuchó el audio. Todo lo de abajo viene de medición (`loudness.tsv`, `golpes.tsv`, `silencios.txt`, espectrogramas) o de la transcripción Whisper. Marcas: [INDIRECTO] = inferido solo de nivel/espectro; [TEXTO] = viene de la transcripción.

## Resumen de sonoridad
- Integrada: -12,7 LUFS; rango de sonoridad (LRA): 9,6 LU; pico: +3,2 dBFS (por encima de 0 dBFS: posible recorte/clipping en algún golpe) (`loudness_resumen.txt`).
- Nivel momentáneo medio por minuto (LUFS, `loudness.tsv`): min 0 -13,9; 1 -12,7; 2 -15,0; 3 -15,4; 4 -14,3; 5 -15,8; 6 -15,0; 7 -14,7; 8 -15,6; 9 -13,5; 10 -13,7; 11 -14,1; 12 -13,6; 13 -12,8; 14 -13,7; 15 -12,4 (más fuerte); 16 -17,8; 17 -19,0; 18 -17,5; 19 -18,0; 20 -14,6; 21 -17,9; 22 -15,7; 23 -15,8; 24 -17,2; 25 -17,5; 26 -19,4 (más suave); 27 -17,5; 28 -13,0; 29 -14,8. Los minutos 16-19 y 24-27 son ~4-5 LU más bajos que 0-15 [INDIRECTO: puede deberse a otro nivel de grabación en alfeñiques y Miauw Cakes más que a una decisión de mezcla].
- `silencios.txt` está vacío: no hay silencio detectado >=0,4 s fuera del inicio y el final. Las pausas más largas son micro-silencios de 0,4-0,8 s en nivel momentáneo (ver tabla).
- El audio empieza con ~0,3 s de silencio digital (-120 LUFS) y el primer golpe de 0:00,4 es la entrada del sonido. El audio termina en 29:54,3 con una bajada a ~-21/-25 LUFS que se apaga hasta ~-37 LUFS en 30:00 (cola de ~6 s sobre negro).
- Música: la transcripción no contiene etiquetas tipo '(música)' (0 coincidencias). Los espectrogramas (espectro_00, 03, 05 revisados; 01, 02, 04, 06 no abiertos) muestran energía continua en 20-300 Hz durante casi todo el video, con bandas más densas en los primeros ~36 s, pero sin ritmo regular legible: [INDIRECTO] no puedo afirmar que haya pista musical continua; el nivel baja a -28/-39 LUFS en pausas de habla, lo que apunta a que no hay cama musical fuerte sostenida, o que está muy baja.

## Voz en off vs voz directa
| TC | tipo | evidencia | qué pasa en imagen / diálogo |
|---|---|---|---|
| 0:08.6-0:10.0 | voz directa a cámara sobre croma | [TEXTO]+imagen | 'para que llegue yo / fingiendo ser un youtuber' |
| 0:20.98-0:22.1; 16:13.4-16:19.2; 20:54.2-20:58.7; 21:04.5-21:08.2; 21:25.3-21:32.3; 22:01.5-22:05.7; 22:11.8-22:35.5; 23:12.7-23:28.1 | comentario a cámara de Daniel grabado aparte sobre croma verde (tono de voz tipo narración retrospectiva) | imagen (fondo verde) + [TEXTO] | cuenta lo ocurrido ('tal vez unos 1500 pesos', 'error de dedo'); alterna con el metraje del recorrido [INDIRECTO sobre cuándo se grabó] |
| resto | voz directa en sitio (micrófono de solapa en Daniel, sonido ambiente de calle en B-roll de mano) | imagen (micrófono visible en camisa) | diálogos con dueños y clientes |

## Eventos
| TC | tipo | evidencia | qué pasa en imagen / diálogo |
|---|---|---|---|
| 0:00.3-0:00.4 | entrada del audio | `golpes.tsv` +112 LU a 0:00,4; antes -120 LUFS | T1: Daniel dice 'En este video'; marco REC |
| 0:00.8-4.4 | golpes/SFX por sticker y texto (3D torta, pastel, calavera, 'A PUNTO DE QUEBRAR') [INDIRECTO] | solo hay golpe medido en 0:00,4 y 0:04,7; entre ambos el nivel oscila -8,7 a -17,7 LUFS (muy variable, compatible con efectos cortos) | cortes T2-T5 con flash blanco |
| 0:04.7 | golpe/impacto (+9,1 LU, -8,6 LUFS) | `golpes.tsv` | corte a Daniel A-cámara tras el cristal roto (4.4-4.5); coincide con 'es' (4,62) |
| 0:24.4 | golpe (+9,6 LU) | `golpes.tsv` | calculadora (T14), voz dice 'verán' 24,40 |
| 0:32.0 | golpe (+9,2 LU) | `golpes.tsv` | Daniel A-cámara en T16 |
| 0:35.2-0:35.8 y 0:36.5-0:37.0 | pausa casi muda de ~0,6 y ~0,5 s (-34 y -39 LUFS), seguida de golpes de nivel a 35,8 (+13,0 LU) y 37,0 (+13,5 LU) | `loudness.tsv`+`golpes.tsv` | [TEXTO] 'no llegó nadie. No hay absolutamente nadie'; pausa dramática dentro de T17 (sin corte) |
| 0:57.2 | golpe (+9,6 LU) | `golpes.tsv` | entra la tarjeta de reseña 'LA NUEVA DEPORTIVA' (0:56.9, T29); la voz lee la reseña ('Mis tíos...' 56,66) |
| 2:06.0-2:09.3 | efecto de sonido del logo 'TRAGANDO Y COMIENDO' y hamburguesa gigante [INDIRECTO] | no hay golpe medido a 2:06; nivel momentáneo sin cambio claro | logo 3D 2:06.0-2:09.3 sobre la voz 'aquí en Tragando y comiendo con JDaniel' |
| 2:30.60 | golpe/impacto (+11.1 LU, -13.3 LUFS) | `golpes.tsv` | T51; voz: 'día en tu vida ¿Sí? Sí' |
| 2:56.40 | golpe/impacto (+14.5 LU, -13.6 LUFS) | `golpes.tsv` | T57; voz: 'no Ah, ok, ok' |
| 3:13.00 | golpe/impacto (+8.7 LU, -8.5 LUFS) coincide con corte T64 | `golpes.tsv` | T64; voz: '' |
| 4:02.30 | golpe/impacto (+8.3 LU, -13.5 LUFS) coincide con corte T78 | `golpes.tsv` | T77; voz: 'Ese güey es bien famoso' |
| 4:08.10 | golpe/impacto (+12.3 LU, -11.5 LUFS) | `golpes.tsv` | T79; voz: 'Qué sorpresa, amigo' |
| 4:11.30 | golpe/impacto (+12.6 LU, -13.1 LUFS) | `golpes.tsv` | T81; voz: 'Está' |
| 4:21.10 | golpe/impacto (+12.2 LU, -13.7 LUFS) | `golpes.tsv` | T84; voz: '¡Ay, YouTube!' |
| 4:58.00 | golpe/impacto (+8.6 LU, -12.2 LUFS) coincide con corte T103 | `golpes.tsv` | T102; voz: 'Primera vez Que bueno' |
| 5:14.50 | golpe/impacto (+11.1 LU, -12.9 LUFS) | `golpes.tsv` | T111; voz: 'Todo vale la pena Con el dinero' |
| 5:25.90 | golpe/impacto (+14.6 LU, -16.4 LUFS) | `golpes.tsv` | T116; voz: 'un abrazo Déjame un abrazo Claro que sí' |
| 5:57.50 | golpe/impacto (+11.0 LU, -17.1 LUFS) | `golpes.tsv` | T127; voz: 'No' |
| 6:48.90 | golpe/impacto (+11.2 LU, -13.6 LUFS) | `golpes.tsv` | T145; voz: '¡Ah! Qué sabroso' |
| 6:50.70 | golpe/impacto (+12.3 LU, -13.5 LUFS) | `golpes.tsv` | T146; voz: 'Otro youtuber ¿Y' |
| 9:00.80 | golpe/impacto (+11.1 LU, -12.0 LUFS) | `golpes.tsv` | T177; voz: '¡La, la, la!' |
| 9:39.70 | golpe/impacto (+13.2 LU, -11.7 LUFS) coincide con corte T194 | `golpes.tsv` | T193; voz: '' |
| 10:53.30 | golpe/impacto (+11.6 LU, -13.5 LUFS) coincide con corte T211 | `golpes.tsv` | T211; voz: '' |
| 12:33.00 | golpe/impacto (+8.6 LU, -8.6 LUFS) coincide con corte T242 | `golpes.tsv` | T241; voz: 'que no había tantos clientes' |
| 13:26.40 | golpe/impacto (+11.0 LU, -13.5 LUFS) | `golpes.tsv` | T258; voz: '' |
| 14:21.20 | golpe/impacto (+11.1 LU, -10.0 LUFS) | `golpes.tsv` | T268; voz: '¡Ay, ese güey está grabando!' |
| 16:54.90 | golpe/impacto (+12.6 LU, -14.4 LUFS) | `golpes.tsv` | T301; voz: '¿Qué tal está?' |
| 17:01.00 | golpe/impacto (+9.2 LU, -14.4 LUFS) coincide con corte T303 | `golpes.tsv` | T302; voz: '¿Cuánto está la sandía' |
| 17:10.20 | golpe/impacto (+11.0 LU, -11.0 LUFS) | `golpes.tsv` | T304; voz: '¡Ah!' |
| 17:52.70 | golpe/impacto (+11.1 LU, -15.1 LUFS) | `golpes.tsv` | T319; voz: '' |
| 18:11.00 | golpe/impacto (+13.3 LU, -17.9 LUFS) | `golpes.tsv` | T323; voz: 'Agarren, agarren, están muy buenas las' |
| 18:17.80 | golpe/impacto (+14.8 LU, -14.9 LUFS) | `golpes.tsv` | T325; voz: '¡Ja, ja! Está' |
| 18:35.50 | golpe/impacto (+13.2 LU, -15.9 LUFS) | `golpes.tsv` | T330; voz: 'Yo no fui, yo traigo lo mío' |
| 18:39.40 | golpe/impacto (+12.9 LU, -16.4 LUFS) | `golpes.tsv` | T330; voz: 'Ya, ya, otra persona' |
| 19:14.10 | golpe/impacto (+11.0 LU, -12.9 LUFS) | `golpes.tsv` | T342; voz: 'todo se salió de control' |
| 20:13.50 | golpe/impacto (+10.3 LU, -17.8 LUFS) coincide con corte T355 | `golpes.tsv` | T355; voz: 'Amigo, ustedes me hacen problemas,' |
| 21:39.40 | golpe/impacto (+15.0 LU, -11.3 LUFS) | `golpes.tsv` | T375; voz: 'No, sí No estamos hablando' |
| 21:42.40 | golpe/impacto (+11.0 LU, -10.8 LUFS) | `golpes.tsv` | T375; voz: 'Así que ahorita vamos' |
| 24:51.60 | golpe/impacto (+11.7 LU, -10.6 LUFS) | `golpes.tsv` | T390; voz: 'colada Ah mira, dame un pastel' |
| 26:25.60 | golpe/impacto (+11.0 LU, -15.3 LUFS) | `golpes.tsv` | T396; voz: 'las gatos Ah, qué padre Entonces,' |

Golpes totales en `golpes.tsv`: 217. Solo 8 caen a <=0,15 s de un corte de `tomas.csv`, así que la mayoría son picos de voz/risa/aplauso/ambiente más que efectos de transición [INDIRECTO]. Aquí se listan los de subida >=11 LU o que coinciden con un corte (33 filas) para no repetir los 217.

## Micro-silencios y pausas bajas (nivel momentáneo < -28 LUFS, ya sin voz)
| TC | tipo | evidencia | contexto |
|---|---|---|---|
| 0:35.20 | silencio/pausa de 0.6 s | mínimo -34.2 LUFS | T17; voz alrededor: 'no llegó nadie' |
| 0:36.50 | silencio/pausa de 0.5 s | mínimo -39.4 LUFS | T17; voz alrededor: 'nadie No hay absolutamente' |
| 5:25.30 | silencio/pausa de 0.6 s | mínimo -31.0 LUFS | T116; voz alrededor: 'Déjame un abrazo Déjame un abrazo' |
| 16:22.50 | silencio/pausa de 0.5 s | mínimo -32.3 LUFS | T289; voz alrededor: 'regreso aquí para grabar el video' |
| 17:30.20 | silencio/pausa de 0.5 s | mínimo -31.0 LUFS | T313; voz alrededor: '¿La brujita?' |
| 18:10.20 | silencio/pausa de 0.7 s | mínimo -31.2 LUFS | T323; voz alrededor: 'Sí Agarren,' |
| 18:37.30 | silencio/pausa de 0.8 s | mínimo -30.4 LUFS | T330; voz alrededor: '' |
| 18:38.60 | silencio/pausa de 0.7 s | mínimo -29.7 LUFS | T330; voz alrededor: 'Ya,' |
| 22:45.10 | silencio/pausa de 0.7 s | mínimo -28.6 LUFS | T380; voz alrededor: '' |
| 27:33.70 | silencio/pausa de 0.5 s | mínimo -33.7 LUFS | T405; voz alrededor: 'pastel' |
| 27:53.40 | silencio/pausa de 0.3 s | mínimo -35.0 LUFS | T409; voz alrededor: 'Ya Ya' |
| 28:02.10 | silencio/pausa de 0.4 s | mínimo -30.8 LUFS | T410; voz alrededor: 'Ya Ya Ya' |

## Otros eventos
| TC | tipo | evidencia | qué pasa en imagen / diálogo |
|---|---|---|---|
| 18:42-19:50 | griterío/multitud [INDIRECTO] | imagen: gente amontonada en el puesto; picos de nivel frecuentes en `golpes.tsv` (p. ej. 1167.3, 1175.2) | clientes llevándose dulces; los subtítulos transcriben voces cruzadas |
| 28:19-28:27 | aplauso de chavos [INDIRECTO] | imagen: chavos aplaudiendo (sin evidencia sonora medida) | brindis en Miauw Cakes |
| 29:44-29:52 | voz en directo sin música aparente [INDIRECTO] | nivel -13 a -15 LUFS estable | despedida de Daniel y entrega de propina |
| 29:54.3-30:00.5 | cola de audio/fade bajo negro | nivel -21 a -37 LUFS | T439 negro sin gráficos |

No inventé nombres de pistas. Tampoco hay whooshes medidos: los cortes con flash blanco de `tomas.md` son los candidatos a llevar whoosh [INDIRECTO].

---
# Video 02_dt8-vlr2lyg

## resumen_registro

# Resumen de registro — 02_dt8-vlr2lyg

- Video: «Pasé Una Noche SOLO en la Ciudad Más Peligrosa del Mundo», 22:59.9. Evidencia revisada: 4 hojas de gancho, 23 hojas min_000-022 (1 fps), 11 hojas tomas_001-011, 5 espectrogramas, voz, golpes, loudness, silencios y 11 fotogramas/tiras extra (en `evidencia/.../extra/`).
- Tomas: 322 filas en `tomas_v2.csv`; 11 falsos positivos (mismo plano: cambios de HUD, texto OBJETIVO, mosaico, movimiento de cámara en el Soriana 17:53-19:49); 3 cortes añadidos (T33b negro 0:25.2, 54b y 54c en la infografía 1:58 y 2:02). Total real: **314 tomas** (mediana 2,94 s, media 4,39 s; plano más largo 132,6 s en el Soriana).
- Cortes de entrada: 264 secos, 12 whip, 8 negros, 7 flashes blancos, 4 glitch, 4 zoom-transición, 3 negativo, 2 filtro B/N. Sin disolvencias claras.
- Gráficos: 46 filas en `graficos.md` (gancho, HUD, infografía 34 HORAS, periódicos, capturas, GIVEAWAY, $300 MXN, OBJETIVO, patrocinio Revolut, tragamonedas, mosaicos), más el estilo de subtítulos descrito una vez.
- Máscaras/rotoscopia: 13 filas; solo 2 con máscara probable (contorno de los 3 sujetos 2.25 y Daniel delante de GIVEAWAY 3:15.8-3:17.6, ±0,1 s); varios mosaicos localizados; 2 casos no concluyentes (3:09 y 3:56).
- Sonido: 39 filas en `sonido.md`; -14.1 LUFS integrado, pico +2.0 dBFS; 164 golpes en `golpes.tsv` de los que se citan ~15; música inferida en 0-25 s y 22:19-22:40 (sin escuchar).
- Rangos no revisados a más de 1 fps: el interior de los selfies largos (posibles FP o cortes sin detectar, p. ej. 16:16-16:45 y 10:08-10:35), los tramos de estudio 1:07-1:50, y los candidatos suaves no listados (~480 de 502).
- Dudas: (1) si T272-T274 son todos FP (verificado a 4 fps 18:15-18:41; 17:53 solo a 1 fps); (2) si «3 extraños» y el contorno rojo usan máscara real; (3) orden de capas en 3:09 y 3:56; (4) momentos exactos de los valores intermedios del HUD (±1 s fuera de 1:29-1:34); (5) los golpes sin gráfico asociado pueden ser voz, no efecto.
- Las sincronías gráfico-voz muestran que los gráficos de datos entran 0,2 a 1,2 s antes de la palabra clave (GIVEAWAY 1,2 s, calendario 1,2 s) y los de cifra la siguen (34 HORAS 0,25 s tras «34», $300 MXN 0,3 s tras «300»).

## tomas

# Tomas — 02_dt8-vlr2lyg

Base: `tomas_v2.csv` (322 filas) cruzada con hojas `tomas_*`, `min_*` y `gancho_*`. Numeración T = columna `n` de `tomas_v2.csv`. Tiempos m:ss.cc. Precisión del TC: la de `tomas_v2.csv` (≈0,05 s). Descripciones tomadas de hojas a 1 fps (±1 s para elementos internos).

Set de estudio = Daniel con chaqueta de cuero negra ante paneles de espuma rojo/negro. HUD = píldora azul de dinero arriba a la derecha.

| T | inicio | fin | dur s | encuadre | movimiento | corte de entrada | contenido | rol |
|---|---|---|---|---|---|---|---|---|
| 1 | 0:00.00 | 0:00.20 | 0.20 | PP | mano | inicio | Selfie nocturno de Daniel mirando hacia arriba, sobreexpuesto y movido, fondo negro | acción |
| 2 | 0:00.20 | 0:01.12 | 0.92 | PP | mano | FP | FP: continuación del selfie inicial (movimiento de cámara/pop inicial) (se une a la toma anterior) | acción |
| 3 | 0:01.12 | 0:03.32 | 2.20 | PG | mano | whip (desenfoque morado) | Mesa de plaza comercial con caja de galletas; desenfoque morado a la izquierda; 3 chicos al fondo marcados con flecha roja y texto '3 extraños' | acción |
| 4 | 0:03.32 | 0:11.81 | 8.49 | PP | mano | seco | Daniel contrapicado en el Soriana mirando el techo; reloj 9:59 a 10:00 PM; subs 'creo que si me estan siguiendo', 'Ey', '*corre*' | acción |
| 5 | 0:11.81 | 0:14.85 | 3.04 | PG | dron | seco | Dron sobre campanario y cúpula de iglesia a contraluz (voz en off 'Salamanca, Guanajuato') | B-roll |
| 6 | 0:14.85 | 0:15.30 | 0.45 | PMC | fija | glitch | Noticiero: reportero de camisa blanca, rótulo 'HOMICIDIOS Y ATAQUE A NEGOCIOS' (clip con grano/glitch) | meme/clip (noticiero) |
| 7 | 0:15.30 | 0:15.72 | 0.42 | PM | zoom digital | seco | Mismo reportero más cerca (recorte/zoom) | meme/clip (noticiero) |
| 8 | 0:15.72 | 0:15.88 | 0.16 | PM | desconocido (clip de archivo) | glitch | Frame del reportero deformado (glitch) | meme/clip (noticiero) |
| 9 | 0:15.88 | 0:16.05 | 0.17 | PG | desconocido (clip de archivo) | glitch | Camioneta policial con cinta amarilla (frame glitcheado) | meme/clip (noticiero) |
| 10 | 0:16.05 | 0:16.20 | 0.15 | PM | desconocido (clip de archivo) | seco | Camioneta policial y policías con cinta; rótulo '12 asesinados en 1 hora' | meme/clip (noticiero) |
| 11 | 0:16.20 | 0:16.47 | 0.27 | PPP | zoom digital | seco | Boca de presentadora muy cerca | meme/clip (noticiero) |
| 12 | 0:16.47 | 0:16.88 | 0.41 | PG | desconocido (clip de archivo) | seco | Puente con camionetas policiales; '12 asesinados en 1 hora' | meme/clip (noticiero) |
| 13 | 0:16.88 | 0:17.27 | 0.39 | PM | desconocido (clip de archivo) | seco | Patrulla y policías; rótulo 'CUATRO HOMICIDIOS EN GTO' (Milenio) | meme/clip (noticiero) |
| 14 | 0:17.27 | 0:17.58 | 0.31 | PM | desconocido (clip de archivo) | seco | Ambulancia de Cruz Roja y policías | meme/clip (noticiero) |
| 15 | 0:17.58 | 0:17.88 | 0.30 | PG | desconocido (clip de archivo) | seco | Guardia Nacional armada avanzando en terreno baldío | meme/clip (noticiero) |
| 16 | 0:17.88 | 0:18.17 | 0.29 | PG | desconocido (clip de archivo) | seco | Guardia Nacional (mismo clip, otro tramo) | meme/clip (noticiero) |
| 17 | 0:18.17 | 0:18.55 | 0.38 | PMC | fija | seco | Pantalla dividida: presentador y reportero en marcos rojos | meme/clip (noticiero) |
| 18 | 0:18.55 | 0:18.97 | 0.42 | PG | desconocido (clip de archivo) | seco | Campo de fútbol con cuerpo cubierto y dolientes (foto de archivo) | meme/clip (noticiero) |
| 19 | 0:18.97 | 0:19.44 | 0.47 | detalle | desconocido (clip de archivo) | seco | Ropa naranja y vaso en el suelo | meme/clip (noticiero) |
| 20 | 0:19.44 | 0:20.22 | 0.78 | PM | fija | seco | Presentadora con micrófono (Aristegui Noticias) | meme/clip (noticiero) |
| 21 | 0:20.22 | 0:20.84 | 0.62 | PP | zoom digital | seco | Presentadora en primer plano (zoom) | meme/clip (noticiero) |
| 22 | 0:20.84 | 0:22.14 | 1.30 | PM | fija | seco | Víctima de extorsión borrosa; rótulo 'Víctima de extorsión en Salamanca, Guanajuato' | meme/clip (noticiero) |
| 23 | 0:22.14 | 0:22.52 | 0.38 | gráfico completo | fija | seco | Tarjeta negra 'VOZ Extorsionador' con texto 'lamentablemente usted y su familia van a tener problemas con nosotros' | meme/clip (noticiero) |
| 24 | 0:22.52 | 0:22.74 | 0.22 | PMC | fija | seco | Presentador de Milenio con traje, logo M grande | meme/clip (noticiero) |
| 25 | 0:22.74 | 0:23.07 | 0.33 | detalle | desconocido (clip de archivo) | seco | Auto con impactos de bala | meme/clip (noticiero) |
| 26 | 0:23.07 | 0:23.31 | 0.24 | detalle | desconocido (clip de archivo) | seco | Agujero de bala en puerta del auto | meme/clip (noticiero) |
| 27 | 0:23.31 | 0:23.67 | 0.36 | PG | desconocido (clip de archivo) | seco | Calle nocturna con patrullas; rótulo '5 PERSONAS ASESINADAS' | meme/clip (noticiero) |
| 28 | 0:23.67 | 0:24.14 | 0.47 | PM | desconocido (clip de archivo) | seco | Patrulla y camioneta roja con cinta; mismo rótulo | meme/clip (noticiero) |
| 29 | 0:24.14 | 0:24.32 | 0.18 | PM | zoom digital | glitch | Mismo clip con zoom y rótulo deformado | meme/clip (noticiero) |
| 30 | 0:24.32 | 0:24.54 | 0.22 | PMC | fija | seco | Conductor en plató ('DOS DETENIDOS') | meme/clip (noticiero) |
| 31 | 0:24.54 | 0:24.76 | 0.22 | PG | desconocido (clip de archivo) | whip (barrido azul) | Barrido azul con calle nocturna | meme/clip (noticiero) |
| 32 | 0:24.76 | 0:25.01 | 0.25 | PMC | fija | flash blanco | Hombre de camisa azul y lentes, sobreexpuesto | meme/clip (noticiero) |
| 33 | 0:25.01 | 0:25.20 | 0.19 | PMC | fija | seco | Hombre de camisa azul y lentes (0,2 s) y fundido a negro | meme/clip (noticiero) |
| 33b | 0:25.20 | 0:28.68 | 3.48 | pantalla negra/blanca | fija | negro | Pantalla negra ~3,4 s con la voz «Y bueno, panas» [AÑADIDO] | gráfico |
| 34 | 0:28.68 | 0:30.88 | 2.20 | PP | mano | seco | Selfie de Daniel con pared rosa y grafiti, reloj 5:00 PM; gesticula con las manos abiertas | A-cámara |
| 35 | 0:30.88 | 0:37.65 | 6.77 | PG | dron | seco | Dron sobre plaza y catedral de Salamanca; rótulo 'Salamanca, Guanajuato, México' (~0:33.6 a 0:37.5) | B-roll |
| 36 | 0:37.65 | 0:44.53 | 6.88 | PP | mano | seco | Selfie de Daniel ante pared rosa/grafiti, reloj 5:00 PM | A-cámara |
| 37 | 0:44.53 | 0:48.20 | 3.67 | PP | mano | seco | Selfie con camioneta blindada de fondo; subs | A-cámara |
| 38 | 0:48.20 | 0:51.65 | 3.45 | POV | caminando | seco | POV caminando por calle y banqueta; subs 'como pueden ver estaba muy nervioso' | B-roll |
| 39 | 0:51.65 | 0:54.66 | 3.01 | PG | fija | seco | Daniel cruza la plaza visto a distancia tras reja blanca, ángulo bajo | B-roll |
| 40 | 0:54.66 | 0:59.78 | 5.12 | PG | fija | seco | Daniel de pie frente al hotel María Teresa con celular/micrófono ('¡A la máquina!') | A-cámara |
| 41 | 0:59.78 | 1:07.60 | 7.82 | PG | fija | seco | Daniel de pie gesticulando; hacia 1:06 se acerca y se agacha a la cámara | A-cámara |
| 42 | 1:07.60 | 1:08.92 | 1.32 | PM | fija | seco | Estudio: Daniel con chaqueta de cuero, set de paneles rojo/negro; subs | A-cámara |
| 43 | 1:08.92 | 1:09.64 | 0.72 | PG | fija | seco | Daniel de pie frente al hotel (b-roll) | B-roll |
| 44 | 1:09.64 | 1:10.37 | 0.73 | PG | mano | flash blanco | Calle soleada sobreexpuesta con tráfico | B-roll |
| 45 | 1:10.37 | 1:11.22 | 0.85 | PP | mano | seco | Selfie de Daniel mirando de costado; subs | A-cámara |
| 46 | 1:11.22 | 1:13.89 | 2.67 | PM | fija | seco | Estudio (cuero); subs 'y me hacian ponerme' | A-cámara |
| 47 | 1:13.89 | 1:21.86 | 7.97 | PP | mano | seco | Selfie en plaza junto a fuente; subs | A-cámara |
| 48 | 1:21.86 | 1:23.27 | 1.41 | PG | mano | seco | Moto con dos tripulantes en calle adoquinada; subs | B-roll |
| 49 | 1:23.27 | 1:24.82 | 1.55 | PG | mano | seco | Motociclistas con rostros pixelados y flecha roja; subs | B-roll |
| 50 | 1:24.82 | 1:27.67 | 2.85 | PP | mano | seco | Selfie agachado frente al hotel con micrófono | A-cámara |
| 51 | 1:27.67 | 1:42.20 | 14.53 | PM | mano | seco | Daniel habla frente al hotel; HUD de dinero desde 1:29.6; billetes en mano 1:34 | A-cámara |
| 52 | 1:42.20 | 1:45.12 | 2.92 | PPP | mano | seco | Pulgar/mano tapando la cámara | acción |
| 53 | 1:45.12 | 1:52.83 | 7.71 | PM | fija | seco | Estudio (cuero) abre bloque de datos; subs | A-cámara |
| 54 | 1:52.83 | 1:58.00 | 5.17 | gráfico completo | fija | seco | Infografía 3D sobre cuadrícula azul: mapa Guanajuato/Salamanca, 3 personas, '34 HORAS' + X (1:53 a 1:58) | gráfico |
| 54b | 1:58.00 | 2:02.00 | 4.00 | gráfico completo | fija | desenfoque/flash (cambio de escena gráfica) | Periódico CORREO «Aumenta 50% extorsión en Salamanca» con resaltado amarillo [AÑADIDO] | gráfico |
| 54c | 2:02.00 | 2:06.01 | 4.01 | gráfico completo | fija | desenfoque (cambio de escena gráfica) | Campo de fútbol con cinta amarilla, X rojas y fotos del lugar [AÑADIDO] | gráfico |
| 55 | 2:06.01 | 2:06.19 | 0.18 | gráfico completo | fija | seco | Recortes de periódico y cinta sobre cuadrícula (cierre de infografía) | gráfico |
| 56 | 2:06.19 | 2:06.91 | 0.72 | pantalla | fija | seco | Captura de nota web con foto de 4 detenidos y policías | inserto (captura/pantalla) |
| 57 | 2:06.91 | 2:07.58 | 0.67 | pantalla | fija | seco | Captura 'Masacre en el centro de Salamanca...' con patrulla | inserto (captura/pantalla) |
| 58 | 2:07.58 | 2:08.19 | 0.61 | pantalla | fija | seco | Captura 'Masacre en Guanajuato: asesinan a 15 personas en un bar' | inserto (captura/pantalla) |
| 59 | 2:08.19 | 2:08.84 | 0.65 | pantalla | fija | seco | Captura 'Masacre deja cinco muertos en Salamanca' (logo OEM) | inserto (captura/pantalla) |
| 60 | 2:08.84 | 2:09.76 | 0.92 | pantalla | fija | seco | Captura con foto de funeral y ataúdes | inserto (captura/pantalla) |
| 61 | 2:09.76 | 2:09.95 | 0.19 | pantalla | fija | flash (negativo) | Captura anterior sobre fondo negro (0,2 s) | inserto (captura/pantalla) |
| 62 | 2:09.95 | 2:12.93 | 2.98 | pantalla | fija | seco | Captura 'Bares de Salamanca reciben amenazas de extorsión' con resaltado amarillo | inserto (captura/pantalla) |
| 63 | 2:12.93 | 2:13.17 | 0.24 | pantalla | fija | flash (negativo) | Captura sobre fondo negro (0,2 s) | inserto (captura/pantalla) |
| 64 | 2:13.17 | 2:17.74 | 4.57 | pantalla | zoom digital | seco | Texto de nota 'Observatorio Ciudadano... más de 800 carpetas' con zoom lento | inserto (captura/pantalla) |
| 65 | 2:17.74 | 2:20.19 | 2.45 | PM | fija | seco | Estudio (cuero), Daniel habla de las 19 personas | A-cámara |
| 66 | 2:20.19 | 2:20.96 | 0.77 | detalle | mano | seco | Memorial con velas y pétalos en el suelo | B-roll |
| 67 | 2:20.96 | 2:21.66 | 0.70 | detalle | mano | seco | Memorial, otro ángulo | B-roll |
| 68 | 2:21.66 | 2:22.71 | 1.05 | PG | mano | seco | Escena nocturna con cinta policial y moto, tonos magenta | B-roll |
| 69 | 2:22.71 | 2:33.45 | 10.74 | PM | fija | seco | Estudio (cuero), Daniel habla a cámara; subs desde 2:24 | A-cámara |
| 70 | 2:33.45 | 2:37.39 | 3.94 | POV | caminando | seco | POV caminando por el centro; HUD $300 | B-roll |
| 71 | 2:37.39 | 2:40.51 | 3.12 | POV | caminando | seco | Calle con autos estacionados; subs | B-roll |
| 72 | 2:40.51 | 2:44.00 | 3.49 | POV | caminando | seco | Calle con auto blanco; subs | B-roll |
| 73 | 2:44.00 | 2:44.75 | 0.75 | PP | mano | seco | Selfie con mano en el mentón | A-cámara |
| 74 | 2:44.75 | 2:46.33 | 1.58 | PP | mano | seco (filtro B/N) | Selfie en blanco y negro | A-cámara |
| 75 | 2:46.33 | 2:52.21 | 5.88 | detalle | zoom digital | seco | Letrero 'COMPRO TU CABELLO' con acercamiento progresivo | B-roll |
| 76 | 2:52.21 | 2:53.96 | 1.75 | detalle | fija | seco | Letrero 'COMPRO TU CABELLO' con subs 'eso esta bastante raro' | B-roll |
| 77 | 2:53.96 | 3:01.16 | 7.20 | detalle | fija | seco | Letrero 'BOTON DE ENLACE CIUDADANO' | B-roll |
| 78 | 3:01.16 | 3:04.52 | 3.36 | PP | mano | seco | Selfie con micrófono; subs 'obviamente por que se sabe' | A-cámara |
| 79 | 3:04.52 | 3:05.50 | 0.98 | PP | mano | seco | Selfie con mano en la cara | A-cámara |
| 80 | 3:05.50 | 3:06.14 | 0.64 | PP | mano | flash blanco | Selfie sobreexpuesto | A-cámara |
| 81 | 3:06.14 | 3:07.25 | 1.11 | PP | mano | seco | Selfie con bolsa de papas; texto legal Revolut arriba | A-cámara |
| 82 | 3:07.25 | 3:10.89 | 3.64 | PP | mano | seco | Nueva locación exterior (casa y montañas), arranca anuncio Revolut | A-cámara |
| 83 | 3:10.89 | 3:12.01 | 1.12 | PP | mano | seco (filtro B/N) | Selfie en blanco y negro 'espera deja saco mi revolut' | A-cámara |
| 84 | 3:12.01 | 3:12.81 | 0.80 | PP | mano | seco | Daniel sostiene tarjeta Revolut | A-cámara |
| 85 | 3:12.81 | 3:13.93 | 1.12 | detalle | mano | zoom-transición | Tarjeta Revolut desenfocada, pasa de cerca | A-cámara |
| 86 | 3:13.93 | 3:17.65 | 3.72 | PP | zoom digital | seco | Selfie con zoom digital lento (cara crece); giveaway 3:15.8 a 3:17.6; app 3:18 a 3:25.8 | A-cámara |
| 87 | 3:17.65 | 3:26.32 | 8.67 | PP | zoom digital | seco | Selfie con zoom digital; maqueta de app Revolut y calendario 'Noviembre' (3:27 a 3:29.9) | A-cámara |
| 88 | 3:26.32 | 3:29.94 | 3.62 | PP | zoom digital | zoom-transición | Cara muy cerca y desenfocada (empuje de zoom) | A-cámara |
| 89 | 3:29.94 | 3:33.03 | 3.09 | PP | zoom digital | seco | Cara cercana en jardín, calendario 'Noviembre' | A-cámara |
| 90 | 3:33.03 | 3:40.37 | 7.34 | PM | mano | seco | Daniel ante muro blanco con plantas; subs; emoji globo 3:39 | A-cámara |
| 91 | 3:40.37 | 3:43.76 | 3.39 | PM | mano | seco | Daniel ante muro blanco; subs | A-cámara |
| 92 | 3:43.76 | 3:45.34 | 1.58 | pantalla | mano | seco | Celular con app Revolut (puntos 588) en primer plano | inserto (captura/pantalla) |
| 93 | 3:45.34 | 3:48.26 | 2.92 | pantalla | mano | seco | Celular con lista de aerolíneas y millas | inserto (captura/pantalla) |
| 94 | 3:48.26 | 3:50.93 | 2.67 | PM | mano | seco | Daniel 'Yo ya ahorre' | A-cámara |
| 95 | 3:50.93 | 3:53.13 | 2.20 | PM | mano | seco | Daniel con QR y link de Revolut abajo | A-cámara |
| 96 | 3:53.13 | 3:59.81 | 6.68 | PM | mano | seco | Daniel con QR/link; PS5 y GTA VI con confeti desde 3:56 | A-cámara |
| 97 | 3:59.81 | 4:01.89 | 2.08 | PM | zoom digital | seco | Daniel en zoom cercano; sub 'O podria ser el GTA 6' | A-cámara |
| 98 | 4:01.89 | 4:03.39 | 1.50 | PM | mano | seco | Daniel 'ademas todos se llevan' | A-cámara |
| 99 | 4:03.39 | 4:06.51 | 3.12 | gráfico completo | fija | seco | '$300 MXN' en verde con lluvia de billetes sobre Daniel | gráfico |
| 100 | 4:06.51 | 4:11.08 | 4.57 | PP | mano | seco | Selfie contrapicado, mano sobre la boca, pensativo; HUD $300 | acción |
| 101 | 4:11.08 | 4:21.63 | 10.55 | PM | mano | whip | Selfie con edificio rojo detrás; subs desde 4:12 | A-cámara |
| 102 | 4:21.63 | 4:24.08 | 2.45 | PM | mano | seco | Selfie con fachada roja y flores | A-cámara |
| 103 | 4:24.08 | 4:30.89 | 6.81 | PM | mano | zoom-transición | Daniel sentado en banca, sobreexpuesto, se frota la cara | A-cámara |
| 104 | 4:30.89 | 4:33.60 | 2.71 | PM | mano | seco | Daniel en banca blanca; texto OBJETIVO 4:33.5 a 4:38.3 con fondo desenfocado | A-cámara |
| 105 | 4:33.60 | 4:39.30 | 5.70 | PM | mano | FP | FP: aparece el gráfico OBJETIVO con fondo oscurecido/desenfocado dentro de la misma toma (se une a la toma anterior) | A-cámara |
| 106 | 4:39.30 | 4:42.67 | 3.37 | PG | fija | seco | Daniel se levanta y se aleja caminando por la plaza | acción |
| 107 | 4:42.67 | 4:47.49 | 4.82 | PP | mano | seco | Selfie ante pared magenta, expresión de angustia | A-cámara |
| 108 | 4:47.49 | 4:54.06 | 6.57 | detalle | mano | seco | Envoltorio de mazapán en el piso | B-roll |
| 109 | 4:54.06 | 4:58.83 | 4.77 | PP | mano | seco | Selfie contrapicado en tienda; subs 'buenas tardes, disculpa' | A-cámara |
| 110 | 4:58.83 | 5:00.70 | 1.87 | PP | mano | seco | Selfie en tienda con refrescos; subs | A-cámara |
| 111 | 5:00.70 | 5:03.15 | 2.45 | PP | mano | seco | Selfie en tienda con adornos de Día de Muertos | A-cámara |
| 112 | 5:03.15 | 5:05.34 | 2.19 | PP | mano | seco | Selfie en tienda con cámara de seguridad | A-cámara |
| 113 | 5:05.34 | 5:12.55 | 7.21 | PM | mano | seco | Daniel abre bolsa de gomitas ante rótulo 'SALI...'; HUD $300 a $270 | A-cámara |
| 114 | 5:12.55 | 5:13.26 | 0.71 | PP | mano | seco | Selfie cerca de la cámara masticando | A-cámara |
| 115 | 5:13.26 | 5:15.87 | 2.61 | PP | mano | seco | Selfie contrapicado contra cielo azul (vendiendo gomitas) | acción |
| 116 | 5:15.87 | 5:19.67 | 3.80 | PP | mano | seco | Selfie contrapicado contra cielo azul, sub 'a ver dejame ver si traigo' | acción |
| 117 | 5:19.67 | 5:23.14 | 3.47 | PP | mano | seco | Selfie contrapicado contra cielo azul, sonríe | acción |
| 118 | 5:23.14 | 5:24.42 | 1.28 | PP | mano | seco | Selfie ante tienda de copias y papelería | A-cámara |
| 119 | 5:24.42 | 5:25.26 | 0.84 | PM | mano | flash (destello) | Plaza con sol a contraluz y destello | A-cámara |
| 120 | 5:25.26 | 5:27.36 | 2.10 | PM | mano | seco | Plaza con sol y catedral al fondo | A-cámara |
| 121 | 5:27.36 | 5:28.06 | 0.70 | PP | mano | seco | Selfie contrapicado cielo azul | acción |
| 122 | 5:28.06 | 5:30.95 | 2.89 | PP | mano | seco | Selfie contrapicado cielo azul (venta de gomitas) | acción |
| 123 | 5:30.95 | 5:40.61 | 9.66 | PP | mano | seco | Selfie contrapicado cielo azul, subs de diálogo con comprador | acción |
| 124 | 5:40.61 | 5:47.83 | 7.22 | PM | mano | seco | Daniel sentado junto a un agave; HUD $270 a $290 | A-cámara |
| 125 | 5:47.83 | 5:54.09 | 6.26 | PP | mano | seco | Selfie en banca, edificios amarillos | A-cámara |
| 126 | 5:54.09 | 5:59.16 | 5.07 | PM | mano | seco | Daniel sentado con gomitas y salsa en la mesa | A-cámara |
| 127 | 5:59.16 | 6:06.67 | 7.51 | PM | mano | seco | Daniel gesticula con gomitas | A-cámara |
| 128 | 6:06.67 | 6:10.77 | 4.10 | PM | mano | seco | Daniel con gomitas, habla a cámara | A-cámara |
| 129 | 6:10.77 | 6:12.52 | 1.75 | PP | mano | seco | Selfie de perfil comiendo | A-cámara |
| 130 | 6:12.52 | 6:15.89 | 3.37 | PM | mano | seco | Daniel abre bolsita roja y se la come | acción |
| 131 | 6:15.89 | 6:17.98 | 2.09 | PM | mano | seco | Daniel sonríe a cámara | A-cámara |
| 132 | 6:17.98 | 6:19.05 | 1.07 | detalle | mano | seco | Mano con bolsita en primer plano | acción |
| 133 | 6:19.05 | 6:19.41 | 0.36 | pantalla negra/blanca | fija | negro | Pantalla negra (0,4 s) | gráfico |
| 134 | 6:19.41 | 6:19.80 | 0.39 | pantalla negra/blanca | fija | negro | Pantalla negra (0,4 s) | gráfico |
| 135 | 6:19.80 | 6:22.55 | 2.75 | PM | fija | seco | Estudio (cuero), Daniel habla | A-cámara |
| 136 | 6:22.55 | 6:28.69 | 6.14 | PM | mano | flash blanco | Regreso a la escena de gomitas, brillante | B-roll |
| 137 | 6:28.69 | 6:36.80 | 8.11 | PM | fija | seco | Estudio (cuero); relata 'mientras realizaba las tomas' | A-cámara |
| 138 | 6:36.80 | 6:41.60 | 4.80 | PG | mano | zoom-transición | Fachada roja de iglesia, ojo de pez; texto amarillo tipo máquina de escribir | B-roll |
| 139 | 6:41.60 | 6:52.01 | 10.41 | PG | mano | seco | Nave interior de la iglesia, pasillo central | B-roll |
| 140 | 6:52.01 | 6:55.12 | 3.11 | PM | mano | seco | Selfie en la iglesia, retablo dorado | A-cámara |
| 141 | 6:55.12 | 6:55.98 | 0.86 | detalle | mano | seco | Micrófono en la mano en primerísimo plano | acción |
| 142 | 6:55.98 | 7:04.17 | 8.19 | PG | fija | seco | Daniel sentado en banca de iglesia, pensativo | A-cámara |
| 143 | 7:04.17 | 7:05.56 | 1.39 | PG | mano | seco | Interior de iglesia, nave | B-roll |
| 144 | 7:05.56 | 7:08.80 | 3.24 | PG | mano | seco | Puerta tallada de la fachada | B-roll |
| 145 | 7:08.80 | 7:12.12 | 3.32 | PG | mano | seco | Altar dorado | B-roll |
| 146 | 7:12.12 | 7:16.57 | 4.45 | detalle | mano | seco | Cartel de misas en la puerta | B-roll |
| 147 | 7:16.57 | 7:18.61 | 2.04 | detalle | mano | seco | Cartel de misas y piso de mosaico | B-roll |
| 148 | 7:18.61 | 7:23.83 | 5.22 | PM | fija | seco | Daniel de pie ante la puerta de madera, brazos cruzados | A-cámara |
| 149 | 7:23.83 | 7:30.25 | 6.42 | PP | mano | seco | Selfie ante la puerta; subs 'si me esta viendo we' | A-cámara |
| 150 | 7:30.25 | 7:33.24 | 2.99 | PM | mano | seco | Policía en caseta con patrulla | B-roll |
| 151 | 7:33.24 | 7:35.59 | 2.35 | PMC | mano | seco | Policía enmascarado con arma, bandera de México | B-roll |
| 152 | 7:35.59 | 7:38.73 | 3.14 | PM | mano | seco | Caseta de policía, otro ángulo | B-roll |
| 153 | 7:38.73 | 7:41.03 | 2.30 | PG | mano | seco | Calle del centro con gente y camionetas | B-roll |
| 154 | 7:41.03 | 7:43.80 | 2.77 | detalle | mano | seco | Tapa de alcantarilla; sub 'voy a tratar de alejarme' | B-roll |
| 155 | 7:43.80 | 7:48.00 | 4.20 | PG | mano | seco | Calle peatonal con bancas blancas | B-roll |
| 156 | 7:48.00 | 7:49.87 | 1.87 | PP | mano | seco | Selfie caminando, reja | A-cámara |
| 157 | 7:49.87 | 7:53.14 | 3.27 | PP | mano | seco | Selfie con escalinatas | A-cámara |
| 158 | 7:53.14 | 7:54.22 | 1.08 | PP | mano | seco | Selfie ante muro blanco | A-cámara |
| 159 | 7:54.22 | 7:59.63 | 5.41 | PP | mano | seco | Selfie ante ventana | A-cámara |
| 160 | 7:59.63 | 8:01.81 | 2.18 | PP | mano | seco | Selfie ante tienda de peluches | A-cámara |
| 161 | 8:01.81 | 8:04.73 | 2.92 | PP | mano | seco | Selfie ante tienda de máscaras | A-cámara |
| 162 | 8:04.73 | 8:08.90 | 4.17 | PP | mano | seco | Selfie pensativo ante reja | A-cámara |
| 163 | 8:08.90 | 8:16.23 | 7.33 | detalle | mano | seco | Mural de figura encapuchada con kufiya; subs | B-roll |
| 164 | 8:16.23 | 8:18.01 | 1.78 | PM | fija | seco | Estudio (cuero) | A-cámara |
| 165 | 8:18.01 | 8:19.95 | 1.94 | PM | mano | whip | Insert: Daniel con billete y gomitas (flashback) | B-roll |
| 166 | 8:19.95 | 8:21.70 | 1.75 | PM | mano | whip | Insert: Daniel en banca viendo la calle | B-roll |
| 167 | 8:21.70 | 8:23.87 | 2.17 | PM | fija | seco | Estudio (cuero) | A-cámara |
| 168 | 8:23.87 | 8:24.70 | 0.83 | detalle | mano | whip | Ficha de persona desaparecida (Omar Saul Barron Mendoza) | B-roll |
| 169 | 8:24.70 | 8:25.27 | 0.57 | detalle | mano | whip | Mural encapuchado | B-roll |
| 170 | 8:25.27 | 8:25.86 | 0.59 | detalle | mano | whip | Cartel 'Ayúdanos a encontrar' en poste | B-roll |
| 171 | 8:25.86 | 8:27.79 | 1.93 | PG | mano | whip | Árbol con fichas de desaparecidos | B-roll |
| 172 | 8:27.79 | 8:39.13 | 11.34 | PM | fija | seco | Estudio (cuero) 11,3 s | A-cámara |
| 173 | 8:39.13 | 8:43.66 | 4.53 | PG | mano | seco | Plaza y árbol cubierto de fichas | B-roll |
| 174 | 8:43.66 | 8:46.49 | 2.83 | PG | mano | seco | Copa del árbol con fichas colgadas | B-roll |
| 175 | 8:46.49 | 8:49.16 | 2.67 | PG | mano | seco | Fichas colgadas, otro ángulo | B-roll |
| 176 | 8:49.16 | 8:50.20 | 1.04 | detalle | mano | seco | Ficha de Alma Rocío Cruz Pérez y otras | B-roll |
| 177 | 8:50.20 | 8:51.70 | 1.50 | PP | mano | seco | Selfie nervioso; sub 'ESTAN GRABANDO' | A-cámara |
| 178 | 8:51.70 | 8:55.72 | 4.02 | PP | mano | seco | Selfie ante el árbol de fichas | A-cámara |
| 179 | 8:55.72 | 8:56.90 | 1.18 | PP | mano | seco | Selfie cerca del árbol de fichas | A-cámara |
| 180 | 8:56.90 | 8:58.00 | 1.10 | PP | mano | seco | Selfie en plaza y patrulla amarilla; flecha roja 8:58 | A-cámara |
| 181 | 8:58.00 | 9:00.26 | 2.26 | PG | mano | whip/desenfoque | Inserto: patrulla amarilla en la calle con flecha roja (b-roll breve) | B-roll |
| 182 | 9:00.26 | 9:06.28 | 6.02 | PP | mano | seco | Selfie ante plaza; subs | A-cámara |
| 183 | 9:06.28 | 9:12.43 | 6.15 | PP | mano | seco | Selfie con patrulla al fondo | A-cámara |
| 184 | 9:12.43 | 9:13.45 | 1.02 | PM | mano | seco | Patrulla amarilla estacionada (b-roll) | B-roll |
| 185 | 9:13.45 | 9:21.96 | 8.51 | PP | zoom digital | seco | Selfie sonriendo; empuje de zoom progresivo | A-cámara |
| 186 | 9:21.96 | 9:22.70 | 0.74 | PPP | zoom digital | seco | Cara muy cerca (zoom/primerísimo plano) | A-cámara |
| 187 | 9:22.70 | 9:27.53 | 4.83 | PP | mano | seco | Selfie contrapicado pidiendo tamal; subs | A-cámara |
| 188 | 9:27.53 | 9:33.47 | 5.94 | PM | mano | seco | Daniel sentado en el piso con tamal, puestos al fondo | acción |
| 189 | 9:33.47 | 9:34.82 | 1.35 | PM | mano | seco | Daniel come tamal | acción |
| 190 | 9:34.82 | 9:37.61 | 2.79 | detalle | fija | flash blanco | Tamal verde con salsa en plato (sobreexpuesto) | B-roll |
| 191 | 9:37.61 | 9:39.56 | 1.95 | PG | fija | seco | Puesto de tamales Martínez | B-roll |
| 192 | 9:39.56 | 9:41.00 | 1.44 | PM | mano | seco | Daniel come tamal | acción |
| 193 | 9:41.00 | 9:42.22 | 1.22 | PM | mano | FP | FP: el HUD de dinero cambia $290 a $260 dentro de la misma toma (se une a la toma anterior) | acción |
| 194 | 9:42.22 | 9:45.18 | 2.96 | PM | mano | seco | Daniel come tamal; HUD baja a $260 | acción |
| 195 | 9:45.18 | 9:47.34 | 2.16 | PM | mano | seco | Daniel come tamal (contrapicado) | acción |
| 196 | 9:47.34 | 9:48.72 | 1.38 | PM | mano | seco | Daniel se frota los ojos, reacciona | reacción |
| 197 | 9:48.72 | 9:51.99 | 3.27 | PM | mano | seco | Daniel habla comiendo | acción |
| 198 | 9:51.99 | 9:52.69 | 0.70 | PM | mano | seco | Daniel come | acción |
| 199 | 9:52.69 | 9:55.66 | 2.97 | PM | mano | seco | Daniel come y gesticula | acción |
| 200 | 9:55.66 | 9:59.43 | 3.77 | detalle | mano | seco | Ficha de Omar Saul Barron Mendoza pegada en pared | B-roll |
| 201 | 9:59.43 | 10:05.21 | 5.78 | detalle | mano | seco | Ficha de Omar Saul Barron Mendoza (más cerca) | B-roll |
| 202 | 10:05.21 | 10:08.11 | 2.90 | PG | mano | seco | Calle al atardecer, terreno baldío, auto rojo | B-roll |
| 203 | 10:08.11 | 10:17.08 | 8.97 | PM | mano | seco | Selfie con lentes; auto rojo | A-cámara |
| 204 | 10:17.08 | 10:21.24 | 4.16 | PG | mano | seco | Terreno baldío al atardecer | B-roll |
| 205 | 10:21.24 | 10:24.74 | 3.50 | PG | mano | seco | Local 'La Refri' con palmeras | B-roll |
| 206 | 10:24.74 | 10:35.18 | 10.44 | PM | mano | seco | Selfie con lentes | A-cámara |
| 207 | 10:35.18 | 10:37.64 | 2.46 | PP | mano | seco | Selfie contrapicado; sub 'tal vez es coincidencia' | A-cámara |
| 208 | 10:37.64 | 10:46.36 | 8.72 | POV | caminando | seco | Camioneta blanca y caminata veloz por banqueta, desenfoque de movimiento | B-roll |
| 209 | 10:46.36 | 10:49.58 | 3.22 | PG | mano | seco | Avenida con palmeras al atardecer | B-roll |
| 210 | 10:49.58 | 10:55.04 | 5.46 | PG | mano | seco | Avenida al caer la noche; subs 'hay que apurarnos' | B-roll |
| 211 | 10:55.04 | 10:56.46 | 1.42 | POV | caminando | seco | Calle nocturna con autos en movimiento | B-roll |
| 212 | 10:56.46 | 11:00.53 | 4.07 | PG | mano | whip | Casino y Red Wings de noche | B-roll |
| 213 | 11:00.53 | 11:03.61 | 3.08 | PP | mano | seco | Selfie nocturno; subs | A-cámara |
| 214 | 11:03.61 | 11:09.42 | 5.81 | PM | mano | seco | Selfie nocturno ante Red Wings | A-cámara |
| 215 | 11:09.42 | 11:16.88 | 7.46 | PP | mano | seco | Selfie nocturno con luz de calle | A-cámara |
| 216 | 11:16.88 | 11:17.89 | 1.01 | PP | mano | seco | Selfie nocturno, fachadas | A-cámara |
| 217 | 11:17.89 | 11:24.07 | 6.18 | PM | mano | seco | Selfie nocturno 'hay una moto we' | A-cámara |
| 218 | 11:24.07 | 11:35.29 | 11.22 | PM | mano | seco | Daniel dentro del casino, pared clara; subs | A-cámara |
| 219 | 11:35.29 | 11:42.12 | 6.83 | PM | mano | seco | Daniel con tarjeta; HUD $60 y contador rojo $0 | A-cámara |
| 220 | 11:42.12 | 11:51.39 | 9.27 | PM | mano | seco | Daniel entusiasmado, subs 'hay una promoción'; HUD doble 11:42 a 12:21 | A-cámara |
| 221 | 11:51.39 | 11:57.15 | 5.76 | PM | mano | seco | Plano en blanco y negro: mano abre puerta del casino | acción |
| 222 | 11:57.15 | 12:03.16 | 6.01 | PM | mano | seco | Casino con luces naranjas | acción |
| 223 | 12:03.16 | 12:12.87 | 9.71 | PM | mano | seco | Mano apunta a cámara en sala de tragamonedas | acción |
| 224 | 12:12.87 | 12:16.80 | 3.93 | PM | mano | seco | Daniel con overlay de rodillos de tragamonedas semitransparentes | acción |
| 225 | 12:16.80 | 12:28.41 | 11.61 | PM | mano | seco | Daniel sobreexpuesto ante tragamonedas | acción |
| 226 | 12:28.41 | 12:35.55 | 7.14 | pantalla | mano | seco | Pantalla de tragamonedas 'PAGO FINALIZADO'; inserción de tarjeta | inserto (captura/pantalla) |
| 227 | 12:35.55 | 12:36.59 | 1.04 | pantalla negra/blanca | fija | negro | Pantalla negra (1 s) | gráfico |
| 228 | 12:36.59 | 12:54.29 | 17.70 | PM | mano | seco | Daniel comiendo tacos; HUD $60 a $0; sub 'ESTAMOS PODRIDOS' | acción |
| 229 | 12:54.29 | 12:55.24 | 0.95 | pantalla negra/blanca | fija | negro | Pantalla negra (1 s) | gráfico |
| 230 | 12:55.24 | 12:59.16 | 3.92 | PM | fija | seco | Estudio (cuero), Daniel habla | A-cámara |
| 231 | 12:59.16 | 13:03.93 | 4.77 | PM | mano | flash blanco | Daniel come tacos, sobreexpuesto | acción |
| 232 | 13:03.93 | 13:09.91 | 5.98 | PM | fija | seco | Estudio (cuero), relata asalto en el negocio | A-cámara |
| 233 | 13:09.91 | 13:22.87 | 12.96 | PG | caminando | seco | Estacionamiento nocturno, plaza | B-roll |
| 234 | 13:22.87 | 13:25.77 | 2.90 | PP | mano | seco | Selfie con lentes en plaza; sub 'y mi plan es' | A-cámara |
| 235 | 13:25.77 | 13:30.18 | 4.41 | PP | mano | seco | Selfie con lentes ante vitrinas | A-cámara |
| 236 | 13:30.18 | 13:43.06 | 12.88 | PP | mano | seco | Selfie con lentes 'aprox a las 3 am' | A-cámara |
| 237 | 13:43.06 | 13:45.42 | 2.36 | PP | mano | seco | Selfie con lentes | A-cámara |
| 238 | 13:45.42 | 13:50.26 | 4.84 | PP | mano | seco | Selfie con lentes | A-cámara |
| 239 | 13:50.26 | 13:57.12 | 6.86 | PG | caminando | seco | Pasillo del centro comercial vacío, 'Toys' | B-roll |
| 240 | 13:57.12 | 14:01.01 | 3.89 | PP | mano | seco | Selfie contrapicado en pasillo | A-cámara |
| 241 | 14:01.01 | 14:02.76 | 1.75 | PP | mano | seco | Selfie con lentes bajo letrero 'Digital Tech' | A-cámara |
| 242 | 14:02.76 | 14:05.88 | 3.12 | PP | mano | seco | Selfie con lentes en pasillo | A-cámara |
| 243 | 14:05.88 | 14:06.76 | 0.88 | PM | fija | seco | Estudio (cuero) | A-cámara |
| 244 | 14:06.76 | 14:08.26 | 1.50 | PG | mano | whip | Pasillo de la plaza desenfocado por movimiento | B-roll |
| 245 | 14:08.26 | 14:12.90 | 4.64 | PP | mano | seco | Selfie con lentes | A-cámara |
| 246 | 14:12.90 | 14:16.86 | 3.96 | PM | fija | seco | Estudio (cuero) | A-cámara |
| 247 | 14:16.86 | 14:19.73 | 2.87 | PP | mano | seco | Selfie contrapicado en plaza, risa | A-cámara |
| 248 | 14:19.73 | 14:21.34 | 1.61 | PM | fija | seco | Estudio (cuero) | A-cámara |
| 249 | 14:21.34 | 14:26.20 | 4.86 | PP | mano | seco | Selfie contrapicado en plaza | A-cámara |
| 250 | 14:26.20 | 14:34.57 | 8.37 | PP | mano | seco | Selfie con letrero azul 'lis' | A-cámara |
| 251 | 14:34.57 | 14:41.95 | 7.38 | PP | mano | seco | Selfie preocupado en plaza | A-cámara |
| 252 | 14:41.95 | 14:43.57 | 1.62 | PG | mano | seco | Pasillo vacío del centro comercial | B-roll |
| 253 | 14:43.57 | 14:45.80 | 2.23 | PG | caminando | seco | Persona de espaldas, imagen pixelada (censura/efecto) | B-roll |
| 254 | 14:45.80 | 14:48.72 | 2.92 | PG | caminando | FP | FP: cambia el mosaico/pixelado y la cámara avanza; misma toma (se une a la toma anterior) | B-roll |
| 255 | 14:48.72 | 14:49.49 | 0.77 | pantalla negra/blanca | fija | flash blanco | Pantalla casi blanca (0,8 s) | gráfico |
| 256 | 14:49.49 | 14:52.33 | 2.84 | detalle | mano | seco | Piso de mármol y zapatos | B-roll |
| 257 | 14:52.33 | 14:57.58 | 5.25 | PP | mano | seco | Selfie con letrero azul | A-cámara |
| 258 | 14:57.58 | 15:07.14 | 9.56 | PP | mano | seco | Selfie riendo con puño en la boca | A-cámara |
| 259 | 15:07.14 | 15:12.80 | 5.66 | PG | mano | seco | Chicos sentados al fondo con pixelado/mosaico | B-roll |
| 260 | 15:12.80 | 15:13.85 | 1.05 | PG | mano | whip | Barrido del pasillo hacia el piso y oscuridad antes del selfie | B-roll |
| 261 | 15:13.85 | 15:19.82 | 5.97 | PP | mano | whip | Selfie con pared curva blanca | A-cámara |
| 262 | 15:19.82 | 15:35.50 | 15.68 | PP | mano | seco | Selfie con letrero 'Divertilandia' | A-cámara |
| 263 | 15:35.50 | 16:07.35 | 31.85 | PP | mano | seco | Selfie en baño de cine, pared azul (31,8 s) | A-cámara |
| 264 | 16:07.35 | 16:07.53 | 0.18 | PP | mano | flash (negativo) | Fotograma en negativo (0,2 s) | gráfico |
| 265 | 16:07.53 | 16:16.91 | 9.38 | PM | fija | seco | Selfie sentado en sillón, mesa al frente | A-cámara |
| 266 | 16:16.91 | 16:30.94 | 14.03 | PM | fija | seco (salto con cambio de escala) | Selfie en sillón; cambia escala | A-cámara |
| 267 | 16:30.94 | 16:40.48 | 9.54 | PM | fija | seco (salto con cambio de escala) | Selfie en sillón; cambia escala | A-cámara |
| 268 | 16:40.48 | 16:44.67 | 4.19 | PM | fija | seco (salto con cambio de escala) | Selfie en sillón | A-cámara |
| 269 | 16:44.67 | 16:54.88 | 10.21 | PM | fija | seco | Selfie en sillón | A-cámara |
| 270 | 16:54.88 | 16:59.54 | 4.66 | PG | mano | zoom-transición (desenfoque morado) | Reutiliza metraje del gancho: mesa, galletas, chicos pixelados y flecha roja | B-roll |
| 271 | 16:59.54 | 17:01.37 | 1.83 | detalle | mano | seco | Piso y pies al correr | acción |
| 272 | 17:01.37 | 17:16.72 | 15.35 | PP | mano | seco | Selfie nocturno contrapicado, caminando | acción |
| 273 | 17:16.72 | 17:23.89 | 7.17 | PP | mano | seco | Selfie contrapicado en el Soriana | acción |
| 274 | 17:23.89 | 17:26.48 | 2.59 | PP | mano | seco | Selfie contrapicado en el Soriana | acción |
| 275 | 17:26.48 | 17:37.27 | 10.79 | PM | fija | seco | Estudio (cuero) | A-cámara |
| 276 | 17:37.27 | 17:53.62 | 16.35 | PP | mano | seco | Selfie contrapicado en el Soriana; subs | acción |
| 277 | 17:53.62 | 18:16.53 | 22.91 | PP | mano | FP | FP probable: mismo plano continuo en el Soriana (revisado a 1 fps) (se une a la toma anterior) | acción |
| 278 | 18:16.53 | 18:21.18 | 4.65 | PP | mano | FP | FP: verificado a 4 fps, la cámara solo baja al pecho (se une a la toma anterior) | acción |
| 279 | 18:21.18 | 18:38.52 | 17.34 | PP | mano | FP | FP: verificado, la cámara sube de nuevo a la cara (se une a la toma anterior) | acción |
| 280 | 18:38.52 | 18:45.20 | 6.68 | PP | mano | FP | FP: verificado a 4 fps, solo movimiento de cámara (se une a la toma anterior) | acción |
| 281 | 18:45.20 | 19:08.40 | 23.20 | PP | mano | FP | FP: movimiento de cámara contra tela (detección gradual) (se une a la toma anterior) | acción |
| 282 | 19:08.40 | 19:42.40 | 34.00 | PP | mano | FP | FP: movimiento de cámara contra tela (detección gradual) (se une a la toma anterior) | acción |
| 283 | 19:42.40 | 19:49.89 | 7.49 | PP | mano | FP | FP: movimiento de cámara contra tela (detección gradual) (se une a la toma anterior) | acción |
| 284 | 19:49.89 | 19:53.54 | 3.65 | PM | mano | seco | Cámara contra la camiseta, subs de diálogo | acción |
| 285 | 19:53.54 | 20:13.83 | 20.29 | PM | fija | seco | Estudio (cuero) | A-cámara |
| 286 | 20:13.83 | 20:34.57 | 20.74 | PM | mano | seco | Daniel dentro de camioneta de noche | A-cámara |
| 287 | 20:34.57 | 20:35.37 | 0.80 | pantalla negra/blanca | fija | negro | Pantalla negra (0,8 s) | gráfico |
| 288 | 20:35.37 | 20:37.70 | 2.33 | PM | fija | seco | Estudio (cuero) | A-cámara |
| 289 | 20:37.70 | 20:43.16 | 5.46 | PM | mano | seco | Daniel en camioneta, de perfil | acción |
| 290 | 20:43.16 | 20:53.20 | 10.04 | PM | fija | seco | Estudio (cuero) | A-cámara |
| 291 | 20:53.20 | 21:00.33 | 7.13 | POV | mano | seco | Calle nocturna pixelada (casa del seguidor) | B-roll |
| 292 | 21:00.33 | 21:13.81 | 13.48 | PM | mano | seco | Daniel en camioneta con lentes | A-cámara |
| 293 | 21:13.81 | 21:14.61 | 0.80 | pantalla negra/blanca | fija | negro | Pantalla negra (0,8 s) | gráfico |
| 294 | 21:14.61 | 21:17.89 | 3.28 | PM | mano | seco | Selfie en cuarto; sub 'no puedo creerlo panas' | A-cámara |
| 295 | 21:17.89 | 21:25.70 | 7.81 | PG | mano | seco | Recorrido por el cuarto: cama y set gamer | B-roll |
| 296 | 21:25.70 | 21:27.15 | 1.45 | PG | mano | seco | Setup gamer y silla | B-roll |
| 297 | 21:27.15 | 21:29.76 | 2.61 | detalle | mano | seco | Fuente china decorativa | B-roll |
| 298 | 21:29.76 | 21:32.62 | 2.86 | PG | mano | seco | Cama y escritorio de cristal | B-roll |
| 299 | 21:32.62 | 21:47.69 | 15.07 | PM | fija | seco | Estudio (cuero), agradece a la comunidad | A-cámara |
| 300 | 21:47.69 | 21:48.31 | 0.62 | pantalla negra/blanca | fija | negro | Pantalla negra (0,6 s) | gráfico |
| 301 | 21:48.31 | 22:01.79 | 13.48 | PM | mano | seco | Selfie en cuarto; subs 'de verdad no tienen una idea' | A-cámara |
| 302 | 22:01.79 | 22:05.14 | 3.35 | PM | mano | seco | Daniel se despide agachado sobre la mesa; subs | A-cámara |
| 303 | 22:05.14 | 22:10.31 | 5.17 | PM | fija | seco | Estudio (cuero) reflexión final | A-cámara |
| 304 | 22:10.31 | 22:10.96 | 0.65 | PG | mano | seco | Calle peatonal con Daniel caminando (montaje) | B-roll |
| 305 | 22:10.96 | 22:11.58 | 0.62 | PG | mano | seco | Plaza y catedral roja (montaje) | B-roll |
| 306 | 22:11.58 | 22:12.18 | 0.60 | PG | mano | seco | Puestos de tamales (montaje) | B-roll |
| 307 | 22:12.18 | 22:12.91 | 0.73 | detalle | mano | seco | Tacos de canasta (montaje) | B-roll |
| 308 | 22:12.91 | 22:14.50 | 1.59 | PM | mano | seco | Daniel sentado comiendo tamal (montaje) | B-roll |
| 309 | 22:14.50 | 22:19.12 | 4.62 | PM | fija | seco | Estudio (cuero) | A-cámara |
| 310 | 22:19.12 | 22:20.67 | 1.55 | PG | dron | seco | Dron: catedral y casco histórico (montaje con música) | B-roll |
| 311 | 22:20.67 | 22:22.42 | 1.75 | PM | mano | seco | Daniel comiendo gomitas (montaje) | B-roll |
| 312 | 22:22.42 | 22:24.36 | 1.94 | PG | dron | seco | Dron: azoteas de la ciudad | B-roll |
| 313 | 22:24.36 | 22:25.98 | 1.62 | PM | mano | seco | Selfie sonriente ante edificio rojo | B-roll |
| 314 | 22:25.98 | 22:27.51 | 1.53 | PG | mano | seco | Calle peatonal con Daniel caminando | B-roll |
| 315 | 22:27.51 | 22:29.48 | 1.97 | PG | mano | seco | Plaza con Daniel caminando y ciclista | B-roll |
| 316 | 22:29.48 | 22:32.80 | 3.32 | PM | mano | seco | Daniel acaricia un pug | B-roll |
| 317 | 22:32.80 | 22:36.47 | 3.67 | PG | dron | seco | Dron: plaza con árboles | B-roll |
| 318 | 22:36.47 | 22:40.01 | 3.54 | PG | dron | seco | Dron cenital: kiosco de la plaza | B-roll |
| 319 | 22:40.01 | 22:50.52 | 10.51 | PM | fija | seco | Estudio (cuero): 'la vida es como una ciudad peligrosa' | A-cámara |
| 320 | 22:50.52 | 22:53.59 | 3.07 | PG | fija | seco | Plaza con letras 'SALAMANCA' y hotel María Teresa | B-roll |
| 321 | 22:53.59 | 22:57.13 | 3.54 | PG | dron | seco | Dron cenital sobre kiosco; subtítulo 'la muy bella salamanca' | B-roll |
| 322 | 22:57.13 | 22:59.89 | 2.76 | PM | fija | seco | Estudio (cuero), despedida con selfie | A-cámara |

## Resumen de la tabla

- Filas de `tomas_v2.csv`: 322. Cortes añadidos `[AÑADIDO]`: 3 (33b, 54b, 54c). Falsos positivos (FP): 11 (T2, T105, T193, T254, T277, T278, T279, T280, T281, T282, T283 en numeración v2; TC 0:00.20, 4:33.60, 9:41.00, 14:45.80, 17:53.62, 18:16.53, 18:21.18, 18:38.52, 18:45.20, 19:08.40, 19:42.40).
- Tomas reales corregidas: 322 − 11 + 3 = **314** (mediana 2,94 s, media 4,39 s). La toma más larga es el plano continuo del Soriana, 17:37.27 a 19:49.89 (132,6 s): 4 FP duros y 3 graduales caen dentro de ese plano (cámara contra el cuerpo de Daniel, verificado a 4 fps en 18:15.5-18:20.5 y 18:36-18:41). El FP de 17:53.62 es probable pero solo revisado a 1 fps.
- FP no verificados a más de 1 fps: puede haber más entre cortes de selfies largos (p. ej. 16:16.91, 16:30.94, 16:40.48 los tomé como saltos con cambio de escala porque la cara cambia de tamaño entre hojas).
- Roles (filas): A-cámara 135, B-roll 88, acción 46, meme/clip de noticiero 28, gráfico 15, inserto/captura 12, reacción 1 (la reacción pura casi no existe: las reacciones van dentro de A-cámara y acción).
- Cortes de entrada (filas): seco 264 + 3 saltos con cambio de escala, whip 12 (incl. desenfoque morado), negro 8, flash blanco 7, glitch 4, zoom-transición 4, flash de negativo 3, filtro B/N 2. No hay disolvencias claras ni cortes por coincidencia (match) detectados.
- El detector de 5 fps no perdió transiciones en las hojas `min_*` salvo las 3 añadidas. Los 8 negros (0,4 a 3,4 s) funcionan como pausas dramáticas o separadores.
- Agrupación de filas: no se agrupó ninguna fila (cada fila conserva su T) para poder cruzar con `tomas_v2.csv`.

## Cambios suaves de `candidatos.csv` confirmados

| TC | qué es |
|---|---|
| 0:05.54 (0,30) | Globos/juguetes de colores aparecen en el borde derecho del Soriana (gancho_1, 4,25 a 5,75 s); parte física de la escena, sin gráfico añadido |
| 0:24.19-0:25.11 | Cadena de barrido azul, flash blanco y fundido a negro al final del montaje de noticias (T30, T31, T32) |
| 1:34.3 (0,22) | El HUD de dinero pasa del centro de la cabeza a la esquina superior derecha tras llegar a $300 (cambio gráfico) |
| 2:12.9-2:13.1 | Cambio entre capturas web con relámpago de negativo (T62 a T63) |
| 2:48.4 (0,27) | Zoom/acercamiento al letrero «COMPRO TU CABELLO»: el letrero crece de 2:46 a 2:50 (aproximación de cámara más recorte digital; no separable) |
| 3:05.6-3:05.7 | Flash blanco de transición a selfie sobreexpuesto (T79) |
| 3:07.3-3:07.4 | Cambio de locación y aparición del texto legal superior de Revolut (cambio gráfico) |
| 4:10.5 (0,25) | Barrido de salida antes de T100 |
| 5:25.2-5:25.3 | Destello solar (flare) entre T117 y T118 |
| 9:17.4 y 9:19.1 | Zoom digital progresivo en el selfie (la cara crece hasta el primerísimo plano de 9:21.96) |
| 11:21.6 (0,30) | Sacudida de cámara por la moto (movimiento, no gráfico) |
| 12:00.4-12:12.5 | Capa semitransparente de rodillos de tragamonedas sobre Daniel, aprox. 12:05 a 12:16.5 |
| 12:32.1 | Inserto de mano con tarjeta en la máquina |
| 14:42.8 (0,24) | Inicio del pixelado/mosaico de la persona de espaldas |
| 16:07.4-16:07.6 | Fotograma en negativo (inversión de color) de 0,2 s |
| 20:56.8 (0,20) | Fin del pixelado de la casa del seguidor (20:53 a ~20:57) |

Los demás candidatos (≈480) coinciden con movimiento de cámara, cambios de luz o subtítulos y no se verificaron uno a uno.

## graficos

# Gráficos y texto — 02_dt8-vlr2lyg

Precisión de TC: gancho (0 a 30 s) ±0,25 s (hojas gancho_* a 4 fps); resto ±1 s (hojas min_* a 1 fps) salvo las filas marcadas **[±0,1]**, medidas con fotogramas extra a 10-20 fps en `evidencia/02_dt8-vlr2lyg/extra/` (hud, giveaway, m300, objetivo, horas34, ventanas). Palabras citadas de `audio/voz.json` (Whisper; TC de inicio de palabra). Golpes de `audio/golpes.tsv` = subidas de nivel (LU), no se oyó el audio.

Convención: m:ss.s. «Tamaño rel.» = ancho aproximado respecto al ancho del cuadro. No se observó: marco tipo REC/cámara, tarjeta de suscripción ni pantalla final (el video termina en plano de estudio, 22:57 a 23:00). No hay capturas de redes sociales; las «capturas» son notas web de prensa.

## Gráficos añadidos por la edición

| entra | sale | dur | qué es | texto literal | posición | tamaño rel. | tipografía/rasgos | color | contorno/sombra | animación entrada/salida | sincronía |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0:01.50 | 0:03.30 | 1.8 | Flecha curva + etiqueta sobre los 3 chicos del fondo (gancho) | «3 extraños» | centro-izquierda, sobre la mesa | ~15 % | sans redonda gorda; el «3» sube curvado sobre «extraños» | texto blanco; flecha roja neón | texto con contorno negro grueso; flecha con halo rojo | flecha dibujada de punta a cabeza 1.5-2.0; texto aparece letra a letra y con rebote 2.25-2.75; sale con el corte T4 (3.32) | «tres» 2.04, «extraños» 2.28 (voz.json): el texto empieza 2.25, con la palabra; la flecha adelanta la voz ~0.5 s; sin golpe en golpes.tsv; no coincide con corte |
| 2.25 | 2.75 | 0.5 | Contorno rojo neón alrededor de los 3 sujetos | — | fondo, centro-izquierda | ~10 % | silueta recortada con resplandor | rojo | halo rojo | aparece con la etiqueta, sale al terminar la animación | junto a «extraños» (2.28) |
| 3.25 | ~7.0 | 3.75 | Reloj en pantalla (hora de la escena) | «9:59 PM» a «10:00 PM» | arriba a la derecha | ~12 % | fuente pixel/LED ancha, tipo marcador digital | blanco | contorno oscuro y sombra | cambio de dígito con parpadeo en 3.75; vibra con glitch en 6.75 | sin palabra clave; coincide con corte T4 (3.32) |
| 3.50 | 7.75 | 4.25 | Subtítulos del gancho | «creo que si me estan siguiendo» (3.5-5.5), «Ey» (5.5-6.0 y 7.0-7.75), «*corre*» (6.25-6.75) | abajo-centro | ~4 % altura de letra | sans gorda sin acentos ni mayúscula inicial | blanco; amarillo para «Ey» y «*corre*» | contorno negro grueso | suben desde abajo en 3.5 | voz «Creo que sí me están siguiendo» empieza en 4.18: el subtítulo sale 0.7 s antes; «Ey» y «*corre*» no están en el Whisper |
| 14.85 | 25.0 | 10.2 | Tratamiento de textura sobre montaje de noticias | — | cuadro completo | 100 % | grano de papel, viñeta, aberración cromática, glitch | tono verde-azulado | — | glitches en 15.72, 15.88, 24.14; barrido azul 24.54; flash blanco 24.76 | voz en off termina en 13.1 («Salamanca, Guanajuato»); luego sonido de archivo; golpes.tsv: ninguno en 14.85-25 |
| 22.14 | 22.52 | 0.4 | Tarjeta de «voz» de extorsionador | «VOZ Extorsionador / lamentablemente usted y su familia van a tener problemas con nosotros» | centro-izquierda, fondo negro | ~45 % | sans fina; «VOZ» roja en negrita; texto se escribe por palabras | rojo y gris claro | sin contorno; línea roja inferior | texto aparece palabra a palabra («van a» en 22.25) | audio de archivo mal transcrito por Whisper; sin golpe |
| 25.25 | 28.68 | 3.4 | Pantalla negra con voz | — | — | 100 % | — | negro | — | fundido a negro rápido en 25.1-25.25; corte seco a escena en 28.68 | voz «Y bueno, panas» 28.18; nivel baja de −10 a −18 LUFS 25-28 |
| 28.75 | 44.5 | 15.8 | Reloj de hora (contador) | «0:00 PM» a «5:00 PM» | arriba a la derecha | ~12 % | misma fuente pixel/LED | blanco | contorno oscuro | arranca «0:00», cambia a «1:00» y «5:00» entre 28.75 y 29.25 (glitch); persiste | la voz dice «5 de la tarde» en 30.08; el reloj anticipa ~0.8 s |
| ~33.6 (±1) | ~37.5 (±1) | ~4 | Rótulo de lugar sobre dron | «Salamanca, Guanajuato, México» | centro-izquierda | ~25 % | mono pequeña tipo máquina | amarillo verdoso | contorno negro fino | aparece por fundido | «salamanca» 32.56; el rótulo llega ~1 s después |
| 0:50 (±1) | 1:00 (±1) | ~10 | Subtítulos en mayúsculas de énfasis | «MIS MANOS SUDANDO», «PARA NADA BIEN.», «¡A LA MAQUINA!» | abajo-centro | ~4 % | mayúsculas sobre el estilo base | blanco | contorno negro | cambio de bloque | «máquina» 58.30; golpe 58.1 (+9.9 LU) |
| 1:22.0 (±1) | 1:25.0 (±1) | ~3 | Flecha roja + pixelado (censura) en motociclistas | — | centro-derecha sobre moto | ~10 % | flecha curva; mosaico sobre rostros 1:23-1:24.9 | rojo; mosaico gris | halo rojo | flecha entra en 1:22; mosaico entra 1:23 | «para no llamar la atención / a miradas innecesarias» 1:20-1:24 |
| **1:29.45 [±0,1]** | ~1:34.3 (±0,3) en pastilla central | 4.9 | **HUD de dinero (contador animado)** | «$0» sube a «$300» (1:31.4 $1; 1:31.5 $4; 1:31.6 $12; 1:31.7 $26; 1:31.8 $47; 1:31.9 $75; $254 en 1:32; $297 en 1:33; $300 en 1:34) | nace sobre la cabeza (centro-derecha) y desde ~1:34.3 pasa a la esquina superior derecha | ~20 % al nacer; ~8 % en esquina | pastilla azul brillante redondeada con número en fuente pixel/arcade | pastilla azul con degradado, número blanco | resplandor azul exterior, borde claro | aparece con destello azul sobre la cabeza; la cifra sube rápido; encoge y viaja a la esquina | «300» 93.0 y «pesitos» 93.7: la cuenta llega a $300 en 1:33.9, con la voz; cuenta empieza 1.5 s antes; golpe 89.0 (+8.0) 0.45 s antes; candidato suave 1:34.3 |
| 1:34.3 | 21:32 (intermitente) | — | HUD de dinero en esquina (estado persistente) | $300 (1:34 a 5:05); $284 (5:08) y $270 (5:10 a 5:44); $285 (5:45) y $290 (5:46 a 9:40); $260 (9:42 a 11:35); $60 (11:37 a 12:36); $12 (12:40) y $0 (12:41 a 21:32) | arriba a la derecha | ~8 % | igual que arriba | igual | igual | cambia el número con animación de contador | $300→$270 durante «compré estas 3 bolsitas...» (5:05-5:11); →$290 con «conseguí 20 pesos» (5:42); →$260 con «me costó 30 pesitos» (9:34-9:39); →$60 con «acabo de meter 200 pesos» (11:34); →$0 con «gasté mis últimos pesos» (12:36-12:41). Ausente en planos de estudio, infografías y montaje final |
| 1:53.0 (±1) | 1:58.0 (±0,5) | ~5 | Infografía 3D: cuadrícula azul con ficha-mapa de Guanajuato («SALAMANCA»), 3 personas, número y X | «34 HORAS» | centro | 40-60 % | mapa blanco brillante en tarjeta azul; números rojos 3D con extrusión y resplandor | azul/blanco; texto rojo | resplandor rojo | mapa entra con el corte T54 (1:52.83); personas entran ~1:55 (±0.5); «34 HORAS» aparece en 1:56.3 [±0,1], nítido en 1:56.7 y la X roja (dos cubiertos cruzados) se dibuja en 1:56.8-1:57.3 | «persona» 115.2, «cada» 115.6, «34» 116.04, «horas» 116.74: el texto entra 0.25 s tras «34»; sin golpe |
| 1:58.0 (±0.5) | 2:02.0 | ~4 | Periódico «CORREO» flotante | «Aumenta 50% extorsión en Salamanca y se convierte en principal foco de inseguridad» | centro | ~60 % | titular serif de diario; recorte con sombra | blanco/negro; resaltado amarillo | sombra suave | entra con desenfoque/flash 1:58.0 y se desliza; resaltado amarillo en 1:59 | «extorsiones» 118.3, «50» 119.9: periódico entra 0.3 s antes de «extorsiones» |
| 2:02.0 (±0.5) | 2:06.0 | ~4 | Campo de fútbol con cinta amarilla/negra, X rojas y fotos | recorte: «Masacre en Salamanca: Revelan que Asesinato de 11 fue Por Disputa» | centro | ~70 % | ícono de campo 3D; cinta | gris/amarillo; X rojas | sombra | las X rojas se dibujan una a una 2:03.0-2:05.0 (2 en 2:03, 6 en 2:04, todas en 2:05) | «mataron 11 personas» (11 en 124.66 = 2:04.7): X coinciden con la cifra |
| 2:06.0 | 2:17.7 | 11.7 | Montaje de capturas de notas web (7 capturas) | 2:06.2 «...detenidos», 2:06.9 «Masacre en el centro de Salamanca: ... muertos, dos heridos y un secuestrado», 2:07.6 «Masacre en Guanajuato: asesinan a 15 personas en un ataque armado en un bar», 2:08.2 «Masacre deja cinco muertos en Salamanca; dos eran adolescentes», 2:08.8 funeral, 2:10-2:12.9 «Bares de Salamanca reciben amenazas de extorsión y autoridades activan operativo nocturno» (resaltado amarillo), 2:13-2:17.7 «Observatorio Ciudadano Unidos por Salamanca... más de 800 carpetas de investigación» | cuadro completo | 100 % | capturas de Chrome/web | blanco crema, resaltado amarillo | sombra suave y recorte inclinado | cambios cada 0.6-0.9 s, parpadeos en negativo en 2:09.76 y 2:12.93; zoom lento en 2:13.2-2:17.7 | «masacres» ~2:07.9, «cuatro bares» ~2:10.6, «más de 900 carpetas» ~2:15.9 (SRT 2:07.86-2:15.98): captura del bar aparece ~0.5 s antes de «cuatro bares» |
| 2:44.75 | 2:46.3 | 1.6 | Filtro blanco y negro en selfie | — | cuadro completo | 100 % | desaturación total | gris | — | corte seco dentro y fuera | «¿cómo?»; sin palabra clave |
| 3:06.1 | 4:06.0 | 60 | Línea legal de Revolut | «...requisitos de contratación, comisiones, términos y condiciones en https://www.revolut.com/es-MX/legal/. Producto garantizado por el IPAB hasta 400 mil UDIS por persona, por banco www.gob.mx/ipab» | arriba, ancho completo, 2 líneas | ~2 % altura | monoespaciada diminuta | gris claro / blanco | sin contorno claro | persistente | durante el bloque de patrocinio (SRT 3:06-4:06) |
| 3:09.0 (±0.5) | 3:10.8 (±0.5) | ~1.8 | Pegatinas de billetes verdes y cajeros automáticos alrededor de la cabeza | — | alrededor de la cabeza | ~40 % | íconos 3D con degradado y brillo | verde lima; azul | halo verde | estalla alrededor de la cabeza y se dispersa | «me dé más por mi dinero» (SRT 3:08.3-3:14.1); golpe 3:07.5 (+10.7) y 3:12.4 (+10.0) |
| **3:15.80 [±0,1]** | **3:17.60 [±0,1]** | 1.8 | **«GIVEAWAY» 3D con confeti** | «GIVEAWAY» | arriba/centro, ancho completo, **detrás de la cabeza** | ~90 % | letras 3D gordas con bisel y brillo (estilo gaming) | cian/turquesa; confeti multicolor; sprites blancos (consola y caja) | brillo exterior | desenfoque de entrada con confeti en 3:15.8 (frame de 195.8), letras completas 3:16.3; sale **seco con el corte T86 (3:17.65)** | «giveaway» 196.98: el gráfico entra 1.2 s antes de la palabra; coincide con corte de salida T86; golpe 3:18.1 (+8.0) 0.5 s después |
| 3:17.80 [±0,1] | 3:25.8 (±0.5) | ~8 | Maqueta de iPhone con app de Revolut | lista de gastos y detalle «−$29.50» (7-Eleven) | izquierda; entra desde abajo-izquierda | ~25 % ancho; ~55 % alto | iPhone oscuro con pantalla de app | negro/gris con verde y rojo | sombra suave | desliza desde abajo en 3:17.8-3:18.1; detalle de transacción en 3:22.8 | «Desde la app puedo ver todos mis gastos en tiempo real» (197.7 «Desde»): entra con la frase |
| 3:26.8 (±0.5) | 3:29.9 (±0.5) | ~3 | Calendario «Noviembre» 2026 | «Noviembre» | izquierda | ~15 % | hoja de calendario 3D con fechas | blanco; cabecera roja | sombra | pop con rebote | «¿Ustedes ya saben en qué gastar en noviembre?» 206.4; «noviembre» 208.2 (3:28.2): entra 1.2 s antes de la palabra |
| 3:39.0 (±0.5) | 3:40.0 (±0.5) | ~1 | Emoji globo terráqueo 3D | — | derecha | ~12 % | emoji 3D | azul/verde | sin contorno | pop | «México» 219.98 (3:40.0): sale cuando se dice |
| 3:50.9 | 3:59.8 | 8.9 | Código QR y enlace de descarga | «Link: https://get.revolut.com/e9Jc/inf-jdaniel-mxq326-ytv3» | abajo-izquierda | QR ~10 %; texto ~35 % ancho | mono pequeña | blanco; QR blanco y negro | contorno negro | aparece con el corte T94 (3:50.93) | voz «así que panas descarguen revolut con mi link» (~3:50.8-3:53.8) |
| 3:56.0 (±0.5) | 3:59.8 | ~3.8 | PS5 y carátula GTA VI con confeti | — | izquierda y derecha de la cabeza | ~25 % | sprites 3D con brillos | blanco; colores del juego; confeti | brillo | pop con confeti | «playstation 5» 237.1 (3:57.1); «gta 6» 239.0 (3:59.0); golpe 3:57.4 (+8.6) |
| **4:03.40 [±0,1]** | **4:04.80 [±0,1]** | 1.4 | **«$300 MXN» gigante con lluvia de billetes** | «$300 MXN» | centro, sobre el pecho y la cara | ~70 % | fuente gorda geométrica con bisel; «MXN» más pequeña | verde lima | sombra verde oscuro, resplandor | entra con motion blur de escala en 4:03.4-4:03.5; los billetes caen hasta 4:05.0; sale con barrido/estela horizontal 4:04.55-4:04.80 | «300» 243.1 (4:03.1), «pesos» 243.5: aparece 0.3 s después de «300»; sin golpe (golpes 4:00.0 y 4:07.3) |
| **4:33.45 [±0,1]** | **4:38.95 [±0,1]** | 5.5 | **Tarjeta «OBJETIVO»** con texto en pantalla | «OBJETIVO» + «conseguir un producto y revenderlo hasta duplicar el dinero» + ícono de tienda | arriba-centro (título) y centro (cuerpo) | título ~30 %; cuerpo ~55 % | título extrabold con relleno brillante; cuerpo sans gorda; tienda emoji 3D | título amarillo-verdoso; cuerpo blanco | resplandor amarillo en el título; contorno negro | fondo oscurecido y desenfocado desde 4:33.5; «OBJETIVO» letra a letra 4:33.45-4:34.1; cuerpo aparece palabra a palabra 4:33.9-4:35.2; tienda en 4:34.3; sale con fundido 4:38.3-4:38.95 | «Así que, bueno, panas» 273.3: el título aparece 0.15 s antes; «misión» antes (4:25.8); golpe 278.0 (4:38.0) cerca de la salida |
| 5:07.0 (±1) | 5:10.0 (±1) | ~3 | HUD baja de $300 a $284 y $270 | «$284», «$270» | esquina superior derecha | ~8 % | igual | igual | igual | contador | ver fila HUD persistente |
| 6:37.0 (±0.5) | 6:41.5 (±0.5) | ~4.5 | Texto narrativo en lugar de voz | «mientras realizaba las tomas, me di cuenta que los hombres de la camioneta sin placas se acercaban a mi por lo que decidi ingresar a la iglesia» | centro, 3 líneas | ~45 % ancho | mono tipo máquina | amarillo | contorno negro | aparece completo | sin voz (hueco 6:36.9-6:42.0 en voz.json) |
| 8:58.0 (±1) | 8:59.9 (±1) | ~2 | Flecha roja neón sobre patrulla | — | centro-izquierda | ~8 % | flecha curva | rojo | halo rojo | dibujada | sin palabra clave; coincide con inserto T180 (8:58.0) |
| ~11:36.0 | ~11:40.0 | 4 | HUD $260 baja a $207 y $60; aparece 2.º HUD rojo «$0» grande y se va a esquina | «$207», «$60», «$0» | centro y luego esquina superior derecha (2.º HUD debajo del primero) | ~15 % y luego ~7 % | pastilla roja al lado de la azul | rojo con borde claro | resplandor rojo | 2.º HUD nace en 11:37 con pulso rojo en el centro y viaja a la esquina en 11:40 | «literalmente casi todo mi dinero» 11:37-11:39 |
| ~11:42.0 | ~12:21.5 | ~40 | 2.º HUD (crédito del casino) sube: $84, $200, $303, $350 | «$84», «$200», «$303», «$350» | esquina superior derecha, debajo | ~7 % | igual | rojo | igual | contador | «recargas 200 pesos... te dan 150 pesos extras» 11:42-11:46 (SRT) |
| ~12:05 | ~12:16.5 | ~11.5 | Capa semitransparente de rodillos de tragamonedas (cerezas, 2, WILD, BONUS) sobre Daniel | «WILD», «BONUS», «2» | cuadro completo | 100 % | íconos de slot a 50 % opacidad, tonos morado/magenta | magenta-morado | — | fundido de entrada y salida | «vamos, vamos, vamos» (12:04) y «rápido, rápido» (12:12-12:16) |
| ~12:22.0 | — | — | 2.º HUD pasa a «$1» | «$1» | esquina | ~7 % | igual | rojo | igual | cae de $350 a $1 | «acabamos de perder todo el dinero» 12:26 (4 s después) |
| 12:34.9 | 12:36.0 | ~1.1 | Subtítulo en mayúsculas | «ESTAMOS PODRIDOS» | abajo-centro | ~4 % | mayúsculas gordas | blanco | contorno negro | corte | «¡Estamos podridos!» 755.02 (12:35.0): sincronía exacta; golpe 12:34.9 (+8.7) |
| 14:43.0 | 14:47.5 | ~4.5 | Pixelado (mosaico) de la persona y pasillo | — | cuadro completo | 100 % | mosaico grueso | color natural | — | pixelado desde el inicio de la toma; se afina hacia 14:46 | candidato suave 14:42.8; sin palabra clave |
| 15:07.1 | 15:13.0 | ~6 | Pixelado sobre los chicos sentados | — | centro | ~12 % | mosaico en la región | color natural | — | persistente durante la toma T254 | «chavos que me estaban viendo raro» |
| 16:07.35 | 16:07.55 | 0.2 | Fotograma en negativo | — | cuadro completo | 100 % | inversión de color | negativo | — | flash de 0.2 s | candidato 16:07.4-16:07.6; sin palabra |
| 16:55.0 (±0.5) | 16:59.5 (±0.5) | ~4.5 | Reutiliza el gancho: flecha roja y mosaico sobre los chicos (sin el texto «3 extraños») | — | centro-izquierda | ~10 % | idem gancho | rojo | halo rojo | flecha dibujada | «son esos chavos que están ahí» 16:54-16:59 |
| 20:53.0 | 20:57.0 | ~4 | Pixelado de la calle y casa (domicilio) | — | cuadro completo | 100 % | mosaico que se afina | color natural | — | mosaico a imagen nítida | «aquí afuera de la casa del seguidor» 20:53 |
| 22:54.0 (±1) | 22:56.5 (±1) | ~2.5 | Subtítulo del cierre sobre dron cenital | «la muy bella salamanca» | izquierda-centro | ~25 % ancho | mono amarilla | amarillo | contorno negro | fundido | «la muy bella Salamanca» ~22:53-22:56 (SRT) |

Filas no incluidas porque son físicas o de la fuente: carteles de la calle («COMPRO TU CABELLO», «BOTÓN DE ENLACE CIUDADANO», fichas de desaparecidos), rótulos de noticieros (cintillos «12 asesinados en 1 hora», «5 PERSONAS ASESINADAS»), pantallas de tragamonedas y reloj/ticker superior de los clips de noticias.

## Subtítulos (estilo, descrito una vez)

- Fuente: sans-serif gorda y redondeada (tipo Poppins/Montserrat extrabold), sin acentos, sin inversión de signos, en minúscula (mayúscula solo en énfasis). [inferido por la forma de las letras]
- Color: blanco; amarillo para voces de terceros y efectos entre asteriscos.
- Contorno: negro grueso con sombra (≈3 a 4 px a 1080p). Posición: abajo-centro, ~88 a 93 % de la altura. Tamaño: ~4 a 5 % de la altura.
- Bloques: 1 línea, 3 a 7 palabras, cambio cada 1.2 a 2.5 s; sin resaltar palabra a palabra (no hay efecto karaoke). Entrada: suben desde abajo en el gancho (3.50).
- Cambios de estilo y anomalías: amarillo en «Ey» y «*corre*» (5.5-7.75); mayúsculas en 0:50-1:00 («MIS MANOS SUDANDO», «PARA NADA BIEN.», «¡A LA MAQUINA!»), 8:50-8:52 («ESTAN GRABANDO», amarillo) y 12:34.9-12:36.0 («ESTAMOS PODRIDOS»); amarillo en diálogos de terceros 5:17-5:40 (gomitas), 18:43-19:53 (los seguidores) y «*cambie el tema por si llamaban a alguien*» 19:50; texto de máquina de escribir amarillo en 6:37-6:41.5 y 22:54-22:56.
- Ausentes (aprox. ±1 s): 0:07-0:28 (voz en off y noticias), 0:30-0:44, 1:25-1:37, 1:42-1:47, 1:53-2:23, 2:33-2:37, 3:10-3:32, 4:07-4:53, y casi todo el estudio fuera de 1:07-1:13, 1:48-1:52 y 2:24-2:32.
- [NO REVISADO: cobertura exacta de subtítulos segundo a segundo fuera de los rangos citados.]

## roto

# Rotoscopia y máscaras — 02_dt8-vlr2lyg

Precisión: gancho ±0,25 s; resto ±1 s; la fila de GIVEAWAY ±0,1 s (fotogramas a 20 fps en `extra/ventanas.png`). Todo es observado en fotogramas fijos a 1 a 20 fps; el método de recorte siempre es inferido.

| entra | sale | dur | qué se recorta | delante | detrás | cómo entra/sale | observado vs inferido |
|---|---|---|---|---|---|---|---|
| 0:02.25 | 0:02.75 | 0.5 | Silueta de los 3 chicos del fondo (mesa de la plaza) con contorno rojo neón | Los 3 sujetos (contorno) | Escena de la plaza; etiqueta «3 extraños» encima | Contorno aparece con la etiqueta (2.25) y sale al terminar la animación (~2.75) | Observado: halo rojo alrededor de figuras; inferido: máscara/rotoscopia o recorte con IA por segmentación; no se ve un borde exacto a 4 fps |
| 3:15.80 | 3:17.60 | 1.8 | Daniel (cabeza y torso) recortado frente a «GIVEAWAY» | Daniel: su cabeza tapa las letras «EA» (se ve «GIV…WAY») | Texto 3D «GIVEAWAY» con confeti y sprites; paisaje | Texto entra con desenfoque en 3:15.8, sale con el corte T86 (3:17.65) | Observado a 20 fps (3:17.2-3:17.6): la cabeza oculta el centro del título de forma estable, con pelo y hombros delante; inferido: máscara de persona (segmentación automática) |
| 3:09.0 | 3:10.8 | ~1.8 | Pegatinas de billetes y cajeros alrededor de la cabeza | Daniel o los stickers (orden **[NO CONCLUYENTE]** a 1 fps) | Fondo del jardín | Estallan alrededor de la cabeza y se dispersan | No concluyente: a 1 fps no se distingue si pasan por detrás de la cabeza |
| 3:56.0 | 3:59.8 | ~3.8 | PS5 y carátula GTA VI con confeti a los lados de la cabeza | **[NO CONCLUYENTE]** | Muro blanco | Pop con confeti | No concluyente (1 fps) |
| 4:03.40 | 4:04.80 | 1.4 | «$300 MXN» y lluvia de billetes sobre Daniel | **Gráfico delante de Daniel** (el número tapa su cara y pecho; sin recorte) | Daniel | Entra con motion blur, sale con estela horizontal | Observado (m300.jpg, 20 fps): no hay recorte; el texto cubre la cara. Se lista como contraejemplo: no hay máscara |
| 4:33.45 | 4:38.95 | 5.5 | «OBJETIVO» y texto: fondo oscurecido y desenfocado | Texto y emoji | Plano completo (Daniel + fachada) | Oscurecimiento y desenfoque desde 4:33.5; vuelve a nitidez 4:38.3-4:38.95 | Observado (objetivo.jpg): desenfoque y oscurecimiento son de cuadro completo; Daniel también se ve borroso, por lo que no es máscara selectiva; en 4:38.5 Daniel recupera nitidez a la vez que el fondo |
| 1:23.0 | 1:24.9 | ~2 | Mosaico sobre rostros de motociclistas | Mosaico | Calle | Aparece con la flecha roja en 1:22 | Observado: mosaico localizado a los rostros; inferido: máscara con seguimiento (tracking) manual o automático |
| 8:58.0 | 8:59.9 | ~2 | Flecha roja sobre patrulla (no recorte) | Flecha | Patrulla | Dibujada | Observado: es un trazo, sin máscara |
| 14:43.0 | 14:47.5 | ~4.5 | Mosaico en toda la escena (persona de espaldas) | Mosaico | — | Mosaico desde el inicio de la toma, se refina hacia 14:46 | Observado: cuadro completo, sin máscara selectiva |
| 15:07.1 | 15:13.0 | ~6 | Mosaico sobre los chicos sentados | Mosaico | Pasillo del centro comercial | Persistente dentro de T254 | Observado: localizado en los sujetos, con ligero movimiento; inferido: tracking de máscara |
| 16:55.0 | 16:59.5 | ~4.5 | Reutiliza el gancho: flecha + mosaico en los chicos | Mosaico/flecha | Mesa y plaza | Igual al gancho | Observado; mismo método que el gancho |
| 20:53.0 | 20:57.0 | ~4 | Mosaico sobre calle y casa (domicilio de seguidor) | Mosaico | — | Pixelado que se afina hasta quedar nítido | Observado: cuadro completo, sin máscara selectiva |
| 12:05 | 12:16.5 | ~11.5 | Capa de rodillos de tragamonedas semitransparente sobre Daniel | Capa a ~50 % de opacidad | Daniel | Fundido de entrada y salida | Observado: mezcla de capa, no es recorte |

Notas:
- No se vieron recortes tipo pegatina con borde blanco, congelados de Daniel («freeze + cutout») ni textos que pasen por detrás de objetos reales, salvo el caso de GIVEAWAY.
- La detección de profundidad en 1 fps es limitada: los demás textos 3D (34 HORAS, OBJETIVO, calendario, globo) no mostraban oclusión visible.
- [NO REVISADO a más de 1 fps: 3:09-3:10 y 3:56-3:59, para decidir si hay oclusión.]

## sonido

# Sonido — 02_dt8-vlr2lyg

Fuentes: `audio/loudness.tsv`, `golpes.tsv`, `silencios.txt`, `voz.json/srt`, espectrogramas `espectro_00-04` y las hojas. **No se oyó el audio**: todo lo no textual es inferencia de nivel o espectro. No se inventan nombres de pistas: solo «música/efecto» como categoría.

## Resumen de sonoridad

- Integrada −14.1 LUFS; rango de loudness 7.9 LU; pico +2.0 dBFS (true peak sobre 0: riesgo de recorte).
- Mediana momentánea por minuto (min 0 a 22, LUFS): −11.8, −14.4, −15.0, −14.1, −13.4, −14.9, −16.2, −15.4, −17.1, −17.1, −16.2, −16.1, −15.1, −18.5, −15.1, −17.6, −16.1, −17.5, −20.4, −17.6, −15.8, −16.0, −13.7. El gancho (min 0) es 3 a 6 LU más fuerte que el cuerpo; el min 18 es el más bajo (−20.4, tramo del Soriana); el cierre sube a −13.7.
- Los primeros ~0.3 s marcan −120.7 por calentamiento de la ventana (artefacto, no silencio); a 0.4 s el nivel es −7.2 LUFS.
- Silencios: un solo hueco en `silencios.txt`, 1245.49-1245.76 s (20:45.5 a 20:45.8), 0.26 s, dentro del plano de estudio (T281 original), por debajo del umbral de 0.4 s.
- Whisper no devolvió etiquetas «(música)».

## Eventos

| TC | tipo | evidencia | qué pasa |
|---|---|---|---|
| 0:00.4-0:25 | música/ambiente [INDIRECTO] | espectrograma 00: energía sostenida 20-130 Hz; nivel −7.2 LUFS en 0.4 s | Cama grave continua bajo el gancho (música o zumbido); la voz entra encima |
| 0:00-4.18 | voz en off [TEXTO] | voz.json: «Este soy yo siendo perseguido por tres extraños…» | Narración posterior sobre imagen del gancho; la voz directa empieza en 4.18 |
| 2.04-2.92 | voz [TEXTO] | «tres» 2.04, «extraños» 2.28 | Coincide con la etiqueta gráfica «3 extraños» |
| 3.5-7.75 | voz directa [TEXTO] | «creo que si me estan siguiendo», «Ey», «corre» (subtítulos) | Voz de la escena original |
| 11.74 | voz en off [TEXTO] | «Salamanca, Guanajuato» | Sobre el dron |
| 13-25 | audio de archivo ruidoso [TEXTO] | Whisper transcribe texto ruidoso/inconexo | Audio de los clips de noticias (voces superpuestas) |
| 22.1-22.5 | voz de archivo [TEXTO] | «lamentablemente usted y su familia van a tener problemas con nosotros» | Voz anónima de extorsionador; coincide con la tarjeta gráfica |
| 24.2-25.1 | transición [INDIRECTO] | barrido azul 24.54 y flash 24.76 en imagen; golpes.tsv sin onsets claros | Posible whoosh/impacto de transición; no verificado |
| 25.3-28.7 | atenuación [INDIRECTO] | nivel cae de −10.5 a −18.7 LUFS en la pantalla negra | Fundido de salida o ducking de la cama durante el negro |
| 0:28.1 | golpe | golpes.tsv: +10.6 LU en 28.1 | «Y bueno, panas» 28.18; la voz arranca sobre negro y el golpe es la voz |
| 0:36.7 y 0:37.8 | golpe | golpes.tsv; 37.8 ≈ corte T 37.65 | Onsets de voz o efecto en cambio a selfie |
| 0:58.1 | golpe | golpes.tsv +9.9 LU; «máquina» 58.30 [TEXTO] | Énfasis de voz en «¡A la máquina!» |
| 1:29.0 | golpe | golpes.tsv +8.0 LU | Cae 0.45 s antes de que nazca el HUD (1:29.45) y 4 s antes de «300» (93.04); posible efecto de aparición del contador [INDIRECTO] |
| 1:29.5-1:34.0 | efecto de contador [INDIRECTO] | HUD cuenta $0 a $300 en imagen; sin evidencia de audio | Probable sonido de monedas/contador; no verificado |
| 3:07.5 | golpe | golpes.tsv +10.7 LU | Cerca del corte T81 (3:07.25) |
| 3:12.4 | golpe | golpes.tsv +10.0 LU | Cerca del corte 3:12.01 (tarjeta Revolut) |
| 3:15.8-3:17.6 | efecto probable [INDIRECTO] | gráfico GIVEAWAY con confeti; golpe 3:18.1 (+8.0) | Posible impacto/aplauso; el golpe llega 0.5 s tras la salida del gráfico |
| 3:45.34 | golpe | golpes.tsv (225.5) | Corte a pantalla de celular T92 |
| 3:57.4 | golpe | golpes.tsv +8.6 LU; «playstation» 237.14 [TEXTO] | Sobre PS5/GTA VI |
| 4:03.4 | sin golpe | golpes.tsv no marca nada en 243.1-243.5 | «$300 MXN» entra sin onset detectable; pico de nivel ausente (sin efecto fuerte) [INDIRECTO] |
| 4:38.0 | golpe | golpes.tsv (278.0) | Cerca de la salida de OBJETIVO |
| 6:36.9-6:42.0 | hueco de voz | voz.json; nivel −16.1 LUFS | Texto en pantalla sin voz; queda ambiente o música [INDIRECTO] |
| 7:00.6-7:09.2 | ambiente de iglesia [INDIRECTO] | espectrograma 01: estructura de bandas 7:00-7:12; −15.1 LUFS | Reverberación de la nave y pasos |
| 10:29.8-10:33.6 | silencio relativo | nivel −24.9 LUFS, sin voz | Tramo muy bajo (caminata) |
| 10:58-11:00 | barrido [INDIRECTO] | espectrograma: barrido diagonal de 2 a 4 kHz; «¡Casino!» 657.34 [TEXTO]; whip al letrero | Posible whoosh o riser |
| 11:51.1-11:57.3 | ruido de casino | nivel −11.6 LUFS sin voz | Ambiente fuerte de sala [INDIRECTO] |
| 11:50-12:35 | sonidos de tragamonedas [INDIRECTO] | espectrograma: franjas armónicas | Máquinas/melodías de casino |
| 12:18.1-12:26.2 | casino fuerte | −11.3 LUFS medio, máx −3.6 | Sonidos de las máquinas durante la pérdida |
| 12:34.9 | golpe | golpes.tsv +8.7 LU; «¡Estamos podridos!» 755.02 [TEXTO] | Exclamación de voz |
| 14:38.5-14:42.9 | silencio relativo | −24.5 LUFS | Tramo bajo antes del pixelado |
| 17:45.0-17:53.5 | silencio relativo | −22.0 LUFS | Tensión en el Soriana |
| 18:29.2-18:33.6 | silencio relativo | −27.8 LUFS (el más bajo) | Pausa de voz; solo ruido de ambiente |
| 18:34.5-18:43.1 | silencio tenso | −24.1 LUFS | Pausa antes de la persecución |
| 18:40 en adelante | piso de ruido cambia [INDIRECTO] | espectrograma: cae el piso grave | Cámara contra el cuerpo/bolsillo; el micrófono pierde ambiente |
| 18:44.3 | golpe | golpes.tsv +15.2 LU, −7.3 LUFS; «si jaja si soy» [TEXTO] | El mayor salto del video: voz fuerte de un seguidor |
| 19:35.9-19:52.7 | hueco de voz | −17.7 LUFS | Diálogo amortiguado |
| 20:34.57 | corte a negro [INDIRECTO] | hueco oscuro en espectrograma ~20:35; fotograma negro | Corte de audio con el negro |
| 22:18.9-22:39.7 | música [INDIRECTO] | 20.8 s sin voz a −12.8 LUFS constante (máx −10.4) | Cama musical bajo el montaje final |
| 22:22.4-fin | música rítmica [INDIRECTO] | espectrograma 04: líneas horizontales densas y rítmicas | Entra el pulso musical con el dron |

Notas:
- Golpes de 1190.2 s (19:50.2) y 1124.3 s (18:44.3) son picos de voz en el Soriana.
- No se detectaron efectos de pantalla (whoosh, pop) verificables; las sincronías gráfico-golpe son pocas: GIVEAWAY, $300 MXN y OBJETIVO no tienen golpe en el instante de entrada.
- [NO REVISADO: audio no escuchado; sin separación voz/música.]


---
# Video 03_rRrL1UKjXS8

## resumen_registro

# resumen_registro.md — 03_rRrL1UKjXS8 "Compré Una Moto Con $1 Peso" (34:16)

- Cobertura: abiertas gancho_1-4, min_000-034, tomas_001-013 y espectro_00-06 (una vez cada una); [NO REVISADO: ninguno]. Extra: 24 hojas a 10 fps en evidencia/03_rRrL1UKjXS8/extra (g01-g15, g09b, g10c, g12c, g14c).
- tomas.md: 397 filas del detector, 22 FP (destellos, glitch, gráficos), 2 tomas añadidas por barrido/desenfoque ocultos (0:15.7 y 15:47); real corregido ~377 (el detector decía 384). Mediana 3.04 s. Toma más larga 77.6 s a 29:36.
- Gancho 0-30 s: estructura clara: moneda (0-1.4) → EN UNA MOTO DEPORTIVA + TIEMPO 3D (1.5-4.7) → promesa a cámara (4.8-7.6) → HUD rojo (7.7-10.9) → reacción B/N → sticker niño pelón (16.4) → calendario (18.5).
- graficos.md: 14 gráficos medidos a ±0.1 s; resto por min_* (±1 s). Estilo repetido: pill de dinero verde amarillento arriba-derecha, texto verde neón con billetes para cifras grandes, rótulos de empleos, tarjetas de tarea, stickers con pop.
- roto.md: no hay rotoscopia de persona; los gráficos van delante de la cara. Único efecto con profundidad: escena 3D de TIEMPO/moto (1.7-4.7 s).
- sonido.md: -13.3 LUFS, pico +2.1 dBFS (clipping), LRA 8.8; 3 silencios (17:24, 31:08, 32:49), los dos últimos coinciden con fotogramas negros; música rítmica débil con ventanas on/off; música/ritmo INDIRECTO (el texto no marca música).
- Dudas: 1) clasificación de FP en flashes 5:11-5:20 (fotos de stock) ±3 filas; 2) salida exacta de G13 (LA PAZ), G8 pill y tarjeta partida 9:22.7 no medidas; 3) los cortes ocultos añadidos son ±1 s; 4) en tomas largas no se buscaron cortes internos más allá de min_*. 
- Corrección pendiente: encuadre/movimiento/contenido de tomas.md está a nivel de escena (segmentos de ~1-60 s), no por toma individual.

## tomas

# tomas.md — 03_rRrL1UKjXS8 "Compré Una Moto Con $1 Peso" (34:16)

Fuente: evidencia/03_rRrL1UKjXS8/tomas_v2.csv (397 filas: 383 duro, 13 gradual, 1 inicio) cruzada con las 35 hojas min_*, 13 hojas tomas_* y 4 gancho_*. Numeración T = columna n de tomas_v2 (NO la de tomas.csv, que tiene 384 filas y difiere). Encuadre/movimiento/contenido salen de la tabla de escenas hecha por mí en min_* (observado, resolución de ~1 s); el rol es mío. Los cortes que no aparecen en el CSV se añaden como `T<n>b [AÑADIDO]`.

## Resumen de conteo
- Filas del detector (tomas_v2): 397. Falsos positivos (FP) marcados: 22 (destellos blancos/naranjas, glitch B/N, graficos de TIEMPO y burst de dinero, etiquetas, fundidos entre inserciones). Candidatos de FP: 3:26.2, 3:26.6, 3:34.4, 3:34.9, 4:04.2, 4:14.2, 4:14.8, 5:11.4, 5:14.2, 5:14.8, 5:16.0, 5:20.2, 5:20.8, 13:39.8, 15:22.0, 15:22.5, 15:48.9, 15:49.4, 23:03.0, 0:00.2 (burst), 34:10.2 (flash final), 34:10.8 (estela de luz). Son cambios de imagen por gráfico/efecto, no cambio de plano; algunos (5:11.4 y 5:16.0 fotos de stock Ford/Honda) son inserciones reales dentro del mismo gesto de edición, por lo que su clasificación como FP es INDIRECTA.
- Tomas añadidas [AÑADIDO] (cortes ocultos tras barrido/desenfoque): 0:15.7 (barrido, dentro de T8) y 15:47 (desenfoque, dentro de T225). Ver tabla final.
- Conteo real corregido: 397 - 22 + 2 = **377 tomas** (el metricas.json decía 384 duros; mediana 3.04 s). Rango de error ±5 por la clasificación de flashes.
- Gancho 0-30 s: 14 filas del CSV (T1-T13 y parte de T14 a 31 s); reales ~12 tras quitar el burst y sumar el barrido 15.7.
- Tomas más largas: T359 29:36.5 (77.6 s, Topete en auto/oficina, plano largo de diálogo con vendedor), T358 28:38.0 (58.4 s), T216 13:49.4 (47.7 s, pantalla REC negra, compradores), T332 24:58.7 (33.9 s), T127 6:22.8 (26.3 s), T349 26:50.0 (24.3 s), T300 22:20.2 (24.4 s), T257 18:55.7 (23.7 s).
- Cortes graduales detectados (13): T2, T3, T92, T94, T95, T109-T114, T214, T303. Todos relacionados con gráficos/destellos.
- Cambios suaves del detector (candidatos.csv, 467 filas 0.12-0.30): se revisaron los más fuertes en min_*; confirmados como cambio real: 6:30.0 (score .26), 7:39.4 (.25, cambio de ángulo en toma T138), 19:09 (.155 mueve la cámara, sin corte), 2:33.25 (.13 entrada del marco REC, no corte). Los demás (~460) son movimiento de cámara, destellos de iluminación o gráficos; no se consideraron cortes.
- Desenfoques/barridos buscados en min_*: 0:15.7 (barrido real, cambio de plano), 0:29.5 (desenfoque cubierto por corte T13), 8:11 (desenfoque coincide con T143 cortes rápidos), 15:47 (desenfoque real, plano nuevo).
- Cobertura visual: 0:00-34:16 completo. [NO REVISADO: ninguno].

## Tabla de tomas
| T | inicio | fin | dur s | encuadre | movimiento | corte de entrada | contenido | rol |
|---|---|---|---|---|---|---|---|---|
| 1 | 0:00.0 | 0:00.2 | 0.20 | PMC/PPP | mano | inicio | Topete selfie en calle con pared roja, sostiene moneda de 1 peso ("tengo que convertir este peso en") | A-cámara |
| 2 | 0:00.2 | 0:01.4 | 1.20 | PMC/PPP | mano | gradual / FP | Topete selfie en calle con pared roja, sostiene moneda de 1 peso ("tengo que convertir este peso en") | A-cámara (FP: flash/gráfico/transición dentro del mismo plano) |
| 3 | 0:01.4 | 0:04.8 | 3.40 | gráfico completo | 3D | gradual | Escena 3D: billetes verdes, moto cubierta con tela roja sobre pedestal, temporizador TIEMPO 00:00:00 a 30:00:00 dorado con confeti | gráfico |
| 4 | 0:04.8 | 0:07.7 | 2.90 | PG | fija, zoom digital al inicio | duro | Topete a cámara en calle, pared roja, coches (sobreexpuesto al inicio) | A-cámara |
| 5 | 0:07.7 | 0:11.7 | 3.94 | gráfico completo/B-roll | desconocido | duro | Montaje B/N con HUD rojo de cuenta regresiva y $0.00 (clips mercado/auto/calle) | B-roll+gráfico |
| 6 | 0:11.6 | 0:12.6 | 0.97 | PMC | mano | duro | Topete frente a pared de piedra | A-cámara |
| 7 | 0:12.6 | 0:13.5 | 0.93 | PMC | mano | duro | Topete pared de piedra habla sonriente | A-cámara |
| 8 | 0:13.6 | 0:18.3 | 4.77 | PMC | mano | duro | Topete pared de piedra habla sonriente | A-cámara |
| 9 | 0:18.3 | 0:20.7 | 2.34 | POV/pantalla | mano | duro | iPhone bloqueado 14:33 Mié sept 23 y tarjeta INICIO DEL RETO | inserto |
| 10 | 0:20.6 | 0:26.7 | 6.07 | POV/pantalla | mano | duro | iPhone bloqueado 14:33 Mié sept 23 y tarjeta INICIO DEL RETO | inserto |
| 11 | 0:26.7 | 0:27.9 | 1.20 | PPP | mano | duro | Selfie con amigo de lentes atrás, otro lugar | A-cámara/diálogo |
| 12 | 0:27.9 | 0:29.4 | 1.50 | PPP | mano | duro | Selfie con amigo de lentes atrás, otro lugar | A-cámara/diálogo |
| 13 | 0:29.4 | 0:31.1 | 1.64 | PPP | mano | duro | Selfie con amigo de lentes atrás, otro lugar | A-cámara/diálogo |
| 14 | 0:31.1 | 0:32.0 | 0.97 | PMC | mano | duro | Amigo de lentes (calle residencial) "te vas a rapar güey?" | reacción |
| 15 | 0:32.0 | 0:32.9 | 0.83 | PMC | mano | duro | Amigo de lentes (calle residencial) "te vas a rapar güey?" | reacción |
| 16 | 0:32.9 | 0:33.8 | 0.90 | PMC | mano | duro | Amigo de lentes (calle residencial) "te vas a rapar güey?" | reacción |
| 17 | 0:33.8 | 0:40.7 | 6.91 | PMC | mano | duro | Amigo de lentes (calle residencial) "te vas a rapar güey?" | reacción |
| 18 | 0:40.7 | 0:44.9 | 4.27 | PMC | mano | duro | Amigo habla "si pierdo he" | reacción |
| 19 | 0:45.0 | 0:48.5 | 3.50 | PG | fija | duro | Transición pixelada (mosaico) | transición |
| 20 | 0:48.5 | 0:58.0 | 9.51 | PM | fija | duro | Topete en cuclillas frente al local; sticker gansito 3D (0:53,5-0:57) | A-cámara |
| 21 | 0:58.0 | 1:01.4 | 3.44 | PM | fija | duro | Reacción B/N glitch, ríe | reacción |
| 22 | 1:01.4 | 1:02.8 | 1.43 | PMC | mano | duro | Topete con micro frente al local | A-cámara |
| 23 | 1:02.8 | 1:03.8 | 0.97 | PMC | mano | duro | Topete con micro frente al local | A-cámara |
| 24 | 1:03.8 | 1:07.6 | 3.77 | PMC | mano | duro | Topete con micro frente al local | A-cámara |
| 25 | 1:07.6 | 1:14.1 | 6.54 | PG | fija | duro | Se va y entra al local con mochila | acción |
| 26 | 1:14.1 | 1:15.5 | 1.37 | POV | mano | duro | POV frutas con etiquetas neón; rótulo PRIMER EMPLEO | acción |
| 27 | 1:15.5 | 1:17.7 | 2.27 | POV | mano | duro | POV frutas con etiquetas neón; rótulo PRIMER EMPLEO | acción |
| 28 | 1:17.7 | 1:19.0 | 1.27 | POV | mano | duro | POV frutas con etiquetas neón; rótulo PRIMER EMPLEO | acción |
| 29 | 1:19.0 | 1:20.0 | 0.94 | POV | mano | duro | POV frutas con etiquetas neón; rótulo PRIMER EMPLEO | acción |
| 30 | 1:20.0 | 1:27.1 | 7.14 | PG interior | fija | duro | Estantería, acomoda papas; "el jefe, el mandil" | acción |
| 31 | 1:27.1 | 1:29.0 | 1.94 | PG interior | fija | duro | Estantería, acomoda papas; "el jefe, el mandil" | acción |
| 32 | 1:29.0 | 1:33.8 | 4.80 | PG interior | fija | duro | Estantería, acomoda papas; "el jefe, el mandil" | acción |
| 33 | 1:33.8 | 1:35.3 | 1.44 | PG interior | fija | duro | Estantería, acomoda papas; "el jefe, el mandil" | acción |
| 34 | 1:35.3 | 1:37.3 | 2.00 | PM | mano | duro | Se pone mandil "Lo bueno se vende solo" (Jerry) | acción |
| 35 | 1:37.3 | 1:37.9 | 0.63 | PM | mano | duro | Se pone mandil "Lo bueno se vende solo" (Jerry) | acción |
| 36 | 1:37.9 | 1:38.9 | 0.97 | PM | mano | duro | Se pone mandil "Lo bueno se vende solo" (Jerry) | acción |
| 37 | 1:38.9 | 1:40.0 | 1.14 | PM | mano | duro | Se pone mandil "Lo bueno se vende solo" (Jerry) | acción |
| 38 | 1:40.0 | 1:43.1 | 3.07 | PM | mano | duro | Se pone mandil "Lo bueno se vende solo" (Jerry) | acción |
| 39 | 1:43.1 | 1:43.9 | 0.80 | PM | mano | duro | Se pone mandil "Lo bueno se vende solo" (Jerry) | acción |
| 40 | 1:43.9 | 1:44.3 | 0.43 | PM | mano | duro | Se pone mandil "Lo bueno se vende solo" (Jerry) | acción |
| 41 | 1:44.3 | 1:45.6 | 1.33 | PM | mano | duro | Se pone mandil "Lo bueno se vende solo" (Jerry) | acción |
| 42 | 1:45.6 | 1:46.9 | 1.27 | PM | mano | duro | Se pone mandil "Lo bueno se vende solo" (Jerry) | acción |
| 43 | 1:46.9 | 1:48.1 | 1.17 | PM | mano | duro | Pasillo de refrigeradores, acomoda bebidas | acción |
| 44 | 1:48.1 | 1:48.8 | 0.70 | PM | mano | duro | Pasillo de refrigeradores, acomoda bebidas | acción |
| 45 | 1:48.8 | 1:50.0 | 1.17 | PM | mano | duro | Pasillo de refrigeradores, acomoda bebidas | acción |
| 46 | 1:49.9 | 1:50.6 | 0.63 | PM | mano | duro | Pasillo de refrigeradores, acomoda bebidas | acción |
| 47 | 1:50.6 | 1:51.2 | 0.60 | PM | mano | duro | Pasillo de refrigeradores, acomoda bebidas | acción |
| 48 | 1:51.2 | 1:51.8 | 0.57 | PM | mano | duro | Pasillo de refrigeradores, acomoda bebidas | acción |
| 49 | 1:51.8 | 1:53.1 | 1.37 | PM | mano | duro | Pasillo de refrigeradores, acomoda bebidas | acción |
| 50 | 1:53.1 | 1:54.6 | 1.47 | PM | mano | duro | Pasillo de refrigeradores, acomoda bebidas | acción |
| 51 | 1:54.6 | 1:55.6 | 1.07 | PM | mano | duro | Pasillo de refrigeradores, acomoda bebidas | acción |
| 52 | 1:55.7 | 1:57.0 | 1.37 | PM | mano | duro | Pasillo de refrigeradores, acomoda bebidas | acción |
| 53 | 1:57.0 | 2:00.7 | 3.67 | PMC | mano | duro | Selfie en tienda hablando con el dueño | A-cámara |
| 54 | 2:00.7 | 2:01.4 | 0.67 | PMC | mano | duro | Selfie en tienda hablando con el dueño | A-cámara |
| 55 | 2:01.4 | 2:05.8 | 4.40 | PMC | mano | duro | Selfie en tienda hablando con el dueño | A-cámara |
| 56 | 2:05.8 | 2:09.8 | 4.07 | PMC | mano | duro | Selfie en tienda hablando con el dueño | A-cámara |
| 57 | 2:09.8 | 2:12.2 | 2.33 | PM | mano | duro | Sentado en el piso frente a congelador Holanda: TAREA N1 contar pulparindos | acción |
| 58 | 2:12.2 | 2:16.0 | 3.87 | PM | mano | duro | Sentado en el piso frente a congelador Holanda: TAREA N1 contar pulparindos | acción |
| 59 | 2:16.0 | 2:16.8 | 0.77 | PM | mano | duro | Sentado en el piso frente a congelador Holanda: TAREA N1 contar pulparindos | acción |
| 60 | 2:16.8 | 2:23.8 | 7.01 | PM | mano | duro | Sentado en el piso frente a congelador Holanda: TAREA N1 contar pulparindos | acción |
| 61 | 2:23.8 | 2:35.2 | 11.34 | PM | mano | duro | Sentado en el piso frente a congelador Holanda: TAREA N1 contar pulparindos | acción |
| 62 | 2:35.2 | 2:39.8 | 4.67 | PMC | mano | duro | TAREA N2 contar pelón pelonetas | acción |
| 63 | 2:39.8 | 2:40.9 | 1.07 | PMC | mano | duro | TAREA N2 contar pelón pelonetas | acción |
| 64 | 2:40.9 | 2:45.3 | 4.40 | PMC | mano | duro | TAREA N2 contar pelón pelonetas | acción |
| 65 | 2:45.3 | 2:46.9 | 1.63 | PMC | mano | duro | TAREA N2 contar pelón pelonetas | acción |
| 66 | 2:46.9 | 2:48.0 | 1.03 | PMC | mano | duro | TAREA N2 contar pelón pelonetas | acción |
| 67 | 2:48.0 | 2:48.3 | 0.37 | PMC | mano | duro | TAREA N2 contar pelón pelonetas | acción |
| 68 | 2:48.3 | 2:49.5 | 1.20 | PMC | mano | duro | TAREA N2 contar pelón pelonetas | acción |
| 69 | 2:49.5 | 2:53.2 | 3.67 | PMC | mano | duro | TAREA N2 contar pelón pelonetas | acción |
| 70 | 2:53.2 | 3:08.9 | 15.72 | PM | mano | duro | TAREA N3 contar tutsi pop; REC en 3:09-3:13 | acción |
| 71 | 3:08.9 | 3:10.4 | 1.53 | PM | mano | duro | TAREA N3 contar tutsi pop; REC en 3:09-3:13 | acción |
| 72 | 3:10.5 | 3:12.0 | 1.53 | PM | mano | duro | Sigue con tutsi pop, marco REC, nota "se lo quería robar xd" | acción |
| 73 | 3:12.0 | 3:13.8 | 1.77 | PM | mano | duro | Sigue con tutsi pop, marco REC, nota "se lo quería robar xd" | acción |
| 74 | 3:13.8 | 3:17.0 | 3.27 | PM | mano | duro | Sigue con tutsi pop, marco REC, nota "se lo quería robar xd" | acción |
| 75 | 3:17.0 | 3:21.7 | 4.67 | PMC | mano | duro | Playground selfie: $0.00 pill, recibe 200 pesos | A-cámara |
| 76 | 3:21.7 | 3:26.2 | 4.47 | PMC | mano | duro | Playground selfie: $0.00 pill, recibe 200 pesos | A-cámara |
| 77 | 3:26.2 | 3:26.6 | 0.47 | flash | - | duro / FP | Flash amarillo | transición (FP: flash/gráfico/transición dentro del mismo plano) |
| 78 | 3:26.6 | 3:26.9 | 0.23 | flash | - | duro / FP | Flash amarillo | transición (FP: flash/gráfico/transición dentro del mismo plano) |
| 79 | 3:26.9 | 3:27.9 | 1.03 | flash | - | duro | Flash amarillo | transición |
| 80 | 3:27.9 | 3:29.5 | 1.64 | PM/PG | mano | duro | Flashback B/N en tienda (b-roll) y flash 3:34 | B-roll |
| 81 | 3:29.5 | 3:31.3 | 1.77 | PM/PG | mano | duro | Flashback B/N en tienda (b-roll) y flash 3:34 | B-roll |
| 82 | 3:31.3 | 3:34.4 | 3.10 | PM/PG | mano | duro | Flashback B/N en tienda (b-roll) y flash 3:34 | B-roll |
| 83 | 3:34.4 | 3:34.9 | 0.47 | PM/PG | mano | duro / FP | Flashback B/N en tienda (b-roll) y flash 3:34 | B-roll (FP: flash/gráfico/transición dentro del mismo plano) |
| 84 | 3:34.9 | 3:35.1 | 0.23 | PM/PG | mano | duro / FP | Flashback B/N en tienda (b-roll) y flash 3:34 | B-roll (FP: flash/gráfico/transición dentro del mismo plano) |
| 85 | 3:35.1 | 3:55.3 | 20.19 | PMC | mano | duro | Playground selfie $200, agradece reseña | A-cámara |
| 86 | 3:55.3 | 3:58.5 | 3.17 | PMC | mano | duro | Selfie parque verde | A-cámara |
| 87 | 3:58.5 | 3:59.6 | 1.17 | PMC | mano | duro | Selfie parque verde | A-cámara |
| 88 | 3:59.6 | 4:01.2 | 1.60 | PMC | mano | duro | Selfie parque verde | A-cámara |
| 89 | 4:01.2 | 4:02.4 | 1.17 | B-roll | desconocido | duro | Montaje de trabajos (tienda, cancha, taquero, panadero, vendedor autos) con etiquetas | B-roll |
| 90 | 4:02.4 | 4:03.8 | 1.34 | B-roll | desconocido | duro | Montaje de trabajos (tienda, cancha, taquero, panadero, vendedor autos) con etiquetas | B-roll |
| 91 | 4:03.7 | 4:04.2 | 0.46 | B-roll | desconocido | duro | Montaje de trabajos (tienda, cancha, taquero, panadero, vendedor autos) con etiquetas | B-roll |
| 92 | 4:04.2 | 4:05.1 | 0.95 | B-roll | desconocido | gradual / FP | Montaje de trabajos (tienda, cancha, taquero, panadero, vendedor autos) con etiquetas | B-roll (FP: flash/gráfico/transición dentro del mismo plano) |
| 93 | 4:05.2 | 4:14.2 | 9.05 | B-roll | desconocido | duro | Montaje de trabajos (tienda, cancha, taquero, panadero, vendedor autos) con etiquetas | B-roll |
| 94 | 4:14.2 | 4:14.8 | 0.60 | flash | - | gradual / FP | Flash blanco | transición (FP: flash/gráfico/transición dentro del mismo plano) |
| 95 | 4:14.8 | 4:18.2 | 3.36 | flash | - | gradual / FP | Flash blanco | transición (FP: flash/gráfico/transición dentro del mismo plano) |
| 96 | 4:18.2 | 4:31.1 | 12.91 | PMC | mano | duro | Selfie parque; capturas de Instagram y CF Moto 300 superpuestas | A-cámara |
| 97 | 4:31.1 | 4:33.7 | 2.67 | PMC | mano | duro | Selfie parque; capturas de Instagram y CF Moto 300 superpuestas | A-cámara |
| 98 | 4:33.7 | 4:36.8 | 3.10 | PMC | mano | duro | Selfie parque; capturas de Instagram y CF Moto 300 superpuestas | A-cámara |
| 99 | 4:36.8 | 4:38.2 | 1.37 | PMC | mano | duro | Selfie parque; capturas de Instagram y CF Moto 300 superpuestas | A-cámara |
| 100 | 4:38.2 | 4:39.7 | 1.47 | meme | - | duro | Meme gato en laptop, gamer cae, hombre con audífonos | meme/clip |
| 101 | 4:39.7 | 4:41.4 | 1.70 | meme | - | duro | Meme gato en laptop, gamer cae, hombre con audífonos | meme/clip |
| 102 | 4:41.4 | 4:42.8 | 1.37 | meme | - | duro | Meme gato en laptop, gamer cae, hombre con audífonos | meme/clip |
| 103 | 4:42.8 | 4:45.6 | 2.87 | meme | - | duro | Meme gato en laptop, gamer cae, hombre con audífonos | meme/clip |
| 104 | 4:45.6 | 4:56.7 | 11.04 | pantalla | - | duro | Captura lista de correos con cursor | inserto |
| 105 | 4:56.7 | 5:00.8 | 4.10 | PMC | mano | duro | Selfie con capturas de anuncios de autos; $30,000 | A-cámara |
| 106 | 5:00.8 | 5:02.1 | 1.33 | PM | fija | duro | Topete y amigo de lentes en el parque | A-cámara/diálogo |
| 107 | 5:02.1 | 5:08.8 | 6.71 | PM | fija | duro | Topete y amigo de lentes en el parque | A-cámara/diálogo |
| 108 | 5:08.8 | 5:11.4 | 2.59 | PM | fija | duro | Topete y amigo de lentes en el parque | A-cámara/diálogo |
| 109 | 5:11.4 | 5:14.2 | 2.80 | flash | - | gradual / FP | Whiteout | transición (FP: flash/gráfico/transición dentro del mismo plano) |
| 110 | 5:14.2 | 5:14.8 | 0.60 | flash | - | gradual / FP | Whiteout | transición (FP: flash/gráfico/transición dentro del mismo plano) |
| 111 | 5:14.8 | 5:16.0 | 1.20 | flash | - | gradual / FP | Whiteout | transición (FP: flash/gráfico/transición dentro del mismo plano) |
| 112 | 5:16.0 | 5:20.2 | 4.20 | inserto | - | gradual / FP | Foto Honda Odyssey 2025 (flash 5:20) | inserto (FP: flash/gráfico/transición dentro del mismo plano) |
| 113 | 5:20.2 | 5:20.8 | 0.60 | PM | fija | gradual / FP | Dos personas, bandas negras cine 5:24-5:29 | A-cámara (FP: flash/gráfico/transición dentro del mismo plano) |
| 114 | 5:20.8 | 5:29.8 | 8.96 | PM | fija | gradual / FP | Dos personas, bandas negras cine 5:24-5:29 | A-cámara (FP: flash/gráfico/transición dentro del mismo plano) |
| 115 | 5:29.8 | 5:31.3 | 1.57 | PM | fija | duro | Dos personas, bandas negras cine 5:24-5:29 | A-cámara |
| 116 | 5:31.3 | 5:33.7 | 2.34 | PM | fija | duro | Dos personas, bandas negras cine 5:24-5:29 | A-cámara |
| 117 | 5:33.7 | 5:34.5 | 0.80 | PM | fija | duro | Dos personas, bandas negras cine 5:24-5:29 | A-cámara |
| 118 | 5:34.5 | 5:39.0 | 4.54 | PM | fija | duro | Dos personas, bandas negras cine 5:24-5:29 | A-cámara |
| 119 | 5:39.0 | 5:44.4 | 5.44 | PG | fija | duro | Cancha: invita a dos jóvenes | acción |
| 120 | 5:44.4 | 5:45.1 | 0.67 | PG | fija | duro | Cancha: invita a dos jóvenes | acción |
| 121 | 5:45.1 | 5:45.5 | 0.40 | sticker | - | duro | Foto caballo "Juan" | meme |
| 122 | 5:45.5 | 5:47.1 | 1.63 | sticker | - | duro | Foto caballo "Juan" | meme |
| 123 | 5:47.1 | 5:51.8 | 4.67 | PMC | mano | duro | Jóvenes en cancha (Charlie y otro) | acción |
| 124 | 5:51.8 | 5:55.7 | 3.87 | PMC | mano | duro | Jóvenes en cancha (Charlie y otro) | acción |
| 125 | 5:55.7 | 6:13.4 | 17.72 | PMC | mano | duro | Topete en cancha, $200 pill, apuesta | A-cámara |
| 126 | 6:13.4 | 6:22.8 | 9.41 | PG | fija | duro | Partido de fútbol 1 con marcador VS | acción |
| 127 | 6:22.8 | 6:49.1 | 26.26 | PG | fija | duro | Partido de fútbol 1 con marcador VS | acción |
| 128 | 6:49.1 | 6:57.3 | 8.28 | PG | fija | duro | Partido de fútbol 1 con marcador VS | acción |
| 129 | 6:57.4 | 6:58.2 | 0.83 | PM | mano | duro | Apuesta 400 con otro joven; $400 pill | acción |
| 130 | 6:58.2 | 6:59.5 | 1.33 | PM | mano | duro | Apuesta 400 con otro joven; $400 pill | acción |
| 131 | 6:59.5 | 7:00.1 | 0.57 | PM | mano | duro | Apuesta 400 con otro joven; $400 pill | acción |
| 132 | 7:00.1 | 7:02.8 | 2.74 | PM | mano | duro | Apuesta 400 con otro joven; $400 pill | acción |
| 133 | 7:02.8 | 7:08.1 | 5.27 | PM | mano | duro | Apuesta 400 con otro joven; $400 pill | acción |
| 134 | 7:08.1 | 7:09.7 | 1.57 | PM | mano | duro | Apuesta 400 con otro joven; $400 pill | acción |
| 135 | 7:09.7 | 7:12.7 | 3.04 | PM | mano | duro | Apuesta 400 con otro joven; $400 pill | acción |
| 136 | 7:12.7 | 7:17.0 | 4.34 | PM | mano | duro | Apuesta 400 con otro joven; $400 pill | acción |
| 137 | 7:17.0 | 7:36.3 | 19.22 | PG | fija | duro | Partido de fútbol 2 con marcador VS | acción |
| 138 | 7:36.3 | 7:41.1 | 4.81 | PG | fija | duro | Partido de fútbol 2 con marcador VS | acción |
| 139 | 7:41.1 | 7:50.5 | 9.44 | PG | fija | duro | Partido de fútbol 2 con marcador VS | acción |
| 140 | 7:50.5 | 7:53.6 | 3.14 | PMC | mano | duro | Topete sudado, reacciones ("cr7") | A-cámara |
| 141 | 7:53.6 | 8:06.9 | 13.28 | PMC | mano | duro | Topete sudado, reacciones ("cr7") | A-cámara |
| 142 | 8:06.9 | 8:10.8 | 3.87 | PM | fija | duro | Topete y joven en cancha, $400 -> $800 (7:57) | A-cámara |
| 143 | 8:10.8 | 8:12.2 | 1.40 | PMC | mano | duro | Selfie nocturno calle, micro, $400 | A-cámara |
| 144 | 8:12.2 | 8:13.8 | 1.57 | PG | fija | duro | Exterior Taquería El Tapatío | B-roll |
| 145 | 8:13.8 | 8:15.3 | 1.57 | PG | fija | duro | Exterior Taquería El Tapatío | B-roll |
| 146 | 8:15.3 | 8:31.0 | 15.65 | PMC | mano | duro | Selfie nocturno, contador $400 | A-cámara |
| 147 | 8:31.0 | 8:35.6 | 4.57 | PMC | mano | duro | Selfie nocturno, contador $400 | A-cámara |
| 148 | 8:35.5 | 8:39.5 | 3.94 | PG | fija | duro | Taquería de noche oscuro | B-roll |
| 149 | 8:39.5 | 8:42.2 | 2.67 | contrapicado | mano | duro | Cámara desde pecho; etiqueta EL PATRÓN | acción |
| 150 | 8:42.1 | 8:46.8 | 4.61 | PG | mano | duro | Carpa del Tapatío, mandil; rótulo SEGUNDO EMPLEO | acción |
| 151 | 8:46.8 | 8:51.1 | 4.37 | PG | mano | duro | Carpa del Tapatío, mandil; rótulo SEGUNDO EMPLEO | acción |
| 152 | 8:51.1 | 8:55.2 | 4.10 | POV | mano | duro | Mesa de jóvenes, toma de órdenes | acción |
| 153 | 8:55.2 | 8:56.9 | 1.70 | POV | mano | duro | Mesa de jóvenes, toma de órdenes | acción |
| 154 | 8:56.9 | 8:58.3 | 1.37 | POV | mano | duro | Mesa de jóvenes, toma de órdenes | acción |
| 155 | 8:58.3 | 9:05.7 | 7.44 | POV invertido | mano | duro | Cámara boca abajo, toma orden; sticker BOING (9:19) | acción |
| 156 | 9:05.8 | 9:22.7 | 16.92 | POV invertido | mano | duro | Cámara boca abajo, toma orden; sticker BOING (9:19) | acción |
| 157 | 9:22.7 | 9:23.8 | 1.17 | POV invertido | mano | duro | Cámara boca abajo, toma orden; sticker BOING (9:19) | acción |
| 158 | 9:23.8 | 9:29.2 | 5.34 | POV | mano | duro | Comanda y mesa | acción |
| 159 | 9:29.2 | 9:31.3 | 2.10 | PMC | mano | duro | Selfie contrapicado fondo azul | A-cámara |
| 160 | 9:31.3 | 9:32.9 | 1.60 | PMC | mano | duro | Selfie contrapicado fondo azul | A-cámara |
| 161 | 9:32.9 | 9:35.2 | 2.30 | PMC | mano | duro | Selfie contrapicado fondo azul | A-cámara |
| 162 | 9:35.2 | 9:35.7 | 0.50 | POV | mano | duro | Mesa, toma orden de nuevo | acción |
| 163 | 9:35.7 | 9:40.3 | 4.61 | POV | mano | duro | Mesa, toma orden de nuevo | acción |
| 164 | 9:40.3 | 9:49.0 | 8.68 | POV | mano | duro | Mesa, toma orden de nuevo | acción |
| 165 | 9:49.0 | 9:51.0 | 2.00 | PM | B/N | duro | SE VA XD, cliente se va | reacción |
| 166 | 9:51.0 | 9:54.5 | 3.54 | PM | B/N | duro | SE VA XD, cliente se va | reacción |
| 167 | 9:54.5 | 10:12.8 | 18.35 | POV invertido | mano | duro | Toma orden cámara boca abajo | acción |
| 168 | 10:12.9 | 10:33.8 | 20.92 | gráfico | - | duro | Imagen encogida y rotada sobre fondo negro (transición) | transición |
| 169 | 10:33.8 | 10:41.8 | 8.04 | POV invertido | mano | duro | Toma orden con libreta | acción |
| 170 | 10:41.8 | 10:54.2 | 12.38 | POV | mano | duro | Cocina de tacos, EL PATRÓN | acción |
| 171 | 10:54.2 | 10:55.7 | 1.53 | POV | mano | duro | Cocina de tacos, EL PATRÓN | acción |
| 172 | 10:55.7 | 10:59.7 | 3.94 | POV | mano | duro | Cocina de tacos, EL PATRÓN | acción |
| 173 | 10:59.7 | 11:02.9 | 3.20 | POV | mano | duro | Cocina de tacos, EL PATRÓN | acción |
| 174 | 11:02.9 | 11:04.0 | 1.13 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 175 | 11:04.0 | 11:06.2 | 2.17 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 176 | 11:06.2 | 11:07.9 | 1.73 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 177 | 11:07.9 | 11:08.5 | 0.60 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 178 | 11:08.5 | 11:09.1 | 0.60 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 179 | 11:09.1 | 11:09.9 | 0.80 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 180 | 11:09.9 | 11:15.5 | 5.61 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 181 | 11:15.5 | 11:17.3 | 1.80 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 182 | 11:17.3 | 11:21.7 | 4.37 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 183 | 11:21.7 | 11:23.9 | 2.27 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 184 | 11:24.0 | 11:25.9 | 1.93 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 185 | 11:25.9 | 11:26.9 | 1.03 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 186 | 11:26.9 | 11:27.9 | 0.97 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 187 | 11:27.9 | 11:29.3 | 1.40 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 188 | 11:29.3 | 11:30.4 | 1.10 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 189 | 11:30.4 | 11:32.0 | 1.60 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 190 | 11:32.0 | 11:33.8 | 1.80 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 191 | 11:33.8 | 11:39.8 | 5.97 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 192 | 11:39.8 | 11:40.3 | 0.50 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 193 | 11:40.3 | 11:45.9 | 5.67 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 194 | 11:45.9 | 11:46.9 | 1.00 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 195 | 11:46.9 | 11:48.3 | 1.40 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 196 | 11:48.3 | 11:50.6 | 2.24 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 197 | 11:50.6 | 11:57.7 | 7.14 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 198 | 11:57.7 | 12:00.9 | 3.17 | POV | mano | duro | Entrega tacos y bebidas a la mesa | acción |
| 199 | 12:00.9 | 12:03.6 | 2.67 | POV | mano | duro | Dibuja escudo de Batman en comanda | acción |
| 200 | 12:03.6 | 12:08.6 | 5.04 | POV | mano | duro | Dibuja escudo de Batman en comanda | acción |
| 201 | 12:08.6 | 12:22.2 | 13.61 | POV | mano | duro | Dibuja escudo de Batman en comanda | acción |
| 202 | 12:22.2 | 12:30.0 | 7.77 | PG/POV | mano | duro | Carpa vacía, amigos se fueron sin pagar; limpia mesas | acción |
| 203 | 12:30.0 | 12:36.9 | 6.94 | PG/POV | mano | duro | Carpa vacía, amigos se fueron sin pagar; limpia mesas | acción |
| 204 | 12:36.9 | 12:41.1 | 4.14 | PMC | mano | duro | Selfie en la carpa del Tapatío | A-cámara |
| 205 | 12:41.1 | 12:49.9 | 8.88 | PMC | mano | duro | Selfie nocturno; pill $800 -> $900 (12:45-12:47) | A-cámara |
| 206 | 12:49.9 | 13:10.2 | 20.25 | PMC | mano | duro | Selfie nocturno; pill $800 -> $900 (12:45-12:47) | A-cámara |
| 207 | 13:10.2 | 13:11.5 | 1.27 | PMC | mano | duro | Encuentra amigos en calle de noche; amigo de lentes | diálogo |
| 208 | 13:11.5 | 13:20.8 | 9.34 | PMC | mano | duro | Encuentra amigos en calle de noche; amigo de lentes | diálogo |
| 209 | 13:20.8 | 13:21.8 | 1.03 | PMC | mano | duro | Encuentra amigos en calle de noche; amigo de lentes | diálogo |
| 210 | 13:21.8 | 13:24.3 | 2.47 | PMC | mano | duro | Encuentra amigos en calle de noche; amigo de lentes | diálogo |
| 211 | 13:24.3 | 13:25.0 | 0.70 | POV/detalle | mano | duro | Auto Mazda CX-5 de noche, interior, volante | B-roll |
| 212 | 13:25.0 | 13:37.0 | 11.98 | POV/detalle | mano | duro | Auto Mazda CX-5 de noche, interior, volante | B-roll |
| 213 | 13:37.0 | 13:39.8 | 2.82 | POV/detalle | mano | duro | Auto Mazda CX-5 de noche, interior, volante | B-roll |
| 214 | 13:39.8 | 13:45.1 | 5.26 | POV/detalle | mano | gradual / FP | Auto Mazda CX-5 de noche, interior, volante | B-roll (FP: flash/gráfico/transición dentro del mismo plano) |
| 215 | 13:45.1 | 13:49.4 | 4.37 | POV/detalle | mano | duro | Auto Mazda CX-5 de noche, interior, volante | B-roll |
| 216 | 13:49.4 | 14:37.1 | 47.71 | POV auto | mano | duro | Interior oscuro con marco REC y etiquetas COMPRADOR(A) | acción |
| 217 | 14:37.1 | 14:43.2 | 6.07 | POV auto | mano | duro | Interior oscuro con marco REC y etiquetas COMPRADOR(A) | acción |
| 218 | 14:43.2 | 14:51.0 | 7.74 | POV auto | mano | duro | Interior oscuro con marco REC y etiquetas COMPRADOR(A) | acción |
| 219 | 14:51.0 | 14:54.0 | 3.04 | POV auto | mano | duro | Interior oscuro con marco REC y etiquetas COMPRADOR(A) | acción |
| 220 | 14:54.0 | 15:00.1 | 6.07 | POV auto | mano | duro | Interior oscuro con marco REC y etiquetas COMPRADOR(A) | acción |
| 221 | 15:00.1 | 15:22.0 | 21.92 | POV auto | mano | duro | Interior oscuro con marco REC y etiquetas COMPRADOR(A) | acción |
| 222 | 15:22.0 | 15:22.5 | 0.47 | POV auto | mano | duro / FP | Interior oscuro con marco REC y etiquetas COMPRADOR(A) | acción (FP: flash/gráfico/transición dentro del mismo plano) |
| 223 | 15:22.5 | 15:22.7 | 0.23 | flash | - | duro / FP | Flash anaranjado | transición (FP: flash/gráfico/transición dentro del mismo plano) |
| 224 | 15:22.7 | 15:34.0 | 11.28 | flash | - | duro | Flash anaranjado | transición |
| 225 | 15:34.0 | 15:48.9 | 14.95 | PMC | mano | duro | Selfie con lentes de noche | A-cámara |
| 226 | 15:48.9 | 15:49.4 | 0.47 | PG | mano | duro / FP | Auto se va con luces traseras, pulgar arriba, placa pixelada | acción (FP: flash/gráfico/transición dentro del mismo plano) |
| 227 | 15:49.4 | 15:49.6 | 0.23 | PMC | mano | duro / FP | Flash 15:49; selfie junto a barandal | A-cámara (FP: flash/gráfico/transición dentro del mismo plano) |
| 228 | 15:49.6 | 15:55.7 | 6.07 | PMC | mano | duro | Flash 15:49; selfie junto a barandal | A-cámara |
| 229 | 15:55.7 | 16:00.3 | 4.64 | PMC | mano | duro | Flash 15:49; selfie junto a barandal | A-cámara |
| 230 | 16:00.3 | 16:03.1 | 2.77 | POV | mano | duro | Interior de auto, papeles de compra | acción |
| 231 | 16:03.1 | 16:10.7 | 7.61 | PMC | mano | duro | Selfie noche junto a barandal, comisión +$50,000, $39,990 moto, captura transferencia | A-cámara |
| 232 | 16:10.7 | 16:27.4 | 16.65 | PMC | mano | duro | Selfie noche junto a barandal, comisión +$50,000, $39,990 moto, captura transferencia | A-cámara |
| 233 | 16:27.4 | 16:45.3 | 17.92 | PMC | mano | duro | Selfie noche junto a barandal, comisión +$50,000, $39,990 moto, captura transferencia | A-cámara |
| 234 | 16:45.3 | 16:47.5 | 2.24 | PG | fija | duro | Banca de parque, duerme con cobija (timelapse/stop); iPhone 03:27 | acción |
| 235 | 16:47.5 | 17:02.0 | 14.51 | PG | fija | duro | Banca de parque, duerme con cobija (timelapse/stop); iPhone 03:27 | acción |
| 236 | 17:02.0 | 17:02.8 | 0.74 | PG | fija | duro | Banca de parque, duerme con cobija (timelapse/stop); iPhone 03:27 | acción |
| 237 | 17:02.8 | 17:06.2 | 3.40 | PG | fija | duro | Banca de parque, duerme con cobija (timelapse/stop); iPhone 03:27 | acción |
| 238 | 17:06.2 | 17:13.6 | 7.47 | PG | fija | duro | Banca de parque, duerme con cobija (timelapse/stop); iPhone 03:27 | acción |
| 239 | 17:13.6 | 17:14.1 | 0.50 | PG | fija | duro | Banca de parque, duerme con cobija (timelapse/stop); iPhone 03:27 | acción |
| 240 | 17:14.1 | 17:19.5 | 5.34 | PG | fija | duro | Banca de parque, duerme con cobija (timelapse/stop); iPhone 03:27 | acción |
| 241 | 17:19.5 | 17:26.3 | 6.81 | PG | fija | duro | Banca de parque, duerme con cobija (timelapse/stop); iPhone 03:27 | acción |
| 242 | 17:26.3 | 17:33.3 | 7.01 | PG | fija | duro | Banca de día, se despierta, se arregla | acción |
| 243 | 17:33.3 | 17:36.7 | 3.40 | PG | fija | duro | Banca de día, se despierta, se arregla | acción |
| 244 | 17:36.7 | 17:37.9 | 1.23 | PG | fija | duro | Banca de día, se despierta, se arregla | acción |
| 245 | 17:37.9 | 17:41.0 | 3.04 | PG | fija | duro | Banca de día, se despierta, se arregla | acción |
| 246 | 17:41.0 | 17:50.9 | 9.98 | PG | fija | duro | Banca de día, se despierta, se arregla | acción |
| 247 | 17:50.9 | 18:02.9 | 11.94 | PG | fija | duro | Banca de día, se despierta, se arregla | acción |
| 248 | 18:02.9 | 18:19.4 | 16.52 | PM | fija | duro | Topete a cámara junto a banca | A-cámara |
| 249 | 18:19.4 | 18:22.9 | 3.54 | POV | mano | duro | Come chatarra en piso (desayuno) | acción |
| 250 | 18:22.9 | 18:26.4 | 3.50 | POV | mano | duro | Come chatarra en piso (desayuno) | acción |
| 251 | 18:26.4 | 18:28.6 | 2.13 | PG | fija | duro | Exterior Panadería La Paz | B-roll |
| 252 | 18:28.6 | 18:36.9 | 8.31 | PG | fija | duro | Exterior Panadería La Paz | B-roll |
| 253 | 18:36.9 | 18:44.4 | 7.51 | PMC | mano | duro | Selfie persianas, rótulo LA PAZ TERCER EMPLEO | A-cámara |
| 254 | 18:44.4 | 18:51.2 | 6.77 | POV | mano | duro | Entra a la panadería | B-roll |
| 255 | 18:51.2 | 18:53.9 | 2.74 | POV | mano | duro | Entra a la panadería | B-roll |
| 256 | 18:53.9 | 18:55.7 | 1.77 | POV | mano | duro | Entra a la panadería | B-roll |
| 257 | 18:55.7 | 19:19.3 | 23.65 | POV | mano | duro | Entra a la panadería | B-roll |
| 258 | 19:19.3 | 19:22.9 | 3.54 | POV | mano | duro | Panadería: jefe, mandil La Paz, panqués y horno | acción |
| 259 | 19:22.9 | 19:25.9 | 3.04 | POV | mano | duro | Panadería: jefe, mandil La Paz, panqués y horno | acción |
| 260 | 19:25.9 | 19:32.1 | 6.20 | POV | mano | duro | Panadería: jefe, mandil La Paz, panqués y horno | acción |
| 261 | 19:32.1 | 19:36.3 | 4.24 | POV | mano | duro | Panadería: jefe, mandil La Paz, panqués y horno | acción |
| 262 | 19:36.3 | 19:37.2 | 0.84 | POV | mano | duro | Panadería: jefe, mandil La Paz, panqués y horno | acción |
| 263 | 19:37.2 | 19:38.4 | 1.23 | POV | mano | duro | Panadería: jefe, mandil La Paz, panqués y horno | acción |
| 264 | 19:38.4 | 19:43.1 | 4.64 | POV | mano | duro | Panadería: jefe, mandil La Paz, panqués y horno | acción |
| 265 | 19:43.0 | 19:45.3 | 2.27 | POV | mano | duro | Panadería: jefe, mandil La Paz, panqués y horno | acción |
| 266 | 19:45.3 | 19:49.2 | 3.93 | POV | mano | duro | Panadería: jefe, mandil La Paz, panqués y horno | acción |
| 267 | 19:49.2 | 19:50.4 | 1.17 | POV | mano | duro | Panadería: jefe, mandil La Paz, panqués y horno | acción |
| 268 | 19:50.4 | 19:52.3 | 1.84 | POV | mano | duro | Panadería: jefe, mandil La Paz, panqués y horno | acción |
| 269 | 19:52.3 | 19:53.9 | 1.63 | POV | mano | duro | Panadería: jefe, mandil La Paz, panqués y horno | acción |
| 270 | 19:53.9 | 19:57.5 | 3.61 | POV | mano | duro | Panadería: jefe, mandil La Paz, panqués y horno | acción |
| 271 | 19:57.5 | 20:07.0 | 9.47 | POV | mano | duro | Panadería: jefe, mandil La Paz, panqués y horno | acción |
| 272 | 20:07.0 | 20:12.7 | 5.71 | POV | mano | duro | Polvorones de estrella, masa, jefe califica | acción |
| 273 | 20:12.7 | 20:15.1 | 2.43 | POV | mano | duro | Polvorones de estrella, masa, jefe califica | acción |
| 274 | 20:15.1 | 20:20.8 | 5.74 | POV | mano | duro | Polvorones de estrella, masa, jefe califica | acción |
| 275 | 20:20.8 | 20:30.4 | 9.58 | POV | mano | duro | Polvorones de estrella, masa, jefe califica | acción |
| 276 | 20:30.4 | 20:32.4 | 1.93 | POV | mano | duro | Polvorones de estrella, masa, jefe califica | acción |
| 277 | 20:32.4 | 20:35.5 | 3.14 | POV | mano | duro | Polvorones de estrella, masa, jefe califica | acción |
| 278 | 20:35.5 | 20:43.1 | 7.64 | POV | mano | duro | Polvorones de estrella, masa, jefe califica | acción |
| 279 | 20:43.1 | 20:51.5 | 8.38 | POV | mano | duro | Polvorones de estrella, masa, jefe califica | acción |
| 280 | 20:51.5 | 20:52.5 | 1.03 | POV | mano | duro | Polvorones de estrella, masa, jefe califica | acción |
| 281 | 20:52.5 | 20:53.3 | 0.77 | POV | mano | duro | Polvorones de estrella, masa, jefe califica | acción |
| 282 | 20:53.3 | 20:54.8 | 1.47 | POV | mano | duro | Polvorones de estrella, masa, jefe califica | acción |
| 283 | 20:54.8 | 20:56.6 | 1.77 | POV | mano | duro | Polvorones de estrella, masa, jefe califica | acción |
| 284 | 20:56.6 | 21:06.1 | 9.54 | POV | mano | duro | Polvorones de estrella, masa, jefe califica | acción |
| 285 | 21:06.1 | 21:14.1 | 7.97 | POV | mano | duro | Polvorones de estrella, masa, jefe califica | acción |
| 286 | 21:14.1 | 21:20.3 | 6.24 | POV | mano | duro | Galletas, panqués, donas | acción |
| 287 | 21:20.3 | 21:25.3 | 5.01 | POV | mano | duro | Galletas, panqués, donas | acción |
| 288 | 21:25.3 | 21:32.3 | 6.94 | POV | mano | duro | Galletas, panqués, donas | acción |
| 289 | 21:32.3 | 21:44.0 | 11.78 | POV | mano | duro | Galletas, panqués, donas | acción |
| 290 | 21:44.0 | 21:47.5 | 3.43 | POV | mano | duro | Galletas, panqués, donas | acción |
| 291 | 21:47.5 | 21:52.9 | 5.41 | POV | mano | duro | Galletas, panqués, donas | acción |
| 292 | 21:52.9 | 21:56.5 | 3.57 | POV | mano | duro | Galletas, panqués, donas | acción |
| 293 | 21:56.5 | 21:59.3 | 2.87 | PM/selfie | mano | duro | Come dona, jefe | A-cámara |
| 294 | 21:59.3 | 22:03.2 | 3.84 | PM/selfie | mano | duro | Come dona, jefe | A-cámara |
| 295 | 22:03.2 | 22:06.4 | 3.20 | PM/selfie | mano | duro | Come dona, jefe | A-cámara |
| 296 | 22:06.4 | 22:11.7 | 5.30 | POV | mano | duro | Galletas polvorones; charla con el jefe y empleada; rótulo LA PAZ (22:43) | acción |
| 297 | 22:11.7 | 22:14.5 | 2.81 | POV | mano | duro | Galletas polvorones; charla con el jefe y empleada; rótulo LA PAZ (22:43) | acción |
| 298 | 22:14.5 | 22:19.1 | 4.60 | POV | mano | duro | Galletas polvorones; charla con el jefe y empleada; rótulo LA PAZ (22:43) | acción |
| 299 | 22:19.1 | 22:20.2 | 1.10 | POV | mano | duro | Galletas polvorones; charla con el jefe y empleada; rótulo LA PAZ (22:43) | acción |
| 300 | 22:20.2 | 22:44.6 | 24.39 | POV | mano | duro | Galletas polvorones; charla con el jefe y empleada; rótulo LA PAZ (22:43) | acción |
| 301 | 22:44.6 | 22:59.4 | 14.85 | POV | mano | duro | Galletas polvorones; charla con el jefe y empleada; rótulo LA PAZ (22:43) | acción |
| 302 | 22:59.4 | 23:03.0 | 3.59 | POV | mano | duro | Exhibidores de pan y galletas listas | B-roll/acción |
| 303 | 23:03.0 | 23:04.8 | 1.78 | POV | mano | gradual / FP | Exhibidores de pan y galletas listas | B-roll/acción (FP: flash/gráfico/transición dentro del mismo plano) |
| 304 | 23:04.8 | 23:15.2 | 10.45 | POV | mano | duro | Exhibidores de pan y galletas listas | B-roll/acción |
| 305 | 23:15.2 | 23:21.5 | 6.27 | POV | mano | duro | Exhibidores de pan y galletas listas | B-roll/acción |
| 306 | 23:21.5 | 23:24.2 | 2.70 | POV | mano | duro | Exhibidores de pan y galletas listas | B-roll/acción |
| 307 | 23:24.2 | 23:29.0 | 4.84 | POV | mano | duro | Exhibidores de pan y galletas listas | B-roll/acción |
| 308 | 23:29.0 | 23:32.6 | 3.60 | POV | mano | duro | Exhibidores de pan y galletas listas | B-roll/acción |
| 309 | 23:32.6 | 23:41.6 | 8.91 | POV | mano | duro | Exhibidores de pan y galletas listas | B-roll/acción |
| 310 | 23:41.5 | 23:45.9 | 4.31 | POV | mano | duro | Exhibidores de pan y galletas listas | B-roll/acción |
| 311 | 23:45.9 | 23:56.1 | 10.21 | PMC | mano | duro | Selfie frente a panadería (terraza), $50,900 | A-cámara |
| 312 | 23:56.1 | 24:01.2 | 5.14 | PMC | mano | duro | Selfie frente a panadería (terraza), $50,900 | A-cámara |
| 313 | 24:01.2 | 24:07.6 | 6.37 | PMC | mano | duro | Selfie frente a panadería (terraza), $50,900 | A-cámara |
| 314 | 24:07.6 | 24:08.4 | 0.80 | PMC | mano | duro | Selfie frente a panadería (terraza), $50,900 | A-cámara |
| 315 | 24:08.4 | 24:10.9 | 2.47 | PMC | mano | duro | Selfie caminando; +$300, $51,100 | A-cámara |
| 316 | 24:10.8 | 24:12.2 | 1.37 | PMC | mano | duro | Selfie caminando; +$300, $51,100 | A-cámara |
| 317 | 24:12.2 | 24:14.5 | 2.23 | PMC | mano | duro | Selfie caminando; +$300, $51,100 | A-cámara |
| 318 | 24:14.5 | 24:19.1 | 4.64 | PMC | mano | duro | Selfie caminando; +$300, $51,100 | A-cámara |
| 319 | 24:19.1 | 24:30.6 | 11.48 | PMC | mano | duro | Selfie caminando; +$300, $51,100 | A-cámara |
| 320 | 24:30.6 | 24:31.5 | 0.90 | PMC | mano | duro | Selfie caminando; +$300, $51,100 | A-cámara |
| 321 | 24:31.5 | 24:32.5 | 1.03 | PMC | mano | duro | Selfie caminando; +$300, $51,100 | A-cámara |
| 322 | 24:32.5 | 24:32.8 | 0.30 | PMC | mano | duro | Selfie caminando; +$300, $51,100 | A-cámara |
| 323 | 24:32.8 | 24:35.3 | 2.54 | PMC | mano | duro | Selfie caminando; +$300, $51,100 | A-cámara |
| 324 | 24:35.3 | 24:36.2 | 0.90 | POV contrapicado | mano | duro | Cámara al pecho: Fiat con vendedor, interior | acción |
| 325 | 24:36.2 | 24:37.0 | 0.80 | POV contrapicado | mano | duro | Cámara al pecho: Fiat con vendedor, interior | acción |
| 326 | 24:37.0 | 24:48.6 | 11.58 | POV contrapicado | mano | duro | Cámara al pecho: Fiat con vendedor, interior | acción |
| 327 | 24:48.6 | 24:49.5 | 0.87 | POV contrapicado | mano | duro | Cámara al pecho: Fiat con vendedor, interior | acción |
| 328 | 24:49.5 | 24:50.8 | 1.27 | POV contrapicado | mano | duro | Cámara al pecho: Fiat con vendedor, interior | acción |
| 329 | 24:50.8 | 24:51.7 | 0.96 | POV contrapicado | mano | duro | Cámara al pecho: Fiat con vendedor, interior | acción |
| 330 | 24:51.7 | 24:55.6 | 3.87 | POV contrapicado | mano | duro | Cámara al pecho: Fiat con vendedor, interior | acción |
| 331 | 24:55.6 | 24:58.7 | 3.14 | POV contrapicado | mano | duro | Cámara al pecho: Fiat con vendedor, interior | acción |
| 332 | 24:58.7 | 25:32.6 | 33.87 | POV contrapicado | mano | duro | Cámara al pecho: Fiat con vendedor, interior | acción |
| 333 | 25:32.6 | 25:34.1 | 1.47 | POV contrapicado | mano | duro | Cámara al pecho: Fiat con vendedor, interior | acción |
| 334 | 25:34.1 | 25:48.9 | 14.81 | PMC | mano | duro | Selfie en estacionamiento plaza | A-cámara |
| 335 | 25:48.9 | 25:51.2 | 2.37 | PMC | mano | duro | Selfie en estacionamiento plaza | A-cámara |
| 336 | 25:51.2 | 25:53.8 | 2.54 | PMC | mano | duro | Selfie en estacionamiento plaza | A-cámara |
| 337 | 25:53.8 | 25:59.6 | 5.83 | PMC | mano | duro | Selfie en estacionamiento plaza | A-cámara |
| 338 | 25:59.6 | 26:10.2 | 10.62 | PMC | mano | duro | Selfie en estacionamiento plaza | A-cámara |
| 339 | 26:10.2 | 26:13.0 | 2.73 | POV contrapicado | mano | duro | Con vendedor del Aveo/Jetta, cámara arriba | acción |
| 340 | 26:13.0 | 26:15.7 | 2.77 | POV contrapicado | mano | duro | Con vendedor del Aveo/Jetta, cámara arriba | acción |
| 341 | 26:15.7 | 26:33.8 | 18.09 | POV contrapicado | mano | duro | Con vendedor del Aveo/Jetta, cámara arriba | acción |
| 342 | 26:33.8 | 26:34.9 | 1.03 | POV contrapicado | mano | duro | Con vendedor del Aveo/Jetta, cámara arriba | acción |
| 343 | 26:34.9 | 26:38.1 | 3.20 | POV contrapicado | mano | duro | Con vendedor del Aveo/Jetta, cámara arriba | acción |
| 344 | 26:38.1 | 26:40.7 | 2.64 | POV contrapicado | mano | duro | Dentro del auto, volante | acción |
| 345 | 26:40.7 | 26:42.5 | 1.77 | POV contrapicado | mano | duro | Dentro del auto, volante | acción |
| 346 | 26:42.5 | 26:43.3 | 0.83 | POV contrapicado | mano | duro | Dentro del auto, volante | acción |
| 347 | 26:43.3 | 26:47.9 | 4.61 | POV contrapicado | mano | duro | Dentro del auto, volante | acción |
| 348 | 26:47.9 | 26:50.0 | 2.07 | POV contrapicado | mano | duro | Dentro del auto, volante | acción |
| 349 | 26:50.0 | 27:14.2 | 24.25 | POV contrapicado | mano | duro | Dentro del auto, volante | acción |
| 350 | 27:14.2 | 27:26.4 | 12.18 | POV contrapicado | mano | duro | Cerrando venta, confeti, $91,100 | acción |
| 351 | 27:26.4 | 27:29.0 | 2.57 | POV contrapicado | mano | duro | Cerrando venta, confeti, $91,100 | acción |
| 352 | 27:29.0 | 27:38.5 | 9.51 | POV contrapicado | mano | duro | Cerrando venta, confeti, $91,100 | acción |
| 353 | 27:38.5 | 27:56.3 | 17.78 | PMC | mano | duro | Selfie calle: venta cerrada | A-cámara |
| 354 | 27:56.3 | 27:58.5 | 2.21 | PM | fija | duro | Topete sentado en banco, mochila | A-cámara |
| 355 | 27:58.5 | 27:59.5 | 1.03 | PM | fija | duro | Topete sentado en banco, mochila | A-cámara |
| 356 | 27:59.5 | 28:23.2 | 23.72 | PM | fija | duro | Topete sentado en banco, mochila | A-cámara |
| 357 | 28:23.2 | 28:38.0 | 14.82 | PM | fija | duro | Topete sentado en banco de concreto, $90,970; capturas CF Moto 300 (28:43) | A-cámara |
| 358 | 28:38.0 | 29:36.5 | 58.42 | PM | fija | duro | Topete sentado en banco de concreto, $90,970; capturas CF Moto 300 (28:43) | A-cámara |
| 359 | 29:36.5 | 30:54.1 | 77.62 | PMC | fija | duro | Noche; cambia grading frío y chamarra oscura; llamada; $85,970 -> $45,970 | A-cámara |
| 360 | 30:54.1 | 30:55.7 | 1.60 | PMC | mano | duro | Selfie | A-cámara |
| 361 | 30:55.7 | 31:09.1 | 13.44 | PMC | mano | duro | Selfie | A-cámara |
| 362 | 31:09.1 | 31:17.4 | 8.31 | PMC/detalle | mano | duro | Selfie en auto Chirey Tiggo 2 Pro, placas pixeladas | A-cámara |
| 363 | 31:17.4 | 31:20.5 | 3.07 | PMC/detalle | mano | duro | Selfie en auto Chirey Tiggo 2 Pro, placas pixeladas | A-cámara |
| 364 | 31:20.5 | 31:22.0 | 1.50 | PMC/detalle | mano | duro | Selfie en auto Chirey Tiggo 2 Pro, placas pixeladas | A-cámara |
| 365 | 31:22.0 | 31:25.0 | 2.97 | PMC/detalle | mano | duro | Selfie en auto Chirey Tiggo 2 Pro, placas pixeladas | A-cámara |
| 366 | 31:25.0 | 31:27.8 | 2.84 | PMC/detalle | mano | duro | Selfie en auto Chirey Tiggo 2 Pro, placas pixeladas | A-cámara |
| 367 | 31:27.8 | 31:34.3 | 6.44 | PMC/detalle | mano | duro | Selfie en auto Chirey Tiggo 2 Pro, placas pixeladas | A-cámara |
| 368 | 31:34.3 | 31:49.5 | 15.28 | POV | mano | duro | Interior de auto con marco REC | B-roll |
| 369 | 31:49.5 | 31:54.5 | 4.97 | POV | mano | duro | Interior de auto con marco REC | B-roll |
| 370 | 31:54.5 | 32:14.9 | 20.39 | PMC | mano | duro | Selfie | A-cámara |
| 371 | 32:14.9 | 32:25.6 | 10.68 | PG | mano | duro | Auto se va; marco REC hasta 32:14 | B-roll |
| 372 | 32:25.6 | 32:48.5 | 22.95 | PMC | mano | duro | Selfie noche, pill $45,970 -> $84,900 (32:27) | A-cámara |
| 373 | 32:48.5 | 32:49.6 | 1.10 | PMC | mano | duro | Selfie noche, pill $45,970 -> $84,900 (32:27) | A-cámara |
| 374 | 32:49.6 | 32:53.6 | 3.94 | negro | - | duro | Frame negro | transición |
| 375 | 32:53.6 | 32:59.5 | 5.91 | POV contrapicado | mano | duro | Agencia CFMOTO: factura y firma | acción |
| 376 | 32:59.5 | 33:01.3 | 1.87 | POV contrapicado | mano | duro | Agencia CFMOTO: factura y firma | acción |
| 377 | 33:01.3 | 33:03.2 | 1.90 | POV contrapicado | mano | duro | Agencia CFMOTO: factura y firma | acción |
| 378 | 33:03.2 | 33:10.1 | 6.84 | POV contrapicado | mano | duro | Agencia CFMOTO: factura y firma | acción |
| 379 | 33:10.1 | 33:15.3 | 5.24 | POV contrapicado | mano | duro | Agencia CFMOTO: factura y firma | acción |
| 380 | 33:15.3 | 33:22.0 | 6.70 | POV | mano | duro | Juego de lotería, saca violonchelo, gorra CFMOTO | acción |
| 381 | 33:22.0 | 33:40.1 | 18.09 | POV | mano | duro | Juego de lotería, saca violonchelo, gorra CFMOTO | acción |
| 382 | 33:40.1 | 33:42.0 | 1.87 | POV | mano | duro | Juego de lotería, saca violonchelo, gorra CFMOTO | acción |
| 383 | 33:42.0 | 33:44.8 | 2.80 | POV | mano | duro | Juego de lotería, saca violonchelo, gorra CFMOTO | acción |
| 384 | 33:44.8 | 33:46.6 | 1.83 | POV | mano | duro | Juego de lotería, saca violonchelo, gorra CFMOTO | acción |
| 385 | 33:46.6 | 33:57.6 | 11.02 | detalle | mano | duro | Factura CFMOTO 89,990 sobre cama | inserto |
| 386 | 33:57.6 | 33:59.6 | 2.00 | negro | - | duro | - | Fotograma negro (cierre del inserto de factura) |
| 387 | 33:59.6 | 34:01.6 | 1.97 | PP | fija | duro | Cara cerca mirando hacia abajo | B-roll |
| 388 | 34:01.6 | 34:09.8 | 8.14 | detalle/POV | mano | duro | Se pone casco y guantes; tablero CFMOTO 34:05-34:06 | B-roll |
| 389 | 34:09.8 | 34:10.2 | 0.46 | detalle | gimbal | duro | Detalle motor | B-roll montaje rápido |
| 390 | 34:10.2 | 34:10.8 | 0.61 | flash | - | duro / FP | Destello blanco | transición (FP: flash/gráfico/transición dentro del mismo plano) |
| 391 | 34:10.8 | 34:11.0 | 0.16 | rayas de luz | - | duro / FP | Estela de luz | transición (FP: flash/gráfico/transición dentro del mismo plano) |
| 392 | 34:11.0 | 34:11.6 | 0.60 | detalle | gimbal | duro | Casco AGV | B-roll |
| 393 | 34:11.6 | 34:12.0 | 0.40 | detalle | gimbal | duro | Luz trasera roja | B-roll |
| 394 | 34:12.0 | 34:12.3 | 0.37 | PG | gimbal | duro | Moto, plano abierto | B-roll |
| 395 | 34:12.3 | 34:12.9 | 0.60 | PG | gimbal | duro | Moto en calle | B-roll |
| 396 | 34:12.9 | 34:15.0 | 2.10 | detalle | gimbal | duro | Tanque de la moto | B-roll |
| 397 | 34:15.1 | 34:15.9 | 0.87 | negro | - | duro | Negro final | cierre |

## Tomas añadidas [AÑADIDO]
| T | inicio | fin | dur s | encuadre | movimiento | corte de entrada | contenido | rol |
|---|---|---|---|---|---|---|---|---|
| T8b [AÑADIDO] | 0:15.7 | 0:16.4 | ~0.7 | PMC | mano | barrido (oculto) | Topete a cámara con pared de piedra; entra barrido y cambio de ángulo antes del sticker del niño pelón | A-cámara |
| T225b [AÑADIDO] | 15:47.0 | 15:48.9 | ~1.9 | PMC | mano | desenfoque (oculto, ±1 s) | cambio de plano tras desenfoque, escena de matrícula | acción |

## graficos

# graficos.md — 03_rRrL1UKjXS8

Precisión: los 10 gráficos principales (G1-G10) están medidos a ±0,1 s con fotogramas extra a 10 fps (evidencia/03_rRrL1UKjXS8/extra/g01..g15, g09b, g10c, g12c, g14c). El resto del inventario sale de las hojas min_* (±1 s) y se marca `~`. Todo lo descrito es OBSERVADO salvo lo marcado [INFERIDO]. Los golpes de audio (golpes.tsv, resolución 0,1 s) son [INDIRECTO]. Tipografía: no hay metadatos, se describe por apariencia.

## Subtítulos (estilo base, una sola vez)
- Posición: centro inferior, a ~88-92 % de la altura, centrado horizontalmente; 3-5 palabras por bloque, una línea.
- Tamaño relativo: x-height ~3 % de la altura de imagen (texto de ~4,5 % de alto).
- Tipografía: sans geométrica gruesa redondeada (parecida a Poppins/Montserrat Bold), minúsculas.
- Color: blanco; contorno negro fino y ligera sombra. Sin caja de fondo.
- Variante amarilla: diálogo de terceros o comentario editorial (p. ej. "no manches", "¿es en serio?", "*chiflido*", "*se lo quería robar xd*", "*EL DANI NO SABIA XD*", "*SE VA XD*", "*decidí apurarme para vender el terreno*", este último en amarillo con asteriscos a 30:53-30:55). Etiqueta de hablante en blanco versalitas pequeña encima del texto amarillo: "EL JEFE", "EL PATRON", "COMPRADORA", "COMPRADOR", "CLIENTE".
- Animación: cambio duro de bloque (sin transición visible a 10 fps); cada bloque dura 0,3-0,8 s. Sincronía: el bloque cambia con la palabra (voz.json) con desfase <0,1 s. Ejemplos medidos: "en menos de 30 horas" aparece a 2,8 s; "pelón güey" 16,3-17,1 s y "rodillezco güey" desde 17,2 s; "su primer sueldito" → "me dieron 200 pesitos" a 3:21,7 s; "y me dieron mi comisión" 16:09,9-16:10,6; "así que bueno aquí" 16:31,5-16:31,9, "les dejo una captura" 16:32,0 s.
- Cambios de estilo: (1) 0:11,75-0:12,4 y 0:57,8-1:00,5 reacción B/N glitch con palabras en amarillo; (2) subtítulos desaparecen durante gráficos a pantalla completa (0:07,7-0:11 se mantienen "si no logro").

## Los 10 gráficos principales (±0,1 s)
| id | entra | sale | dur | qué es | texto literal | posición | tamaño rel. | tipografía/rasgos | color | contorno/sombra | animación entrada/salida | sincronía |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G1 | 0:01.5 | 0:03.0 | 1.5 | Texto cinético sobre lluvia de billetes verdes y escena 3D de la moto cubierta con tela roja | EN UNA / MOTO / DEPORTIVA | centro; "EN UNA" rotado/inclinado, "MOTO" y "DEPORTIVA" centrados sobre la moto | texto de ~35-45 % del ancho | sans extrabold en mayúsculas; sustituye palabra por palabra (EN UNA 1.5-1.8, MOTO 1.9-2.2, DEPORTIVA 2.3-2.8) | blanco | contorno negro grueso y sombra paralela | EN UNA: aparece con barrido/zoom a la moneda a 1.5 s; MOTO: pop a 1.9; DEPORTIVA reemplaza a 2.3; sale cayendo/volteándose hacia adelante 2.9-3.0 (3D flip y escala) | palabra a palabra con "en una moto deportiva" (voz 0-4.76 s); golpe de audio a 0.4 s (-8.9 LUFS, subida 112 LU) del inicio; los 3 textos coinciden con la voz [INDIRECTO] |
| G2 | 0:01.8 (visible 00:00:00) | 0:04.7 | 2.9 | Contador "TIEMPO" 3D en la escena de la moto | TIEMPO 00:00:00 → 30:00:00 | centro-superior de la escena | ~30 % del ancho | dígitos 3D biselados, bloque de etiqueta TIEMPO encima | blanco → dorado al llegar a 30:00:00 | brillo (glow) y confeti de colores desde 4.0 s | cuenta: 03:00:10 a 3.0 s, +3 h por 0.1 s hasta 27:01:37 a 3.8 s, 30:00:00 a 3.9 s; dorado y confeti 4.0-4.7; corte duro a la cámara A en 4.8 s | cuenta mientras dice "en menos de 30 horas" (sub a 2.8 s); fin del contador = fin de la frase a 4.76 s |
| G3 | 0:07.7 | 0:10.9 | 3.2 | HUD rojo: caja de temporizador + caja "$0.00" sobre montaje B/N de clips; líneas de cruz divididas | 26:29:47 → 00:00:00 (temporizador); $0.00 | HUD arriba (temporizador y cuenta) | cajas de ~10-15 % del ancho cada una | dígitos monoespaciados | rojo sobre fondo B/N | contorno oscuro | entra con destello blanco 7.7 s; cuenta regresiva -1.5 h por 0.1 s (26:29:47 a 7.9, 24:59:41 a 8.0, 23:29:36 a 8.1, 18:59:20 a 8.4); 00:00:00 visible desde 9.75; sale con corte duro a cámara A en 10.9 | "si no logro comprar esta moto en las 30 horas que dije, me raparé" (7.8-11.62 s); golpes de audio en 7.2 y 8.1 s |
| G4 | 0:16.4 | 0:17.3 | 0.9 | Sticker foto de niño pelón con marco blanco sobre Topete | (subtítulo "pelón güey") | centro-derecha a 16.4-16.5, se mueve a la izquierda 16.6-17.0 (sigue su cabeza) | ~27 % de alto | foto cuadrada borde blanco | color natural | sin sombra apreciable | entra con pop a 16.4 s (no estaba a 16.3); sale con mosaico/pixelado de cara a 17.3 s y desaparece a 17.4 | en la palabra "pelón" (16.3-17.1); sale con "rodillezco" (17.2); golpe de audio a 18.7 s ajeno |
| G5 | 0:18.5 | 0:22.55 | 4.05 | Tarjeta de calendario esquina superior izquierda | 23 / INICIO 2:33 PM / FIN 10:00 PM (arriba "INICIO DEL RETO") | superior izquierda | ~15 % del ancho | icono calendario "23" + dos líneas, sans negrita pequeña | blanco sobre placa oscura translúcida, icono rojo | sombra suave | entra con slide/pop a 18.5 (parcial), completa a 18.8; sale con fundido rápido 22.5-22.7 | durante el inserto del iPhone (14:33 en pantalla 18.3-19.4) y "inicio del reto"; golpe de audio a 18.7 s |
| G6 | 0:44.9 | 0:46.9 | 2.0 | Transición de mosaico/pixelado blanco (cuadros en forma de cruz) sobre toma del local | (sin texto) | pantalla completa | 100 % | partículas cuadradas blancas y grises que giran en espiral | blanco/gris | sin | entra a 44.9 (a 44.8 sigue el plano con subtítulo "en este hermoso lugar"); pico 45.0-45.3; se disuelve de 45.4 a 46.8 revelando fachada "Abarrotes, Frutería y Papelería"; limpia a 46.9 | golpe de audio a 45.5 s (-6.6 LUFS) coincide con la revelación [INDIRECTO] |
| G7 | 2:05.8 | 2:28.9 | 23.1 | Tarjeta TAREA N1 arriba-derecha (logo producto + texto) | TAREA N1 / CONTAR LOS PULPARINDOS | superior derecha | ~14 % del ancho | sans negrita, logo Pulparindo a la izquierda | amarillo/negro sobre placa | sombra | aparece en el mismo corte duro que cambia a plano nuevo en 2:05.8 (blanco sobreexpuesto); sustituida por TAREA N2 (logo Pelón Pelonetá, verde) a 2:28.9-2:29.0, N3 "CONTAR LOS TUTSI POP" 2:50-3:08 | entra con el plano nuevo; golpe de audio a 2:05.7 (-22 LUFS) |
| G8 | 3:21.7 | sigue (persistente hasta 5:57) | - | Contador de dinero (pill redondeado) arriba-derecha con cambios +$200 | $0.00 → +$200 → $200 | superior derecha | ~8 % del ancho | sans negrita en pill verde amarillento redondeado | blanco sobre pill verde-amarillo | sombra | $0.00 ya visible a 3:21.5; "+$200" pequeño aparece bajo el pill a 3:22.4 y crece 3:22.5-22.6; pill pasa a $200 poco después (~3:23); sin salida en el segmento | "me dieron 200 pesitos" (sub 3:21.7); el billete aparece en cámara a 3:21.7 (destello blanco) |
| G9 | 16:10.0 (pill pequeño) / 16:10.7 (texto) | 16:12.5 | 1.8 (texto) | Texto "+$50,000 MXN" verde neón con billetes cayendo y destello de hoja | +$50,000 MXN; (pill $900 → $50,900 a 16:11.6) | centro de imagen sobre la cara | ~55 % del ancho | sans extrabold itálica con "MXN" más pequeño | verde neón | brillo exterior verde (glow) y contorno oscuro | destello blanco a 16:10.7 y texto desenfocado que entra; estalla blob verde 10.8-10.9; billetes caen 10.9-12.2; texto vuelve a desenfocarse y sale a 16:12.3-12.5; un "+$50,000" pequeño bajo el pill 10.9-11.4 | entra en "comisión" cuando sonríe (16:10.4); pill salta a $50,900 a 16:11.6 |
| G10 | 16:32.4 | 16:36.8 | 4.4 | Captura "Transferencia exitosa $50,000.00" a la derecha | Transferencia exitosa / $50,000.00 | derecha, ~25-30 % del ancho, alto casi total | ~30 % del ancho | UI bancaria; check verde | blanco/verde claro | sombra suave | entra deslizando desde el borde derecho a 16:32.4 (borroso), definida a 16:32.6; sale deslizando hacia la derecha 16:36.5-16:36.9 | "les dejo una captura de pantalla de la transferencia" 16:32.0-16:35.0; sale con "es 100 real y ahora sí" |

## Gráficos adicionales medidos a ±0,1 s
| id | entra | sale | dur | qué es | texto literal | posición | tamaño rel. | tipografía/rasgos | color | contorno/sombra | animación entrada/salida | sincronía |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G11 | 4:31.1 | 4:32.7 | 1.6 | "$90,000 MXN" verde con billetes y blob | $90,000 MXN | centro sobre los ojos de Topete | ~50 % del ancho | igual a G9 | verde neón | glow verde | destello blanco y blob de hoja a 31.1-31.2; billetes 31.3-32.3; texto se desenfoca y sale 32.6-32.7; a 32.8 solo queda la captura de teléfono a la derecha | dice "económicas" justo antes (30.5-30.6); el celular con la CFMOTO está en pantalla desde antes (inserto a la derecha) |
| G12 | 9:19.0 | 9:20.5 | 1.5 | Sticker "BOING!" mascota mango sobre fondo amarillo | BOING! | arriba-centro-izquierda | ~15 % del ancho | tarjeta amarilla con letras verdes | amarillo/verde | sombra | pop a 19.0 (pequeño), 19.1 completo; se queda; a 20.5 se desenfoca y se encoge, sale a 20.6 con un destello amarillo; luego tarjeta partida (hombre + mascota) 9:22.7-≥9:23.4 sin salida medida | "no tienes... boing de mango" (sub 19.0-19.4); golpe de audio a 9:20.6 (-16 LUFS) coincide con la salida |
| G13 | 18:28.8 | persiste (~18:42, no medido) | ≥13 | Rótulo "LA PAZ / TERCER EMPLEO / UBICACIÓN EN LA DESCRIPCIÓN" | LA PAZ TERCER EMPLEO UBICACIÓN EN LA DESCRIPCIÓN | arriba-derecha | ~18 % del ancho | icono de local a la izquierda, texto sans negrita | blanco y amarillo sobre placa oscura | sombra | desliza desde arriba/derecha: parcial a 28.8, completo a 29.0 | tras "yo sé que nos quedan muy pocas horas"; mismo rótulo vuelve 22:43-22:58 |
| G14 | 27:41.8 | 27:46.4 | 4.6 | Sticker moneda dorada con cara (león/mascota) abajo-izquierda | (ninguno) | abajo-izquierda, ocupa ~30 % del alto al inicio y encoge a ~8 % | variable | ilustración | dorado/amarillo | sombra | entra a 41.8 (parcial por borde izquierdo), crece hasta 43.1; desde 43.6 se encoge y se mueve hacia el centro-izquierda; a 46.8-48.4 aparece una moneda pequeña flotando al lado de su boca; desaparece ~27:48.4 | "vender este auto... llegar a nuestra meta" (27:42.4-27:46); pill $91,100 siempre visible |

## Inventario del resto (±1 s, de min_*)
- 0:07,7-0:10,9: HUD (G3). 0:11,75-0:12,4 y 0:57,8-1:00,5: reacciones B/N glitch con zoom y aberración cromática.
- 0:53,5-0:57: sticker gansito 3D a la izquierda. 1:08-1:13: rótulo PRIMER EMPLEO / UBICACIÓN EN LA DESCRIPCIÓN arriba-izquierda. 1:19-1:22 etiquetas de precio (starburst rosa/amarillo) grabadas en cámara [probablemente reales de la tienda, no añadidas].
- 2:10-2:11, 2:33-2:34, 3:09-3:13: marco REC de visor (esquinas blancas y timecode). 2:29-2:49 TAREA N2 (CONTAR LOS PELÓN PELONETA), 2:50-3:08 TAREA N3 (CONTAR LOS TUTSI POP).
- 3:17-5:57: pill $ (G8); $200 hasta 5:58; "+$200" 6:58 → "$400" 6:59; "$400" → "$800" 7:57-7:58; $800 +$100 → $900 12:45-12:47.
- 3:26 y 3:34 destellos amarillo/naranja; 4:00-4:07 etiquetas TAQUERO / PANADERO / VENDEDOR arriba-derecha con icono; 4:07-4:14 pantalla oscura con tarjetas verdes de autos y rosas de casas; 4:14 destello blanco.
- 4:37-4:42 clips meme (gato en laptop, gamer que se cae, hombre con audífonos); 4:43-4:46 captura de lista de correos con cursor de mano; 4:55-4:56 "$30,000 MXN" (mismo estilo que G9).
- 5:11, 5:14 y 5:20 destellos blancos alrededor de fotos de stock Ford Transit 5:12-5:14 y Honda Odyssey 5:16-5:20; 5:24-5:29 barras de cine negras; 5:45 sticker "Juan" (caballo).
- 6:15-6:52 y 7:17-7:50 marcador de fútbol arriba-derecha ("vs", balones, emojis de cara).
- 8:36-8:40 etiqueta EL PATRON; 8:43-8:47 rótulo SEGUNDO EMPLEO / UBICACIÓN EN LA DESCRIPCIÓN; 9:47-9:50 B/N con "*SE VA XD*"; 10:10-10:12 imagen encogida inclinada sobre negro (transición).
- 13:49-15:21 marco REC con icono y etiquetas COMPRADORA/COMPRADOR; 15:22 y 15:49 destellos naranja/blanco; 15:34-15:38 matrícula pixelada.
- 16:27-16:28 "$39,990 MXN" estilo G9 con destello blanco a 16:27; 17:15-17:17 inserto iPhone 03:27; 18:50 letrero real "ENTRADA EMPUJE" (en escena).
- 22:43-22:58 rótulo LA PAZ de nuevo; 23:46- pill $50,900; 24:08-24:09 "+$300" → "$51,100".
- 27:26-27:27 pill → "$91,100" con confeti de colores; 27:59 pill "$90,970"; 28:43-28:53 captura web CFMOTO 300 a la derecha; 29:18 pill → "$85,970"; 30:14 pill → "$45,970"; 32:25-32:27 pill → "$84,900".
- 31:17-31:21, 31:29-31:31, 31:55-31:57 matrícula pixelada; 31:34-32:14 marco REC; 32:32-32:49 marco REC; 32:50-33:14 subtítulos amarillos del vendedor.
- 33:45-33:58 inserto de factura CFMOTO (sin gráfico añadido); 33:58-34:15 cierre cinematográfico sin gráficos.
- [NO REVISADO: ninguno] — todas las hojas min_000-034 abiertas; la medición precisa a 0,1 s se limitó a los 14 gráficos de las tablas superiores.

## roto

# roto.md — 03_rRrL1UKjXS8

Recortes (rotoscopia / máscara de persona o de objeto) observados. Todo se infiere de fotogramas: "delante/detrás" y el método de máscara son [INFERIDO] cuando no se ve el borde. Tiempos ±0,1 s para los marcados con extra; los demás ±1 s.

| entra | sale | dur | qué se recorta | delante | detrás | cómo entra/sale | observado vs inferido |
|---|---|---|---|---|---|---|---|
| 0:01.7 | 0:04.7 | 3.0 | escena 3D: moto cubierta con tela roja sobre pedestal; dígitos TIEMPO 3D | (texto "MOTO"/"DEPORTIVA" 1.9-2.8 y contador) | lluvia de billetes verdes y fondo | escena entra con barrido/zoom a 1.5-1.7; sale con corte duro a 4.8 | observado: texto pasa por delante y por detrás de partes del pedestal en 1.9-2.8 (inferido que es composición 3D, no rotoscopia de persona) |
| 0:16.4 | 0:17.3 | 0.9 | sticker foto de niño pelón con marco blanco | Topete queda DETRÁS del sticker (el sticker tapa pecho y mano) | pared de piedra | pop a 16.4; sale con pixelado a 17.3 | observado: el sticker cubre a Topete, no hay recorte de persona; el pixelado cubre el sticker, no la cara |
| 0:53.5 | 0:57.0 | 3.5 | sticker gansito 3D a la izquierda | sticker delante de Topete | fachada del local | ~ | observado (±1 s) |
| 2:05.8 | 2:28.9 | 23.1 | logo de producto en tarjeta (Pulparindo/Pelón Pelonetá) | tarjeta delante | estante de tienda | entra con el corte | observado: cuadro plano, no recorte |
| 4:31.1 | 4:32.7 | 1.6 | texto "$90,000 MXN" + billetes cayendo | texto DELANTE de la cara (cubre los ojos) | cara y cuerpo de Topete, celular a la derecha | blob de hoja verde detrás del texto en 31.1-31.2 | observado: el texto tapa la cara; no hay máscara que devuelva la cara por delante del texto; el blob verde parece un alfa de "salpicadura" [INFERIDO] |
| 16:10.7 | 16:12.5 | 1.8 | texto "+$50,000 MXN" + billetes (G9) | texto DELANTE de la cara | cara, barandal gris | mismo blob verde y destello blanco 10.7-10.9 | observado; sin rotoscopia de persona |
| 16:27.4 | ~16:28.5 | ~1 | "$39,990 MXN" con blob verde | texto delante | cara de Topete | destello blanco a 16:27.4 | observado (±1 s) |
| 9:19.0 | 9:20.6 | 1.6 | sticker BOING mango (tarjeta amarilla) | tarjeta delante | cuerpos y techo | pop; se desenfoca 20.5 y sale con destello amarillo | observado: tarjeta rectangular, no recorte |
| 9:22.7 | ≥9:23.4 | ~0.7+ | tarjeta partida: hombre (foto) + mascota 3D (versión con cuerpo) | tarjetas delante | escena giratoria | entra directo a 22.7 | observado; recorte de la mascota sobre blanco [INFERIDO] |
| 27:41.8 | 27:48.4 | 6.6 | moneda dorada con cara (G14) | moneda delante de Topete (cubre su pecho y mano izquierda) | calle/coche rojo | entra por el borde izquierdo, se encoge y vuelve flotar | observado; tracking suave alrededor del cuerpo, la moneda pasa por detrás del subtítulo (el subtítulo siempre delante) |
| 5:45 | ~5:47 | ~2 | sticker "Juan" (caballo) | sticker delante | escena | ~ | observado (±1 s) |
| 0:44.9 | 0:46.9 | 2.0 | transición mosaico (G6) revela fachada | mosaico delante | plano nuevo | entra por mosaico, sale por disolución de bloques | observado: el mosaico se mueve en espiral desde el centro (donde estaba Topete), por lo que parece un recorte de Topete convertido en partículas [INFERIDO] |
| 17:15 | 17:17 | ~2 | inserto del iPhone 03:27 | inserto delante | escena | ~ | observado (±1 s) |
| 15:34 / 31:17 / 31:29 / 31:55 | +4 s c/u | ~2-4 | pixelado de matrículas (censura) | bloque pixelado delante | placa del auto | aparece/sale con el movimiento de cámara (tracking) | observado: bloque sigue la placa con ligero retraso; no hay máscara humana |
| 28:43 | 28:53 | 10 | captura web CFMOTO 300 lado derecho | captura delante | Topete a la izquierda | corte duro | observado (±1 s) |
| 0:11.75 / 0:57.8 | 0:12.4 / 1:00.5 | 0.65 / 2.7 | reacciones B/N glitch (la persona no se recorta, es filtro de pantalla completa con zoom) | n/a | n/a | glitch cromático | observado: sin recorte |

No se detectó rotoscopia de persona con el borde delante de texto (p. ej. texto que pase por detrás de la cabeza). Los gráficos tapan la cara; el único efecto 3D con profundidad real es la escena de TIEMPO/moto de 1.7-4.7 s. [NO REVISADO: ninguno]

## sonido

# sonido.md — 03_rRrL1UKjXS8

## Resumen de loudness (audio/loudness.tsv y métricas)
- Integrado -13.3 LUFS, LRA 8.8 LU, pico real +2.1 dBFS (positivo: riesgo de recorte; es un master caliente para YouTube que normaliza a -14).
- Diálogo en exterior con viento; golpes de audio (golpes.tsv, 287 filas) marcan aumentos súbitos de volumen (subidas de 9-112 LU en 0.1 s).
- El archivo de transcripción (voz.srt/json/txt) NO contiene marcas "(música)" ni efectos escritos [TEXTO]: la presencia de música se infiere solo de cama.tsv/espectros [INDIRECTO].
- Cama de graves continua < 300 Hz en los 7 espectros (espectro_00-06): ambiente/música de fondo constante [INDIRECTO].

## Tabla de eventos
| TC | tipo | evidencia | qué pasa en imagen / diálogo |
|---|---|---|---|
| 0:00.4 | golpe (-8.9 LUFS, +112 LU) | golpes.tsv | inicio del video; Topete mueve la moneda; "Tengo que convertir..." |
| 0:01.5-3.0 | whoosh/impactos [INDIRECTO] | picos en golpes.tsv no hay; espectro_00 banda alta activa | EN UNA / MOTO / DEPORTIVA y cuenta del TIEMPO |
| 0:04.0 | confeti/celebración [INFERIDO] | no medido | contador dorado |
| 0:07.2 y 0:08.1 | golpes (-12.6 y -8.8 LUFS) | golpes.tsv | entra el HUD rojo con la cuenta regresiva a 7.7 |
| 0:18.7 | golpe (-12.2 LUFS) | golpes.tsv | entra la tarjeta calendario 18.5 |
| 0:45.5 | golpe (-6.6 LUFS) | golpes.tsv | transición mosaico, revelación de la fachada |
| 1:20-1:28 | hueco oscuro en espectro_00 (~80-88 s) | espectro_00.png [INDIRECTO] | zona con etiquetas de precio y cambios rápidos de plano; posible silencio de música |
| 1:35 | ritmo (cama_cambios 95 s ritmo on) | cama_cambios.tsv [INDIRECTO] | cortes rápidos T35-T53 (1:37-1:57), edición acelerada con música |
| 1:55-2:15 | ritmo off/on (115 off, 125 on, 135 off, 175 on, 180 off, 185 on, 195 off) | cama_cambios.tsv [INDIRECTO] | recorrido de tienda: tareas N1-N3 |
| 2:05.7 | golpe (-22 LUFS, +11 LU) | golpes.tsv | corte a la tienda con TAREA N1 |
| 7:50 | ritmo on (cama_cambios 470) | cama_cambios.tsv [INDIRECTO] | tras el marcador de fútbol |
| 8:30-8:35 | ritmo -18 dB y off | cama_cambios.tsv [INDIRECTO] | segundo empleo: etiqueta EL PATRON |
| 9:20.6 | golpe (-16 LUFS) | golpes.tsv | sale la tarjeta BOING; tarjeta partida a 9:22.7 |
| 15:00-15:05 | ritmo -30 dB y off | cama_cambios.tsv [INDIRECTO] | marco REC de compradores |
| 16:10.7 | whoosh/impacto [INFERIDO] | sin golpe detectado en golpes.tsv | texto +$50,000 con destello blanco |
| 17:08-17:17 | hueco de banda alta en espectro_03 (~128-137 s del bloque) | espectro_03.png [INDIRECTO] | escena de noche en banca, ambiente bajo |
| 17:24.3-17:25.1 | silencio (0.74 s) | silencios.txt | Topete en pausa dramática (toma 242) |
| 19:05-19:10 | ritmo -26 dB y off | cama_cambios.tsv [INDIRECTO] | tras el rótulo LA PAZ |
| 21:55-22:05 | ritmo on/off (1315 on, 1325 off) | cama_cambios.tsv [INDIRECTO] | cambio de estructura |
| 25:15-25:20 | ritmo on/off | cama_cambios.tsv [INDIRECTO] | tomas largas de ventas |
| 31:08.0-31:09.2 | silencio (1.15 s) | silencios.txt | fotograma negro (T361 termina, T362 empieza 31:09.1) |
| 32:49.0-32:49.7 | silencio (1.10 s) | silencios.txt | fotograma negro (T373 32:48.5-32:49.6) |
| 32:50 | nivel -180 dB | cama_cambios | negro/silencio |
| 32:55-33:00 | ritmo -16 dB / off | cama_cambios.tsv [INDIRECTO] | inicio de música de cierre |
| 33:55-34:16 | ritmo -17 dB hasta el final | cama_cambios.tsv [INDIRECTO] | cierre cinematográfico; espectro_06 muestra final cinemático fuerte (~34:10-34:15) |
| 34:10.2-34:15.0 | impactos/whoosh [INFERIDO] | espectro_06 | destello blanco, estela de luz, montaje rápido de la moto |

## Notas
- Sin efectos de sonido escritos en el texto (sin [TEXTO]); todo lo de música/ritmo es de espectros y cama_cambios (INDIRECTO). No se pudo verificar por oído.
- Las banderas "ritmo on/off" son ventanas de música rítmica muy tenue (hasta -30 dB); el montaje se apoya en música baja, con subidas puntuales en gráficos.
- [NO REVISADO: ninguno]; los 7 espectros se abrieron una vez.


---
# Video 04_rVdb_e2Ew00

## resumen_registro

# resumen_registro.md — 04_rVdb_e2Ew00 (17:37.44, 1274x720, 24 fps)

- Cobertura: abiertas una vez cada una las hojas `gancho_1-4`, `tomas_001-005`, `min_000-017` (18) y `espectro_00-03`; además ~30 imágenes extra en `evidencia/04_rVdb_e2Ew00/extra/` (`g_*` a 10 fps, `h_*` a 5 fps, `ct_*` contactos de v2 #61-149, `sub_all.png`). No hay rangos `[NO REVISADO]`.
- Tomas: 149 filas v2; 4 FP (#1, #110, #126, #143); 16 cortes ocultos añadidos `[AÑADIDO]`; **161 tomas reales** (`metricas.json` dice 142, que no incluye los ocultos ni los planos de ~0.5 s). Las hojas `tomas_*` usan la numeración de `tomas.csv` (T hoja = T v2 - 1 a - 7).
- Gancho (0-30 s): la fila v2 #2 se divide en 3 tomas reales (glitch/slice a 1.15 y 2.45 s); gráfico principal: círculo+flecha 2.5-4.08 y "McDONALDS" 3.35-4.08 (sincronizado con "McDonald's@3.50").
- Gráficos: 34 entradas en `graficos.md` (5 relojes con efecto de máquina de escribir, tarjetas Andy/Carls Jr/CÁMARA PAGADA, PIP, QR 4:26-4:34, bloque Revolut con texto legal, 5+ memes con texto, pantalla final) + estilo de subtítulos (blanco/amarillo con contorno negro, ~85-90 % de altura). ±0.1 s en los marcados con `*`.
- Rotoscopiado/máscaras: 10 entradas, todas geométricas (círculo 2.5-4.08, viñeta B/N 14.79-18.08, tarjetas, PIP) o inferidas en memes; **ningún recorte de persona delante de texto**.
- Sonido: I -13.4 LUFS, LRA 2.6, pico -4.2 dBFS; sin silencios >= 0.4 s; 64 golpes de nivel (la mayoría inicios de frase/gritos); 1 cama con ritmo probable (14:05) y música de pantalla final probable [INDIRECTO] 17:27-17:37; "CÁMARA PAGADA" casi sin voz.
- Dudas: (1) los cortes en 9:09.7 (whip-pan) y 17:07-17:15 se dejaron como movimiento, no corte; (2) los 220 candidatos de `candidatos.csv` solo se verificaron los citados en `tomas.md`; (3) tiempos y textos de los gráficos medios (distintos de los de `*`) tienen ±1 s; (4) los nombres de fuentes tipográficas son inferidos; (5) la caja de texto 1:16.5-1:22.5 se leyó en miniatura y puede tener errores de transcripción; (6) los memes como recortes: "inferido"; (7) algunas descripciones de v2 #61-149 salieron de un solo fotograma por toma (`ct_*`).
- Archivos: `tomas.md`, `graficos.md`, `roto.md`, `sonido.md`, `resumen_registro.md`.

## tomas

# tomas.md — 04_rVdb_e2Ew00 · "Pase La Noche En Los Juegos de Mcdonalds Sin Que Nadie Supiera" (17:37.44)

Fuente: `tomas_v2.csv` (149 filas) cruzado con hojas `tomas_001-005`, `min_000-017`, `gancho_1-4`, `candidatos.csv` y fotogramas extra a 5-10 fps en `evidencia/04_rVdb_e2Ew00/extra/` (ventanas `g_*` = 10 fps, `h_*` = 5 fps). Video real 1274x720, 24 fps.
TC = mm:ss.cc. Numeración = la de `tomas_v2.csv`. Las hojas `tomas_*` usan la numeración de `tomas.csv`: T hoja = T v2 - 1 (v2 3-109), -2 (v2 111-125), -3 (v2 127-137), -4 (v2 139), -5 (v2 141-142), -6 (v2 144-145), -7 (v2 147-149).
Precisión de los cortes: ±0,05 s en los que vienen de `tomas_v2.csv`; ±0,1-0,2 s en los marcados `[AÑADIDO]` (detectados en `min_*`/fotogramas extra, confirmados con `candidatos.csv` cuando lo cita la nota).

Glosario de personajes (solo descriptivo):
- **PRES** = presentador a cámara en "estudio" (camiseta negra, pared de espuma acústica turquesa + panel azul).
- **PROT** = protagonista en los juegos (camiseta negra, cable de micro lavalier visible), a veces grabando selfie dentro del tobogán.
- **AMI** = amigo con gafas y sudadera negra "Essentials" (hace de vigía fuera).
- **SPON** = bloque Revolut: presentador de camisa azul + amigo con gafas y chaqueta negra, cocina clara (2:55-4:35).
- "two-shot barra" = PROT + AMI sentados en la barra del Carl's Jr con luces RGB.

Colores/luz: los juegos tienen iluminación RGB que cambia (verde/rojo/azul/morado). Eso produce muchos "cambios suaves" que NO son cortes.

## Tabla de tomas

| T | inicio | fin | dur s | encuadre | movimiento | corte de entrada | contenido | rol |
|---|---|---|---|---|---|---|---|---|
| T1 | 00:00.00 | 00:00.20 | 0.20 | PPP | zoom digital/whip (borroso) | inicio — **FP** | primer fotograma: cara de PROT desenfocada que "entra" a cuadro; es el mismo plano que T2a (efecto de arranque zoom-blur) | A-cámara |
| T2a | 00:00.20 | 00:01.15 | 0.95 | PMC | fija (trípode) | whip/blur (continuación de T1) | PROT en exterior nocturno, micro en mano, gesticula: "En este video vamos a pasar la noche..." | A-cámara |
| T2b | 00:01.15 | 00:02.45 | 1.30 | PMC | mano (selfie) | glitch/slice wipe (1.10-1.30) **[AÑADIDO]** | selfie de PROT bajo tobogán rojo/morado, mano en la barbilla, luz magenta | acción/A-cámara |
| T2c | 00:02.45 | 00:04.08 | 1.63 | PG | fija | glitch/slice wipe (2.40-2.60) **[AÑADIDO]** | interior de los juegos verde-amarillo con lámpara; encima: círculo con la cara de PROT, flecha roja y texto "DE UN McDONALDS" (ver graficos.md). Fila v2 "2" (gradual) = T2a+T2b+T2c | B-roll + gráfico |
| T3 | 00:04.08 | 00:06.25 | 2.17 | PG | fija | seco | PROT asomado en el túnel circular de los juegos, mano en la boca; "un señor no se veía muy feliz" | B-roll |
| T4 | 00:06.25 | 00:09.17 | 2.92 | PMC | mano (selfie, whip al entrar) | whip | PROT selfie dentro del tobogán rojo, susurra "ahí está el empleado... estamos jo**" | acción |
| T5 | 00:09.17 | 00:12.04 | 2.88 | cenital/POV | caminando | seco | suelo de goma verde, tobogán turquesa, vaso rojo; voz de empleado "retírese por favor". Es el mismo clip que 16:55-17:06 (reutilizado) | B-roll |
| T6 | 00:12.04 | 00:14.79 | 2.75 | PM | fija | seco | PROT en exterior nocturno sonríe, retuerce el micro; "así que vamos a entrar para que les cuente mi plan" | A-cámara |
| T7 | 00:14.79 | 00:18.08 | 3.29 | PG (encuadre reducido) | mano | fundido desde negro (14.75-15.00) | B/N tipo visión nocturna: PROT de espaldas caminando; imagen al ~45 % del cuadro con viñeta sobre negro (ver roto.md) | B-roll |
| T8 | 00:18.08 | 00:22.25 | 4.17 | PP contrapicado | mano/caminando | seco | selfie desde abajo entrando al local, techo naranja; "ya estamos entrando al lugar"; la mano barre la lente 21.5-22.1 (cambio suave 0.21) | acción |
| T9 | 00:22.25 | 00:24.29 | 2.04 | PP contrapicado | caminando | seco (flare) | cara de PROT vista desde abajo, luces de techo con flare | acción |
| T10 | 00:24.29 | 00:28.58 | 4.29 | PP contrapicado | caminando/mano | seco | PROT sube escalera, sonríe, se acerca a la lente ("algo barato para iniciar"); cambios suaves 27.3-28.5 = acercamiento a lente | acción |
| T11 | 00:28.58 | 00:29.83 | 1.25 | PPP | fija | whip (frame 28.50 borroso) | PRES en estudio, ríe | A-cámara |
| T12a | 00:29.83 | 00:35.40 | 5.57 | gráfico completo | fija | seco (29.75-29.85, inicia a pantalla completa y hace zoom-out a tarjeta 29.9-30.6) | captura de YouTube "Una noche en los juguitos de McDonald's // Andy" enmarcada con brillo sobre fondo negro cuadriculado; el video de dentro cambia de plano 34.0 (cambio suave interno = FP) | inserto (captura) |
| T12b | 00:35.40 | 00:39.83 | 4.43 | PP | fija | slide/slice vertical con blur (35.2-35.5) **[AÑADIDO]** | PRES en estudio habla de Andy; zoom digital hacia 38.96 (cand. 0.261) | A-cámara |
| T13 | 00:39.83 | 00:41.42 | 1.58 | PPP | zoom digital | seco (jump + B/N) | PRES en blanco y negro, sonriente, más cerca ("eso sonó raro") | reacción |
| T14 | 00:41.42 | 00:51.83 | 10.42 | PG contrapicado | fija | seco | desde el mostrador: PROT de pie con brazos abiertos visto desde abajo; pide vaso de refresco ($55) | acción |
| T15a | 00:51.83 | 00:54.25 | 2.42 | POV | mano/whip | seco | máquina de refrescos y comedor, barrido rápido 53.4-54.2 | B-roll |
| T15b | 00:54.25 | 00:59.70 | 5.45 | gráfico completo | fija (tarjeta) | disolvencia (54.2-54.5; foto fachada Carl's Jr en blanco) **[AÑADIDO]** | foto de fachada Carl's Jr como fondo + tarjeta con título "CARLS JR" | gráfico |
| T15c | 00:59.70 | 01:00.62 | 0.92 | PG | fija | wipe horizontal (59.5-59.8) **[AÑADIDO]** | mesa vacía con servilletero, bancas de madera ("nos vamos a sentar aquí") | B-roll |
| T16 | 01:00.62 | 01:04.21 | 3.58 | POV | mano (whip) | whip | recorrido por el segundo piso, pasan dos chicos ("pasen, pasen, actúa normal") | B-roll |
| T17 | 01:04.21 | 01:12.71 | 8.50 | PM (two-shot mesa) | mano (selfie) | seco | PROT + AMI de espaldas a la mesa; inserto PIP 1:08.45-1:12.65 del juego de McDonald's | A-cámara |
| T18 | 01:12.71 | 01:29.33 | 16.62 | PM (two-shot mesa) | mano | seco (jump, cambia fondo) | mismo two-shot; caja de texto inferior 1:16.5-1:22.5; cambio suave 1:28.0 (0.20) = gesto de mano | A-cámara |
| T19 | 01:29.33 | 01:30.50 | 1.17 | PPP | fija | seco | meme: cara con ojos desorbitados sobre fondo blanco con barras laterales | meme/clip |
| T20 | 01:30.50 | 01:34.21 | 3.71 | PM | mano | seco | two-shot mesa; "los juegos, hay niños, no podemos grabar así" | A-cámara |
| T21 | 01:34.21 | 01:35.21 | 1.00 | PM | fija | seco | meme: policía mexicano (cuerpo entero) sobre blanco | meme/clip |
| T22 | 01:35.21 | 01:42.75 | 7.54 | PM | mano | seco | two-shot mesa; "con justa razón... me reconocieron los del Carl's Jr" | A-cámara |
| T23 | 01:42.75 | 01:50.17 | 7.42 | PM (pantalla) | fija (video) | seco | meme: hombre barbudo escribiendo en pizarrón + título "EL DANIEL NO LO GRABO"; el audio del meme trae diálogo ("¿tú eres jDaniel?...") | meme/clip |
| T24 | 01:50.17 | 01:55.83 | 5.67 | PM | mano | seco | two-shot: AMI se toca la cara, PROT ríe | reacción |
| T25 | 01:55.83 | 02:01.00 | 5.17 | PM | mano | seco | two-shot: PROT gesticula, AMI cruzado de brazos | A-cámara |
| T26 | 02:01.00 | 02:02.58 | 1.58 | PM | fija | seco | meme: mono con labios rojos, "para este grupo" | meme/clip |
| T27 | 02:02.58 | 02:04.29 | 1.71 | PM | mano | seco | two-shot mesa | reacción |
| T28 | 02:04.29 | 02:05.62 | 1.33 | PM | fija | seco | meme "TUS TÍOS": dos señores cara a cara | meme/clip |
| T29 | 02:05.62 | 02:08.50 | 2.88 | PM | mano | seco | two-shot; servilleta pasa frente a la lente 2:07.3-2:07.9 | A-cámara |
| T30 | 02:08.50 | 02:15.96 | 7.46 | PP cenital | mano | seco | ticket de Carl's Jr sobre la mesa ($298, 19:48 pm); el ticket gira/escala al acercarlo | inserto (objeto) |
| T31 | 02:15.96 | 02:18.08 | 2.12 | PPP | fija | whip | PRES en estudio | A-cámara |
| T32 | 02:18.08 | 02:22.29 | 4.21 | PG contrapicado | fija | seco | desde el mostrador, PROT brazos abiertos esperando (reutiliza el encuadre de T14) | B-roll |
| T33 | 02:22.29 | 02:25.83 | 3.54 | PPP | fija | seco | PRES estudio, mueca/sonrisa | A-cámara |
| T34 | 02:25.83 | 02:30.54 | 4.71 | PP | fija | seco (jump) | PRES estudio, algo más abierto, ríe | A-cámara |
| T35 | 02:30.54 | 02:34.46 | 3.92 | PG/PM | mano (whip) | whip | PROT caminando hacia el local, cruza puerta (sin cámara a cara) | B-roll |
| T36 | 02:34.46 | 02:38.12 | 3.67 | PM (two-shot barra) | mano | seco | PROT y AMI en barra, luces magenta/azules | acción |
| T37 | 02:38.12 | 02:39.75 | 1.62 | PP | fija | seco | PRES estudio, entrecierra ojos | A-cámara |
| T38 | 02:39.75 | 02:40.38 | 0.62 | PPP | zoom digital | seco (jump con zoom, mismo plano) | PRES estudio, gesto "OK" | reacción |
| T39 | 02:40.38 | 02:46.54 | 6.17 | PM | mano | flash naranja/blanco (2:40.3-2:40.9) | tras el flash: PROT come hamburguesa en la barra, la levanta a cámara (2:46) | acción |
| T40 | 02:46.54 | 02:47.08 | 0.54 | PM | mano | seco | two-shot barra con hamburguesa (plano breve) | acción |
| T41 | 02:47.08 | 02:47.88 | 0.79 | PM | fija | seco | foto de dos personas (hombre de negro y mujer) sobre blanco, "pero miren esa joya" | meme/clip |
| T42 | 02:47.88 | 02:52.79 | 4.92 | PM | mano | seco | two-shot barra con hamburguesa/AMI | acción |
| T43 | 02:52.79 | 02:54.00 | 1.21 | PM | fija | seco | meme "pov: sabes el contexto": muñeco con moño rojo sobre fondo oscuro/blanco | meme/clip |
| T44 | 02:54.00 | 02:55.54 | 1.54 | PP | mano | seco | AMI sonriendo a cámara con auricular, cable | reacción |
| T45 | 02:55.54 | 02:59.83 | 4.29 | PM | fija | seco (cambio de locación) | **inicio bloque SPON**: presentador de camisa azul ante pared blanca/gris, "Panas, vamos a hacer una pausa..." | A-cámara |
| T46-T49 | 02:59.83 | 03:06.46 | 6.63 | PM (two-shot cocina) | fija | seco (4 jump cuts: 3:00.96, 3:02.83, 3:04.12) | camisa azul + amigo chaqueta negra en la barra de cocina; platos de pollo y botanas; broma "pagamos cada quien" | A-cámara/acción |
| T50-T52 | 03:06.46 | 03:11.71 | 5.25 | PM (two-shot cocina) | fija | seco (3 jump cuts: 3:07.12, 3:10.08) | mismo two-shot; "yo voy a pagar... con Revolut" | A-cámara |
| T53 | 03:11.71 | 03:15.50 | 3.79 | gráfico completo | fija | seco a negro | logo "Revolut" blanco con reflejo sobre negro + texto legal inferior (ver graficos.md) | gráfico |
| T54-T55 | 03:15.50 | 03:21.67 | 6.17 | PM | fija | seco (jump 3:19.50) | two-shot cocina, explica dividir la cuenta | A-cámara |
| T56 | 03:21.67 | 03:25.92 | 4.25 | PM | fija | seco | two-shot, "¿qué es Revolut?... banco, super app" | A-cámara |
| T57 | 03:25.92 | 03:28.54 | 2.62 | gráfico completo | fija | seco | blanco: "ADMINISTRAR TU DINERO" → "HACER PAGOS" (tipografía fina negra) | gráfico |
| T58 | 03:28.54 | 03:36.67 | 8.13 | PM | fija | seco | two-shot; cambios suaves 3:32.25 (0.24) y 3:35.75 (0.24) = micro jump-cuts con ligero cambio de encuadre (~5 %), comprobados a 5 fps; "ver más funciones" | A-cámara |
| T59-T60 | 03:36.67 | 03:39.92 | 3.25 | PM→PMC | fija | seco (jump con punch-in en 3:36.67; otro 3:37.25) | acercamiento al two-shot ("convénceme") | A-cámara |
| T61 | 03:39.92 | 03:47.96 | 8.04 | gráfico completo | fija | seco | captura de pantalla de la app Revolut (móvil azul sobre blanco, saldo $0) + subtítulo "puedes..." + texto legal | gráfico |
| T62 | 03:47.96 | 03:49.71 | 1.75 | PM | fija | seco | two-shot cocina, camisa azul levanta el dedo "también" | A-cámara |
| T63 | 03:49.71 | 03:54.08 | 4.38 | gráfico completo | fija | seco | tarjeta blanca "Compras y Acumulas" + tarjeta Revolut girada, "Cada vez..." | gráfico |
| T64 | 03:54.08 | 04:00.21 | 6.12 | PM | fija | seco | two-shot cocina, "recompensas" | A-cámara |
| T65 | 04:00.21 | 04:01.12 | 0.92 | PMC | fija | seco (jump con acercamiento) | camisa azul más cerca, amigo mira de lado | A-cámara |
| T66 | 04:01.12 | 04:02.83 | 1.71 | PM | fija | seco | two-shot ("A ver... pago") | A-cámara |
| T67 | 04:02.83 | 04:04.00 | 1.17 | PMC | fija | seco | camisa azul en PP lateral, dedo arriba ("no tan...") | A-cámara |
| T68 | 04:04.00 | 04:05.08 | 1.08 | PM | fija | seco | two-shot ("Si pagas") | A-cámara |
| T69 | 04:05.08 | 04:09.00 | 3.92 | gráfico completo | fija | seco (aparece en fundido: título gris que se aclara) | tarjeta blanca "Sí, y con cualquier tarjeta..." + tarjeta Revolut azul + logo Mastercard, "crédito" | gráfico |
| T70 | 04:09.00 | 04:11.75 | 2.75 | PM | fija | seco | two-shot ("Ningún...") | A-cámara |
| T71 | 04:11.75 | 04:12.75 | 1.00 | gráfico completo | fija | seco | negro con logo "Revolut" gris metálico, subtítulo "solo" | gráfico |
| T72 | 04:12.75 | 04:14.92 | 2.17 | PM | fija | seco | two-shot ("función") | A-cámara |
| T73 | 04:14.92 | 04:20.75 | 5.83 | gráfico completo | fija | seco | captura app Revolut blanca, subtítulo "gastos" (cand. 4:20.88 = 0.296: corte ya incluido en v2) | gráfico |
| T74 | 04:20.75 | 04:22.54 | 1.79 | PM | fija | seco | two-shot ("manches") | A-cámara |
| T75 | 04:22.54 | 04:23.50 | 0.96 | PM | fija | seco | two-shot, amigo hace gesto con la mano ("Me convenciste") | reacción |
| T76 | 04:23.50 | 04:27.29 | 3.79 | PM | fija | seco | two-shot ("ya sabes"); aparece QR arriba-izquierda en 4:26.0 | A-cámara |
| T77 | 04:27.29 | 04:29.54 | 2.25 | PM contrapicado/cenital | mano | seco | camisa azul se inclina sobre la cámara (plano muy cercano), QR visible, "Descarga Revolut" | A-cámara |
| T78 | 04:29.54 | 04:34.21 | 4.67 | PM cenital | mano | seco (jump) | camisa azul sigue inclinado sobre la mesa hablando a lente; amigo come; QR hasta 4:34.0 | A-cámara |
| T79 | 04:34.21 | 04:35.75 | 1.54 | PM | mano | seco | camisa azul se levanta y toma el celular del amigo ("Revolut") | acción |
| T80 | 04:35.75 | 04:51.12 | 15.38 | PM (two-shot barra) | fija/mano | seco (fin del bloque SPON, vuelta al local) | PROT y Dani en la barra (sudadera negra / camiseta negra); luces RGB; "ok, panas"; cama de música 4:40 (-15.7 dB, [INDIRECTO]) | A-cámara |
| T81 | 04:51.12 | 04:52.33 | 1.21 | PM | fija | seco | meme: perrito chihuahua blanco, texto "Yo viendo como la de 1500 se le sale un huevo" sobre fondo blanco | meme/clip |
| T82 | 04:52.33 | 04:54.21 | 1.88 | PPP | fija | seco | PRES en estudio (espuma acústica turquesa), habla a cámara | A-cámara |
| T83 | 04:54.21 | 04:58.71 | 4.50 | PM | mano | seco | PROT en el comedor con cesta de comida, come | acción |
| T84 | 04:58.71 | 05:05.12 | 6.42 | PP | fija | seco | PRES estudio | A-cámara |
| T85 | 05:05.12 | 05:06.79 | 1.67 | PPP | zoom digital | seco (jump + acercamiento) | PRES estudio, plano más cerrado | A-cámara |
| T86 | 05:06.79 | 05:09.17 | 2.38 | PP | fija | seco | PRES estudio | A-cámara |
| T87 | 05:09.17 | 05:32.58 | 23.42 | PM (two-shot barra) | mano | flash naranja (5:09.12-5:09.46; cand. 0.296 en 5:09.42) | PROT y Dani comiendo, luz cambia naranja/magenta/azul (cambios suaves 5:15.67 y 5:26.83 = luz, no corte); "panas, ya lo vamos a hacer al queso" | acción |
| T88 | 05:32.58 | 05:42.42 | 9.83 | gráfico completo | fija | seco (cand. 5:32.29-5:32.46) | tarjeta negra "CÁMARA PAGADA" blanco, centrada, estática (golpe de nivel +8.0 LU en 5:33.7) | gráfico |
| T89 | 05:42.42 | 05:45.29 | 2.88 | POV | mano | seco | tobogán verde turquesa con mano de PROT; "panas, estamos dentro" | acción |
| T90 | 05:45.29 | 05:50.92 | 5.62 | PM | mano (selfie) | seco | PROT dentro del tobogán verde con micro en mano, cámara cae 5:47.0-5:47.3; reloj "08:25pm" entra 5:48.2 | acción + gráfico |
| T91 | 05:50.92 | 06:04.25 | 13.33 | PM | mano (selfie) | match / seco (el reloj sigue encima) | PROT selfie en tobogán verde, mano con micro; reloj se desvanece 5:54.5-5:55.2; "para que pues no noten" | A-cámara |
| T92 | 06:04.25 | 06:08.33 | 4.08 | PP contrapicado | mano | seco | Dani en primer plano sonriendo desde abajo (subtítulo amarillo "Dani sigue arriba") | reacción |
| T93 | 06:08.33 | 06:18.50 | 10.17 | detalle | mano | seco | manos de Dani con anillos sobre sudadera negra, fondo luz roja ("supongo yo") | B-roll |
| T94 | 06:18.50 | 06:29.25 | 10.75 | PM | mano (selfie) | seco | PROT en tobogán verde, mano con micro en la boca ("me dicen allá afuera") | A-cámara |
| T95 | 06:29.25 | 06:36.08 | 6.83 | POV | fija/mano | seco | interior del tobogán turquesa con destello de linterna ("donde más voy a estar"); golpe +9.5 LU en 6:34.3 | B-roll |
| T96 | 06:36.08 | 06:38.75 | 2.67 | PP | fija | seco | PRES estudio sonriente | A-cámara |
| T97 | 06:38.75 | 06:53.79 | 15.04 | PM | mano (selfie) | seco | PROT en tobogán naranja, ventana con noche detrás ("miren"); reloj "09:30pm" 6:49.5-6:52.8 (corte a tobogán naranja ~6:51.0 según fotogramas, v2 no lo marca aparte porque ya es esta toma) | A-cámara + gráfico |
| T98a | 06:53.79 | 07:07.40 | 13.61 | PM | mano | seco | Dani en banca de madera con celular, subtítulo amarillo "un mensaje a Daniel" | acción |
| T98b | 07:07.40 | 07:15.08 | 7.68 | POV | mano | whip/blur (7:06.0-7:07.9) **[AÑADIDO]** | paneles de madera del comedor, cuadro borroso; luego plano del vaso | B-roll |
| T99 | 07:15.08 | 07:38.50 | 23.42 | POV→PM | mano | seco (golpe +9.9 en 7:14.9) | vaso en primer plano sobre madera, la cámara retrocede a Dani en 7:17.8 (sin corte), Dani habla por teléfono | acción |
| T100 | 07:38.50 | 07:48.21 | 9.71 | PM | mano (selfie) | seco | PROT en tobogán rojo; reloj "10:45pm" 7:40.8-7:43.8 | A-cámara + gráfico |
| T101 | 07:48.21 | 07:55.75 | 7.54 | PP | fija | seco | PRES estudio, ríe | A-cámara |
| T102 | 07:55.75 | 07:58.58 | 2.83 | PM | mano (selfie) | seco/flash naranja (cand. 7:55.7-7:56.04) | PROT en luz naranja saturada con micro en la boca ("así que tenemos que salir"); golpe +13.4 LU 7:54.6 | acción |
| T103a | 07:58.58 | 08:00.80 | 2.22 | POV | mano | seco | pies de PROT en el tobogán turquesa ("voy a intentar de que sea...") | B-roll |
| T103b | 08:00.80 | 08:08.46 | 7.66 | PM | mano | seco (cand. 8:01.17 = 0.183) **[AÑADIDO]** | Dani asomado al balcón/barandal | acción |
| T104 | 08:08.46 | 08:15.12 | 6.67 | PG | mano | seco | pantalla casi negra con viñeta verde ("oh no, panas") | acción |
| T105a | 08:15.12 | 08:19.50 | 4.38 | PG | fija/mano | seco | Dani junto a la cerca del segundo piso, mirando hacia abajo ("ahorita vamos a esperar", golpe +8.7 en 8:17.6) | acción |
| T105b | 08:19.50 | 08:21.15 | 1.65 | detalle | mano | seco (cand. 0.185/0.164/0.188) **[AÑADIDO]** | mano de Dani en la oscuridad | acción |
| T105c | 08:21.15 | 08:22.30 | 1.15 | POV | mano | seco **[AÑADIDO]** | POV dentro del tobogán rojo | B-roll |
| T105d | 08:22.30 | 08:29.83 | 7.53 | pantalla negra | fija | seco **[AÑADIDO]** | negro con audio, subtítulo "ahí viene alguien" 8:27 | B-roll (negro con audio) |
| T106 | 08:29.83 | 08:36.17 | 6.33 | PP | fija | seco | PRES estudio | A-cámara |
| T107 | 08:36.17 | 08:39.96 | 3.79 | PM | mano (selfie) | seco | PROT en el tobogán verde con micro | acción |
| T108 | 08:39.96 | 08:42.67 | 2.71 | PP | fija | seco | PRES estudio | A-cámara |
| T109 | 08:42.67 | 08:43.20 | 0.53 | PM | mano | seco | Dani con luz naranja intensa, manos en la boca | reacción |
| T110 | 08:43.20 | 08:54.50 | 11.30 | PM | mano | **FP** (gradual: solo la luz naranja pasa a neutra, mismo encuadre) | Dani sentado en el piso del juego, manos en la boca ("no sé si me escuche muy bien") | A-cámara/reacción |
| T111 | 08:54.50 | 09:02.21 | 7.71 | POV | mano | seco | pantalla casi negra, siluetas ("ok, panas, voy a salir") | B-roll |
| T112 | 09:02.21 | 09:04.46 | 2.25 | POV | mano (whip) | seco | tobogán verde borroso + barra del restaurante girando | B-roll |
| T113 | 09:04.46 | 09:19.67 | 15.21 | PM | gimbal/mano | seco | Dani sentado de lado en el comedor, hace gestos hacia PROT (posible whip-pan a 9:09.7; no se confirmó como corte); golpes +9.2 y +8.8 en 9:05.0/9:06.3, +11.8 en 9:10.7 | A-cámara |
| T114 | 09:19.67 | 09:40.75 | 21.08 | PM | mano | seco | Dani entre paneles rojos, mira a PROT ("haz de cuenta que empezó a subir"), subtítulos amarillos | A-cámara |
| T115 | 09:40.75 | 10:00.62 | 19.88 | PM | fija | seco | Dani con luz naranja intensa junto a la cerca ("chicos, ahorita") | A-cámara |
| T116a | 10:00.62 | 10:10.95 | 10.33 | PG | fija | seco | Dani de pie en el área de juegos (plano abierto), "una señora" | acción |
| T116b | 10:10.95 | 10:17.42 | 6.47 | PM | fija | seco (cand. 0.27) **[AÑADIDO]** | mismo Dani, plano más cerrado | acción |
| T117 | 10:17.42 | 10:19.12 | 1.71 | POV | mano (whip) | seco | tobogán azul y escalera blanca en barrido ("ok, panas") | B-roll |
| T118 | 10:19.12 | 10:21.38 | 2.25 | POV | mano | seco | oscuro, tobogán azul ("ya estamos entrando de nuevo") | B-roll |
| T119 | 10:21.38 | 10:33.42 | 12.04 | POV | mano/caminando | seco | pasillo de juegos azul con tobogán amarillo ("vamos por acá") | B-roll |
| T120 | 10:33.42 | 10:44.21 | 10.79 | POV | mano | seco | mirando por ventana del tobogán verde a la calle; "11:30pm" entra 10:37.7 (golpe +9.0 en 10:39.8) | B-roll + gráfico |
| T121 | 10:44.21 | 10:49.08 | 4.88 | PP | mano | seco | Dani oculta cara junto a pared de madera, mano en la cara; golpe +16.2 LU en 10:45.8 | reacción |
| T122 | 10:49.08 | 10:50.04 | 0.96 | PG | fija | seco | meme: mujer riendo con lentes sobre la cabeza, texto "Jajajaja vete alv" (fondo blanco, barras laterales) | meme/clip |
| T123 | 10:50.04 | 10:56.25 | 6.21 | PM | mano | seco | Dani se agarra la cabeza; reloj "12:10am" 10:51.4-10:55.5; golpes +15.1 (10:53.5) y +16.2 (10:56.9) | reacción + gráfico |
| T124 | 10:56.25 | 10:59.88 | 3.62 | POV | mano | seco | mirando por persiana a un comedor vacío ("cómo pueden ver ya está") | B-roll |
| T125 | 10:59.88 | 11:00.40 | 0.52 | PM | mano | seco | Dani con luz naranja, manos en el pecho | reacción |
| T126 | 11:00.40 | 11:20.17 | 19.77 | PM | mano | **FP** (gradual: la luz naranja pasa a azul/neutra) | Dani en la barra con luz cálida, "ok, chicos"; en 11:05 caption "Live de TikTok" | acción |
| T127 | 11:20.17 | 11:46.25 | 26.08 | PG (captura vertical) | fija | seco | captura de TikTok Live del celular (vertical con chat y corazones, bordes desenfocados); golpe +11.7 en 11:25.0 | inserto (captura) |
| T128 | 11:46.25 | 11:51.42 | 5.17 | PM | mano | seco | Dani oscuro de perfil, pantallas de juegos al fondo | B-roll |
| T129 | 11:51.42 | 12:11.71 | 20.29 | PM | mano (selfie) | seco | PROT riendo en tobogán rojo/turquesa ("panas, la verdad"); golpe +9.6 en 12:11.5 | A-cámara |
| T130 | 12:11.71 | 12:28.54 | 16.83 | PM | mano | seco | Dani en la barra con celular, "hay un señor ahí, güey?" | A-cámara |
| T131 | 12:28.54 | 12:44.17 | 15.62 | PM | mano | seco | Dani con celular junto a la boca ("ya voy para allá") | A-cámara |
| T132 | 12:44.17 | 12:58.04 | 13.88 | PM | mano | flash naranja (12:44.12-12:44.46) | Dani con luz naranja, bebe y sostiene celular ("bueno, panas") | A-cámara |
| T133 | 12:58.04 | 13:14.71 | 16.67 | PM contrapicado | mano | seco | Dani visto desde abajo, entre juegos rojos ("vamos a esperar") | A-cámara |
| T134 | 13:14.71 | 13:19.62 | 4.92 | PG (borroso) | mano (whip) | seco | rojo desenfocado ("creo que si me consiguieron") | B-roll |
| T135a | 13:19.62 | 13:20.70 | 1.08 | POV | mano | seco | boca del tobogán rojo/verde con mano de Dani | B-roll |
| T135b | 13:20.70 | 13:35.17 | 14.47 | POV | mano | seco (cand. 0.238; golpe +8.0 en 13:20.6) **[AÑADIDO]** | interior tobogán rojo/turquesa oscuro, Dani de espaldas | B-roll |
| T136 | 13:35.17 | 13:40.50 | 5.33 | cenital | mano | seco | piso azul con vaso rojo, mira hacia abajo ("y bueno, panas") | B-roll |
| T137a | 13:40.50 | 13:49.90 | 9.40 | PM | mano (selfie) | seco | PROT sentado en el piso del tobogán azul, ríe ("está buena, eh") | A-cámara |
| T137b | 13:49.90 | 13:55.70 | 5.80 | PM | mano | seco (cand. 0.267) **[AÑADIDO]** | PROT bajo luz rosa/magenta, ángulo nuevo | A-cámara |
| T137c | 13:55.70 | 13:59.80 | 4.10 | POV | mano (whip) | whip **[AÑADIDO]** | bola azul y piernas de PROT en POV (continúa hasta 14:02.7) | B-roll |
| T138 | 13:59.80 | 14:02.75 | 2.95 | POV | mano | gradual (barrido, real) | mano con reloj sosteniendo vaso rojo en el tobogán | B-roll |
| T139 | 14:02.75 | 14:04.60 | 1.85 | POV | mano | seco | vaso rojo junto al agujero del tobogán turquesa | B-roll |
| T140 | 14:04.60 | 14:08.17 | 3.57 | POV | mano (whip) | gradual (barrido real; música probable +0.38 en 14:05 [INDIRECTO]) | borrón crema/amarillo | B-roll |
| T141 | 14:08.17 | 14:21.67 | 13.50 | PM | fija (en mesa) | seco | Dani con celular sobre la mesa ("ok, sobrinos") | A-cámara |
| T142 | 14:21.67 | 14:52.80 | 31.13 | PM | fija | seco (corte original 14:21.67) | Dani hablando por teléfono, sudadera con capucha, mesa; subtítulos amarillos | A-cámara |
| T143 | 14:52.80 | 15:29.46 | 36.66 | PM→PP | fija | **FP** (gradual: reencuadre/cambio de luz; en el fotograma 14:55-15:03 sigue la misma toma, ligero cambio de encuadre a las 15:00.0) | Dani sigue en la llamada ("mejor lo dejamos para otro día", "me van a correr", "es que sabes que") | A-cámara |
| T144a | 15:29.46 | 15:44.00 | 14.54 | PM | mano (selfie) | seco | PROT en el tobogán verde, ríe ("no, panas") | A-cámara |
| T144b | 15:44.00 | 16:09.67 | 25.67 | PP | fija | seco (cand. 0.254) **[AÑADIDO]** | PRES estudio hablando a cámara | A-cámara |
| T145 | 16:09.67 | 16:10.20 | 0.53 | PG | mano | flash/whip (blanco-naranja) | destello y desenfoque entre el estudio y el POV | B-roll (transición) |
| T146 | 16:10.20 | 16:24.79 | 14.59 | POV | mano | gradual (solo luz) | patas de silla y piso de madera, zapatos de adulto ("cayó un señor al tobogán") | B-roll |
| T147a | 16:24.79 | 16:47.60 | 22.81 | POV | mano/caminando | seco | interior de tobogán verde, oscuro; luego recorrido; reutiliza el clip de 0:09 hacia 16:56 | B-roll |
| T147b | 16:47.60 | 17:17.38 | 29.78 | POV | caminando | whip (16:46.7-16:47.75) **[AÑADIDO]** | suelo con pies, salida del lugar ("este es un área para niños", "pero ya vamos de salida"); golpes +9.2/+8.5 (16:56.3/16:58.6), +11.2 (17:07.4), +13.0 (17:11.1), +8.0 (17:16.9); sin cortes confirmados 17:07-17:15 (whips de movimiento 17:09.5 y 17:11.4) | B-roll |
| T148 | 17:17.38 | 17:27.62 | 10.24 | PP | fija | seco | PRES estudio sonríe a cámara ("gracias por haber visto el video") | A-cámara |
| T149 | 17:27.62 | 17:37.44 | 9.82 | gráfico completo | fija | seco | pantalla final con textura de cartón, círculo rojo "Suscríbete" y rectángulo rojo para video | gráfico |

## Resumen numérico

- Filas de `tomas_v2.csv`: 149.
- Falsos positivos (FP): 4 (v2 #1 arranque borroso; v2 #110, #126 y #143 = solo cambio de luz/encuadre). Más 1 FP interno en T12a (cambio de plano dentro de la captura de Andy a 0:34.0, que es parte del gráfico).
- Cortes añadidos `[AÑADIDO]` (no estaban en v2 como corte propio): T2b, T2c, T12b, T15b, T15c, T98b, T103b, T105b, T105c, T105d, T116b, T135b, T137b, T137c, T144b, T147b = 16 tomas nuevas. T2a/T2b/T2c salen de dividir la fila "gradual" v2 #2.
- Filas de tabla (con las filas agrupadas T46-49, T50-52, T54-55, T59-60 expandidas a 4+3+2+2 tomas) = 165 entradas; menos 4 FP = **161 tomas reales** (por encima del cómputo de `metricas.json`, 142, que se basa en `tomas.csv` y no ve los cortes ocultos ni las tomas muy cortas de 0.5 s).
  - Desglose: 149 filas v2 - 4 FP = 145; + 16 cortes añadidos; la fila v2 #2 se desglosó en 3 tomas (T2a-c, con 2 de ellas ya contadas en los 16) = 161.
- Cortes sin confirmar visualmente (candidatos): 8:42-8:43 y 14:52.8 se resolvieron como FP; 9:09.7 y 17:07-17:15 se dejaron como movimiento (no corte).

## Cambios suaves de `candidatos.csv` resueltos

(`candidatos.csv` tiene 220 candidatos con score 0.12-0.30; la mayoría son gestos de mano, parpadeos de luz o movimiento de cámara. Solo se listan los que se miraron en fotogramas.)

| TC | score | qué es |
|---|---|---|
| 0:21.50-0:22.12 | 0.11-0.23 | mano de PROT barre la lente (no hay corte) |
| 0:27.33-0:28.46 | 0.14-0.18 | acercamiento a lente (no hay corte) |
| 0:35.92 / 0:38.96 | 0.157 / 0.261 | zoom digital punch-in sobre PRES (38.96); 35.92 = cola de la transición vertical de T12b |
| 0:51.88 | 0.210 | entrada del plano de la máquina de refrescos (corte ya en v2) |
| 1:28.00 | 0.201 | gesto de mano, mismo plano |
| 2:15.83 | 0.177 | whip del corte T31 (ya en v2) |
| 2:40.33-2:40.67 | 0.12-0.22 | flash naranja del corte T39 |
| 3:32.25, 3:35.75, 3:38.17, 3:38.46 | 0.24-0.25 | micro jump-cuts del two-shot Revolut con ligero reencuadre (~5 %), mismo rol; son zoom digital sutil, no cortes nuevos |
| 4:20.88 | 0.296 | corte ya en v2 (T74) |
| 5:09.12-5:09.46 | 0.13-0.30 | flash naranja de T87 |
| 5:15.67, 5:26.83 | 0.21 | cambio de luz del bar |
| 7:06.00-7:07.92 | 0.12-0.20 | barrido de T98b |
| 7:15.04 | 0.272 | corte T99 (v2) |
| Resto (≈170 candidatos entre 6:04 y 17:00) | 0.12-0.30 | no verificados uno por uno; solo se confirmaron los cortes añadidos de la lista anterior |

## graficos

# graficos.md — 04_rVdb_e2Ew00

Precisión de tiempos: **±0,25 s en el gancho (0-30 s)**, **±1 s en el resto del video**, y **±0,1 s en los gráficos principales** (marcados con asterisco `*` en la primera columna; medidos con fotogramas extra a 10 fps/5 fps en `evidencia/04_rVdb_e2Ew00/extra/`: `g_*.jpg`, `h_*.jpg`). Fuente de palabras: `voz.json`/`voz.tsv` (tiempos en s). Golpes: `golpes.tsv`. T# = fila de `tomas.md`.
Video 1274x720. Posiciones en % del cuadro (x desde la izquierda, y desde arriba). Tamaños relativos = alto del texto / alto del cuadro.
Las columnas "tipografía", "color", "contorno" son por observación visual de miniaturas: la familia exacta es una inferencia (sans-serif geométrica bold tipo Montserrat/Inter; no se puede asegurar el nombre).

## A. Gráficos y textos (excepto subtítulos)

| entra | sale | dur | qué es | texto literal | posición | tamaño rel. | tipografía/rasgos | color | contorno/sombra | animación entrada/salida | sincronía |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0:02.50* | 0:04.08* | 1.58 | círculo con la cara de PROT + flecha dibujada a mano que apunta al fondo | (sin texto) | círculo centrado en x~25 %, y~45 %, diámetro ~35 % del alto; flecha de él hacia la derecha-abajo | círculo ~0.35 | recorte circular con borde blanco grueso; flecha roja de trazo a mano irregular | borde blanco; flecha rojo (#E02020 aprox.) | sombra suave | entra con el corte glitch/slice de 2.4-2.6 s; sale por corte seco 4.08 | corte T2c (2.45), palabra "juegos@2.56"; golpe 0.4 no coincide |
| 0:03.20* | 0:04.08* | 0.9 | texto "DE UN" | `DE UN` | a la izquierda del texto grande, x~45 %, y~40 % | ~0.06 | sans bold pequeña, mayúsculas | blanco | contorno negro fino | fundido de entrada 3.2-3.35; sale por corte seco 4.08 | palabra "de@2.96", "un@3.32" |
| 0:03.35* | 0:04.08* | 0.73 | título principal "McDONALDS" | `McDONALDS` | derecha del círculo, x~55-95 %, y~40 %; texto encima de los postes del juego | ~0.13 | extra-bold, mayúsculas con "Mc" en minúscula, sans geométrica | amarillo (#FFE000 aprox.) | contorno negro + sombra difusa | pop-in con escalado de 80 % a 100 % entre 3.35 y 3.9; sale por corte seco | palabra "McDonald's@3.50" (el texto aparece 0.15 s antes de la palabra); delante del poste rojo (las letras cubren el poste) |
| 0:29.75* | 0:35.40* | 5.65 | tarjeta de captura de YouTube del video de Andy | `Una noche en los juguitos de McDonald's // Andy` (título de la captura) | centrada, ocupa ~60 % del ancho, y~50 % | tarjeta ~0.6 alto | captura de la interfaz de YouTube (reproductor 16:9 + título) con borde y sombra, brillo azul | fondo negro cuadriculado (rejilla gris) | sombra/halo azul alrededor de la tarjeta | entra a pantalla completa 29.75-29.85 y hace zoom-out a tarjeta 29.9-30.6; sale por corte a la slide vertical 35.2-35.5 (T12b) | palabra "Andy@30.00"; corte T12a (29.83) y T12b (35.40) |
| 0:54.25* | 0:59.70* | 5.45 | tarjeta de foto de la fachada Carl's Jr con título | `CARLS JR` | título arriba de la foto, centrado, y~15 %; foto con marco redondeado centrada ~60 % del ancho | título ~0.07 | mayúsculas bold, sans | título blanco/amarillo; marco blanco | sombra del marco; fondo = misma foto desenfocada y aclarada | disolvencia de entrada 54.2-54.5; "pop" de la tarjeta a 55.0 (escala 90 %→100 %); salida por wipe horizontal 59.5-59.8 | palabras "pequeño@55.76 Carlitos@56.20"; corte T15b/T15c |
| 1:08.45* | 1:12.65* | 4.20 | picture-in-picture del juego de McDonald's | (imagen, sin texto) | ventana rectangular de esquinas redondeadas, x~58-98 %, y~55-95 % (inferior derecha) | ~0.3 de alto | borde fino blanco | - | sombra suave | entra desde abajo con desenfoque, estable a 1:08.9; sale entre 1:12.6 y 1:12.7 por corte | palabra "McDonald's@67.80/69.36" (entra 0.65 s después de la primera mención; "juegos@69.02") |
| 1:16.50 | 1:22.50 | 6.0 | caja de texto inferior (cita/aclaración tipo wiki) | "Sí, es verdad, pero son muy pocos. En Santiago de Querétaro hay cientos y específicos establecimientos de comida y cafeterías que operan todo el día, además de algunos autoservicios de comida rápida con servicio permanente y ventanilla continua" (el texto literal se leyó en min_001; puede faltar alguna palabra, lectura de miniatura) | parte inferior, ancho ~80 %, y~80 % | ~0.035 | sans regular | blanco | caja negra semitransparente | aparece/desaparece de golpe (sin animación visible a 5 fps) | palabras "es@76.32 24@76.80 horas@77.92" (la caja entra con "es 24 horas") |
| 1:29.33 | 1:30.50 | 1.17 | meme: cara con ojos desorbitados | (sin texto) | pantalla completa con barras blancas laterales | - | imagen estática | - | - | corte seco de entrada y salida | corte T19 |
| 1:34.21 | 1:35.21 | 1.0 | meme: policía mexicano | (sin texto) | pantalla completa sobre blanco | - | - | - | - | seco | corte T21 |
| 1:42.75* | 1:50.17* | 7.42 | meme-clip "EL DANIEL NO LO GRABO" | `EL DANIEL NO LO GRABO` (título sobreimpreso) | texto en la parte superior o inferior del recuadro, ancho ~70 % | ~0.06 | mayúsculas bold tipo impacto | blanco | contorno negro | corte seco 1:42.7/1:42.8 de entrada; salida 1:50.1/1:50.2 | palabra "grabando@102.20", "papá@104.56" (el audio del meme se oye desde 1:43.0) |
| 2:01.00 | 2:02.58 | 1.58 | meme: mono con labios rojos; texto rojo parcial arriba | "para este grupo" (subtítulo) + texto rojo arriba (ilegible) | cuadro completo | - | - | rojo | - | seco | corte T26 |
| 2:04.29 | 2:05.62 | 1.33 | meme "TUS TÍOS" | `TUS TIOS` | texto arriba o abajo | ~0.06 | mayúsculas bold | blanco | contorno negro | seco | corte T28 |
| 2:08.50 | 2:15.96 | 7.46 | ticket de compra (objeto real filmado, no gráfico) | `$298`, hora "19:48 pm" (del ticket) | centro del cuadro | - | tipografía de ticket térmico | negro sobre papel | - | - | palabra "$298@131.54", "hamburguesita@129.84" |
| 2:47.08 | 2:47.88 | 0.8 | meme: foto de hombre y mujer | (sin texto) | pantalla completa, fondo blanco | - | - | - | - | seco | frase "pero miren esa joya" ([TEXTO]) |
| 2:52.79 | 2:54.00 | 1.2 | meme "pov : sabes el contexto" | `pov : sabes el contexto` | arriba o abajo del meme | ~0.05 | sans regular con espacios | blanco/negro | contorno | seco | corte T43 |
| 3:11.65* | 4:35.75 | ~84 | texto legal inferior durante el bloque Revolut (en T53 y el resto) | `Consulta requisitos de contratación, comisiones, términos y condiciones en https://www.revolut.com/es-MX/legal/.` | centrado abajo, y~92 %, ancho ~70 % | ~0.025 | sans regular diminuta, sin negrita | blanco | sin contorno (más pequeña que los subtítulos) | aparece con el corte al logo; permanece ~84 s | "Revolut@191.84"; logo corte 191.65 |
| 3:11.65* | 3:15.50 | 3.85 | logo negro "Revolut" | `Revolut` | centrado, y~45 % | ~0.2 | tipografía del logo (sans redondeada fina) en gris metálico con reflejo | gris claro sobre negro | reflejo debajo | entra con desenfoque (blur-in 3:11.65-3:12.9); sale por corte seco | "Revolut@191.84" (el logo aparece 0.2 s antes de la palabra); golpe de nivel no detectado |
| 3:25.92 | 3:28.54 | 2.62 | tarjeta blanca de títulos | `ADMINISTRAR TU DINERO` → `HACER PAGOS` | centrados arriba | ~0.05 | sans fina tracking amplio, mayúsculas | negro sobre blanco | - | transición de texto por fundido | corte T57 |
| 3:39.92 | 3:47.96 | 8.04 | captura de la app Revolut (móvil vertical azul/blanco) | saldo "$0" | centro, ancho ~22 % | - | UI del móvil | azul/blanco | - | corte seco | T61; subtítulo "puedes" |
| 3:49.71 | 3:54.08 | 4.38 | tarjeta blanca | `Compras y Acumulas` + `Cada vez...` + tarjeta Revolut azul girada | título arriba centro | ~0.07 | sans geométrica con tracking | negro sobre blanco | - | corte seco | T63 |
| 4:05.08 | 4:09.00 | 3.92 | tarjeta blanca "Sí, y con cualquier tarjeta..." | `Cada que haces compras acumulas puntos que puedes usar` (texto gris que sube) → `Sí, y con cualquier tarjeta...` | izquierda, y~40 % | ~0.06 | sans bold | negro/gris | - | texto superior en fundido; tarjeta Revolut + logo Mastercard en la derecha | T69 |
| 4:11.75 | 4:12.75 | 1.0 | logo negro "Revolut" (segundo) | `Revolut` | centro | ~0.18 | logo gris metálico | gris | reflejo | corte seco | T71; subtítulo "solo" |
| 4:14.92 | 4:20.75 | 5.83 | captura de la app Revolut | saldo "$0" | centro | - | - | - | - | corte seco | T73 |
| 4:26.00* | 4:34.00* | 8.0 | código QR | (QR) | arriba-izquierda, x~2-12 %, y~2-17 % | ~0.14 | QR negro sobre blanco | blanco/negro | ninguno | aparece sin animación visible a 4:26.0 (±0.1) y desaparece a 4:34.0-4:34.2 | frase "link@266.98 ... Descarga@267.40 Revolut@267.80" |
| 4:51.12 | 4:52.33 | 1.2 | meme del perro chihuahua | `Yo viendo como la de 1500 se le sale un huevo` | centro del cuadro blanco | ~0.04 | sans regular | gris oscuro | - | seco | corte T81 |
| 5:32.55* | 5:42.40* | 9.85 | tarjeta negra | `CÁMARA PAGADA` | centrada, y~50 % | ~0.09 | sans extra-bold condensada, mayúsculas | blanco | ninguno | corte seco de entrada (5:32.55); salida seco entre 5:42.3 y 5:42.4; sin animación | el texto no corresponde a ninguna palabra (voz: "Tardaste, no?@335.10" después); golpe +8.0 LU en 5:33.7; corte T88 |
| 5:48.20* | 5:55.20* | 7.0 | reloj "08:25pm" (con efecto de máquina de escribir) | `08:25pm` | centro, y~50 % | ~0.11 | geométrica extra-bold (tipo Montserrat), tabular | blanco | sombra ligera | "0" 5:48.2, "08" 5:48.3, "08:" 5:48.4, "08:25" 5:48.5, "08:25p" 5:48.8, "08:25pm" 5:49.0; fundido de salida 5:54.5-5:55.2 | palabra "resbaladilla@348.82"; el reloj cruza el corte T90/T91 (5:50.92) |
| 6:49.50* | 6:52.80* | 3.3 | reloj "09:30pm" | `09:30pm` | centro | ~0.11 | idem | blanco | sombra ligera | "0" 6:49.5, "09" 6:49.6, "09:" 6:49.7, "09:30" 6:49.8, "09:30pm" 6:50.0; fundido 6:52.2-6:52.8 | golpe +8.0 LU en 6:52.5 al final del fundido |
| 7:40.80* | 7:43.80* | 3.0 | reloj "10:45pm" | `10:45pm` | centro | ~0.11 | idem | blanco | sombra ligera | "1" 7:40.8, "10" 7:40.9, "10:" 7:41.0, "10:4" 7:41.1, "10:45" 7:41.2, "10:45p" 7:41.4, "10:45pm" 7:41.8; salida 7:43.5-7:44 | palabra "me vio y nos@460.84"; sin golpe de nivel; golpe +13.4 LU en 7:54.6 (10 s después) |
| 10:37.70* | 10:40.50* | 2.8 | reloj "11:30pm" | `11:30pm` | centro | ~0.11 | idem | blanco | sombra ligera | "1" 10:37.7, "11" 10:37.8, "11:" 10:37.9, "11:30" 10:38.0, "11:30p" 10:38.3, "11:30pm" 10:38.7 | palabras "las@637.08 11@637.90 .30@638.20" (el texto empieza con "11") |
| 10:51.40* | 10:55.50* | 4.1 | reloj "12:10am" | `12:10am` | centro | ~0.11 | idem | blanco | sombra ligera | "1" 10:51.4, "12" 10:51.5, "12:" 10:51.6, "12:1" 10:51.7, "12:10" 10:51.8 (el "am" completa ~10:52.2) | palabra "ahorita@651.24"; golpes +15.1 LU en 10:53.5 y +16.2 en 10:56.9 |
| 11:05.00 | 11:06.50 | ~1.5 | rótulo "Live de TikTok" | `Live de TikTok` | centro inferior | ~0.05 | sans bold | blanco | contorno negro | seco | antes de T127 (11:20) |
| 11:20.17 | 11:46.25 | 26.08 | captura de pantalla de TikTok Live (vertical con chat y corazones) | (chat de TikTok, no legible) | recuadro vertical centrado ~24 % de ancho; lados con fondo desenfocado | ~1.0 alto | UI de TikTok | - | fondo desenfocado a los lados | corte seco | T127; golpe +11.7 LU en 11:25.0 |
| 17:27.55* | 17:37.44* | 9.89 | pantalla final (end screen) con textura de cartón cuadriculado | `no importa cuanto tiempo nos tome, lo lograremos` (frase inferior, "lo lograremos" en rojo) + botón `Suscríbete` | círculo rojo arriba-izquierda (x~13 %, y~25 %, diámetro ~12 %), botón debajo (x~10-30 %, y~48 %), rectángulo rojo (x~50-98 %, y~10-88 %), frase y~80 % | frase ~0.05 | sans bold | rojo (#FF0000) + texto negro/blanco | sin contorno | rectángulo crece desde 17:27.6, círculo en 17:27.8, botón+frase tipeados 17:27.8-17:28.4, luego estático | palabras "video@1047.34" y "YouTube cree que este video te podría interesar@1049.08"; corte seco T149 (17:27.55-17:27.6) |

## B. Subtítulos (estilo descrito una vez)

- Posición: parte inferior centrada, y ~85-90 % del alto; ancho máximo ~60 %. Tamaño ~0.035-0.045 del alto (4-5 %). 2-5 palabras por bloque, se renueva cada 0.2-1 s, bloques sincronizados con la voz (palabra a palabra por frase).
- Tipografía: sans-serif bold geométrica (tipo Montserrat/Inter, inferencia); minúsculas salvo nombres; contorno negro grueso, sin sombra visible.
- Color: **blanco** cuando habla PROT/PRES; **amarillo** (~#FFEE00) cuando habla Dani u otras personas (empleado, señora). Palabras censuradas con asteriscos ("jo**", "no ma**", "ma***").
- No hay subtítulos entre 0:00 y 0:04.08; comienzan en "un señor" (0:04.08).
- Cambios de estilo/ausencias (TC ±1 s): amarillo en 0:44.0 ("claro, de qué tamaño?"), 6:04-6:25 ("Dani sigue arriba"), 7:00-7:38, 8:15-8:30, 8:43-8:55, 9:20-9:40, 9:41-10:17, 14:21-15:29 (llamada). En el bloque SPON (2:55-4:35) los subtítulos son blancos pero más pequeños y sin los asteriscos; el texto legal blanco (~0.025) queda debajo. Los subtítulos no se resaltan palabra por palabra (sin karaoke); solo cambian de bloque.
- Subtítulos que desaparecen: en las tarjetas de texto (T88 "CÁMARA PAGADA") y la pantalla final no hay subtítulo; en T105d (8:22-8:29, pantalla negra) hay subtítulo "ahí viene alguien" en 8:27.

## roto

# roto.md — 04_rVdb_e2Ew00

Resultado: **no se observó ningún rotoscopiado de persona por delante de un texto** ("persona delante / texto detrás") en las 18 hojas `min_*`, `gancho_*` y los fotogramas extra a 10 fps. Los recortes/máscaras que sí hay son geométricos (círculo, rectángulos redondeados, viñeta) y recortes de imagen en memes. Precisión: ±0,25 s en el gancho (0-30 s), ±1 s en el resto, ±0,1 s en los marcados con `*`.

| entra | sale | dur | qué se recorta | delante | detrás | cómo entra/sale | observado vs inferido |
|---|---|---|---|---|---|---|---|
| 0:02.50* | 0:04.08* | 1.58 | máscara circular con la cara de PROT (recorte del selfie del tramo T2b) con borde blanco grueso | círculo con la cara + flecha roja dibujada | interior de los juegos (verde/amarillo, T2c) | entra con el glitch/slice de 2.4-2.6 s; sale por corte seco 4.08 | observado: máscara circular y borde blanco en `extra/g_2.3.jpg`; inferido: que la cara viene del clip de T2b y no de un clip aparte |
| 0:03.35* | 0:04.08* | 0.73 | NO es recorte: texto "McDONALDS" delante del fondo; las letras cubren el poste rojo del juego | texto "McDONALDS" (amarillo) | poste y fondo del juego | pop-in 3.35-3.9, sale por corte | observado en `g_0.8`/`g_2.3` y hoja gancho: el texto está delante del poste, sin máscara que deje pasar el poste por delante |
| 0:14.79 | 0:18.08 | 3.29 | viñeta/máscara suave en forma de óvalo que reduce la imagen B/N al ~45 % del cuadro, con borde difuso sobre negro | imagen B/N de PROT caminando | negro | fundido desde negro 14.75-15.00; sale por corte seco 18.08 | observado: encuadre reducido con borde suave (hoja gancho_2/min_000); inferido: es una máscara de viñeta con pluma + filtro B/N, no un recorte de sujeto |
| 0:29.75* | 0:35.40* | 5.65 | tarjeta de captura de YouTube enmarcada | tarjeta (reproductor + título) con halo azul | fondo negro cuadriculado con brillo | entra a pantalla completa y hace zoom-out a tarjeta 29.9-30.6; sale por slide vertical 35.2-35.5 | observado en `g_29.1`, `g_31.5`, `g_34`; el video interior cambia de plano a 0:34.0 (corte interno, FP) |
| 0:54.25* | 0:59.70* | 5.45 | foto de la fachada Carl's Jr recortada en rectángulo de esquinas redondeadas con marco y sombra | foto enmarcada + título "CARLS JR" | misma foto desenfocada y aclarada como fondo | disolvencia 54.2-54.5, "pop" a 55.0, salida con wipe 59.5-59.8 | observado en `g_53.5`, `g_59.5` |
| 1:08.45* | 1:12.65* | 4.20 | ventana PIP rectangular de esquinas redondeadas con el video del juego de McDonald's | PIP (esquina inferior derecha) | two-shot de la mesa (T17) | entra desde abajo con desenfoque, estable a 1:08.9; sale por corte entre 1:12.6 y 1:12.7 | observado en `g_68.5`, `g_72` |
| 1:29.33 | 1:30.50 | 1.17 | recorte de cara sobre fondo blanco con barras laterales (meme) | cara | fondo blanco liso | corte seco | inferido: el fondo blanco puede ser del propio meme; no se puede asegurar que sea recorte |
| 1:34.21 | 1:35.21 | 1.0 | policía de cuerpo entero sobre fondo blanco (meme) | policía | blanco | corte seco | inferido: recorte de figura (fondo uniforme); no verificado a más resolución |
| 2:47.08 | 2:47.88 | 0.8 | foto de dos personas sobre blanco (meme) | personas | blanco | corte seco | inferido |
| 3:26-4:20 | idem | - | tarjeta Revolut y móvil de la app (imágenes de producto con fondo blanco) | tarjeta/móvil | fondo blanco | corte seco | observado: imágenes de producto de la marca, no rotoscopiado propio |
| 11:20.17 | 11:46.25 | 26.08 | captura vertical de TikTok Live centrada con el mismo video desenfocado y ampliado como fondo | captura vertical | copia desenfocada | corte seco | observado: laterales borrosos |
| 5:48.20 | 5:55.20 | 7.0 | reloj "08:25pm" sobre el selfie (sin máscara: texto sobre imagen) | texto | selfie | máquina de escribir 5:48.2-5:49.0 | observado: el texto no tiene recorte de persona (la mano/micro de PROT no pasa por delante) |

Notas: no se vio máscara de movimiento (tracking) sobre cuerpos; los "cambios de luz" naranja/azul de los juegos son luz real, no gradación. Cualquier recorte de personaje en los memes se marca "inferido" porque las miniaturas no permiten distinguir recorte de fondo blanco original.

## sonido

# sonido.md — 04_rVdb_e2Ew00

## Resumen de loudness (`loudness_resumen.txt`)

- I (integrado): **-13.4 LUFS** · LRA: **2.6 LU** · Peak: **-4.2 dBFS**. Audio AAC 44.1 kHz estéreo.
- `loudness.tsv` (momentáneo por minuto): medias entre -13.0 y -14.8 LUFS en todos los minutos (el minuto 7 -14.7, 10 y 11 ~ -14.4, 15 -14.8); mínimos puntuales hasta -34 LUFS en pausas muy cortas; ningún tramo sostenido de silencio.
- `silencios.txt`: **vacío** (sin silencios >= 0.4 s). El material es voz casi continua; `cama.tsv` clasifica 133 ventanas de 5 s como "voz continua", 78 como "cama alta sin ritmo claro: ambiente/música suave" y 1 como "cama con ritmo: música probable" (14:05).
- Espectros (`espectro_00-03.png`, vistos todos): voz con energía ancha sin bandas rítmicas regulares; graves sostenidos fuertes hacia 5:40-5:50 y desde ~17:28; líneas tonales horizontales a 2-4 kHz cerca de 17:30-17:37 [INDIRECTO: música de pantalla final]; cambios de energía en agudos hacia 5:00-5:20, 6:30 y 14:30.
- No se identifican nombres de pistas ni de canciones: las "camas" son inferencias por nivel/espectro, no lecturas de pista.

## Camas y cambios de nivel (`cama_cambios.tsv` + `cama.tsv`) [INDIRECTO]

| TC | tipo | evidencia | qué pasa en imagen / diálogo |
|---|---|---|---|
| 0:20-0:30 | cama alta sin ritmo (huecos -15.7/-11.8 dBFS) | `cama.tsv` | gancho: selfies en el local; fin de la presentación de Andy [TEXTO "Andy@30.00"] |
| 0:40 / 0:45 | sin_ritmo -> ritmo (0:40) y ritmo -> sin_ritmo (0:45, -12 dB) | `cama_cambios.tsv` | T13-T14: PRES en B/N y PROT pidiendo el vaso; posible música de fondo breve |
| 0:45-0:60 | cama alta sin ritmo (-12/-10.7 dBFS) | `cama.tsv` | T14-T15: refresco, tarjeta Carl's Jr |
| 1:40-1:45, 2:25 | cama alta sin ritmo (-12 dBFS) | `cama.tsv` | meme "EL DANIEL NO LO GRABO" (1:42.75): su audio de diálogo se oye desde ~1:43 [TEXTO: "¿Tú eres papá?@104.56 Sí, sí@105.04"] |
| 4:40 | cama alta sin ritmo (-15.7 dBFS) | `cama.tsv` | vuelta al local tras el bloque Revolut (T80) |
| 5:10-5:35 | cama alta sin ritmo (-11 a -14.7) | `cama.tsv` | two-shot barra con luces cambiantes; flash 5:09.2; tarjeta CÁMARA PAGADA 5:32.55 |
| 5:40 | cama alta (-10 dBFS, fracción de voz 0.26) | `cama.tsv`, espectro_01 | tarjeta negra "CÁMARA PAGADA" (5:32.55-5:42.40): casi sin voz, graves sostenidos (posible tema o efecto) |
| 5:50 / 5:55 | sin_ritmo -> ritmo (5:50), ritmo -> sin_ritmo (5:55) | `cama_cambios.tsv` | reloj "08:25pm" (entra 5:48.2, sale 5:55.2): la música aparece cuando el reloj termina |
| 6:45, 7:05, 7:10, 7:15, 7:35 | cama alta (-12 a -17 dBFS) | `cama.tsv` | Dani y POV de madera |
| 8:15-8:25 | cama alta sin voz (fracción de voz 0.34 -> 0.00/0.06; -15.4 -> -11.7 -> -12.3) | `cama.tsv` | T105-T105d: tramo de oscuridad con subtítulo "ahí viene alguien" (8:27); solo ambiente [INDIRECTO] |
| 8:50-9:20 | cambios de nivel: 8:55 (-20 -> -11), 9:05 (-12 -> -26), 9:10 (-26 -> -15) | `cama_cambios.tsv` | T111-T114: POV oscuro y Dani; el hueco de -26 dB en 9:05 coincide con silencio de ambiente tras el salto de nivel |
| 10:25-11:00 | cama alta (-12 a -21 dBFS) | `cama.tsv` | Dani y reloj "11:30pm", "12:10am" |
| 11:20 | cama alta (voz 0.40) | `cama.tsv` | captura de TikTok Live (T127) [INDIRECTO: audio de la captura] |
| 11:50 / 12:20 | (-22 -> -12) y (-24 -> -14) | `cama_cambios.tsv` | corte a PROT en el tobogán (T129) y Dani en la barra (T130) |
| 13:00-13:10 | cama alta (voz 0.18-0.28) | `cama.tsv` | Dani esperando; POV de tobogán |
| 14:05 | sin_ritmo (-11) -> ritmo (-16), score 0.382, ~120 bpm | `cama.tsv`, `cama_cambios.tsv` | T140: barrido crema/amarillo; **única ventana con "música probable"** [INDIRECTO] |
| 14:10 | ritmo -> sin_ritmo (-21) | `cama_cambios.tsv` | T141: Dani sobre la mesa |
| 14:20 / 14:50 | (-27 -> -16) y (-15 -> -24) | `cama_cambios.tsv` | inicio y fin de la llamada de Dani (T142) |
| 16:15-16:20 | (-14 -> -26) y (-26 -> -15) | `cama_cambios.tsv` | T146: patas de silla; tramo con hueco de ambiente |
| 16:55 | (-11 -> -23) | `cama_cambios.tsv` | T147b: salida del lugar; coincide con golpes +9.2 y +8.5 LU en 16:56.3/16:58.6 |
| 17:15 / 17:20 | sin_ritmo (-22) -> ritmo (17:15), ritmo -> sin_ritmo (17:20) | `cama_cambios.tsv` | T148: PRES estudio, "gracias por haber visto el video@1046.12" [TEXTO] |
| 17:25-17:37 | cama alta (-11.2, -9.3, -10.7 dBFS; voz 0.64 -> 0.00) | `cama.tsv`, espectro_03 | pantalla final (T149, 17:27.55): música de pantalla final probable [INDIRECTO] con graves sostenidos y líneas tonales a 2-4 kHz; coincide con "YouTube cree que este video te podría interesar@1049.08" |

## Golpes de nivel (`golpes.tsv`, 64 eventos: umbral subida >= +8 LU)

Todos son subidas rápidas de nivel; la mayoría coincide con el inicio de una frase tras una pausa de voz o con el cambio de plano, no con efectos de sonido independientes. Tipo = golpe de nivel [INDIRECTO]; las palabras entre paréntesis son de `voz.json` [TEXTO]. Los T# vienen de `tomas.md`.

| TC | tipo | evidencia | qué pasa en imagen / diálogo |
|---|---|---|---|
| 0:00.40 | golpe de nivel (subida +106.6 LU, nivel -14.1 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: En este video [TEXTO] | en T2a: PROT en exterior nocturno, micro en mano, gesticula: "En este video va; corte T2a a 0:00.20 (+0.20 s) |
| 0:09.60 | golpe de nivel (subida +8.8 LU, nivel -12.4 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: Retírese, [TEXTO] | en T5: suelo de goma verde, tobogán turquesa, vaso rojo; voz de empleado "ret; corte T5 a 0:09.17 (+0.43 s) |
| 5:33.70 | golpe de nivel (subida +8.0 LU, nivel -22.0 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: Agri, Rupet [TEXTO] | en T88: tarjeta negra "CÁMARA PAGADA" blanco, centrada, estática (golpe de niv |
| 6:34.30 | golpe de nivel (subida +9.5 LU, nivel -13.8 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: se alcanza [TEXTO] | en T95: interior del tobogán turquesa con destello de linterna ("donde más voy |
| 6:52.50 | golpe de nivel (subida +8.0 LU, nivel -11.6 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: y un empleado [TEXTO] | en T97: PROT en tobogán naranja, ventana con noche detrás ("miren"); reloj "09 |
| 7:13.60 | golpe de nivel (subida +8.8 LU, nivel -12.7 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: pero trabajando [TEXTO] | en T98b: paneles de madera del comedor, cuadro borroso; luego plano del vaso |
| 7:14.90 | golpe de nivel (subida +9.9 LU, nivel -15.4 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: ya [TEXTO] | en T98b: paneles de madera del comedor, cuadro borroso; luego plano del vaso; corte T99 a 7:15.08 (-0.18 s) |
| 7:17.50 | golpe de nivel (subida +8.1 LU, nivel -18.1 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: ok, [TEXTO] | en T99: vaso en primer plano sobre madera, la cámara retrocede a Dani en 7:17. |
| 7:19.10 | golpe de nivel (subida +8.3 LU, nivel -19.5 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: están subiendo [TEXTO] | en T99: vaso en primer plano sobre madera, la cámara retrocede a Dani en 7:17. |
| 7:33.00 | golpe de nivel (subida +9.0 LU, nivel -23.1 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: y esperar [TEXTO] | en T99: vaso en primer plano sobre madera, la cámara retrocede a Dani en 7:17. |
| 7:54.60 | golpe de nivel (subida +13.4 LU, nivel -18.7 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: No era nada [TEXTO] | en T101: PRES estudio, ríe |
| 8:17.60 | golpe de nivel (subida +8.7 LU, nivel -14.2 LUFS) [INDIRECTO] | `golpes.tsv` [TEXTO] | en T105a: Dani junto a la cerca del segundo piso, mirando hacia abajo ("ahorita  |
| 8:38.70 | golpe de nivel (subida +8.1 LU, nivel -14.4 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: me dieron muchas [TEXTO] | en T107: PROT en el tobogán verde con micro |
| 9:05.00 | golpe de nivel (subida +9.2 LU, nivel -17.2 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: Ya va a bajar, Dani. [TEXTO] | en T113: Dani sentado de lado en el comedor, hace gestos hacia PROT (posible wh |
| 9:06.30 | golpe de nivel (subida +8.8 LU, nivel -17.4 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: Tiene que [TEXTO] | en T113: Dani sentado de lado en el comedor, hace gestos hacia PROT (posible wh |
| 9:10.70 | golpe de nivel (subida +11.8 LU, nivel -15.7 LUFS) [INDIRECTO] | `golpes.tsv` [TEXTO] | en T113: Dani sentado de lado en el comedor, hace gestos hacia PROT (posible wh |
| 10:13.50 | golpe de nivel (subida +8.6 LU, nivel -20.9 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: porque si vuelve a [TEXTO] | en T116b: mismo Dani, plano más cerrado |
| 10:20.20 | golpe de nivel (subida +8.8 LU, nivel -17.7 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: a los [TEXTO] | en T118: oscuro, tobogán azul ("ya estamos entrando de nuevo") |
| 10:23.50 | golpe de nivel (subida +8.0 LU, nivel -16.6 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: aquí tenemos el [TEXTO] | en T119: pasillo de juegos azul con tobogán amarillo ("vamos por acá") |
| 10:29.10 | golpe de nivel (subida +8.7 LU, nivel -13.4 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: aquí es donde [TEXTO] | en T119: pasillo de juegos azul con tobogán amarillo ("vamos por acá") |
| 10:39.80 | golpe de nivel (subida +9.0 LU, nivel -14.1 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: en la noche y [TEXTO] | en T120: mirando por ventana del tobogán verde a la calle; "11:30pm" entra 10:3 |
| 10:45.80 | golpe de nivel (subida +16.2 LU, nivel -18.1 LUFS) [INDIRECTO] | `golpes.tsv` [TEXTO] | en T121: Dani oculta cara junto a pared de madera, mano en la cara; golpe +16.2 |
| 10:49.50 | golpe de nivel (subida +8.4 LU, nivel -14.2 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: con mi puta tiktok, [TEXTO] | en T122: meme: mujer riendo con lentes sobre la cabeza, texto "Jajajaja vete al; corte T122 a 10:49.08 (+0.42 s) |
| 10:53.50 | golpe de nivel (subida +15.1 LU, nivel -17.9 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: este, [TEXTO] | en T123: Dani se agarra la cabeza; reloj "12:10am" 10:51.4-10:55.5; golpes +15. |
| 10:56.90 | golpe de nivel (subida +16.2 LU, nivel -15.7 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: como pueden ver [TEXTO] | en T124: mirando por persiana a un comedor vacío ("cómo pueden ver ya está") |
| 11:06.50 | golpe de nivel (subida +12.6 LU, nivel -16.3 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: entonces estamos [TEXTO] | en T126: Dani en la barra con luz cálida, "ok, chicos"; en 11:05 caption "Live  |
| 11:18.20 | golpe de nivel (subida +10.1 LU, nivel -16.6 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: y pues [TEXTO] | en T126: Dani en la barra con luz cálida, "ok, chicos"; en 11:05 caption "Live  |
| 11:25.00 | golpe de nivel (subida +11.7 LU, nivel -18.6 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: porque acá [TEXTO] | en T127: captura de TikTok Live del celular (vertical con chat y corazones, bor |
| 11:26.60 | golpe de nivel (subida +8.9 LU, nivel -16.7 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: una persona [TEXTO] | en T127: captura de TikTok Live del celular (vertical con chat y corazones, bor |
| 11:45.50 | golpe de nivel (subida +8.4 LU, nivel -14.9 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: voy a mandar mensaje [TEXTO] | en T127: captura de TikTok Live del celular (vertical con chat y corazones, bor |
| 11:47.50 | golpe de nivel (subida +8.2 LU, nivel -15.7 LUFS) [INDIRECTO] | `golpes.tsv` [TEXTO] | en T128: Dani oscuro de perfil, pantallas de juegos al fondo |
| 12:11.50 | golpe de nivel (subida +9.6 LU, nivel -14.9 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: Bueno [TEXTO] | en T129: PROT riendo en tobogán rojo/turquesa ("panas, la verdad"); golpe +9.6 ; corte T130 a 12:11.71 (-0.21 s) |
| 12:16.40 | golpe de nivel (subida +8.1 LU, nivel -14.5 LUFS) [INDIRECTO] | `golpes.tsv` [TEXTO] | en T130: Dani en la barra con celular, "hay un señor ahí, güey?" |
| 12:17.80 | golpe de nivel (subida +9.3 LU, nivel -18.3 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: Bueno, me puedes [TEXTO] | en T130: Dani en la barra con celular, "hay un señor ahí, güey?" |
| 12:34.00 | golpe de nivel (subida +8.2 LU, nivel -18.1 LUFS) [INDIRECTO] | `golpes.tsv` [TEXTO] | en T131: Dani con celular junto a la boca ("ya voy para allá") |
| 13:03.40 | golpe de nivel (subida +9.8 LU, nivel -15.3 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: ¿Taní? [TEXTO] | en T133: Dani visto desde abajo, entre juegos rojos ("vamos a esperar") |
| 13:07.20 | golpe de nivel (subida +8.8 LU, nivel -21.1 LUFS) [INDIRECTO] | `golpes.tsv` [TEXTO] | en T133: Dani visto desde abajo, entre juegos rojos ("vamos a esperar") |
| 13:09.20 | golpe de nivel (subida +8.7 LU, nivel -14.9 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: ¿Taní? [TEXTO] | en T133: Dani visto desde abajo, entre juegos rojos ("vamos a esperar") |
| 13:14.00 | golpe de nivel (subida +11.5 LU, nivel -17.1 LUFS) [INDIRECTO] | `golpes.tsv` [TEXTO] | en T133: Dani visto desde abajo, entre juegos rojos ("vamos a esperar") |
| 13:20.60 | golpe de nivel (subida +8.0 LU, nivel -16.7 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: ¿Qué me [TEXTO] | en T135a: boca del tobogán rojo/verde con mano de Dani; corte T135b a 13:20.70 (-0.10 s) |
| 13:22.80 | golpe de nivel (subida +8.3 LU, nivel -14.6 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: ¡No! Una [TEXTO] | en T135b: interior tobogán rojo/turquesa oscuro, Dani de espaldas |
| 13:46.30 | golpe de nivel (subida +9.3 LU, nivel -13.8 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: La verdad, [TEXTO] | en T137a: PROT sentado en el piso del tobogán azul, ríe ("está buena, eh") |
| 14:06.80 | golpe de nivel (subida +8.8 LU, nivel -13.9 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: Se [TEXTO] | en T140: borrón crema/amarillo |
| 14:11.80 | golpe de nivel (subida +8.0 LU, nivel -15.0 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: Nada, [TEXTO] | en T141: Dani con celular sobre la mesa ("ok, sobrinos") |
| 14:15.40 | golpe de nivel (subida +8.1 LU, nivel -15.1 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: pero [TEXTO] | en T141: Dani con celular sobre la mesa ("ok, sobrinos") |
| 14:19.80 | golpe de nivel (subida +9.6 LU, nivel -20.2 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: Entonces, [TEXTO] | en T141: Dani con celular sobre la mesa ("ok, sobrinos") |
| 14:46.50 | golpe de nivel (subida +10.2 LU, nivel -19.9 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: y ya no sé [TEXTO] | en T142: Dani hablando por teléfono, sudadera con capucha, mesa; subtítulos ama |
| 14:49.10 | golpe de nivel (subida +8.3 LU, nivel -16.6 LUFS) [INDIRECTO] | `golpes.tsv` [TEXTO] | en T142: Dani hablando por teléfono, sudadera con capucha, mesa; subtítulos ama |
| 14:52.30 | golpe de nivel (subida +10.8 LU, nivel -16.7 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: yo diría que a [TEXTO] | en T142: Dani hablando por teléfono, sudadera con capucha, mesa; subtítulos ama; corte T143 a 14:52.80 (-0.50 s) |
| 14:54.80 | golpe de nivel (subida +9.8 LU, nivel -17.2 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: mejor bajamos [TEXTO] | en T143: Dani sigue en la llamada ("mejor lo dejamos para otro día", "me van a  |
| 15:08.10 | golpe de nivel (subida +11.5 LU, nivel -19.9 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: pero yo diría [TEXTO] | en T143: Dani sigue en la llamada ("mejor lo dejamos para otro día", "me van a  |
| 15:10.70 | golpe de nivel (subida +12.5 LU, nivel -18.3 LUFS) [INDIRECTO] | `golpes.tsv` [TEXTO] | en T143: Dani sigue en la llamada ("mejor lo dejamos para otro día", "me van a  |
| 15:11.60 | golpe de nivel (subida +16.2 LU, nivel -15.9 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: no, no, [TEXTO] | en T143: Dani sigue en la llamada ("mejor lo dejamos para otro día", "me van a  |
| 15:22.80 | golpe de nivel (subida +12.8 LU, nivel -17.0 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: creo que si puede [TEXTO] | en T143: Dani sigue en la llamada ("mejor lo dejamos para otro día", "me van a  |
| 15:26.30 | golpe de nivel (subida +11.7 LU, nivel -17.1 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: si preparan se [TEXTO] | en T143: Dani sigue en la llamada ("mejor lo dejamos para otro día", "me van a  |
| 15:51.90 | golpe de nivel (subida +8.2 LU, nivel -20.2 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: señor [TEXTO] | en T144b: PRES estudio hablando a cámara |
| 15:56.40 | golpe de nivel (subida +13.3 LU, nivel -16.8 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: muy enojado [TEXTO] | en T144b: PRES estudio hablando a cámara |
| 16:19.70 | golpe de nivel (subida +12.0 LU, nivel -17.0 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: ¿Qué llama es? [TEXTO] | en T146: patas de silla y piso de madera, zapatos de adulto ("cayó un señor al  |
| 16:21.60 | golpe de nivel (subida +10.8 LU, nivel -15.5 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: No, que sí. Creo [TEXTO] | en T146: patas de silla y piso de madera, zapatos de adulto ("cayó un señor al  |
| 16:56.30 | golpe de nivel (subida +9.2 LU, nivel -13.2 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: Sí, no, [TEXTO] | en T147b: suelo con pies, salida del lugar ("este es un área para niños", "pero  |
| 16:58.60 | golpe de nivel (subida +8.5 LU, nivel -12.2 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: Pero ya vamos [TEXTO] | en T147b: suelo con pies, salida del lugar ("este es un área para niños", "pero  |
| 17:07.40 | golpe de nivel (subida +11.2 LU, nivel -17.2 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: Calcetines [TEXTO] | en T147b: suelo con pies, salida del lugar ("este es un área para niños", "pero  |
| 17:11.10 | golpe de nivel (subida +13.0 LU, nivel -14.7 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: Pero ahí dice [TEXTO] | en T147b: suelo con pies, salida del lugar ("este es un área para niños", "pero  |
| 17:16.90 | golpe de nivel (subida +8.0 LU, nivel -13.5 LUFS) [INDIRECTO] | `golpes.tsv`; palabras: Vamos a interrumpir. [TEXTO] | en T147b: suelo con pies, salida del lugar ("este es un área para niños", "pero ; corte T148 a 17:17.38 (-0.48 s) |

Observaciones sobre golpes:
- 0:00.40 (+106.6 LU) es el inicio del archivo (arranque del audio desde silencio): no es un efecto.
- Golpes con "palabras" ausentes en una ventana de ±0.3 s son sonidos no verbales (ambiente de juegos, grito, golpe del celular): [INDIRECTO], sin identificar la fuente.
- Golpes que coinciden (±0.5 s) con un corte `tomas.md`: 7:15.08 (T99), 12:11.71 (T129), 13:20.65 (T135b) y el inicio 0:00.2; los demás ocurren dentro de una toma.
- Mayores subidas: 10:45.8 (+16.2 LU, T121), 10:56.9 (+16.2, T123), 15:11.6 (+16.2), 10:53.5 (+15.1), 7:54.6 (+13.4), 17:11.1 (+13.0): son gritos o reacciones fuertes en los tramos de pánico/espera en los juegos [INDIRECTO].

## Efectos de sonido y voz identificados por transcripción [TEXTO]

| TC | tipo | evidencia | qué pasa en imagen / diálogo |
|---|---|---|---|
| 0:09.60 | voz de empleado | "Retírese" `voz.json` | T5: cenital de suelo; el empleado ordena salir |
| 1:42.75-1:50.17 | audio de meme (diálogo) | "¿Tú eres papá? Sí, sí" `voz.tsv` 103.76-105.50 [TEXTO] | T23: meme "EL DANIEL NO LO GRABO" |
| 2:08-2:15 | voz | "una hamburguesita por $298@131.54" | T30: ticket |
| 3:11.65 | logo Revolut | no se detecta efecto propio en `golpes.tsv` | T53 |
| 5:33.70 | golpe de nivel con voz baja (-22 LUFS) | `golpes.tsv` + "Agri, Rupet, Linsky" [TEXTO] | T88 "CÁMARA PAGADA": voz de otra persona/clip sobre tarjeta negra |
| 10:39.8, 10:45.8 | golpes después del reloj "11:30pm" | `golpes.tsv` | T120/T121 |
| 17:27.55 | cambio a música/ambiente de pantalla final | espectro_03 [INDIRECTO] | T149 |


---
# Video 05_G0MCyR536E4

## resumen_registro

# resumen_registro.md — 05_G0MCyR536E4 "Vendí Nopales Hasta Comprarme un iPhone" (25:24)

- Cobertura: revisadas las 4 hojas `gancho_*`, las 26 `min_000–025` y las 11 `tomas_001–011` (todas, una vez cada una), 6 espectrogramas y 9 tiras extra (`evidencia/05_G0MCyR536E4/extra/`, 10 fps) para precisar gráficos a ±0,1 s. Archivos: `tomas.md`, `graficos.md`, `roto.md`, `sonido.md`, este resumen.
- Tomas: 323 en `tomas_v2` · 6 falsos positivos (B/N y flashes sobre el mismo plano: 1:24.4, 1:25.3, 9:33.5, 9:36.5, 10:48.7, 11:31.0) · 24 cortes añadidos (whips y jump-cuts no detectados, sobre todo 12:30–12:43, 13:15–13:29, 20:07–20:18, 4:37–4:47) → **≈ 341 tomas reales**. Mediana v2 2,8 s; toma más larga 85 s (llamada con Jonathan).
- Gráficos: ≈ 55 apariciones registradas; 10 ★ precisados a ±0,1 s (DÍA 1/2, UNICAMENTE/VENDIENDO, +$30, −$10, HUD XP, rótulo JESXR_, "Los Arcos", mapa con sticker, transferencia $3,000, e inserto iPhone). Recurrentes: HUD de nopal con multiplicador/dinero/día (arriba), hotbar de videojuego, "REGLAS", etiquetas de personaje (CLIENTA/JONATHAN/TAQUERIA n), rótulos DÍA n, flashes, letterbox 23:15–23:59. Subtítulos blancos con contorno, amarillo para otras voces.
- Máscaras/recortes: 1 recorte real tipo sticker (cara en el mapa, 21:12); varias máscaras probables de efectos (glow de mochila/cuchillo/nopal, B/N con borde borroso). No se observa persona delante de texto gigante, pantallas divididas ni congelados.
- Sonido: −12,8 LUFS, pico +1,1 dBFS (posible clipping); 243 golpes (47 coinciden con corte); 6 silencios clave ligados a negros (4:34, 6:12, 16:15, 22:32) con golpes de +32 a +108 LU al volver; voz en off en 22:33–23:35; 24 s sin voz en el montaje 23:35–23:59; Whisper sin marcas de música.
- Dudas / no revisado: (1) cortes o efectos <1 s dentro de tomas (hojas a 1 fps); (2) los 288 candidatos suaves solo se verificaron por muestreo (los confirmados están en `tomas.md`); (3) no hay evidencia directa de música (solo espectro, marcado [INDIRECTO]); (4) 25:00–25:24 sin subtítulos pero con voz [TEXTO] y sin tarjeta final/suscripción visible; (5) numeración T de las hojas `tomas_*` ≠ v2 (cruzar por TC); (6) algunas celdas de sincronía en `graficos.md` están marcadas "?" o "[no verificado]".

## tomas

# tomas.md — Registro mecánico de tomas · 05_G0MCyR536E4 "Vendí Nopales Hasta Comprarme un iPhone" (25:24, 1523,67 s)

Fuente: `tomas_v2.csv` (323 tomas) + 24 cortes añadidos `T<n>b…` marcados `[AÑADIDO]` (detectados en hojas `min_*`, precisión ±1 s). TC = m:ss.cc. La numeración T es la de `tomas_v2.csv` (las hojas `tomas_*` usan `tomas.csv`, 312 tomas: T_hoja = T_v2 − nº de graduales previos). Las filas consecutivas iguales (mismo encuadre, rol, contenido, movimiento, <10 s en total) están agrupadas como `Ta–Tb`.
Limitación: las hojas `min_*` son 1 fotograma/s; cortes o efectos de <1 s dentro de una toma pueden no verse. Movimiento: lo que se ve en 1 fps (los "mano" son inferidos por temblor/selfie).

| T | inicio | fin | dur s | encuadre | movimiento | corte de entrada | contenido | rol |
|---|---|---|---|---|---|---|---|---|
| T1 | 0:00.00 | 0:00.20 | 0.20 | PPP | mano | inicio | selfie PPP sonriendo a cámara (arranque) | A-cámara |
| T2 | 0:00.20 | 0:00.50 | 0.30 | PM | mano | zoom-transición (pop a gráfico) | PM sonriendo, mochila al hombro; cámara retrocede | A-cámara |
| T2b | 0:00.50 | 0:02.10 | 1.60 | gráfico completo | CGI | pop de gráfico (cambio gráfico) [AÑADIDO] | "$$$$" 3D verde + nopal 3D + lluvia de billetes; silueta de él detrás | gráfico |
| T3 | 0:02.10 | 0:02.80 | 0.70 | gráfico completo | CGI | glitch cromático | tienda Apple en B/N con glitch cromático, iPhone en pedestal; lluvia de billetes 2.7-3.3 | gráfico |
| T4 | 0:02.80 | 0:03.70 | 0.90 | gráfico completo | CGI | glitch/flash | tienda Apple en B/N con glitch cromático, iPhone en pedestal; lluvia de billetes 2.7-3.3 | gráfico |
| T5 | 0:03.70 | 0:08.40 | 4.70 | PM | fija | seco | PM a cámara en el cerro; saca mochila Porsche, cuchillo (glow 4.5-5.9), zoom digital 6.0-8.3 | A-cámara |
| T5b | 0:08.40 | 0:12.10 | 3.70 | PM | fija | whip/desenfoque [AÑADIDO] | PM a cámara; hotbar tipo videojuego (mochila, cuchillo, manta, nopal) 8.75-12.0 | A-cámara |
| T5c | 0:12.10 | 0:16.45 | 4.35 | PM (desenfocado) | fija | transición pixelada/mosaico [AÑADIDO] | él sentado cortando nopal, fondo oscurecido/desenfocado bajo texto REGLAS | B-roll |
| T6–T7 | 0:16.45 | 0:20.72 | 4.27 | PM | mano | seco | PM a cámara riendo; twirl/torsión de imagen 19.4-20.6 | A-cámara |
| T8 | 0:20.72 | 0:25.59 | 4.87 | PM | mano | seco | PM en cerro con mochila, se la pone y camina | A-cámara |
| T9 | 0:25.59 | 0:29.23 | 3.64 | PM/PP trasera | zoom digital | glitch + B/N | B/N con glitch cromático, él de espaldas caminando, zoom digital | acción |
| T10 | 0:29.23 | 0:30.63 | 1.40 | PG | fija | flash blanco | PG brillante (sobreexpuesto) él al fondo del sendero | A-cámara |
| T11 | 0:30.63 | 0:33.17 | 2.54 | detalle | fija | seco | nopales en el pasto (primer hallazgo) | B-roll |
| T12–T13 | 0:33.17 | 0:35.74 | 2.57 | PM | mano | seco | PM a cámara hablando "viste brincó un grillo" | A-cámara |
| T14 | 0:35.74 | 0:37.00 | 1.26 | detalle | fija | seco | nopal con brillo verde de selección (36.0) | B-roll |
| T15 | 0:37.00 | 0:39.34 | 2.34 | PG | fija | seco | él agachado cortando nopal con cuchillo (PG fija) | acción |
| T16 | 0:39.34 | 0:42.38 | 3.04 | PM | mano | seco | PM agachado cortando nopal | acción |
| T17 | 0:42.38 | 0:43.11 | 0.73 | detalle/PM | mano | seco | jump-cuts rápidos cortando: filtro rojo 43.1, marco de cámara retro 44.7 | acción |
| T18 | 0:43.11 | 0:43.91 | 0.80 | detalle/PM | mano | filtro color (rojo) + seco | jump-cuts rápidos cortando: filtro rojo 43.1, marco de cámara retro 44.7 | acción |
| T19 | 0:43.91 | 0:44.71 | 0.80 | detalle/PM | mano | seco | jump-cuts rápidos cortando: filtro rojo 43.1, marco de cámara retro 44.7 | acción |
| T20 | 0:44.71 | 0:46.78 | 2.07 | detalle/PM | mano | marco/filtro retro + seco | jump-cuts rápidos cortando: filtro rojo 43.1, marco de cámara retro 44.7 | acción |
| T21 | 0:46.78 | 0:48.35 | 1.57 | PP | mano | seco | PP riendo (selfie) | acción |
| T22 | 0:48.35 | 0:51.42 | 3.07 | PG | fija | seco | PG él cortando nopales; HUD XP desde 49.7 | acción |
| T23–T24 | 0:51.42 | 0:55.09 | 3.67 | PG/PM | mano | seco | PG y PM cortando, HUD XP arriba-izq | acción |
| T25 | 0:55.09 | 0:59.00 | 3.91 | PM | fija | seco | PM mostrando nopal sobre cuchillo ("no tengo idea") | A-cámara |
| T25b | 0:59.00 | 1:01.33 | 2.33 | detalle | fija | seco/whip [AÑADIDO] | nopal con flor en mano (PP) | B-roll |
| T26 | 1:01.33 | 1:02.60 | 1.27 | negro | - | seco | pantalla negra (fundido a negro ~1.5 s) | gráfico |
| T27 | 1:02.60 | 1:05.47 | 2.87 | PG | fija | seco | PG él con nopal en la mano | A-cámara |
| T28 | 1:05.47 | 1:07.03 | 1.56 | PP | mano | seco | clip de otro chico con lentes (abuelita) quitando espinas (inserto/meme) | inserto |
| T29 | 1:07.03 | 1:10.64 | 3.61 | detalle | mano | seco | manos de otra persona quitando espinas de nopal | inserto |
| T30 | 1:10.64 | 1:16.71 | 6.07 | PM | mano | seco | él agachado junto a nopales "ya el primer nopal" | acción |
| T31–T32 | 1:16.71 | 1:22.25 | 5.54 | PM | mano | seco | él en cuclillas, brazo extendido a nopales | acción |
| T33–T34 | 1:22.25 | 1:24.42 | 2.17 | PM | mano | seco | jump-cuts del mismo plano; B/N 1:24; "como baila el nopal" | acción |
| T35 | 1:24.42 | 1:25.25 | 0.83 | PM | mano | FP (B/N flash dentro de la misma toma (T32-T34)) | jump-cuts del mismo plano; B/N 1:24; "como baila el nopal" | acción |
| T36 | 1:25.25 | 1:27.29 | 2.04 | PM | mano | FP (vuelta a color del mismo plano) | jump-cuts del mismo plano; B/N 1:24; "como baila el nopal" | acción |
| T37–T38 | 1:27.29 | 1:31.69 | 4.40 | PG | fija | seco | él camina, se agacha a cortar | acción |
| T39 | 1:31.69 | 1:36.46 | 4.77 | PM | mano | seco | él agachado con nopal en mano | acción |
| T40 | 1:36.46 | 1:42.07 | 5.61 | PP | mano | seco | PP riendo con nopal pegado a la cara | A-cámara |
| T41 | 1:42.07 | 1:49.88 | 7.81 | PP | mano | seco | selfie PP con nopales; HUD X2/X10 | A-cámara |
| T42 | 1:49.88 | 2:06.03 | 16.15 | PM | fija | seco | PM a cámara hablando con las manos ("inversión inicial") | A-cámara |
| T43 | 2:06.03 | 2:06.89 | 0.86 | PG/PM | mano | seco | hormigas en la pierna; él cambia de lugar | acción |
| T44 | 2:06.89 | 2:09.40 | 2.51 | PG | fija | seco | él con nopal grande en quebrada rocosa | acción |
| T45 | 2:09.40 | 2:19.01 | 9.61 | PM | fija | seco | PM a cámara con nopal grande en primer plano | A-cámara |
| T46 | 2:19.01 | 2:21.27 | 2.26 | PM | mano | seco | PM sentado con nopal (flash sobreexpuesto 2:19) | A-cámara |
| T47 | 2:21.27 | 2:22.64 | 1.37 | PM | mano | seco | PM quitando espinas | acción |
| T48 | 2:22.64 | 2:31.82 | 9.18 | PG | fija | seco | PG sentado quitando espinas al nopal | acción |
| T49 | 2:31.82 | 2:33.79 | 1.97 | PM | mano | seco | PM agachado cortando | acción |
| T50–T51 | 2:33.79 | 2:39.23 | 5.44 | PM | fija | seco | PM a cámara: "se los prometo" | A-cámara |
| T52 | 2:39.23 | 2:47.90 | 8.67 | PM | fija | seco | con Jonathan (JESXR_) en banca partiendo nopales, noche azul | acción |
| T53–T54 | 2:47.90 | 2:52.54 | 4.64 | PM | mano | seco | cielo y suelo; recorridos del parque (insertos) | acción |
| T55–T56 | 2:52.54 | 3:02.31 | 9.77 | PM | mano | seco | PM él y amigo, comiendo Doritos | A-cámara |
| T57–T58 | 3:02.31 | 3:08.56 | 6.25 | PP | mano | seco | PP comiendo, reacción de asco; B/N 3:09 | reacción |
| T59–T60 | 3:08.56 | 3:16.43 | 7.87 | PM | mano | seco | Jonathan y él con nopales en banca | acción |
| T61–T63 | 3:16.43 | 3:24.60 | 8.17 | PP | mano | seco | PP él riéndose; PM Jonathan | reacción |
| T64 | 3:24.60 | 3:27.17 | 2.57 | PP | mano | seco | PP él riéndose; PM Jonathan | reacción |
| T65–T66 | 3:27.17 | 3:36.85 | 9.68 | PM | fija | seco | ambos sentados partiendo nopales, bajo árboles (noche) | acción |
| T67–T68 | 3:36.85 | 3:41.66 | 4.81 | PM | fija | seco | ambos sentados partiendo nopales, bajo árboles (noche) | acción |
| T69 | 3:41.66 | 3:56.74 | 15.08 | PM | fija | seco | ambos sentados partiendo nopales, bajo árboles (noche) | acción |
| T70–T71 | 3:56.74 | 4:04.11 | 7.37 | PM | mano | seco | PM él riendo | A-cámara |
| T72 | 4:04.11 | 4:04.60 | 0.49 | PG | fija | seco | él con persona de sudadera rosa en calle lloviendo | acción |
| T73 | 4:04.60 | 4:12.92 | 8.32 | PG | fija | whip/desenfoque (gradual v2) | él con persona de sudadera rosa en calle lloviendo | acción |
| T74–T77 | 4:12.92 | 4:22.43 | 9.51 | detalle | mano | seco | POV mochila Porsche, inspeccionando contenido | B-roll |
| T78–T80 | 4:22.43 | 4:30.80 | 8.37 | detalle | mano | seco | POV mochila Porsche, inspeccionando contenido | B-roll |
| T81–T82 | 4:30.80 | 4:34.88 | 4.08 | detalle | mano | whip/desenfoque (gradual v2) | POV mochila Porsche, inspeccionando contenido | B-roll |
| T83 | 4:34.88 | 4:37.80 | 2.92 | PM/POV | mano | seco | él caminando de noche con bolsa negra; Los Arcos | acción |
| T83b | 4:37.80 | 4:40.00 | 2.20 | PM/POV | mano | seco/whip [AÑADIDO] | él caminando de noche con bolsa negra; Los Arcos | acción |
| T83c | 4:40.00 | 4:47.00 | 7.00 | PM/POV | mano | seco/whip [AÑADIDO] | él caminando de noche con bolsa negra; Los Arcos | acción |
| T83d | 4:47.00 | 4:51.96 | 4.96 | PM/POV | mano | seco/whip [AÑADIDO] | él caminando de noche con bolsa negra; Los Arcos | acción |
| T84–T85 | 4:51.96 | 4:57.00 | 5.04 | PG/POV | caminando | seco | caminata nocturna con HUD; cruza charco | acción |
| T85b | 4:57.00 | 5:01.20 | 4.20 | PG/POV | caminando | seco/whip [AÑADIDO] | caminata nocturna con HUD; cruza charco | acción |
| T86–T89 | 5:01.20 | 5:09.88 | 8.68 | PG | fija | seco | pasos en piso mojado; PG Los Arcos | acción |
| T90 | 5:09.88 | 5:16.55 | 6.67 | PM | mano | seco | él con nopal vendiendo "nopales por 5 pesos" | acción |
| T91–T92 | 5:16.55 | 5:25.02 | 8.47 | PG | fija | seco | PG calle roja, gente pasa | acción |
| T93 | 5:25.02 | 5:34.77 | 9.75 | PM | mano | seco | PM él con nopal en parque nocturno | A-cámara |
| T94 | 5:34.77 | 5:39.77 | 5.00 | PM | mano | seco | él y otra persona; luces ciudad | acción |
| T95 | 5:39.77 | 5:57.52 | 17.75 | PM | mano | seco | PM él caminando con nopal, calle nocturna | acción |
| T96 | 5:57.52 | 6:12.71 | 15.19 | PM | mano | seco | PM a cámara junto a muro de piedra, oscuro | A-cámara |
| T97 | 6:12.71 | 6:27.29 | 14.58 | PG | fija | seco | PG mirador de Los Arcos de noche, él con nopal | A-cámara |
| T98 | 6:27.29 | 6:32.63 | 5.34 | PM | mano | seco | PM bajo la lluvia, gesticulando | A-cámara |
| T99 | 6:32.63 | 6:38.90 | 6.27 | PM/PP | mano | seco | selfie bajo lluvia, mojado | A-cámara |
| T99b | 6:38.90 | 6:43.00 | 4.10 | PM/PP | mano | seco/whip [AÑADIDO] | selfie bajo lluvia, mojado | A-cámara |
| T99c | 6:43.00 | 6:47.44 | 4.44 | PM/PP | mano | seco/whip [AÑADIDO] | selfie bajo lluvia, mojado | A-cámara |
| T100 | 6:47.44 | 6:59.05 | 11.61 | PG | fija | seco | él preparando banca con mochila y manguera | acción |
| T101–T103 | 6:59.05 | 7:07.86 | 8.81 | PG | fija | seco | él se acuesta en la banca, cubierto con manta | acción |
| T104–T107 | 7:07.86 | 7:17.24 | 9.38 | PG | fija | seco | él se acuesta en la banca, cubierto con manta | acción |
| T108 | 7:17.24 | 7:22.51 | 5.27 | PG/PM | fija | seco | él acostado habla a cámara (PG y PM alternos) | A-cámara |
| T109 | 7:22.51 | 7:27.91 | 5.40 | PG/PM | fija | seco | él acostado habla a cámara (PG y PM alternos) | A-cámara |
| T110 | 7:27.91 | 7:36.89 | 8.98 | PG | fija | seco | banca con él dormido; cierra el día | A-cámara |
| T111 | 7:36.89 | 7:40.26 | 3.37 | PG | fija | seco | banca de día: rótulo DÍA 1 -> DÍA 2 | gráfico |
| T112–T115 | 7:40.26 | 7:44.76 | 4.50 | PM | mano | seco | él se levanta; PM sentado en banca | A-cámara |
| T116 | 7:44.76 | 7:45.40 | 0.64 | PM | mano | seco | él en cuclillas "hoy es el día número dos" | A-cámara |
| T117 | 7:45.40 | 7:46.37 | 0.97 | gráfico completo | CGI | flash/zoom-transición | inserto iPhone Apple Store con billetes (0.6 s) | gráfico |
| T118 | 7:46.37 | 7:48.10 | 1.73 | PM | fija | seco (tras inserto) | él en cuclillas, texto UNICAMENTE VENDIENDO | A-cámara |
| T119–T122 | 7:48.10 | 7:56.64 | 8.54 | PG | fija | seco | él camina a la banca, guarda manta | acción |
| T123 | 7:56.64 | 7:57.11 | 0.47 | flash | - | flash blanco/naranja | flash naranja/blanco transición 7:56.6-7:57.4 | gráfico |
| T124 | 7:57.11 | 7:57.41 | 0.30 | flash | - | flash blanco | flash naranja/blanco transición 7:56.6-7:57.4 | gráfico |
| T125 | 7:57.41 | 7:57.98 | 0.57 | flash | - | seco | flash naranja/blanco transición 7:56.6-7:57.4 | gráfico |
| T126–T128 | 7:57.98 | 8:00.31 | 2.33 | PG | mano | seco | él sube la resbaladilla; flexiones | acción |
| T129 | 8:00.31 | 8:10.09 | 9.78 | PM | fija | seco | él sentado en parque infantil come nopal crudo | A-cámara |
| T130–T135 | 8:10.09 | 8:17.13 | 7.04 | PP | mano | seco | PP mordiendo nopal; twirl 8:17-8:18 | reacción |
| T136–T137 | 8:17.13 | 8:25.07 | 7.94 | PM | fija | seco | PM sentado en el parque comiendo nopal | A-cámara |
| T138–T140 | 8:25.07 | 8:29.94 | 4.87 | PM | mano | seco | PM selfie junto a la banca; negro 8:29 | A-cámara |
| T141 | 8:29.94 | 8:32.88 | 2.94 | PM | mano | seco | selfie caminando hacia mercado | A-cámara |
| T142–T148 | 8:32.88 | 8:41.49 | 8.61 | PG/detalle | mano | seco | Mercado General Mariano Escobedo (exteriores) | B-roll |
| T149–T152 | 8:41.49 | 8:51.20 | 9.71 | PM | mano | seco | selfie caminando, bolsa negra | A-cámara |
| T153–T154 | 8:51.20 | 8:57.14 | 5.94 | PM | mano | seco | selfie caminando entre árboles; HUD 8:51 | A-cámara |
| T155 | 8:57.14 | 9:05.85 | 8.71 | PP | mano | seco | selfie en mercado, HUD 2/5 | A-cámara |
| T156–T158 | 9:05.85 | 9:12.79 | 6.94 | PM | mano | seco | selfie caminando mercado | A-cámara |
| T159–T160 | 9:12.79 | 9:20.36 | 7.57 | PM | mano | seco | selfie caminando mercado | A-cámara |
| T161–T163 | 9:20.36 | 9:27.37 | 7.01 | PP | mano | seco | selfie mercado, B/N 9:34 | A-cámara |
| T164 | 9:27.37 | 9:33.51 | 6.14 | PP | mano | seco | selfie mercado, "10 pesos caballeros" | A-cámara |
| T165 | 9:33.51 | 9:36.48 | 2.97 | PP | mano | FP (inicio de B/N sobre selfie continuo) | selfie mercado, "10 pesos caballeros" | A-cámara |
| T166 | 9:36.48 | 9:37.61 | 1.13 | PP | mano | FP (fin de B/N, mismo plano) | selfie mercado, "10 pesos caballeros" | A-cámara |
| T167–T169 | 9:37.61 | 9:45.32 | 7.71 | PP | mano | seco | selfie mercado, "10 pesos caballeros" | A-cámara |
| T170 | 9:45.32 | 9:48.29 | 2.97 | PP | mano | seco | selfie mercado, "10 pesos caballeros" | A-cámara |
| T171 | 9:48.29 | 9:57.50 | 9.21 | PM | mano | seco | selfie con cactus pintado al fondo | A-cámara |
| T172 | 9:57.50 | 10:04.40 | 6.90 | PP | mano | seco | selfie mirando hacia arriba; ofreciendo nopales | acción |
| T173–T174 | 10:04.40 | 10:06.00 | 1.60 | PP/POV | mano | whip/desenfoque (gradual v2) | CLIENTA/negociación; planos rápidos | reacción |
| T175 | 10:06.00 | 10:06.60 | 0.60 | PP/POV | mano | whip/desenfoque (gradual v2) | CLIENTA/negociación; planos rápidos | reacción |
| T176 | 10:06.60 | 10:07.20 | 0.60 | PP/POV | mano | whip/desenfoque (gradual v2) | CLIENTA/negociación; planos rápidos | reacción |
| T177–T178 | 10:07.20 | 10:11.71 | 4.51 | PP/POV | mano | whip/desenfoque (gradual v2) | CLIENTA/negociación; planos rápidos | reacción |
| T179–T182 | 10:11.71 | 10:18.32 | 6.61 | PP | mano | seco | selfie PP; HUD X9 | A-cámara |
| T183–T184 | 10:18.32 | 10:28.13 | 9.81 | PP | mano | seco | selfie PP; HUD X9 | A-cámara |
| T185–T186 | 10:28.13 | 10:33.63 | 5.50 | PP | mano | seco | selfie PP; HUD X9 | A-cámara |
| T187 | 10:33.63 | 10:44.74 | 11.11 | PP contrapicado | mano | seco | venta a clienta bajo toldo rojo; HUD X9 | acción |
| T188 | 10:44.74 | 10:48.68 | 3.94 | PP contrapicado | mano | seco | cierre venta $30; HUD X0 desde 10:48.6 | acción |
| T189 | 10:48.68 | 10:53.15 | 4.47 | PP contrapicado | mano | FP (flash blanco + HUD X9->X0 sobre misma toma (+$30)) | cierre venta $30; HUD X0 desde 10:48.6 | acción |
| T190 | 10:53.15 | 11:00.56 | 7.41 | PP | mano | seco | él riéndose; billete y monedas en mano | reacción |
| T191 | 11:00.56 | 11:04.33 | 3.77 | PP | mano | seco | él riéndose; billete y monedas en mano | reacción |
| T192 | 11:04.33 | 11:06.40 | 2.07 | POV | mano | seco | mano con 30 pesos | inserto |
| T193–T195 | 11:06.40 | 11:15.01 | 8.61 | PM | mano | seco | selfie mercado, billete en mano | A-cámara |
| T196 | 11:15.01 | 11:21.25 | 6.24 | PM | mano | seco | selfie mercado, billete en mano | A-cámara |
| T197–T198 | 11:21.25 | 11:28.02 | 6.77 | PM | mano | seco | selfie, "comer algo de energía" | A-cámara |
| T199 | 11:28.02 | 11:30.99 | 2.97 | PP | mano | seco | B/N llorando 11:28 | reacción |
| T200 | 11:30.99 | 11:47.21 | 16.22 | PP | mano | FP (B/N termina; mismo plano de selfie) | selfie tortillería ("perdón panas") | A-cámara |
| T201–T202 | 11:47.21 | 11:54.71 | 7.50 | PP contrapicado | mano | seco | le pide 10 pesos de tortillas a vendedor; -$10 | acción |
| T203 | 11:54.71 | 12:10.96 | 16.25 | PG | fija | seco | él sentado come tortillas junto a muro colorido | acción |
| T204–T206 | 12:10.96 | 12:17.44 | 6.48 | PG | fija | seco | PG sentado comiendo, HUD X0 | A-cámara |
| T207 | 12:17.44 | 12:28.28 | 10.84 | PG | fija | seco | PG él con tortillas | A-cámara |
| T208 | 12:28.28 | 12:30.00 | 1.72 | PM | mano | seco | noche cerro: PM a cámara; panorámicas con luces | A-cámara |
| T208b | 12:30.00 | 12:36.50 | 6.50 | PM | mano | seco/whip [AÑADIDO] | noche cerro: PM a cámara; panorámicas con luces | A-cámara |
| T208c | 12:36.50 | 12:41.00 | 4.50 | PM | mano | seco/whip [AÑADIDO] | noche cerro: PM a cámara; panorámicas con luces | A-cámara |
| T208d | 12:41.00 | 12:43.00 | 2.00 | PM | mano | seco/whip [AÑADIDO] | noche cerro: PM a cámara; panorámicas con luces | A-cámara |
| T208e | 12:43.00 | 12:49.24 | 6.24 | PM | mano | seco/whip [AÑADIDO] | noche cerro: PM a cámara; panorámicas con luces | A-cámara |
| T209 | 12:49.24 | 13:00.50 | 11.26 | PG | fija | seco | nopales con tunas y Jonathan | acción |
| T209b | 13:00.50 | 13:03.25 | 2.75 | PG | fija | seco/whip [AÑADIDO] | nopales con tunas y Jonathan | acción |
| T210 | 13:03.25 | 13:06.89 | 3.64 | detalle | mano | seco | nopal tunas | B-roll |
| T211 | 13:06.89 | 13:13.66 | 6.77 | detalle | mano | seco | nopal tunas | B-roll |
| T212 | 13:13.66 | 13:15.00 | 1.34 | PG | fija | seco | él cortando nopales de noche | acción |
| T212b | 13:15.00 | 13:23.00 | 8.00 | PG | fija | seco/whip [AÑADIDO] | él cortando nopales de noche | acción |
| T212c | 13:23.00 | 13:25.00 | 2.00 | PG | fija | seco/whip [AÑADIDO] | él cortando nopales de noche | acción |
| T212d | 13:25.00 | 13:29.00 | 4.00 | PG | fija | seco/whip [AÑADIDO] | él cortando nopales de noche | acción |
| T212e | 13:29.00 | 13:39.42 | 10.42 | PG | fija | seco/whip [AÑADIDO] | él cortando nopales de noche | acción |
| T213 | 13:39.42 | 13:40.55 | 1.13 | PM | fija | seco | nopal en mano | A-cámara |
| T214 | 13:40.55 | 13:42.65 | 2.10 | flash | - | flash blanco | flash/pantalla blanca | gráfico |
| T215–T216 | 13:42.65 | 13:51.30 | 8.65 | PM | fija | seco | él sentado junto a auto, noche | A-cámara |
| T217 | 13:51.30 | 14:06.95 | 15.65 | PM | fija | seco | él sentado cortando/comiendo nopal | A-cámara |
| T218–T219 | 14:06.95 | 14:10.92 | 3.97 | PP | fija | seco | él mordiendo nopal | reacción |
| T220 | 14:10.92 | 14:20.36 | 9.44 | PM | fija | seco | sentado junto a coche negro, hace cuentas | A-cámara |
| T221 | 14:20.36 | 14:26.93 | 6.57 | PP | mano | seco | PP noche, desmotivado | A-cámara |
| T222–T223 | 14:26.93 | 14:31.57 | 4.64 | PM | fija | seco | PM bajo farol (contraluz) | A-cámara |
| T224–T225 | 14:31.57 | 14:39.31 | 7.74 | PG | fija | seco | él camina de noche junto a cancha | acción |
| T226 | 14:39.31 | 14:40.28 | 0.97 | PM | mano | seco | PM mirando abajo contraluz | A-cámara |
| T227–T229 | 14:40.28 | 14:44.35 | 4.07 | detalle/PG | mano | seco | flashback: calle roja, mercado, Jonathan, cerro (14:39-14:44) | B-roll |
| T230 | 14:44.35 | 14:48.52 | 4.17 | PP | mano | seco | PP noche hablando | A-cámara |
| T231 | 14:48.52 | 14:49.36 | 0.84 | negro | - | seco | negro 0.8 s | gráfico |
| T232 | 14:49.36 | 16:14.47 | 85.11 | PM | fija | seco | llamada con Jonathan (PM él con celular junto a barra) | A-cámara |
| T233 | 16:14.47 | 16:16.94 | 2.47 | negro | - | seco | negro 2.5 s | gráfico |
| T234 | 16:16.94 | 16:34.43 | 17.49 | PG | fija | seco | él acomoda manta en banca | acción |
| T235–T237 | 16:34.43 | 16:41.37 | 6.94 | PG | fija | seco | banca; negro previo | acción |
| T238 | 16:41.37 | 17:09.19 | 27.82 | PG | fija | seco | DÍA 2 -> DÍA 3; él despierta; habla a cámara desde banca | A-cámara |
| T239 | 17:09.19 | 17:16.00 | 6.81 | PG | fija | seco | él hace flexiones y se sienta | acción |
| T239b | 17:16.00 | 17:26.38 | 10.38 | PG | fija | seco/whip [AÑADIDO] | él hace flexiones y se sienta | acción |
| T240 | 17:26.38 | 17:33.32 | 6.94 | PM | mano | seco | selfie ("nos iremos") | A-cámara |
| T241–T242 | 17:33.32 | 17:38.76 | 5.44 | PG/detalle | mano | seco | mercado Pedro Escobedo, pasillos | B-roll |
| T243 | 17:38.76 | 17:53.67 | 14.91 | PM | mano | seco | selfie con lentes en mercado de flores | A-cámara |
| T244–T245 | 17:53.67 | 18:00.48 | 6.81 | PM | mano | seco | él baila por mercado, escalera | acción |
| T246 | 18:00.48 | 18:09.02 | 8.54 | PM | mano | seco | selfie mercado: "okey panas" | A-cámara |
| T247–T250 | 18:09.02 | 18:17.70 | 8.68 | PP contrapicado | mano | seco | pregunta precios; báscula calabacitas | acción |
| T251 | 18:17.70 | 18:30.01 | 12.31 | PG | fija | seco | PG frente a cortina metálica | A-cámara |
| T252–T254 | 18:30.01 | 18:39.02 | 9.01 | PP contrapicado | mano | seco | cuello, pregunta precio ("nopal a 34") | acción |
| T255 | 18:39.02 | 18:40.55 | 1.53 | PP contrapicado | mano | seco | cuello, pregunta precio ("nopal a 34") | acción |
| T256 | 18:40.55 | 18:56.00 | 15.45 | PM | mano | seco | selfie con micrófono: "fueron 28 pesos" | A-cámara |
| T257 | 18:56.00 | 19:02.34 | 6.34 | PM | mano | seco | PM a cámara frente a cortina | A-cámara |
| T258 | 19:02.34 | 19:28.70 | 26.36 | PG | fija | seco | él sentado en banca llamando a TAQUERIA 1 | acción |
| T259 | 19:28.70 | 19:51.92 | 23.22 | PM | fija | seco | PM a cámara: pitch "seamos el intermediario" | A-cámara |
| T260 | 19:51.92 | 20:07.60 | 15.68 | PG | fija | seco | jardín: llamadas a taquerías 2-8 | acción |
| T260b | 20:07.60 | 20:10.00 | 2.40 | PG | fija | seco/whip [AÑADIDO] | jardín: llamadas a taquerías 2-8 | acción |
| T260c | 20:10.00 | 20:15.60 | 5.60 | PG | fija | seco/whip [AÑADIDO] | jardín: llamadas a taquerías 2-8 | acción |
| T260d | 20:15.60 | 20:17.70 | 2.10 | PG | fija | seco/whip [AÑADIDO] | jardín: llamadas a taquerías 2-8 | acción |
| T260e | 20:17.70 | 20:19.12 | 1.42 | PG | fija | seco/whip [AÑADIDO] | jardín: llamadas a taquerías 2-8 | acción |
| T261–T262 | 20:19.12 | 20:23.29 | 4.17 | PG | fija | seco | jardín; recap B/N | acción |
| T263 | 20:23.29 | 20:29.56 | 6.27 | PM | mano | seco | selfie "finalmente me llamó" | A-cámara |
| T264–T266 | 20:29.56 | 20:34.17 | 4.61 | PP | mano | seco | selfie con celular; stock CDMX 20:30 | A-cámara |
| T267 | 20:34.17 | 20:43.24 | 9.07 | PM | mano | seco | selfie parque: reacción | A-cámara |
| T268–T269 | 20:43.24 | 20:50.38 | 7.14 | PM | mano | seco | selfie "no hay..." | A-cámara |
| T270 | 20:50.38 | 20:55.92 | 5.54 | PP | mano | seco | selfie "la sucursal no" | A-cámara |
| T271 | 20:55.92 | 20:59.02 | 3.10 | PG | fija | seco | él recoge mochila; corre | acción |
| T272–T274 | 20:59.02 | 21:03.50 | 4.48 | PG | fija | seco | muro azul; corre desenfocado | B-roll |
| T275 | 21:03.50 | 21:07.80 | 4.30 | PG | fija | seco | calle/edificio (B-roll) | B-roll |
| T276–T277 | 21:07.80 | 21:11.84 | 4.04 | stock | fija | seco | stock: contando billetes; boleto de autobús | B-roll |
| T278 | 21:11.84 | 21:15.74 | 3.90 | gráfico completo | CGI | seco (mapa) | mapa Querétaro-CDMX con sticker de su cara | gráfico |
| T279 | 21:15.74 | 21:19.58 | 3.84 | detalle | mano | seco | pantalla de autobús | B-roll |
| T280 | 21:19.58 | 21:25.75 | 6.17 | PG | fija | seco | calle CDMX semáforo; "bienvenidos" | B-roll |
| T281–T282 | 21:25.75 | 21:29.55 | 3.80 | PG | mano | seco | calle | B-roll |
| T283 | 21:29.55 | 21:36.03 | 6.48 | PM | mano | seco | selfie en calle CDMX | A-cámara |
| T284 | 21:36.03 | 21:50.08 | 14.05 | PM | mano | seco | selfie en calle CDMX (mismo plano) | A-cámara |
| T285 | 21:50.08 | 21:58.65 | 8.57 | PM | mano | seco | selfie bajo árbol | A-cámara |
| T286 | 21:58.65 | 22:07.79 | 9.14 | PM | mano | seco | selfie bajo árbol, gesticula | A-cámara |
| T287 | 22:07.79 | 22:14.33 | 6.54 | PG | fija | seco | él en calle con señal de no estacionar | A-cámara |
| T288 | 22:14.33 | 22:26.85 | 12.52 | PM | mano | seco | PM crepúsculo, "nervioso" | A-cámara |
| T289–T291 | 22:26.85 | 22:32.98 | 6.13 | PP contrapicado | mano | seco | paraguas de colores; llamada | acción |
| T292 | 22:32.98 | 23:15.06 | 42.08 | PG | fija | seco | parque infantil resbaladilla, él sentado; voz en off | A-cámara |
| T293–T294 | 23:15.06 | 23:23.00 | 7.94 | PG letterbox | fija | seco | montaje letterbox sin subtítulos (recap) | B-roll |
| T295–T301 | 23:23.00 | 23:31.41 | 8.41 | PG letterbox | fija | seco | montaje letterbox: planos rápidos de recap | B-roll |
| T302 | 23:31.41 | 23:33.00 | 1.59 | PG letterbox | fija | seco | montaje letterbox: planos rápidos de recap | B-roll |
| T303 | 23:33.00 | 23:34.00 | 1.00 | PG letterbox | fija | whip/desenfoque (gradual v2) | montaje letterbox: planos rápidos de recap | B-roll |
| T304–T308 | 23:34.00 | 23:42.22 | 8.22 | PG letterbox | fija | whip/desenfoque (gradual v2) | montaje letterbox: planos rápidos de recap | B-roll |
| T309–T310 | 23:42.22 | 23:47.76 | 5.54 | PG letterbox | fija | seco | montaje letterbox: planos rápidos de recap | B-roll |
| T311–T312 | 23:47.76 | 23:56.67 | 8.91 | PG letterbox | fija | seco | montaje letterbox: planos rápidos de recap | B-roll |
| T313 | 23:56.67 | 24:25.63 | 28.96 | PG | fija | seco | callejón: él sentado contra pared | A-cámara |
| T314 | 24:25.63 | 24:30.20 | 4.57 | PM | mano | seco | PM sentado con celular en pasto | A-cámara |
| T315 | 24:30.20 | 24:35.01 | 4.81 | PP | mano | seco | selfie oscuro | A-cámara |
| T316 | 24:35.01 | 24:42.65 | 7.64 | PM | mano | seco | él en mesa con captura de transferencia $3,000 | acción |
| T317–T318 | 24:42.65 | 24:50.96 | 8.31 | POV | mano | seco | manos con celular; cajero ATM | acción |
| T319 | 24:50.96 | 24:57.70 | 6.74 | POV | mano | seco | manos con celular; cajero ATM | acción |
| T320 | 24:57.70 | 25:03.10 | 5.40 | PM | fija | seco | PM sentado, hablando con celular (altavoz) | A-cámara |
| T321 | 25:03.10 | 25:04.07 | 0.97 | detalle | mano | seco | mano con papel | inserto |
| T322 | 25:04.07 | 25:14.95 | 10.88 | PP | mano | seco | selfie con iPhone negro en mano | A-cámara |
| T323 | 25:14.95 | 25:23.67 | 8.72 | PG | fija | seco | él se aleja caminando (fin del video) | acción |

## Resumen
- Filas v2: 323 · falsos positivos (FP): **6** · cortes añadidos `[AÑADIDO]`: **24** → **tomas reales corregidas ≈ 341** (323 − 6 + 24). Mediana de v2: 2,8 s; el ritmo sube en el gancho (0:00–1:00 ≈ 23 tomas v2 + 3 añadidas).
- Tomas "negro" (fundido/pantalla negra, contadas como tomas por v2): 1:01.3–1:03 · 4:33–4:35 · 6:09.5–6:12.7 · 8:29 · 10:12 · 14:48.5 · 16:13.5–16:17 · 20:19 · 22:32 · 23:15 · 23:44.5–23:48 · 23:52.5–23:57 (≈12; también en `tomas_v2` como filas propias).
- Toma más larga: T232 (14:49–16:14, 85,1 s) = llamada con Jonathan, plano fijo (verificado en `min_014`–`min_016`).
- Los cortes añadidos se concentran en vlog nocturno y mercado (whips/desenfoque que el detector a 5 fps no marcó): 12:30–12:43 (panorámicas del cerro), 13:15–13:29 (nopales de noche), 20:07–20:18 (taquerías 3–8 en jump-cut), 4:37–4:47 (arcos).

### Falsos positivos (FP)
| T v2 | TC | qué es |
|---|---|---|
| T35 | 1:24.42 | B/N + glitch (flash de efecto) sobre el mismo plano de él en cuclillas junto a los nopales |
| T36 | 1:25.25 | vuelta a color del mismo plano |
| T165 | 9:33.51 | inicio de B/N sobre selfie continuo ("carnal güey", subt. amarillo) |
| T166 | 9:36.48 | fin del B/N, mismo plano |
| T189 | 10:48.68 | flash blanco + HUD X9→X0 y "+$30" sobre el mismo plano contrapicado |
| T200 | 11:30.99 | fin de B/N (11:28–11:31) sobre el mismo plano de la tortillería; el corte real es 11:28.02 |

### Cambios suaves de `candidatos.csv` confirmados (zoom digital / cambio gráfico)
| TC | qué es |
|---|---|
| 0:00.60 | entrada del gráfico "$$$$" (corte a gráfico; ver T2b) |
| 0:02.13 | glitch cromático de entrada a tienda Apple |
| 0:08.38 | whip del cuchillo/mochila al plano limpio (ver T5b) |
| 0:12.01 | transición pixelada hacia plato REGLAS (ver T5c) |
| 0:22.79–0:24.69 | cambio de ángulo en el descenso (selfie → plano seguido) |
| 0:43.14 / 0:44.75 | filtro rojo y marco retro |
| 0:59.39 | corte a detalle del nopal con flor (T25b) |
| 1:07.07 | corte entre clip del chico y detalle de manos |
| 4:30.27–4:30.67 | zoom/movimiento del interior de la mochila (inferido) |
| 7:57.18 / 7:57.34 | flash naranja de transición |
| 10:48.48 | flash blanco + "+$30" (FP T189) |
| 13:40.62 | flash blanco de linterna |
| 17:38.79–17:42.59 | ráfaga de micro-cambios = whips en mercado de flores |
| 23:18.20–23:20.20 | cortes del montaje letterbox |
| 24:06.95 / 24:11.68 | B/N encendido/apagado sobre el mismo plano (callejón) |
| 24:36.64–24:37.11 | entrada de la tarjeta "Transferencia exitosa" (ver graficos.md) |

Zoom digital visto dentro de toma (no marcado como corte): 0:06–0:08.3 (crece mochila/cuchillo), 0:25.6–0:29 (B/N), 1:34 PP, 7:34–7:36 y 16:34–16:37 (acercamiento a manta sobre banca, atribuible a zoom digital/dolly). Resto de candidatos no revisados individualmente: [NO REVISADO: candidatos 0,12–0,20 sin evidencia visible en 1 fps].

## graficos

# graficos.md — Texto y gráficos · 05_G0MCyR536E4

Precisión: gancho (0–30 s) ±0,25 s (hoja a 4 fps); resto ±1 s (hoja a 1 fps), salvo los 10 gráficos marcados con ★ que se precisaron a ±0,1 s con fotogramas extra en `evidencia/05_G0MCyR536E4/extra/` (10 fps). Palabras citadas de `voz.json`. "Golpe" = `golpes.tsv` (subida en LU). Tamaño rel. = % de la altura del cuadro.

## Estilo de subtítulos (descrito una vez)
- Fuente sans-serif geométrica tipo Inter/Montserrat (semibold/bold), blanco, contorno negro fino + sombra suave; posición abajo-centro (≈ 88–92 % de la altura), alto de letra ≈ 3–4 % del cuadro. Bloques de 2–4 palabras (una frase corta por bloque), sin animación visible a 1 fps; sin resaltar palabras sueltas. Texto en minúsculas salvo nombres propios; autocensura con asteriscos ("p**a madre", "sa**e", "s***").
- Cambia a **amarillo** cuando habla otra voz distinta de la del narrador: clip del chico (1:05–1:10 "he visto a mi abuelita"), Jonathan en persona (3:25–3:26 "claro es rico / pero te espina"; 3:32 "ya empezó a llover"), la clienta (10:00–10:11, 10:36–10:43, 10:52), Jonathan por teléfono (14:52–16:13), taquerías (19:02–20:18). Estas líneas amarillas llevan encima una etiqueta blanca pequeña en MAYÚSCULAS con el nombre del hablante (ver tabla). También amarillo puntual: "me hundí loco" (5:00), "si y dónde vas a dormir eh" (5:36), "carnal güey" (9:34), "20 pesos?" (12:55), "¿diez?" (11:49), "qpd wey" (14:52).
- Acotaciones entre asteriscos/paréntesis en amarillo: "*inaudible*" (19:03–19:05), "*cuelga*" (20:06.5), "*no contesta*" (20:16), "(despertándose)" (15:02).
- Desaparecen: 0:00–0:00.2 (aún no), 23:15–23:59 (montaje letterbox sin subtítulos), 24:00–24:03.5, y **25:00–25:24 (cierre sin subtítulos)**; vuelven 24:04. Tamaño igual en todo el video; no hay cambio de fuente.
- Sin subtítulo mientras hay "REGLAS" (12.25–16.3): el texto de reglas ocupa el centro; ver abajo.

## Tabla de apariciones
| entra | sale | dur | qué es | texto literal | posición | tamaño rel. | tipografía/rasgos | color | contorno/sombra | animación entrada/salida | sincronía |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0:00.50 | 0:02.00 | 1,5 | ★ Gráfico gancho "$$$$" 3D + nopal 3D + lluvia de billetes | "$$$$" (símbolos $) | centro, ocupa casi todo | 60–70 % altura | $ 3D extruido, bordes redondeados, brillo neón | verde lima brillante | glow verde, borde oscuro | $ pequeño entra 0:00.50 (con silueta de él detrás), crece a 4 $ en 0:00.75–1.00; nopal 3D entra 1.00 y se desplaza; corte seco a tienda | palabras "voy a"@0.72–1.06; "vender"@1.16, "nopales"@1.42 (nopal 3D visible desde 1.00); golpe 0.4 (+110,6 LU, arranque del audio) |
| 0:02.00 | 0:03.70 | 1,7 | Tienda Apple en B/N con iPhone en pedestal jónico (CGI) + billetes verdes | — (carteles pequeños de tienda) | pantalla completa | 100 % | B/N alto contraste, aberración cromática (glitch) en bordes | gris/blanco; billetes verde neón 2.7–3.35 | glow blanco en pedestal | entra con glitch cromático (2.0); iPhone rota 2.0–2.7; lluvia de billetes 2.7–3.35; corte seco a 3.7 | "hasta"@1.96, "comprarme"@2.36, "iPhone"@3.30; corte en 3.70 coincide con "Empezando"@3.60 |
| 0:04.50 | 0:05.90 | 1,4 | Efecto glow/rayos X sobre mochila (transparente con vetas rojas) | — | derecha de la persona | 35 % altura | brillo blanco interior | rosa/rojo + blanco | halo | aparece en 4.50 (mochila translúcida), se solidifica 6.0 | "mochila"@4.86 |
| 0:05.25 | 0:05.90 | 0,65 | Destello en el cuchillo | — | izquierda | 15 % | estela blanca | blanco | halo | pulso | "cuchillo"@5.66 |
| 0:06.00 | 0:08.30 | 2,3 | Zoom digital progresivo (no gráfico, efecto) | — | cuadro | 100→130 % | — | — | — | crece hasta whip a 8.4 | "para cortar"@6.0–"nopalitos"; corte 8.4 con "Ah,"@7.92/"también"@8.72 |
| 0:08.70 | 0:12.25 | 3,5 | ★ Hotbar estilo videojuego (inventario) de 4 casillas | iconos: mochila, cuchillo, manta roja, nopal | abajo-centro (≈ 78–88 % de altura) | 12 % altura, 30 % ancho | marco gris-verde pixelado tipo Minecraft, iconos 2D | gris/verde; manta roja, nopal verde | borde claro | sube desde el borde inferior; casilla 1 (mochila) 8.75, cuchillo 9.0–9.25 (destello blanco), manta 9.5 (resplandor rojo), nopal 9.75 (resplandor verde); sale deslizando hacia abajo 12.0–12.5 | mochila@8.75≈"también"@8.72; cuchillo@9.0≈"cobija"@9.00; manta@9.5≈"Ray"@9.58; nopal@9.75≈"McQueen"@9.76; sin golpe |
| 0:12.00 | 0:12.25 | 0,25 | Transición pixelada/mosaico a plato de reglas | — | cuadro | 100 % | bloques desenfocados | — | — | mosaico vertical a 12.0, fondo se oscurece y desenfoca | golpe 12.0 (+8,0 LU); "Todo el dinero"@11.96 |
| 0:12.25 | 0:16.40 | 4,15 | ★ Título "REGLAS" | REGLAS | arriba-centro (≈ 6–10 %) | 9 % altura | sans extra-bold condensada, mayúsculas, inclinación leve | amarillo neón | glow amarillo exterior + contorno oscuro | pop con letras recortadas "REG" (12.25), completo 12.5; sale con el corte a 16.45 | "dinero"@12.36 (no cita las reglas, son texto aparte) |
| 0:13.00 | 0:16.40 | 3,4 | Regla 1 | "1.- Empiezo con $0" | centro (≈ 25–27 %) | 4,5 % | sans bold blanca, sin cursiva | blanco | contorno negro grueso + sombra | escritura por letras con desenfoque, 13.0 → completo 13.5 | "comer,"@13.32 (≈) |
| 0:13.90 | 0:16.40 | 2,5 | Regla 2 | "2.- Solo puedo ganar dinero vendiendo nopales" (2 líneas) | centro | 4,5 % | idem | blanco | idem | idem, completo 14.5 | "dormir"@14.12 |
| 0:14.80 | 0:16.40 | 1,6 | Regla 3 | "3.- tengo 5 dias para completar el reto" (2 líneas) | centro | 4,5 % | idem (sin tilde en "dias") | blanco | idem | idem, completo 15.5 | "sacar"@15.18 |
| 0:19.40 | 0:20.60 | 1,2 | Distorsión twirl (torsión de imagen) | — | cabeza/cuadro | 100 % | efecto de remolino | — | — | entra/sale en 1,2 s sobre la cabeza | "Y no está tan chido": "no"@19.92 |
| 0:25.60 | 0:29.20 | 3,6 | Look B/N + glitch cromático + viñeta | — | cuadro | 100 % | B/N alto contraste, aberración cromática | gris | — | corte con glitch; fin con flash blanco 29.23 | "¡Madre"@26.26, "un grillo"; golpe 24.4 (+8,9) no coincide |
| 0:29.23 | 0:29.60 | 0,4 | Flash blanco de transición | — | cuadro | 100 % | sobreexposición | blanco | — | flash a 29.23 y vuelve | "¿Está listo,"@28.52; golpe 29.7 (+8,1) |
| 0:35.90 | 0:36.40 | 0,5 | Brillo/selección verde sobre nopal | — | nopal | 15 % | resplandor | verde | halo | pulso | "máquina"? [no verificado palabra] |
| 0:43.10 | 0:43.90 | 0,8 | Filtro de color rojo/amarillo saturado | — | cuadro | 100 % | grading | rojo/amarillo | — | seco | golpe 43.3 (+14,9) |
| 0:44.70 | 0:46.70 | 2,0 | Marco de cámara retro (borde negro grueso) con sobresaturación rosa | — | cuadro 85 % centrado | 85 % | borde negro tipo película/visor | rosa | — | seco | golpe 44.8 (+10,3) |
| 0:49.65 | 0:55.00 | 5,3 | ★ HUD XP "X0" (1/5) — primera aparición | "X0 · $0.0 · 1/5" (el sheet lee "X1" parcial; la segunda línea muestra dinero y día) | arriba-izquierda | 8 % ancho | cápsula verde oscuro con icono nopal circular, "X#" bold blanco | verde oscuro / verde claro / blanco | contorno claro | pop con escala (49.65–49.90) | "muy"@50.06 (≈0.4 s después); sin golpe |
| 1:00.0 | 1:03.0 | 3 | Fundido a negro | — | cuadro | 100 % | — | negro | — | cae a negro ≈1:00.5–1:01.3, negro hasta ≈1:03 | "es posible"@?; silencio no listado; [INDIRECTO] |
| 1:05.0 | 1:10.5 | 5 | Subtítulo amarillo (voz del chico) | "he visto a mi abuelita" … "oye oye si le sabes" | abajo-centro | 3 % | igual al estilo | amarillo | igual | — | clip insertado de otra persona |
| 1:24.40 | 1:25.30 | 0,9 | B/N + glitch sobre mismo plano (FP) | — | cuadro | 100 % | — | gris | — | corte a B/N y regreso | "se que ahí"; golpe no |
| 1:37.0 | 1:49.9 | 12,9 | HUD multiplicador (ciclo X2 → X10 → X2) | "X2", "X10" | arriba-izquierda | 8 % | misma cápsula | verde | — | cambia de X2 (1:37–1:41) a X10 (≈1:42–1:46) y vuelve a X2 (1:46–1:49) | "con diez"@1:42.0 ("10"@102.34): X10 cae con la palabra; sale a 1:49.9 con el corte |
| 2:37.20 | 2:38.60 | 1,4 | ★ Rótulo de persona (@usuario con verificado) | "JESXR_" + check azul de verificado | derecha-centro (≈ 55 % altura, junto al hombro) | 3 % altura | sans bold blanca en barra gris translúcida | blanco / azul | sombra | aparece en el corte 2:37.22 (T49), estable | "mi amigo"@157.98; corte T49 157.22 |
| 2:39.0 | 2:47.9 | 8,9 | HUD pequeño | "X? · $0.0 · 1/5" | arriba-izquierda | 5 % | idem | verde | — | sin animación visible | "banca"… |
| 3:06.0 | 3:10.5 | 4,5 | B/N sobre escena de Jonathan | — | cuadro | 100 % | B/N | gris | — | sin corte duro de entrada (3:06) | "se rió la señora" |
| 4:37.90 | 4:40.70 | 2,8 | ★ Rótulo de ubicación "Los Arcos Querétaro, Qro" | "Los Arcos Querétaro, Qro" (con pin 📍 morado) | arriba-derecha (≈ 5 % desde arriba, 80 % desde izquierda) | 4 % altura, 22 % ancho | tarjeta blanca con esquinas redondeadas, texto negro sans, icono pin | blanco/negro/morado | sombra suave | cae rotando desde arriba-derecha (277.9–278.1), estable ≥ 2 s, sale ≈4:40.7 | "Aquí"@277.74 "ya estamos"@278.22 (≈0,15 s después de "Aquí"); sin golpe |
| 4:51.9 | 6:09.0 | 77 | HUD de día/dinero | "$ 0.0 · 1/5" | arriba-izquierda | 4 % | cápsula pequeña | verde | — | — | durante toda la caminata nocturna |
| 7:37.10 | 7:39.60 | 2,5 | ★ Rótulo "DÍA 1 → DÍA 2" | "DIA 1" (457.15–458.0) luego "DIA 2" (458.05–459.5) | arriba-centro, sobre la pared (≈ 8–35 % altura) | 25 % altura (número), "DIA" 4 % | sans bold condensada, "DIA" pequeño arriba, número grande; parece detrás de la banca | gris medio (~50 % opacidad) | ninguno / sombra mínima | aparece con fundido+subida 457.15 (0:00.65 en extra); número rueda (flip vertical) de 1 a 2 en 458.05–458.25; sale por fundido antes de 7:40 | golpe 457.1 (+19,5 LU) coincide; voz "Buenos"@458.70 |
| 7:45.40 | 7:46.37 | 1,0 | ★ Inserto iPhone + billetes (gancho reutilizado) | — | pantalla completa | 100 % | CGI tienda con billetes verdes | verde/gris | glow | corte de entrada con flash (465.4), seco a 466.37 | "iPhone"@465.86 |
| 7:46.37 | 7:49.0 | ≈2,6 | ★ "UNICAMENTE" → "VENDIENDO" | "UNICAMENTE" (466.40) luego "VENDIENDO" (≈467.0) | izquierda-arriba (≈ 30 % altura, 8 % desde izq.) | 4 % → 6 % | sans bold; "VENDIENDO" más grande | blanco / amarillo | contorno + sombra | aparece con el corte T113 (466.37); "VENDIENDO" cambia a amarillo y más grande | "Únicamente"@466.10, "vendiendo"@466.98 (palabra a palabra); sin golpe |
| 7:56.64 | 7:57.40 | 0,8 | Flash naranja/blanco de transición | — | cuadro | 100 % | light leak | naranja/blanco | — | entra 476.64 (0,5 s) + flash 477.11 | "cómoda"@476.20; golpe no |
| 8:17.0 | 8:18.5 | 1,5 | Distorsión twirl sobre la cara | — | cara | 60 % | torsión | — | — | en/out 1 s | "las albañiles" |
| 8:51.0 | 12:10.5 | 199 | HUD de dinero/día (2/5) con multiplicador | "X5 → X9 → X0; $ 0.0 → 30 → 20; 2/5" | arriba-izquierda (8:51–10:12), arriba-derecha y grande (10:15.8–12:10) | 5 %→9 % | cápsula verde con icono nopal | verde | — | pasa a arriba-derecha y más grande en 10:15.8 | X9 a 10:15.8 |
| 9:34.0 | 9:36.4 | 2,4 | B/N sobre selfie (FP v2) con subtítulo amarillo "carnal güey" | "carnal guey" | cuadro | 100 % | B/N | gris | — | seco | — |
| 10:00.5 | 10:11.0 | 10 | Etiquetas de personaje "CLIENTA" | "CLIENTA" | encima del subtítulo, abajo-centro (≈ 83 %) | 1,6 % | sans bold blanca, mayúsculas, pequeña | blanco | contorno/sombra | aparece con cada línea de la clienta | líneas "a 10 pesos el kilo?", "no pues me das todos" |
| 10:36.0 | 10:43.0 | 7 | Etiqueta "CLIENTA" | "CLIENTA" | idem | idem | idem | blanco | idem | idem | "cuánto?, cuánto?"; "30 por todo?" |
| 10:48.70 | 10:49.50 | 0,8 | ★ "+$30" y cambio de HUD | "+$30" (verde) y HUD "X0 · 30 · 2/5" | texto bajo HUD, arriba-derecha | 2 % | pequeño verde con borde oscuro, sube y se desvanece | verde | contorno | HUD cambia X9→X0 a 648.55; flash blanco 648.70; "+$30" sube desde HUD hasta 649.3 | "perfecto"@649.32; "30,"@648.30; golpe 648.9 (+11,2) |
| 11:52.05 | 11:52.90 | 0,85 | ★ "-$10" | "-$10" | centro-abajo (bajo el mentón, ≈ 55 %) | 4 % | sans bold, bordes redondeados | rosa/blanco | contorno negro grueso | pop pequeño→grande 712.05–712.2, estable ≈0.6 s, se encoge y sale 712.8 | golpe 712.3 (+11,7 LU) coincide; "diez"/ "¿diez?" ya dicho a 11:49 |
| 12:10.5 | 12:10.6 | – | HUD desaparece | — | — | — | — | — | — | (queda X0 hasta 12:10) | — |
| 13:40.55 | 13:42.5 | 2 | Flash blanco de linterna | — | cuadro | 100 % | sobreexposición | blanco/rosa | — | entra con corte, decae | "justo esto"@? ; golpe no |
| 14:52.5 | 16:13.5 | 81 | Etiqueta "JONATHAN" sobre subt. amarillo | "JONATHAN" | encima del subtítulo (≈ 83 %) | 1,6 % | sans bold blanca mayúsculas pequeña | blanco | contorno | aparece con cada turno de Jonathan (14:52.5–15:00; 15:03.5–15:05; 15:34–16:13) | — |
| 16:13.5 | 16:17.0 | 3,5 | Negro (fundido) | — | cuadro | 100 % | — | negro | — | corte a negro | silencio [INDIRECTO] |
| 16:38.2 | 16:40.2 | 2,0 | ★ Rótulo "DÍA 2 → DÍA 3" | "DIA 2" luego "DIA 3" | arriba-centro (≈ 8–30 %) | 20 % | idem DÍA 1/2 | gris | — | entra con el corte T227 (998.2); número cambia ≈999.0 | — |
| 19:02.5 | 19:05 / 19:14.5–19:17 | – | Etiqueta "TAQUERIA 1" | "TAQUERIA 1" | encima del subtítulo amarillo | 1,6 % | idem | blanco | idem | por turno | "hola muy buenas tardes" |
| 19:53.0 | 20:18.5 | 25 | Etiquetas "TAQUERIA 2 … 8" | "TAQUERIA 2/3/4/5/6/7/8" | idem | idem | idem | blanco | idem | cambia por jump-cut (20:07.6 T3, 20:10 T4, 20:13.7 T5, 20:16 T6, 20:17 T7, 20:18 T8) | "buzón de voz", "no está disponible" |
| 20:19.6 | 20:22.9 | 3,3 | Recap B/N de llamadas con etiquetas | "TAQUERIA 2/4/5" | idem | idem | B/N + viñeta | gris | — | 3 planos rápidos en B/N | — |
| 20:30.0 | 20:31.6 | 1,6 | Stock aéreo CDMX (inserto) | — | pantalla completa | 100 % | tilt-shift con aberración | cálido | — | seco | "Ciudad de México"@? |
| 21:11.84 | 21:15.7 | ★ 3,9 | Mapa Querétaro→CDMX con sticker de cara y ruta roja | — (rótulos de mapa reales; subt. "para viajar a la ciudad de México") | pantalla completa; sticker sigue la ruta | sticker 15 % altura | mapa estilo Google, sticker con recorte de su cara (borde blanco fino) | verde claro/blanco; ruta roja punteada | sombra suave | corte seco a 1271.84; sticker pop (zoom) 0:00.4 → baja a tamaño 10 %; ruta punteada se dibuja con el recorrido hasta CDMX (≈ 1275) | "viajar"@1272.04 "a la Ciudad"@1272.66; sin golpe |
| 22:27.0 | 22:32.0 | 5 | B/N + viñeta y grano (clip durmiendo / paraguas) | — | cuadro | 100 % | B/N | gris | — | seco | "no tenía dónde"; "horas había fracasado" |
| 22:32.0 | 22:33.0 | 1 | Negro | — | — | — | — | negro | — | — | — |
| 22:33.0 | 23:15.0 | 42 | Grano/viñeta cálida + aberración en parque infantil | — | cuadro | 100 % | grading naranja con viñeta | naranja | — | estático (sin animación) | voz en off sobre fijo |
| 23:15.0 | 23:59.0 | 44 | Letterbox 2,35:1 (barras negras arriba y abajo) | — | arriba/abajo ≈ 11 % cada una | 22 % total | barras negras sólidas | negro | — | entran en seco 23:15 | montaje sin subt.; muy poca voz [INDIRECTO] |
| 23:44.5 | 23:48.0 | 3,5 | Negro dentro del letterbox | — | — | — | — | negro | — | fundido | silencio [INDIRECTO] |
| 23:52.5 | 23:57.0 | 4,5 | Negro | — | — | — | — | negro | — | fundido | silencio; golpe 24:00? |
| 24:07.0 | 24:12.0 | 5 | B/N sobre plano fijo en callejón | — | cuadro | 100 % | B/N | gris | — | seco a las 24:06.95 y vuelve 24:11.68 | "no hay"; persona pasa por delante 24:10 (oclusión, no corte) |
| 24:37.10 | 24:42.60 | 5,5 | ★ Captura de pantalla "Transferencia exitosa $3,000.00" | "Transferencia exitosa" "$3,000.00" "Monto transferido" "Origen / Destino José Daniel / Concepto: nopales" (texto legible parcial) | centro-derecha (≈ 40 % ancho, 60 % altura) | 55 % altura | tarjeta de app bancaria (fondo blanco, check verde en círculo, serif azul oscuro) | blanco/verde/azul | sombra suave | entra desde arriba con blur y giro 1477.0–1477.3 ("lanzada" hacia el centro), estable, sale borroso ≈1482.5; cuts: sale con el corte T? 1482.65 | "y hablamos"@1477.26 ("$3000" dicho "3000 pesos"@? ≈1478.6); sin golpe |
| 24:43–24:47 | | | Capturas POV (no gráficos; manos y celular reales) | — | — | — | — | — | — | — | — |
| 25:00.0 | 25:24.0 | 24 | Sin subtítulos ni gráficos; fin en plano fijo; sin tarjeta final/suscripción visible | — | — | — | — | — | — | — | — |

Gráficos que NO aparecen en este video (verificado en las hojas): contadores animados de dinero flotante propios, flechas/círculos de resalte, marco "REC", pixelado/censura de rostro, stickers/emojis 3D (salvo el sticker de cara en el mapa), tarjeta de suscripción/CTA, mapas aparte del 21:11.

## Notas de precisión
- Gancho (0–30 s) ±0,25 s (a 4 fps). Resto ±1 s. ★: ±0,1 s (fotogramas extra: `extra/g_456.5.jpg` DÍA, `g_464.8.jpg` UNICAMENTE/inserto, `g_1271.5.jpg` mapa, `g_1476.2.jpg` captura, `g_276.8.jpg` ubicación, `g_648.5.jpg` +$30, `g_711.2.jpg` −$10, `g_49.0.jpg` HUD, `g_156.5.jpg` JESXR). Los ★ del gancho (hotbar, REGLAS, $$$$) quedan a ±0,25 s (no se extrajeron fotogramas extra: el gancho ya está a 4 fps).
- Las celdas con "?" o "[no verificado]" no se pudieron cruzar con una palabra exacta.

## roto

# roto.md — Rotoscopía, máscaras y recortes · 05_G0MCyR536E4

Resultado honesto: con 1 fotograma/s y 4 fps en el gancho **no hay ningún caso claro de persona recortada delante de texto gigante, pantalla dividida, sticker con contorno blanco de objeto ni congelado con recorte**. Lo que sí se ve son gráficos encima de la imagen, efectos de color/distorsión y un recorte de cara (sticker) en el mapa. `[NO REVISADO: detalle de bordes < 1 s]`.

| entra | sale | dur | qué se recorta | delante | detrás | cómo entra/sale | observado vs inferido |
|---|---|---|---|---|---|---|---|
| 0:00.50 | 0:02.00 | 1,5 s | silueta de él (tronco oscuro) con círculo de billetes y "$$$$" | "$" 3D + billetes brillantes + nopal 3D | silueta de él / cerro en 0.5; luego fondo verde-oscuro | el "$" pequeño y el círculo de billetes cubren su torso (0.5); a 0.75 la imagen ya es gráfica | OBSERVADO: la figura oscura queda detrás de los $ (capa de gráfico encima). INFERIDO: no hay matte de persona, solo gráfico opaco/aditivo encima. |
| 0:04.50 | 0:05.90 | 1,4 s | mochila (objeto) con brillo/transparencia | mochila con vetas rojas y glow | su torso/fondo del cerro visibles a través | fundido de la mochila normal a "transparente" y de vuelta | OBSERVADO: la mochila se ve translúcida con trazos blancos/rojos. INFERIDO: máscara + seguimiento del objeto con efecto de brillo/inversión; sin evidencia de rotoscopía fina. |
| 0:05.25 | 0:05.90 | 0,65 s | cuchillo con estela | cuchillo + halo | mano/torso | pulso de brillo | OBSERVADO: halo blanco alrededor. INFERIDO: máscara sencilla/track de mano. |
| 0:08.70 | 0:12.25 | 3,5 s | — (hotbar encima de él) | hotbar de 4 casillas | él (PM) | sube desde abajo, baja al salir | OBSERVADO: el hotbar tapa la parte baja del pecho/manos; no se corta nada de él. INFERIDO: simple superposición, sin máscara. |
| 0:12.25 | 0:16.40 | 4,2 s | fondo desenfocado y oscurecido | "REGLAS" + 3 líneas | escena de él sentado cortando nopal, desenfocada + viñeta oscura | pasa por mosaico pixelado a 0:12.0 | OBSERVADO: toda la imagen detrás del texto está desenfocada y oscurecida (también la persona, que está pequeña a la izquierda); NO hay persona nítida delante del texto. INFERIDO: desenfoque + oscurecimiento global (capa de ajuste), no desenfoque selectivo. |
| 0:19.40 | 0:20.60 | 1,2 s | cabeza y fondo torcidos | — | — | entra/sale en ~0,3 s | OBSERVADO: la cara y el pasto giran en remolino (twirl). INFERIDO: efecto de distorsión (twirl/warp) con centro en la cabeza; sin máscara de persona visible. |
| 0:25.60 | 0:29.20 | 3,6 s | bordes del cuadro desenfocados | centro nítido (él de espaldas) | bordes borrosos + aberración cromática + B/N | seco | OBSERVADO: bordes difuminados y centro nítido (efecto tilt-shift/lens blur). INFERIDO: máscara radial/elíptica con desenfoque y viñeta; no recorte de persona. |
| 0:35.90 | 0:36.40 | 0,5 s | nopal (objeto) | brillo verde | pasto | pulso | OBSERVADO: nopal con halo verde. INFERIDO: máscara sobre el nopal (selección tipo videojuego), seguimiento estático. |
| 0:44.70 | 0:46.70 | 2,0 s | clip reducido al 85 % con marco negro | clip en marco retro | negro | seco | OBSERVADO: el plano ocupa un recuadro con borde negro grueso. INFERIDO: escala del clip + marco/overlay; sin máscara de persona. |
| 1:07.0 | 1:10.5 | ≈3 s | ninguna | — | — | — | OBSERVADO: clip de otra persona a pantalla completa; sin recortes. |
| 7:37.15 | 7:39.60 | 2,5 s | DÍA 1/2 sobre la pared | número gris "DIA 1/2" | pared, banca delante | fundido + flip | OBSERVADO: el rótulo está sobre la pared por encima de la banca, sin solapar a la persona dormida. INFERIDO: posible capa "detrás" de la banca; NO se aprecia oclusión del objeto sobre el texto → [no determinable]. |
| 20:19.6 | 20:22.9 | 3,3 s | bordes desenfocados | centro nítido | B/N + viñeta | seco | OBSERVADO: viñeta y desenfoque de bordes en recap B/N (igual al estilo de 0:25.6). INFERIDO: mismo preset de efecto. |
| 21:11.84 | 21:15.7 | 3,9 s | **cara de él recortada (sticker)** | sticker de cara con borde suave (blanco muy fino) | mapa Querétaro→CDMX | pop de zoom (1272.0–1272.2), baja de tamaño y se desplaza por la ruta; ruta roja punteada se dibuja detrás | OBSERVADO: cabeza recortada sin cuerpo, con pelo y piel, borde limpio. INFERIDO: recorte de un fotograma de selfie (auto-máscara/rotoscopía de cabeza), animado con keyframes de posición/escala. Único recorte tipo "sticker" del video. |
| 22:27 | 22:31 | ≈4 s | bordes desenfocados | centro nítido | B/N | seco | OBSERVADO: clip en B/N con viñeta (reuso) → mismo efecto de 0:25.6. |
| 22:33.0 | 23:15.0 | 42 s | viñeta cálida | — | parque infantil | estático | OBSERVADO: viñeta + grano + aberración cromática en bordes; él sentado lejos (PG). INFERIDO: preset de gradación con viñeta. |
| 24:10 | 24:11.5 | 1,5 s | transeúnte que pasa por delante de la cámara | persona de negro (primer plano) | él sentado en el callejón | — | OBSERVADO: oclusión natural, no es máscara. |
| 24:37.10 | 24:42.60 | 5,5 s | captura bancaria sobre su cuerpo | tarjeta de app (fondo blanco) | él y mesa | cae desde arriba con blur/giro (1477.0–1477.3); sale borrosa ≈1482.5 | OBSERVADO: la tarjeta tapa parte de su torso; las manos pasan al lado. INFERIDO: capa encima sin máscara; [no determinable] si su mano pasa por delante (24:38.4 y 24:41). |

Congelados con recorte: ninguno visto. Pantallas divididas: ninguna. Círculos/viñetas que encierran un objeto: solo viñetas globales (REGLAS 0:12–0:16, B/N 0:25–0:29, 20:19–20:22, 22:33–23:15).

## sonido

# sonido.md — Registro de audio · 05_G0MCyR536E4

Sin escuchar el audio, toda la evidencia es indirecta: `[INDIRECTO]` = inferido de nivel/espectro; `[TEXTO]` = viene de la transcripción Whisper. No se inventan nombres de pistas.

## Sonoridad (`loudness_resumen.txt`)
- Integrado **−12,8 LUFS** (alto; típico de YouTube con música/compresión), LRA **10,2 LU**, pico **+1,1 dBFS** (por encima de 0 dBFS: posible recorte/clipping en algún golpe de audio).
- Mediana de nivel momentáneo por minuto (LUFS): m0 −10,9 · m1 −13,3 · m2 −12,7 · m3 −14,0 · m4 −12,4 · m5 −17,2 · m6 −18,8 · m7 −18,9 · m8 −14,0 · m9 −12,6 · m10 −16,9 · m11 −17,3 · m12 −14,8 · m13 −15,6 · m14 −14,8 · m15 −19,4 · m16 −16,7 · m17 −16,5 · m18 −17,5 · m19 −15,1 · m20 −16,6 · m21 −13,7 · m22 −13,5 · m23 −12,2 · m24 −17,1 · m25 −20,7. El primer minuto es el más fuerte (−10,9; p90 −7,9). Las escenas nocturnas bajo la lluvia (5:00–8:00) y la llamada con Jonathan (14:49–16:14, −19,4) son las más bajas.
- Habla (Whisper, 448 segmentos): ≈ 84 % del tiempo con voz [TEXTO]. Tramos largos sin voz (>3 s): 0:42–0:50, 4:08–4:11, 5:57–6:02, **7:28–7:39** (banca/DÍA), 8:10–8:13, 8:21–8:25, 11:28–11:34, 11:48–11:54, 12:10–12:19, 12:39–12:43, 13:25–13:28, 15:01–15:06, 20:14–20:19, 20:34–20:38, 20:57–21:03, 22:17–22:22, **23:35–23:59 (24 s)**, **24:51–25:03 (12 s)**. `[TEXTO]`
- Whisper **no transcribe "(música)"** ni marcas de ambiente; solo "¡Oh, s***!" (≈0:26) y "¡Madre, un grillo!" [TEXTO]. No hay evidencia textual de música.
- Espectrogramas (`espectro_00..05.png`): energía grave continua y alta (20–300 Hz) casi todo el video, más pronunciada en 3:42–4:12 (franja plana), 5:20–6:00 y 23:15–23:52; bandas armónicas regulares en 2–4 kHz en 4:04–4:12, ~23:26–23:52 y en el último bloque. `[INDIRECTO]` compatible con una cama musical/ambiente, pero **no se puede confirmar música** ni su género.

## Eventos
| TC | tipo | evidencia | qué pasa en imagen / diálogo |
|---|---|---|---|
| 0:00.4 | golpe/arranque | `golpes.tsv` 0,4 s, +110,6 LU, −10,1 LUFS (salida del silencio digital) | selfie PPP "En este video voy a…"; audio inicia fuerte [INDIRECTO] |
| 0:00.5–2.0 | impacto/whoosh probable | pico de nivel −10 LUFS (m0); no hay golpe separado | entrada del gráfico "$$$$" con billetes [INDIRECTO] |
| 0:12.0 | golpe | +8,0 LU, −13,2 | transición pixelada a "REGLAS"; voz "Todo el dinero"@11.96 |
| 0:29.7 | golpe | +8,1 LU, −6,6 LUFS (muy fuerte) | flash blanco 29.23 + corte a PG [INDIRECTO] |
| 0:37.2 / 0:39.6 / 0:43.3 / 0:44.8 | golpes | +16,2 / +10,7 / +14,9 / +10,3 LU | cortes de jump-cut al cortar el nopal; 43.3 coincide con filtro rojo 43.11 |
| 0:47.0 | golpe | +29,2 LU | corte a PP riendo (T21 46.78) — posible risa [INDIRECTO] |
| 0:51.6 | golpe | +17,5 LU | corte T22 (HUD ya visible) |
| 1:01.3–1:03 | negro con audio continuo | pantalla negra; no aparece en `silencios.txt` (≥0,25 s) | fundido a negro con voz o ambiente continuo; [INDIRECTO] |
| 1:17.1 | golpe | +8,5 LU | corte T30→T31 |
| 1:29.1 | golpe | +15,0 LU | corte en cortes de nopal |
| 2:08.0 / 2:13.0 | golpes | +13,5 / +10,3 LU | cambios de plano en el cerro |
| 2:57–3:03 | reacción | picos y voz cerca de −10 LUFS (golpes 3:06.9 +9,1, 3:24.9) | come Doritos, hace caras; "gracias jonathan" [TEXTO] |
| 4:04.6 | golpe | +9,2 LU, −9,7 LUFS | pasa persona de rosa, baile |
| **4:33.96–4:34.93** | **silencio** | `silencios.txt` 0,98 s; `loudness` <−50 LUFS 274,4–275,0 | pantalla negra 4:33–4:34.5 entre la mochila y la caminata nocturna |
| 4:35.1 | **golpe/entrada** | +107,5 LU, −14,9 LUFS (sale del silencio) | corte a POV caminando de noche ("y panas después") |
| 4:57–4:59 | whoosh probable | subidas moderadas (golpes 5:01.4 +12,8); imagen en whip/desenfoque | POV al suelo/charco, "no no no" [INDIRECTO] |
| 5:16.8 | golpe | +14,7 LU | corte en caminata, "nopalitos caballero" |
| 5:57–6:00 | silencio parcial | hueco de voz 5:57.5–6:01.8 [TEXTO]; nivel bajo m5–m6 | muro de piedra oscuro, "pues no" [INDIRECTO] |
| **6:11.91–6:12.76** | **silencio** | `silencios.txt` 0,85 s | negro 6:09.5–6:12.7 antes del mirador de Los Arcos |
| 6:12.9 | **golpe** | +38,2 LU, −20,3 LUFS | corte a PG del mirador |
| 7:31–7:39 | silencio de voz / ambiente | hueco Whisper 7:28–7:38.7; nivel bajo (m7 −18,9) | él duerme en la banca; DÍA 1→2 a 7:37 [TEXTO][INDIRECTO] |
| 7:37.1 | golpe | +19,5 LU (golpes 457.1) | aparece "DIA 1" |
| 7:45.4–7:46.4 | whoosh/impacto probable | sin golpe listado en `golpes.tsv` (el candidato 464,80 es cambio de imagen, no de audio) | inserto iPhone + "UNICAMENTE" [INDIRECTO] |
| 7:56.6–7:57.4 | whoosh/flash | candidatos 477.18/477.34 | flash naranja entre banca y parque [INDIRECTO] |
| 8:36.6 / 8:37.2 | whoosh | candidatos de movimiento | whips en mercado [INDIRECTO] |
| 9:20–9:33 | ambiente | picos de golpes 9:09–10:20 (18+17 golpes/min, los máximos del video) | selfie en el mercado: ruido de calle y voz alta [INDIRECTO] |
| 10:48.9 | golpe | +11,2 LU | "+$30" y cambio X9→X0; "30 perfecto"@648.3 |
| 10:53–10:57 | risa | audio muy cercano a −9 LUFS (golpe 10:52.x) y imagen de risa | él ríe tras vender [INDIRECTO] |
| 11:52.3 | golpe | +11,7 LU | "-$10" en pantalla |
| 12:33–12:48 | whoosh/ambiente | cambios de plano por whip (candidatos 12:35–12:44) | hyperlapse de luces ciudad [INDIRECTO] |
| 13:40.6 | golpe | 819.7 +23,6 LU, silencio 13:39.98–13:40.25 (0,26 s) | flash blanco de linterna |
| 14:49–16:14 | **voz directa + teléfono** | nivel bajo −19,4 (m15); voz amarilla "JONATHAN" ... | llamada telefónica; el audio de Jonathan es de teléfono [TEXTO] |
| 15:24.3–15:24.9 | silencio corto | 0,54 s | pausa en la llamada ("porque…") |
| **16:15.0–16:17.0** | **silencio** | `silencios.txt` 975,04–977,00 (1,96 s) y `loudness` <−50 | pantalla negra entre llamada y banca (DÍA 2→3) |
| 16:17.1 | **golpe** | +35,3 LU, −20,4 | corte a la banca |
| 16:32.7–16:36.0 | pausas dramáticas | silencios 992,66–993,16 · 993,70–994,26 · 995,66–995,97 (0,5 s c/u) | "descansen" / zoom a manta; golpes 993.2 (+27,1), 994.6 (+34,5), 996.4 (+26,7) |
| 17:57.7–17:58.4 | silencios cortos | 1077,65–1077,92 y 1078,02–1078,40 | él baila en el mercado; golpe 1078.6 (+24,3) |
| 19:02–20:18 | voces de teléfono | subt. amarillos "TAQUERIA n" | llamadas a taquerías (voz directa + audio de teléfono) [TEXTO] |
| 22:20.4–22:22.2 | silencios cortos | 1340,45–1340,79 y 1341,84–1342,17 (0,33 s) | "okay bueno"; golpes 1341.4 (+21,5) y 1342.5 (+23,9) |
| **22:31.8–22:33.0** | **silencio** | 1351,79–1352,34 y 1352,72–1353,04 | negro + corte al parque infantil |
| 22:33.2 | **golpe** | +32,6 LU, −14,0 | arranca el pasaje de voz en off |
| 22:33–23:14 | **voz en off** | PG fijo lejano de él sentado (sin sincronía labial posible); subt. presentes | monólogo "soy demasiado optimista…" [TEXTO] |
| 23:15–23:35 | voz en off sobre montaje | Whisper 1395–1415: "esto apenas empieza… lo vamos a lograr" [TEXTO] | letterbox recap, sin subtítulos |
| 23:35–23:59 | **música/ambiente sin voz** | hueco Whisper 1415,2–1439,4 (24 s); espectro con armónicos regulares ≈ 23:26–23:52 y m23 con p90 −6,4 (el más alto de m23) | montaje + negros 23:44.5–23:48 y 23:52.5–23:57; [INDIRECTO] |
| 24:00–24:03 | voz directa | "Me está lloviendo otra vez" 1439–1442 [TEXTO] | vuelve la voz con ambiente de lluvia |
| 24:36.6–24:37.1 | impacto probable | no hay golpe listado (1476–1477) | entrada de la captura bancaria [INDIRECTO] |
| 24:51–25:03 | sin voz | hueco Whisper 1490,8–1503,0 | ATM / POV celular; posible música/ambiente [INDIRECTO] |
| 25:03–25:14.8 | voz directa | "y por dos mil pesos aquí lo tenemos un iphone 11 … muchas gracias por haber visto el vídeo" [TEXTO] | selfie con el iPhone; despedida sin subtítulos visibles |
| 25:15–25:24 | ambiente | sin voz; nivel −20,7 (m25) | él se aleja caminando; fin |

### Resumen de eventos
- Silencios ≥0,4 s listados: **6 grupos** que coinciden con negro (4:34, 6:12, 16:15, 22:32) y pausas dramáticas (16:33–16:36, 22:20, 17:58). Silencios en `silencios.txt`: 18 entradas (≈13 s en total).
- Golpes en `golpes.tsv`: 243; 47 coinciden con un corte de `tomas_v2` (±0,25 s); los mayores son 0:00.4 (+110,6), 4:35.1 (+107,5), 6:12.9 (+38,2), 16:17.1 (+35,3), 16:34.6 (+34,5), 22:33.2 (+32,6), 7:37.1 (+19,5). Los golpes más fuertes **siempre ocurren al salir de un silencio/negro**, no en el medio de una toma [INDIRECTO].
- Música bajo diálogo (ducking): no se puede medir; el nivel de voz domina en todos los minutos y el 10º–90º percentil por minuto es de unos 10 LU, consistente con voz sin música fuerte salvo en el montaje 23:15–23:52. `[INDIRECTO]`


---
# Video 06_ls0cy2qbKfQ

## resumen_registro

# resumen_registro.md — 06_ls0cy2qbKfQ "Me Infiltré en una Batalla de Aura" (17:40)

- Tomas: 310 en `tomas_v2.csv` (307 duros + 2 graduales + inicio); +6 cortes añadidos [AÑADIDO] → ~316 tomas reales. Falsos positivos confirmados: 0 (revisadas las 11 hojas `tomas_*`).
- Ritmo: mediana de toma 2,25 s; gancho 0–30 s con 19 tomas (36 cortes/min); desarrollo ~15 cortes/min; cierre (últimos 2 min) 61 tomas y 30 cortes/min, por el montaje VHS (15:51–16:50) con cortes de 0,4–2 s.
- Estructura: gancho con texto gigante (DE/INCOGNIITO/CONCURSO/AURA, COMO SERIA?) → captura IG y calendarios → misión/permisos → entrevistas → batalla (Thanos) → reflexión 'recuerdos' → montaje nostálgico VHS → despedida y créditos rebotando.
- Gráficos tabulados: ~38 filas (títulos, stickers de calendario, dinero 3D, HUD VS, lupa, bracket, tarjetas de red social, créditos) más estilo de subtítulos y efectos globales. 4 con precisión ±0,1 s (calendarios, $3,000MXN, HUD VS, OBJETIVO).
- Máscaras/recortes: ~22 filas; recortes con contorno neón + calavera (01:41, 01:49, 05:09, 10:20), texto detrás de multitud en AURA (a verificar), pantallas reducidas, fondo desenfocado detrás de tarjeta vertical.
- Sonido: ~35 eventos; -14,0 LUFS, LRA 11,1 LU, pico +1,1 dBFS; golpes grandes en 00:00.40, 04:45.1, 16:53.8; silencios en 11:13, 12:06.9, 16:51.
- Tramos no revisados: ninguno de hojas (18 `min_*`, 4 `gancho_*`, 11 `tomas_*` vistas); correcciones tras `tomas_001`–`009` aplicadas (1:56–1:58, 10:19.8 whip, 10:27.9 glitch, negro 13:33.8, toma larga 11:09–11:24). Solo 4 gráficos medidos a ±0,1 s; sonido solo por métricas/espectro (no escuchado).
- Dudas: (1) si el texto AURA/COMO va detrás de la multitud (rotoscopía) en 00:03.75–00:05.75; (2) la máscara Thanos en 11:15–11:21 sobre J Daniel parece real/tracking; (3) 01:49–01:52 parece congelado con recorte; (4) sin voz transcrita 15:46–17:04: el montaje VHS probablemente lleva música/efectos; (5) cortes dentro de A-cam largos pueden ser reencuadres de un mismo plano (no se distinguieron FP).
- Archivos: `tomas.md`, `graficos.md`, `roto.md`, `sonido.md`, `resumen_registro.md` en `analisis/06_ls0cy2qbKfQ/`; extras en `evidencia/06_ls0cy2qbKfQ/extra/`.

## tomas

# tomas.md — Video 06_ls0cy2qbKfQ "Me Infiltré en una Batalla de Aura" (17:40, 1059.94 s)

Fuente de cortes: `tomas_v2.csv` (310 filas: 307 duros, 2 graduales, 1 inicio). TC en mm:ss.cc. Los TC de inicio/fin vienen del CSV (precisos); encuadre, movimiento y contenido los anoté mirando las hojas `min_*` (1 fotograma/s) y `gancho_*`, así que en tramos de cortes rápidos son aproximados.

Convención: filas agrupadas = tomas consecutivas con mismo encuadre/rol/contenido y suma < 10 s (rango T indicado; "+n cortes secos internos" = cuántas tomas del CSV caen dentro de la fila). Personaje recurrente: J Daniel, polo verde, depa blanco (A-cámara), con variantes: gafas de sol, lentes, pasamontañas naranja, camisa negra (solo 15:34-15:46). "A-cam" incluye saltos de reencuadre PM/PP (jump cuts de zoom).

| T | inicio | fin | dur s | encuadre | movimiento | corte de entrada | contenido | rol |
|---|---|---|---|---|---|---|---|---|
| T1 | 00:00.00 | 00:01.00 | 1.0 | PPP→PM | zoom digital (zoom-out) | inicio | J Daniel camisa verde, depa blanco; abre con cara muy cerca | A-cam |
| T2 | 00:01.00 | 00:01.87 | 0.9 | PG | mano | glitch | plaza Jardín Guerrero, multitud; rótulo JDANIEL; aberración cromática | B-roll |
| T3 | 00:01.87 | 00:02.80 | 0.9 | PM | fija | seco | camisa negra, máscara de pescado; texto DE / INCOGNIITO | A-cam |
| T4 | 00:02.80 | 00:04.37 | 1.6 | PM | fija | flash blanco | camisa negra fondo blanco; EN UN / CONCURSO; círculo con clip | A-cam |
| T5 | 00:04.37 | 00:05.87 | 1.5 | PG | mano | seco | multitud bailando con AURA 3D; zoom/blur | B-roll |
| T6 | 00:05.87 | 00:07.21 | 1.3 | - | - | seco | pantalla negra 1.3 s | negro |
| T7 | 00:07.21 | 00:08.07 | 0.9 | PP | fija | seco | verde, ladea cabeza: 'para descubrir' | A-cam |
| T8 | 00:08.07 | 00:09.11 | 1.0 | PM | mano | seco | multitud; señor de blanco baila (desenfoque, aberración) | B-roll |
| T9 | 00:09.11 | 00:09.71 | 0.6 | PM | mano | seco | chico encapuchado, manos en la cabeza | B-roll |
| T10 | 00:09.71 | 00:12.08 | 2.4 | PM | mano | seco | chico con hoodie gritando; mano con celular en primer plano | B-roll |
| T11 | 00:12.08 | 00:15.25 | 3.2 | PM | fija | seco | verde, gesticula (arranca con PPP de ojo en zoom-out) | A-cam |
| T12-T16 | 00:15.25 | 00:17.68 | 2.4 | PG | mano | seco (+4 cortes secos internos) | multitud con AURA 3D; luego COMO / SERIA? / COMO / SENTIRIAS? | B-roll |
| T17 | 00:17.68 | 00:21.19 | 3.5 | PG gran angular | mano | seco | batalla nocturna: hombre sin camisa, pistola de agua naranja | B-roll |
| T18 | 00:21.19 | 00:28.33 | 7.1 | PM | fija | seco | verde: 'vamos a descubrirlo… miren yo me enteré' | A-cam |
| T19 | 00:28.33 | 00:36.30 | 8.0 | pantalla | pan/zoom digital | flash blanco | captura Instagram: cartel 'Batalla de Farmear Aura en Querétaro' + comentarios | inserto |
| T20 | 00:36.30 | 00:38.80 | 2.5 | PM lateral | fija | seco | verde, dedo en la boca (shh) 'pero había algo' | A-cam |
| T21 | 00:38.80 | 00:40.40 | 1.6 | PMC | fija | seco | verde, se inclina a la derecha 'y es que decía sábado' | A-cam |
| T22 | 00:40.40 | 00:44.34 | 3.9 | pantalla | zoom digital | whip/desenfoque (gradual) | cartel IG con lupa 3D sobre fecha 'sábado 23 de agosto' | inserto |
| T23 | 00:44.34 | 00:45.15 | 0.8 | PP | fija | seco | verde muy cerca 'no existe' | A-cam |
| T24 | 00:45.15 | 00:55.99 | 10.8 | PM | fija | seco | verde; calendarios 3D DOMINGO 23 / SABADO 22 | A-cam |
| T25-T28 | 00:55.99 | 01:04.26 | 8.3 | PM | mano | seco (+3 cortes secos internos) | vestidor: chicos con máscara Shrek + traje Spiderman | B-roll |
| T29-T32 | 01:04.26 | 01:12.51 | 8.2 | PM | mano | seco (+3 cortes secos internos) | vestidor: chicos con máscara Shrek + traje Spiderman | B-roll |
| T33-T37 | 01:12.51 | 01:20.51 | 8.0 | PM | mano | seco (+4 cortes secos internos) | chico de lentes y camisa blanca 'ciudadano promedio'; $3,000MXN | B-roll |
| T38 | 01:20.51 | 01:22.92 | 2.4 | PM | mano | seco | chico de lentes y camisa blanca 'ciudadano promedio'; $3,000MXN | B-roll |
| T39 | 01:22.92 | 01:27.09 | 4.2 | PM | mano | seco | chico Spiderman con máscara Shrek, gesto | B-roll |
| T40-T41 | 01:27.09 | 01:29.12 | 2.0 | PM | fija | seco (+1 cortes secos internos) | verde 'miren la verdad' | A-cam |
| T42 | 01:29.12 | 01:30.26 | 1.1 | PM | mano | seco | Spiderman + J Daniel vestidor | B-roll |
| T43 | 01:30.26 | 01:32.83 | 2.6 | detalle | mano | seco | celular en mano reproduciendo TikTok de batalla | inserto |
| T44 | 01:32.83 | 01:36.00 | 3.2 | PM | fija | seco | verde 'en ceros… de conocimiento' | A-cam |
| T45 | 01:36.00 | 01:42.94 | 6.9 | PG | fija | seco | Spiderman-Shrek baila en depa vacío; HUD VS marcador; contorno rojo neón | acción |
| T46-T47 | 01:42.94 | 01:52.75 | 9.8 | PG | fija | seco (+1 cortes secos internos) | chico máscara pescado baila; contorno verde neón (1:49-1:52) | acción |
| T48 | 01:52.75 | 01:55.98 | 3.2 | PG | fija | seco | choque de manos (high five) de los dos | acción |
| T49 | 01:55.98 | 01:56.75 | 0.8 | PM | fija | seco | verde con gafas de sol 'pero cuando' | A-cam |
| T50 | 01:56.75 | 01:57.62 | 0.9 | PM | mano | seco | vestidor: Spiderman-Shrek y J Daniel se saludan | B-roll |
| T51 | 01:57.62 | 01:58.65 | 1.0 | PM | mano | seco | hombre sin camisa con máscara oscura gesticula ('finalmente llegó') | B-roll |
| T52 | 01:58.65 | 02:00.15 | 1.5 | PM | mano | seco | J Daniel conduciendo con lentes, Spiderman detrás | B-roll |
| T53 | 02:00.15 | 02:03.89 | 3.7 | PP | fija | seco | verde con gafas de sol | A-cam |
| T54 | 02:03.89 | 02:09.06 | 5.2 | PM | mano | glitch | calle colonial de Querétaro caminando; calendario '22' sup. izq. | B-roll |
| T55 | 02:09.06 | 02:11.06 | 2.0 | PP | fija | seco | verde gafas de sol | A-cam |
| T56 | 02:11.06 | 02:12.13 | 1.1 | PG | tilt-shift | seco | plaza con árboles, efecto miniatura | B-roll |
| T57 | 02:12.13 | 02:13.23 | 1.1 | PP | fija | seco | verde gafas de sol, inclina cabeza | A-cam |
| T58-T60 | 02:13.23 | 02:15.34 | 2.1 | PG | tilt-shift | seco (+2 cortes secos internos) | fuente en la plaza | B-roll |
| T61-T63 | 02:15.34 | 02:25.15 | 9.8 | PP | fija | seco (+2 cortes secos internos) | verde con pasamontañas naranja | A-cam |
| T64-T65 | 02:25.15 | 02:33.55 | 8.4 | PM | mano | seco (+1 cortes secos internos) | conversación con Jonathan (chamarra de cuero) bajo árboles; subtítulos amarillos | acción |
| T66-T69 | 02:33.55 | 02:41.43 | 7.9 | PM | mano | seco (+3 cortes secos internos) | conversación con Jonathan (chamarra de cuero) bajo árboles; subtítulos amarillos | acción |
| T70 | 02:41.43 | 02:50.27 | 8.8 | PM | mano | seco | conversación con Jonathan (chamarra de cuero) bajo árboles; subtítulos amarillos | acción |
| T71-T76 | 02:50.27 | 03:00.20 | 9.9 | PM | mano | seco (+5 cortes secos internos) | conversación con Jonathan (chamarra de cuero) bajo árboles; subtítulos amarillos | acción |
| T77 | 03:00.20 | 03:05.49 | 5.3 | gráfico completo | animación 2D | whip/desenfoque (gradual) | ilustración de permisos: hojas, casco PC, gorra policía, gobierno, sello DENEGADO | gráfico |
| T78-T79 | 03:05.49 | 03:11.72 | 6.2 | PP | fija | seco (+1 cortes secos internos) | verde pasamontañas naranja; se lo quita 3:17 | A-cam |
| T80 | 03:11.72 | 03:21.07 | 9.3 | PP | fija | seco | verde pasamontañas naranja; se lo quita 3:17 | A-cam |
| T81 | 03:21.07 | 03:22.24 | 1.2 | PPP | fija | seco | cara muy cerca y reencuadre | A-cam |
| T82 | 03:22.24 | 03:29.78 | 7.5 | PM | mano | seco | entrevista con Jonathan | acción |
| T83-T85 | 03:29.78 | 03:37.92 | 8.1 | PP | fija | seco (+2 cortes secos internos) | verde habla de la llamada, gesticula | A-cam |
| T86 | 03:37.92 | 03:40.32 | 2.4 | PG | mano | seco | plaza con multitud en otro concurso de aura | B-roll |
| T87 | 03:40.32 | 03:43.82 | 3.5 | PP | fija | seco | verde 'que corrimos de inmediato' | A-cam |
| T88-T89 | 03:43.82 | 03:53.07 | 9.2 | PMC | mano | seco (+1 cortes secos internos) | Jonathan caminando por el jardín con micrófono | acción |
| T90-T91 | 03:53.07 | 03:58.44 | 5.4 | PMC | mano | seco (+1 cortes secos internos) | Jonathan caminando por el jardín con micrófono | acción |
| T92 | 03:58.44 | 04:10.95 | 12.5 | PMC | mano | seco | entrevista a 'ORGANIZADOR' con subtítulos amarillos | acción |
| T93 | 04:10.95 | 04:12.75 | 1.8 | - | - | seco | pantalla negra (~2 s) | negro |
| T94 | 04:12.75 | 04:19.33 | 6.6 | PM | mano | seco | entrevista a chicos en la plaza | acción |
| T95-T97 | 04:19.33 | 04:29.00 | 9.7 | PM | mano | seco (+2 cortes secos internos) | entrevista a chicos en la plaza | acción |
| T98-T100 | 04:29.00 | 04:32.44 | 3.4 | PM | mano | seco (+2 cortes secos internos) | entrevista a chicos en la plaza | acción |
| T101 | 04:32.44 | 04:35.21 | 2.8 | PP | fija | seco | verde 'pero era importante' | A-cam |
| T102-T104 | 04:35.21 | 04:44.75 | 9.5 | PM | mano | seco (+2 cortes secos internos) | amigo con máscara oscura, charla en terraza | acción |
| T105-T108 | 04:44.75 | 04:49.76 | 5.0 | PM | mano | seco (+3 cortes secos internos) | amigo con máscara oscura, charla en terraza | acción |
| T109-T110 | 04:49.76 | 04:52.63 | 2.9 | PP | fija | seco (+1 cortes secos internos) | verde 'puse la máscara' | A-cam |
| T111 | 04:52.63 | 04:55.53 | 2.9 | PM | mano | seco | chico de pescado, oscuro | B-roll |
| T112 | 04:55.53 | 04:59.17 | 3.6 | PP | fija | seco | verde 'me metí al concurso' | A-cam |
| T113 | 04:59.17 | 05:00.80 | 1.6 | PM | mano | seco | concurso de aura, multitud | B-roll |
| T114-T115 | 05:00.80 | 05:02.50 | 1.7 | PP | fija | seco (+1 cortes secos internos) | verde | A-cam |
| T116-T119 | 05:02.50 | 05:11.14 | 8.6 | PG | mano | seco (+3 cortes secos internos) | batalla: Spiderman-Shrek, pescado bailando, flexiones | B-roll |
| T120 | 05:11.14 | 05:17.28 | 6.1 | PG | mano | seco | batalla: Spiderman-Shrek, pescado bailando, flexiones | B-roll |
| T121-T123 | 05:17.28 | 05:23.36 | 6.1 | PM | fija | seco (+2 cortes secos internos) | verde 'duró como 30 segundos' | A-cam |
| T124 | 05:23.36 | 05:25.99 | 2.6 | PM | mano | seco | batalla, personajes | B-roll |
| T125 | 05:25.99 | 05:29.03 | 3.0 | PG | fija | seco | verde, entra a cuadro (gafas de sol 5:27) | A-cam |
| T126 | 05:29.03 | 05:39.31 | 10.3 | pantalla | fija | seco | tarjeta vertical tipo TikTok 'SUSCRIPTOR' sobre fondo borroso | inserto |
| T127 | 05:39.31 | 05:40.01 | 0.7 | PM | fija | seco | verde gafas | A-cam |
| T128-T130 | 05:40.01 | 05:43.14 | 3.1 | PM | mano | seco (+2 cortes secos internos) | fotos con fans | B-roll |
| T131 | 05:43.14 | 05:45.14 | 2.0 | PM | fija | seco | verde con lentes | A-cam |
| T132 | 05:45.14 | 05:52.99 | 7.9 | PG | mano | seco | multitud con OBJETIVO + texto | B-roll |
| T133 | 05:52.99 | 05:58.06 | 5.1 | PM | fija | seco | verde 'así que… día siguiente' | A-cam |
| T134 | 05:58.06 | 05:59.36 | 1.3 | PM | fija | seco | camisa estampada: 'hoy es el día correcto' | A-cam |
| T135 | 05:59.36 | 06:02.60 | 3.2 | pantalla | zoom digital | seco | cartel IG | inserto |
| T136 | 06:02.60 | 06:11.50 | 8.9 | pantalla | zoom digital | seco | cartel IG | inserto |
| T137 | 06:11.50 | 06:13.57 | 2.1 | PMC | fija | seco | camisa estampada, prueba máscara Thanos (compuesto de brillo verde 6:04) | A-cam |
| T138 | 06:13.57 | 06:25.05 | 11.5 | PMC | fija | seco | camisa estampada, prueba máscara Thanos (compuesto de brillo verde 6:04) | A-cam |
| T139 | 06:25.05 | 06:30.86 | 5.8 | PMC | fija | seco | camisa estampada, prueba máscara Thanos (compuesto de brillo verde 6:04) | A-cam |
| T140 | 06:30.86 | 06:36.66 | 5.8 | POV | mano | seco | interior de auto, mano toca pantalla GPS | B-roll |
| T141 | 06:36.66 | 06:49.24 | 12.6 | POV | mano | seco | interior de auto, mano toca pantalla GPS | B-roll |
| T142 | 06:49.24 | 06:56.08 | 6.8 | - | - | flash blanco | flash blanco | B-roll |
| T143 | 06:56.08 | 06:59.82 | 3.7 | PG | mano | seco | plaza con mucha gente | B-roll |
| T144 | 06:59.82 | 07:03.26 | 3.4 | PP | mano | seco | selfie gorra | A-cam |
| T145-T146 | 07:03.26 | 07:09.36 | 6.1 | PM | fija | seco (+1 cortes secos internos) | verde gafas 'quiero ser honestos' | A-cam |
| T147-T148 | 07:09.36 | 07:15.57 | 6.2 | PM | mano | seco (+1 cortes secos internos) | plaza, patrullas (tilt-shift) | B-roll |
| T149 | 07:15.57 | 07:19.84 | 4.3 | PM | fija | seco | verde gafas | A-cam |
| T150 | 07:19.84 | 07:28.01 | 8.2 | PP | mano | seco | selfie con máscara Thanos | A-cam |
| T151 | 07:28.01 | 07:39.56 | 11.6 | PP | mano | seco | selfie con máscara Thanos | A-cam |
| T152 | 07:39.56 | 07:44.83 | 5.3 | PP | mano | seco | selfie con máscara Thanos | A-cam |
| T153-T154 | 07:44.83 | 07:54.44 | 9.6 | PM | fija | seco (+1 cortes secos internos) | verde | A-cam |
| T155-T157 | 07:54.44 | 08:00.31 | 5.9 | PG | mano | seco (+2 cortes secos internos) | batalla de baile (tilt-shift/aberración) | B-roll |
| T158 | 08:00.31 | 08:00.85 | 0.5 | - | - | seco | pantalla negra | negro |
| T159 | 08:00.85 | 08:06.42 | 5.6 | PG | mano | seco | batalla de baile | B-roll |
| T160 | 08:06.42 | 08:10.89 | 4.5 | PG | mano | seco | batalla de baile | B-roll |
| T161 | 08:10.89 | 08:20.27 | 9.4 | PG | mano | seco | batalla de baile | B-roll |
| T162-T163 | 08:20.27 | 08:28.64 | 8.4 | PG | mano | seco (+1 cortes secos internos) | batalla de baile | B-roll |
| T164 | 08:28.64 | 08:34.75 | 6.1 | PM | fija | seco | verde con lentes, luego gafas de sol | A-cam |
| T165-T167 | 08:34.75 | 08:39.79 | 5.0 | PG | mano | seco (+2 cortes secos internos) | multitud | B-roll |
| T168 | 08:39.79 | 08:46.96 | 7.2 | PM lateral | fija | seco | verde ladeado a la derecha | A-cam |
| T169 | 08:46.96 | 08:52.20 | 5.2 | PM lateral | fija | seco | verde ladeado a la derecha | A-cam |
| T170 | 08:52.20 | 08:54.17 | 2.0 | PM | mano | seco | Thanos con gafas y personaje marrón | B-roll |
| T171 | 08:54.17 | 08:57.10 | 2.9 | PP | mano | seco | selfie Thanos contrapicado | B-roll |
| T172 | 08:57.10 | 09:04.31 | 7.2 | PG | fija | seco | verde cuerpo entero | A-cam |
| T173-T175 | 09:04.31 | 09:09.18 | 4.9 | PM | mano | seco (+2 cortes secos internos) | Thanos sentado / baile | B-roll |
| T176 | 09:09.18 | 09:21.39 | 12.2 | PM | fija | seco | verde alternando PM/PG/lentes | A-cam |
| T177-T178 | 09:21.39 | 09:30.70 | 9.3 | PG | mano | seco (+1 cortes secos internos) | plaza, batalla | B-roll |
| T179 | 09:30.70 | 09:32.50 | 1.8 | PG | mano | seco | plaza, batalla | B-roll |
| T180 | 09:32.50 | 09:41.58 | 9.1 | PM | fija | seco | verde lentes | A-cam |
| T181 | 09:41.58 | 09:44.48 | 2.9 | PG | mano | seco | batalla | B-roll |
| T182 | 09:44.48 | 09:52.09 | 7.6 | PG | mano | seco | J Daniel baila con camisa estampada ante la multitud | B-roll |
| T183 | 09:52.09 | 09:59.40 | 7.3 | PG | mano | seco | J Daniel baila con camisa estampada ante la multitud | B-roll |
| T184 | 09:59.40 | 10:09.44 | 10.0 | PG | mano | seco | J Daniel baila con camisa estampada ante la multitud | B-roll |
| T185 | 10:09.44 | 10:19.79 | 10.3 | PG | mano | seco | J Daniel baila con camisa estampada ante la multitud | B-roll |
| T186 | 10:19.79 | 10:22.49 | 2.7 | PG | whip | whip/flash | transición con rayas rosas/blancas y efecto B/N + silueta neón azul (10:20-10:22) | B-roll |
| T187 | 10:22.49 | 10:27.03 | 4.5 | PG | mano | seco | batalla de baile | B-roll |
| T188 | 10:27.03 | 10:27.89 | 0.9 | PG | fija | seco | verde 'gané' | A-cam |
| T189 | 10:27.89 | 10:32.76 | 4.9 | gráfico completo | zoom digital | glitch (franjas verticales) | bracket del torneo 'Batalla de Farmear Aura en Querétaro' | gráfico |
| T190 | 10:32.76 | 10:38.47 | 5.7 | PM | fija | seco | verde '3 mil pesos'; luego PG | A-cam |
| T191 | 10:38.47 | 10:42.34 | 3.9 | PG | tilt-shift | seco | plaza | B-roll |
| T192 | 10:42.34 | 11:01.06 | 18.7 | PP | fija | seco | verde narra sobre el hombro | A-cam |
| T193-T194 | 11:01.06 | 11:09.37 | 8.3 | POV bajo | mano | seco (+1 cortes secos internos) | contrapicado de Thanos con chaqueta | B-roll |
| T195 | 11:09.37 | 11:24.02 | 14.6 | PM | fija | seco | toma larga sin corte duro: verde 'fueron muy amables'; 11:13-11:15 cuadro vacío desaturado; 11:15-11:20 con máscara Thanos; 11:21 PG con pasamontañas | A-cam |
| T196-T197 | 11:24.02 | 11:25.95 | 1.9 | PG | mano | seco (+1 cortes secos internos) | plaza gran angular | B-roll |
| T198 | 11:25.95 | 11:36.16 | 10.2 | PP | fija | seco | verde pasamontañas naranja | A-cam |
| T199 | 11:36.16 | 11:37.13 | 1.0 | PM | fija | seco | verde 'pero las batallas' | A-cam |
| T200-T204 | 11:37.13 | 11:44.70 | 7.6 | PG | mano | seco (+4 cortes secos internos) | batalla nocturna | B-roll |
| T205 | 11:44.70 | 11:52.64 | 7.9 | PG | mano | seco | batalla nocturna | B-roll |
| T206 | 11:52.64 | 11:55.82 | 3.2 | PM | fija | seco | verde 'feliz emocionado' | A-cam |
| T207 | 11:55.82 | 11:58.75 | 2.9 | PG | mano | seco | plaza, subtítulos amarillos ORGANIZADOR | B-roll |
| T208-T209 | 11:58.75 | 12:07.29 | 8.5 | PG | mano | seco (+1 cortes secos internos) | plaza, subtítulos amarillos ORGANIZADOR | B-roll |
| T210 | 12:07.29 | 12:08.39 | 1.1 | PM | fija | seco | verde | A-cam |
| T211 | 12:08.39 | 12:11.23 | 2.8 | PG | mano | seco | baile de Thanos desde atrás (POV amigo) | B-roll |
| T212 | 12:11.23 | 12:24.54 | 13.3 | PG | mano | seco | baile de Thanos desde atrás (POV amigo) | B-roll |
| T213 | 12:24.54 | 12:30.32 | 5.8 | PG | mano | seco | baile de Thanos desde atrás (POV amigo) | B-roll |
| T214 | 12:30.32 | 12:38.06 | 7.7 | PG | mano | seco | baile de Thanos desde atrás (POV amigo) | B-roll |
| T215 | 12:38.06 | 12:49.80 | 11.7 | PG | mano | seco | baile de Thanos desde atrás (POV amigo) | B-roll |
| T216 | 12:49.80 | 12:51.40 | 1.6 | PP | fija | seco | verde llora | A-cam |
| T217-T218 | 12:51.40 | 12:58.28 | 6.9 | PG | mano | seco (+1 cortes secos internos) | Thanos vs chico sin camisa | B-roll |
| T219-T220 | 12:58.28 | 13:05.99 | 7.7 | PG | mano | seco (+1 cortes secos internos) | Thanos de espaldas | B-roll |
| T221 | 13:05.99 | 13:09.69 | 3.7 | PG | mano | seco | Thanos de espaldas | B-roll |
| T222 | 13:09.69 | 13:23.30 | 13.6 | PG | mano | seco | Thanos de espaldas | B-roll |
| T223 | 13:23.30 | 13:30.81 | 7.5 | PG | mano | seco | Thanos y chico sin camisa | B-roll |
| T224 | 13:30.81 | 13:33.81 | 3.0 | PG | mano | seco | Thanos y chico sin camisa | B-roll |
| T225 | 13:33.81 | 13:34.25 | 0.4 | - | - | seco | pantalla negra 0.4 s | negro |
| T226-T227 | 13:34.25 | 13:39.45 | 5.2 | PM | fija | seco (+1 cortes secos internos) | verde gafas de sol | A-cam |
| T228-T230 | 13:39.45 | 13:44.52 | 5.1 | PM | mano | seco (+2 cortes secos internos) | selfie con fans | B-roll |
| T231 | 13:44.52 | 13:48.36 | 3.8 | PM | fija | seco | verde gafas | A-cam |
| T232 | 13:48.36 | 14:07.28 | 18.9 | PG | mano | seco | Thanos de espaldas en la batalla (B/N 14:00-14:06) | B-roll |
| T233 | 14:07.28 | 14:10.98 | 3.7 | PG | fija | seco | verde cuerpo entero | A-cam |
| T234 | 14:10.98 | 14:20.46 | 9.5 | PP | mano | seco | selfie nocturna con amigo | B-roll |
| T235-T236 | 14:20.46 | 14:27.83 | 7.4 | PM | fija | seco (+1 cortes secos internos) | verde con lentes | A-cam |
| T237 | 14:27.83 | 14:30.17 | 2.3 | PG gran angular | mano | seco | batalla nocturna | B-roll |
| T238 | 14:30.17 | 14:40.71 | 10.5 | PM | fija | seco | verde (reencuadre a PG 14:33 y PM derecha 14:35) | A-cam |
| T239 | 14:40.71 | 14:45.22 | 4.5 | PM | fija | seco | verde (reencuadre a PG 14:33 y PM derecha 14:35) | A-cam |
| T240 | 14:45.22 | 14:46.79 | 1.6 | PM | fija | seco | verde gafas | A-cam |
| T241 | 14:46.79 | 14:50.86 | 4.1 | PG | mano | seco | batalla | B-roll |
| T242 | 14:50.86 | 14:53.33 | 2.5 | PM | fija | seco | verde con lentes | A-cam |
| T243-T244 | 14:53.33 | 15:00.50 | 7.2 | PG gran angular | mano | seco (+1 cortes secos internos) | batalla nocturna, breakdance | B-roll |
| T245 | 15:00.50 | 15:24.29 | 23.8 | PG gran angular | mano | seco | batalla nocturna, breakdance | B-roll |
| T246 | 15:24.29 | 15:33.03 | 8.7 | PG gran angular | mano | seco | batalla nocturna, breakdance | B-roll |
| T247 | 15:33.03 | 15:33.83 | 0.8 | - | - | seco | pantalla negra | negro |
| T248 | 15:33.83 | 15:38.40 | 4.6 | PM | fija | seco | camisa negra, fondo claro | A-cam |
| T249 | 15:38.40 | 15:41.07 | 2.7 | pantalla | fija | seco | captura de comentario de YouTube sobre fondo oscuro | inserto |
| T250-T255 | 15:41.07 | 15:45.98 | 4.9 | PG | mano | seco (+5 cortes secos internos) | batalla | B-roll |
| T256 | 15:45.98 | 15:51.45 | 5.5 | - | - | seco | negro | negro |
| T257-T264 | 15:51.45 | 16:00.83 | 9.4 | pantalla | fija | seco (+7 cortes secos internos) | montaje nostalgia en marco tipo VHS/REC (juegos, caricaturas, clips) | meme/clip |
| T265-T278 | 16:00.83 | 16:10.40 | 9.6 | pantalla | fija | seco (+13 cortes secos internos) | montaje nostalgia en marco tipo VHS/REC (juegos, caricaturas, clips) | meme/clip |
| T279-T288 | 16:10.40 | 16:20.15 | 9.8 | pantalla | fija | seco (+9 cortes secos internos) | montaje nostalgia en marco tipo VHS/REC (juegos, caricaturas, clips) | meme/clip |
| T289-T291 | 16:20.15 | 16:29.55 | 9.4 | pantalla | fija | seco (+2 cortes secos internos) | montaje nostalgia en marco tipo VHS/REC (juegos, caricaturas, clips) | meme/clip |
| T292-T301 | 16:29.55 | 16:38.46 | 8.9 | pantalla | fija | seco (+9 cortes secos internos) | montaje nostalgia en marco tipo VHS/REC (juegos, caricaturas, clips) | meme/clip |
| T302-T303 | 16:38.46 | 16:46.54 | 8.1 | pantalla | fija | seco (+1 cortes secos internos) | montaje nostalgia en marco tipo VHS/REC (juegos, caricaturas, clips) | meme/clip |
| T304 | 16:46.54 | 16:53.58 | 7.0 | pantalla | fija | seco | montaje nostalgia en marco tipo VHS/REC (juegos, caricaturas, clips) | meme/clip |
| T305 | 16:53.58 | 16:54.58 | 1.0 | - | - | seco | marco VHS vacío, negro | negro |
| T306-T307 | 16:54.58 | 17:04.06 | 9.5 | PM | fija | seco (+1 cortes secos internos) | verde | A-cam |
| T308 | 17:04.06 | 17:06.99 | 2.9 | PM | mano | seco | plaza | B-roll |
| T309 | 17:06.99 | 17:20.87 | 13.9 | PM | fija | seco | verde: despedida (saluda 17:02; vacío 17:18) | A-cam |
| T310 | 17:20.87 | 17:39.94 | 19.1 | gráfico completo | animación 2D | seco | créditos sobre negro | gráfico |

## Cortes añadidos (no están en tomas_v2.csv) [AÑADIDO]
| T | inicio | fin | dur s | encuadre | movimiento | corte de entrada | contenido | rol |
|---|---|---|---|---|---|---|---|---|
| T164b | 08:31.5 | 08:34.8 | 3.3 | PM | fija | seco (jump cut, cambia de lentes a gafas de sol) ±1 s [AÑADIDO] | verde 'y es que si bien parecía' | A-cam |
| T238b | 14:33.0 | 14:35.0 | 2.0 | PG | fija | seco (reencuadre a cuerpo entero) ±1 s [AÑADIDO] | verde gesticula con brazos abiertos 'llorando porque perdió' | A-cam |
| T195b | 11:13.0 | 11:15.0 | 2.0 | PG | fija | disolvencia/desaturación (sin corte duro en v2) [AÑADIDO] | cuadro del depa vacío, color apagado; J Daniel fuera de cuadro | B-roll |
| T195c | 11:15.0 | 11:21.0 | 6.0 | PM | fija | seco (aparece con máscara Thanos) [AÑADIDO] | verde con máscara de Thanos puesta | A-cam |
| T195d | 11:21.0 | 11:24.0 | 3.0 | PG | fija | seco (reencuadre a cuerpo entero) [AÑADIDO] | verde con pasamontañas naranja, 'mientras el evento' | A-cam |
| T238c | 14:35.0 | 14:40.0 | 5.0 | PM lateral | fija | seco (reencuadre, desplazado a la derecha) ±1 s [AÑADIDO] | verde 'imagínense… que tu padre lloró' | A-cam |

## Totales y falsos positivos
- Filas del CSV: 310 tomas (T1–T310); añadidas: 6 → **316 tomas reales aproximadas**.
- Falsos positivos (FP) confirmados: **0** (revisadas las 11 hojas de primeras imágenes). No pude contrastar cada corte individualmente: en tramos A-cam largos, algunos cortes del CSV pueden ser reencuadres/saltos (jump cuts) del mismo plano; los traté como cortes reales porque en las hojas se ve cambio de encuadre. Posibles FP no confirmados: ninguno marcado por falta de evidencia visual contraria.
- Cortes graduales de v2: T22 (00:40.4, lupa 3D sobre cartel, transición con desenfoque) y T77 (03:00.2, entrada del gráfico de permisos); ambos son cambios reales.
- Revisé las 11 hojas `tomas_*` (`tomas_001`–`tomas_011`) y las 18 `min_*`. La numeración T de las hojas (tomas.csv, solo cortes duros) va ~2 por debajo de v2 desde T195 (p. ej. T193 de hoja = T195 de v2); crucé por TC. Correcciones tras `tomas_001`–`009`: 1:56.7–1:58.6 son vestidor/depa (no auto) y el auto empieza en 1:58.6; 10:19.8 es una transición whip (rayas rosas) y 10:27.9 entra con glitch de franjas verticales; 13:33.8 es un negro de 0.4 s; 11:13–11:24 es una sola toma larga con efecto/jump cuts internos (añadidos T195b–d). Cada hoja confirma que no hay falsos positivos visibles: todas las primeras imágenes de toma muestran un plano distinto del anterior (T184 de hoja = whip con rayas, T187 = glitch, ambos cortes reales).

## Cambios suaves (candidatos.csv) confirmados como zoom digital / cambio gráfico
| TC | qué es |
|---|---|
| 00:04.40 | AURA 3D sobre B-roll: cambio de clip + zoom/blur dentro del gráfico (gancho) |
| 00:08.11, 00:09.14, 00:09.58 | cambios blandos entre clips de la multitud con desenfoque de movimiento (gancho) |
| 00:22.56 | A-cam sin cambio de plano; movimiento de mano/cuerpo (no es gráfico) — no confirmado |
| 01:31.02 | inserto de celular con TikTok: cambia el vídeo de la pantalla (gráfico/inserto) |
| 01:40.67 | contorno rojo neón + calavera sobre Spiderman (efecto de rotoscopia) |
| 02:03.92 | entrada de calle con calendario '22' (transición con desenfoque) |
| 03:00.21 | entrada del gráfico de permisos (ilustración) |
| 05:45.25, 05:47.55 | título OBJETIVO (neón amarillo) y texto de objetivo sobre B-roll |
| 06:04.06 | resplandor verde alrededor de J Daniel con camisa estampada |
| 06:49.71 | flash blanco entre auto y selfie en la calle |
| 10:22.52 | fin del efecto B/N + neón azul (10:20–10:22) y vuelta a color |
| 10:33.90 | desaparece '$3.000MXN' verde al cierre del bracket |
| 14:35.34 | zoom digital / reencuadre de A-cam (PG→PM) |
| 15:57–16:49 (varios) | cambios de clip del montaje VHS no detectados como corte duro |

## graficos

# graficos.md — Video 06_ls0cy2qbKfQ

Precisión: gancho (0–30 s) ±0,25 s (hojas gancho a 4 fps); el resto ±1 s (hojas min_* a 1 fps) salvo los marcados `[±0,1 s]`, que medí con fotogramas extra a 10 fps en `evidencia/06_ls0cy2qbKfQ/extra/` (cal.jpg, mxn.jpg, obj.jpg, vs.jpg). Sincronía contra `voz.json` (palabras con TC). TC en mm:ss.

## Subtítulos (estilo base, descrito una vez)
- Fuente sans-serif negrita pequeña (~3% del alto del cuadro), blanca con contorno/sombra negra fina, centrada abajo (~92% del alto), 2–4 palabras por bloque, un bloque por frase corta de habla; sin resaltar palabras clave en el estilo base. Aparición seca (sin animación observable a 1 fps).
- Cambios de estilo: (a) tramos de entrevistas/conversación en B-roll (02:25–02:57, 03:22–03:29, 03:44–04:31, 11:59–12:05, 12:03–14:19 'ORGANIZADOR'/diálogo): texto en **amarillo** (el interlocutor; a veces con rótulo blanco 'ORGANIZADOR' encima, ~03:58–04:05 y 11:59–12:04); (b) 14:14–14:17: un bloque en cian ('yo no soy feliz… ganado mi compa'); (c) 10:10–10:19: bloque de dos líneas en cursiva entre asteriscos '*el ganador era el que lograba juntar más aplausos del público*'; (d) 15:47–15:50: sobre negro, texto blanco centrado (no subtítulo de voz: es un gráfico, ver tabla); (e) desaparecen subtítulos en 05:45–05:53 sustituidos por el título OBJETIVO + texto, y en 10:28–10:32 (bracket) sí siguen; (f) en 01:36–01:52 siguen; en el montaje VHS (15:51–16:50) no hay subtítulos de voz; en créditos (17:21–17:40) no hay. Las palabras en `voz.srt` coinciden con los subtítulos mostrados.

## Tabla de gráficos
| entra | sale | dur | qué es | texto literal | posición | tamaño rel. | tipografía/rasgos | color | contorno/sombra | animación entrada/salida | sincronía |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 00:01.00 | 00:02.75 | 1.75 | rótulo de canal sobre B-roll | JDANIEL ✓ (insignia verificado azul) | izquierda, a media altura | pequeño (~8% ancho) | sans negrita con círculo azul | blanco + azul | sombra suave | aparece con el corte (glitch) ±0,25 | corte T2 (01.0); sin palabra |
| 00:01.75 | 00:02.25 | 0.5 | palabra gigante | DE | centro | gigante (~15% alto) | sans ultra negrita redondeada, efecto 3D | blanco | contorno negro grueso + sombra | pop (escala) ±0,25 | 'de' 01.74 (coincide exacto); corte T3 |
| 00:02.25 | 00:02.75 | 0.5 | palabra gigante | INCOGNIITO (sic) | centro | gigante, ~60% ancho | igual, 3D | rosa pastel → blanco | negro grueso | pop; cambio de color rosa→blanco | 'incógnito' 02.02 (gráfico +0,25 s); T3 |
| 00:02.75 | 00:03.0 | 0.25 | palabra gigante | EN UN | centro | gigante | igual | rosa | negro | pop sobre flash blanco | 'en' 02.66 / 'un' 02.90; corte T4 flash |
| 00:03.0 | 00:03.75 | 0.75 | palabra gigante | CONCURSO | centro, delante de la persona | gigante (~70% ancho) | igual | blanco con degradado lila | negro | pop; 03.5 círculo con clip encima de la 'N' | 'concurso' 03.16; círculo ~03.5 sin palabra |
| 00:03.5 | 00:03.75 | 0.25 | clip en círculo (viñeta) | — | centro, sobre CONCURSO | mediano (~20% alto) | recorte circular con borde negro | color | borde negro | aparece y se funde al corte | justo antes del corte a B-roll de multitud (03.75) |
| 00:03.75 | 00:05.75 | 2.0 | palabra gigante 3D + resplandor | AURA | centro | gigante (~60% ancho) | letras 3D extruidas, perspectiva | blanco con brillo violeta/azul | extrusión gris/negra, glow violeta | entra letra a letra (A 03.75, 'AUR' 04.0, AURA 04.25), glow crece, sale bajando con desenfoque (05.25) | 'aura' 03.96; golpe `golpes.tsv` 00:07.3 no; golpe 00:00.40 inicio |
| 00:05.75 | 00:07.2 | 1.45 | pantalla negra | — | completa | 100% | — | negro | — | corte seco | silencio visual; golpe 00:07.30 al volver (+17,5 LU) |
| 00:15.0 | 00:16.1 | 1.1 | palabra gigante 3D + glow (reaparece) | 'A U' → AURA | centro | gigante | igual que AURA anterior | blanco + glow violeta | igual | AU empieza sobre A-cam (15.0), AURA completo 15.25, sube y sale 16.0–16.25 | 'aura' 15.86 (gráfico anticipa ~0,6 s); corte T12 (15.2) |
| 00:16.25 | 00:16.5 | 0.25 | palabra gigante | COMO | arriba-centro | grande (~40% ancho) | sans ultra negrita | rosa → blanco | negro | pop | 'como' 16.06 |
| 00:16.5 | 00:17.0 | 0.5 | palabra gigante | SERIA? (sin tilde) | centro | grande | igual | rosa → blanco | negro | pop, cambio de color | 'sería' ~16.5 |
| 00:17.0 | 00:17.75 | 0.75 | palabra gigante | COMO | centro | grande | igual | rosa → blanco | negro | pop | 'como' 17.2 |
| 00:17.6 | 00:17.75 | 0.15 | palabra gigante | TE (visible en la hoja tomas a 17.68; frase 'COMO TE SENTIRÍAS?') | centro | grande | igual | blanco/rosa | negro | pop | ±0,25 |
| 00:17.75 | 00:18.5 | 0.75 | palabra gigante | SENTIRIAS? | centro | grande | igual, perspectiva inclinada y desenfoque de salida (18.25–18.5) | blanco | negro | pop; sale con motion-blur diagonal | 'sentirías' ~17.9; corte T17 (17.7) |
| 00:28.0 | 00:28.5 | 0.5 | flash blanco de transición | — | completa | 100% | — | blanco | — | blanco entra con el cartel | cierra 'que decía' (≈28.2) ±1 s |
| 00:28.3 | 00:36.3 | 8.0 | captura de redes (Instagram) | 'BATALLA DE FARMEAR AURA EN QUERÉTARO — PREMIO $3,000 — BATALLA 1 VS 1 — ¡EL PÚBLICO DECIDE QUIÉN GANA CON APLAUSOS! — 6:00 PM' + comentarios | completa, cartel a la izquierda, comentarios a la derecha | completa | UI de Instagram | morado/dorado + blanco | sombra suave | zoom lento + pan (28.3–36) | 'Sábado' 30.28; corte T19 (28.3) |
| 00:40.0 | 00:44.0 | 4.0 | lupa 3D sobre cartel | lupa lee 'JARDÍN GUERRERO / SÁBADO 23 DE AGOSTO DE 2025' | centro-izq | mediano (~25% alto) | icono 3D de lupa con aumento real | cristal + mango negro | reflejos | entra desde la izquierda y se desplaza (40–43) | 'sábado' 39.78/42.3, 'agosto' 41.56/43.7; T22 gradual (40.4) |
| 00:45.5 | 00:49.5 | 4.0 | sticker 3D calendario | DOMINGO 23 AGOSTO | izquierda | mediano (~25% alto) | icono tipo iOS, 3D con perspectiva | rojo/blanco | sombra suave | entra deslizando de la izquierda con motion-blur (45.5→45.8) [±0,1 s]; se apaga a gris en 46.4; sale ~49.5 | 'domingo' 45.44 (coincide ±0,1 s) |
| 00:47.1 | 00:49.5 | 2.4 | sticker 3D calendario | SÁBADO 22 AGOSTO | derecha | mediano | igual | rojo/blanco | sombra suave | entra de la derecha con motion-blur (47.1→47.3) [±0,1 s]; flota/inclina al final | 'sábado' 47.4 (gráfico anticipa ~0,3 s) |
| 01:03.8 | 01:06.5 | 2.7 | efecto rayos eléctricos | — | alrededor del cuerpo | mediano | contorno de electricidad azul | azul eléctrico | brillo | aparece con el golpe 01:06.4 / 01:02.0 ±1 s | 'mucha aura' (≈65 s); golpes 01:06.40, 01:08.60 |
| 01:18.4 | 01:19.4 | 1.0 | dinero grande 3D | $3,000MXN | centro-inferior | grande (~40% ancho) | sans ultra negrita 3D; 'MXN' en versalitas menores | verde neón con brillo | resplandor verde + flash de pantalla verde (78.5–78.9) | pop con escala, luego cae/derrite hacia abajo (79.2–79.4) [±0,1 s] | 'mil pesos' 78.72 (gráfico anticipa 0,3 s); 'ganar' 78.1; golpe 01:20.70 |
| 01:26.0 | 01:26.9 | 0.9 | transición pantalla reducida | — | recuadro rotado en perspectiva sobre negro | ~60% | clip reducido 3D | — | — | zoom-out a recuadro y corte | corte T40 (87.1); golpe 01:26.30 (+26,8 LU) |
| 01:36.0 | 01:42.0 | 6.0 | marco VS / marcador | 00 VS 00 + icono pez + icono Shrek | inferior centro | mediano (~15% alto) | HUD de videojuego, dígitos azul/verde | azul + verde | brillo neón | aparece pop desde abajo (96.1–96.3) [±0,1 s]; sigue hasta ~1:48 | 'conocimiento' 95.02; corte T40 (96.0); golpe 01:36.30 |
| 01:41.0 | 01:42.9 | 1.9 | contorno neón + icono calavera | — | alrededor de Spiderman-Shrek; calavera arriba izq | silueta completa | contorno rojo neón grueso | rojo | glow | aparece con golpe | golpe 01:40.67-ish (candidato 0.275) |
| 01:48.8 | 01:52.9 | 4.1 | contorno neón + icono calavera | — | silueta del bailarín | silueta | contorno verde neón | verde | glow | aparece con golpe 01:49 | candidato 01:40/01:49 |
| 02:04.0 | 02:09.0 | 5.0 | sticker calendario fijo | '22 AGOSTO' | esquina sup. izquierda | pequeño-mediano (~15%) | icono iOS | rojo/blanco | sombra | permanece (≈02:04–02:08) | 'sábado' 02:03 ±1 s |
| 03:00.0 | 03:05.0 | 5.0 | gráfico completo animado | ilustración: hojas 'PERMISO', sello 'DENEGADO', casco protección civil, gorra de policía, edificio de gobierno, pluma, sello | completa | 100% | ilustración plana/3D sobre escritorio gris claro | gris claro + rojo del sello | sombras suaves | elementos entran uno a uno (casco → gorra → edificio) | 'permisos' 180.38 y 185.2; golpe 03:00.50 |
| 03:57.0 | 03:58.0 | 1.0 | foto insertada | foto de Claudia (Sheinbaum) | izquierda | pequeña (~25%) | foto con borde claro | color | — | pop | 'invento de Claudia' |
| 03:58.0 | 04:05.0 | 7.0 | rótulo de persona | ORGANIZADOR | centro-bajo, encima del subtítulo amarillo | pequeño | sans negrita mayúsculas | blanco | contorno negro | fijo | entrevista |
| 05:29.0 | 05:39.0 | 10.0 | tarjeta de red social (TikTok-like) | 'SUSCRIPTOR' + comentarios del suscriptor | centro, vertical 9:16 sobre fondo borroso | ~35% ancho | UI de TikTok | gris/azul oscuro + blanco | — | entra con zoom y fondo desenfocado | subtítulos 'fijate' ..., 'buscalo en yt' |
| 05:45.3 | 05:53.0 | 7.7 | título 3D + texto | OBJETIVO / 'participar en un concurso de aura sin ser descubierto como una persona normal' + icono espía 3D + '@jdanielyt' | OBJETIVO arriba-centro; texto centro-bajo; icono abajo; handle esquina inf. der. | OBJETIVO grande (~20% ancho); texto mediano | OBJETIVO sans ultra negrita; texto sans con aparición letra a letra dispersa | amarillo neón; texto blanco | brillo amarillo en OBJETIVO | OBJETIVO crece/aparece 345.3–346.0, icono espía ~346.2, texto letra a letra desde ~346.7 [±0,1 s] | 'objetivo' no dicho (gráfico sin palabra exacta); cambio de plano 345.1 |
| 05:58.0 | 06:03.0 | 5.0 | sticker calendario | 23 AGOSTO (esquina) | sup. izq. | pequeño | icono iOS | rojo/blanco | — | fijo | 'hoy es el día correcto' 358.4–358.9 |
| 06:04.0 | 06:06.0 | 2.0 | resplandor verde | — | alrededor de la persona | silueta | glow verde | verde | — | destello al entrar | 06:04 'miren me puse' ±1 s |
| 10:10.0 | 10:19.0 | 9.0 | subtítulo especial | '*el ganador era el que lograba juntar más aplausos del público*' | centro-bajo, 2 líneas | normal | cursiva con asteriscos | blanco | negro | seco | narración ±1 s |
| 10:20.0 | 10:22.0 | 2.0 | efecto B/N + silueta neón + calavera | — | persona recortada con glow azul; calavera blanca arriba | mitad izq. | recorte + fondo B/N | azul neón | glow | aparece con golpe 10:18.10; sale 10:22.5 | golpe 10:18.10 (+12,1 LU) |
| 10:27.8 | 10:33.0 | 5.2 | bracket de torneo a pantalla completa | 'BATALLA DE FARMEAR AURA EN QUERÉTARO — FINAL — SEMIFINALES — CUARTOS DE FINAL — OCTAVOS' | completa | 100% | arte morado/dorado con rayos | morado + dorado | glow | zoom lento in; sale al cortar a A-cam | 'siguiente ronda' 628.22; corte T184 (628) |
| 10:32.0 | 10:34.0 | 2.0 | dinero grande 3D | $3.000MXN (con punto) | abajo-izquierda | grande | igual que $3,000 | verde neón | glow | sube con zoom | 'mil' 632.0; golpes 10:32.20/10:33.00 |
| 15:38.0 | 15:41.0 | 3.0 | captura de comentario de YouTube | comentarios sobre juegos/ 'Los juegos los idiotisa…' (parcialmente borroso) | centro | ~60% | UI de YouTube modo oscuro | blanco/gris sobre negro | — | blur selectivo en parte del texto | ±1 s |
| 15:47.0 | 15:51.0 | 4.0 | texto sobre negro | Vívelo hoy por que mañana será un recuerdo. | centro | pequeño (~3% alto) | sans negrita | blanco | — | aparece (fade) a 15:47 | voz ±1 s |
| 15:51.0 | 16:50.0 | 59.0 | marco de cámara tipo VHS/REC | marco redondeado con icono cuadrado 'REC' vacío en esquina inf. izq.; rótulos 'Hola, soy German', 'Y el tema de esta semana es…', 'BATALLAS DE AURA 2026' (16:46–16:49) | marco centrado ~85% del cuadro, negro alrededor | gran parte del cuadro | bordes redondeados dorados tenues, grano, B/N inicial → color | dorado tenue / negro | — | marco fijo toda la secuencia; clips cambian cada 0,4–2 s | cortes densos T256–T302; golpe 16:50.5 |
| 17:21.0 | 17:40.0 | 19.0 | créditos | 'Editor : Sebas Pedral / Camara: Jonathan jesxra_ / Mbappe: Lia_gav_z' | 3 líneas, bloque que cambia de posición cada ~1 s (rebota como salvapantallas) | pequeño (~12% ancho) | sans regular, alineación centrada | blanco sobre negro | — | rebote continuo | golpes 17:21.50, 17:23.20, 17:26.90, 17:29.00, 17:34.40, 17:36.50 (cambios de posición posibles) |

## Efectos de imagen globales observados (no texto)
- Aberración cromática (bordes RGB separados) y tilt-shift/desenfoque en B-roll de plaza durante gancho, 07:07–07:13, 08:01–08:23, 10:38–10:41 (observado).
- Lente gran angular con viñeta en batalla nocturna (14:22–15:32) (observado).
- Desaturación B/N: 11:13–11:14, 14:00–14:06 (observado).

[NO REVISADO a ±0,1 s]: salvo los 4 gráficos marcados, no extraje fotogramas extra de los demás (precisión ±1 s).

## roto

# roto.md — rotoscopía, máscaras y recortes (06_ls0cy2qbKfQ)

Precisión de TC: ±0,25 s en el gancho, ±1 s en el resto (hojas a 1 fps). Distingo OBSERVADO (visible en hojas) de INFERIDO (cómo se hizo). Solo revisé a resolución de contacto-hoja: los puntos con "verificar" convendría confirmarlos a 25 fps.

| entra | sale | dur | qué se recorta | delante | detrás | cómo entra/sale | observado vs inferido |
|---|---|---|---|---|---|---|---|
| 00:03.5 | 00:03.75 | 0.25 | clip de multitud en viñeta circular con borde negro | círculo con clip | palabra CONCURSO y A-cam | pop circular y corte a B-roll en 03.75 | OBS: círculo con clip sobre la 'N'/'U' de CONCURSO. INF: máscara circular animada que se expande como transición |
| 00:03.75 | 00:05.75 | 2.0 | bailarín central sobre letras AURA | persona (en 03.75 una figura cubre parte de la 'U') | letras AURA 3D | letras entran detrás de la gente | OBS: en 03.75 la figura queda sobre el texto (letra 'U' parcialmente tapada); en 15.5–16.0 piernas/cabezas parecen delante de la base de las letras. INF: rotoscopía o máscara de profundidad para meter el texto detrás de la multitud (verificar fotograma a fotograma) |
| 00:15.0 | 00:16.1 | 1.1 | cara de J Daniel / multitud | AURA 3D (parcialmente detrás de la cara en 15.0 con 'A U' separadas) | A-cam y luego B-roll | letras aparecen alrededor de la cara | OBS: en 15.0 la 'U' queda a la altura de la boca y la cara no está tapada por las letras centrales. INF: texto detrás del sujeto |
| 00:40.0 | 00:44.0 | 4.0 | lupa 3D sobre captura | lupa (con aumento) | cartel IG | desplaza lupa sobre el cartel | OBS: la lente amplía la fecha. INF: composición de objeto con refracción; la lupa 'lee' el texto (zoom en capa recortada circular) |
| 00:45.5 | 00:49.5 | 4.0 | stickers de calendario 3D | calendarios (izq. y der.) | J Daniel (queda al centro, no tapado) | entran desplazándose con motion-blur | OBS: los iconos no tocan la cara. INF: sin rotoscopía necesaria; capas planas con perspectiva |
| 01:03.8 | 01:06.5 | 2.7 | silueta de Spiderman-Shrek con rayos azules | rayos eléctricos | fondo del vestidor | aparece con golpe; desaparece al corte | OBS: contorno de electricidad alrededor de cuerpo y brazos. INF: recorte (roto/IA de segmentación) + glow |
| 01:18.4 | 01:19.4 | 1.0 | $3,000MXN sobre chico Spiderman | texto 3D verde | chicos | pop y caída | OBS: el texto tapa el torso, no hay recorte. INF: capa de texto simple |
| 01:26.0 | 01:26.9 | 0.9 | clip reducido y rotado en negro | recuadro 3D | negro | zoom-out | OBS: pantalla encogida con perspectiva. INF: transform 3D / pip animado |
| 01:36.0 | 01:48.0 | 12.0 | Spiderman-Shrek y pez bailando; marcador VS | HUD (abajo) | bailarín | pop desde abajo (96.1–96.3, ±0,1 s) | OBS: HUD sobre cuerpo; los iconos de pez/Shrek recortados con borde limpio. INF: máscaras de los objetos y capa HUD |
| 01:41.0 | 01:42.9 | 1.9 | contorno rojo neón en silueta completa | contorno + calavera | piso/pared | aparece de golpe, se mantiene | OBS: silueta del bailarín delineada con rojo; calavera blanca sup. izq. INF: rotoscopía de personaje (máscara por frame o IA) + glow/contorno |
| 01:48.8 | 01:52.9 | 4.1 | silueta del chico de pescado con contorno verde neón | contorno + calavera | depa vacío (fondo oscurecido) | aparece con golpe | OBS: figura en negro con contorno verde; fondo desenfocado/oscuro. INF: recorte de silueta, fondo atenuado; posible congelado con recorte (la pose se repite igual en 1:49–1:52: parece **freeze frame** con recorte) |
| 02:58.0 | 03:00.0 | 2.0 | J Daniel duplicado (dos copias en el cuadro con pasamontañas) | copia en primer plano a la izquierda (pequeña) | copia grande a la derecha | corte seco | OBS: dos versiones de J Daniel simultáneas en 02:58–02:59. INF: capas duplicadas o pantalla dividida con recorte (verificar) |
| 03:00.0 | 03:05.0 | 5.0 | objetos del gráfico de permisos | iconos (casco, gorra, edificio) | escritorio con hojas | entran escalonados | OBS: iconos con sombra sobre fondo. INF: elementos 3D/recortes en capas |
| 03:57.0 | 03:58.0 | 1.0 | foto sobre B-roll | foto | B-roll | pop | OBS: foto pequeña en el costado. INF: capa de imagen sin recorte fino |
| 05:09.0 | 05:11.0 | 2.0 | chica bailando con rayos azules y calavera | rayos + calavera | multitud (fondo) | aparece con golpe | OBS: rayos eléctricos azul-violeta sobre la silueta; calavera blanca a la izquierda. INF: recorte de silueta de la bailarina (mismo recurso que 01:41 / 10:20) |
| 05:29.0 | 05:39.0 | 10.0 | tarjeta vertical TikTok | tarjeta con clip | misma escena ampliada y desenfocada | zoom + blur del fondo | OBS: el fondo es el mismo vídeo ampliado y muy desenfocado; la tarjeta en el centro (técnica de relleno vertical). INF: duplicado del clip con blur gaussiano detrás |
| 05:45.3 | 05:53.0 | 7.7 | OBJETIVO + icono espía sobre B-roll | texto e icono | B-roll de multitud desenfocado (blur selectivo con viñeta) | OBJETIVO crece, icono ~346.2, texto letra a letra | OBS (extras 10 fps): B-roll está desenfocado detrás del título y se oscurece progresivamente. INF: desenfoque + oscurecimiento de la capa de fondo |
| 06:04.0 | 06:06.0 | 2.0 | J Daniel con resplandor verde | glow | fondo depa | destello | OBS: halo verde alrededor del cuerpo. INF: recorte del sujeto + glow |
| 10:20.0 | 10:22.0 | 2.0 | persona (Thanos/J Daniel) con contorno azul neón sobre fondo B/N | silueta + calavera | multitud en blanco y negro | aparece con golpe 10:18.1 | OBS: fondo desaturado, sujeto en color/neón, calavera. INF: rotoscopía de personaje y fondo en B/N (efecto de congelado + recorte) |
| 11:13.0 | 11:15.0 | 2.0 | cuadro del depa vacío desaturado dentro de la toma larga de A-cam | — | — | sin corte duro en v2 (hoja tomas: misma toma 11:09–11:24) | OBS: J Daniel desaparece y el color se apaga 2 s, luego reaparece con máscara Thanos. INF: salto/máscara de transición con gradación de color; coincide con silencio 11:12.99–11:13.66 |
| 11:15.0 | 11:21.0 | 6.0 | máscara de Thanos en la cara de J Daniel (A-cam) | máscara | cara | corte | OBS: la máscara sigue la cara en todo el tramo. INF: puede ser máscara real puesta en la toma de depa o tracking; sin evidencia de composición |
| 14:00.0 | 14:06.0 | 6.0 | B-roll de Thanos quitándose la máscara en B/N con aberración | — | — | entra con desaturación progresiva | OBS: tono B/N + aberración. INF: gradación de color + cámara lenta |
| 15:51.0 | 16:50.0 | 59.0 | montaje dentro de marco de cámara VHS | marco con bordes redondeados e icono REC | negro | marco fijo, clips cambian | OBS: todo el material de archivo está recortado/encuadrado dentro del marco; B/N al inicio, color luego. INF: máscara rectangular redondeada con overlay de grano/REC |
| 15:38.0 | 15:41.0 | 3.0 | captura de comentario de YouTube | — | fondo oscuro | — | OBS: algunas palabras desenfocadas selectivamente (censura de usuario). INF: blur parcial por máscara |

## Ausencias notables
- No vi pantallas divididas formales ni 'persona delante de texto gigante' de forma inequívoca en el resto del vídeo: el texto gigante del gancho (DE, INCOGNIITO, CONCURSO) va **delante** de la persona (tapa la cara).
- No vi stickers con contorno blanco (estilo recorte de pegatina) ni emojis 3D, salvo los iconos de calavera y espía.

## sonido

# sonido.md — Video 06_ls0cy2qbKfQ (sin escuchar; evidencia indirecta)

## Resumen de sonoridad (`loudness_resumen.txt`)
Integrada -14,0 LUFS · LRA 11,1 LU · Pico +1,1 dBFS (peak por encima de 0 dBFS: posible clipping en un golpe, p. ej. 00:00.40 con salto de +112 LU desde silencio digital).
Media de sonoridad momentánea por minuto (LUFS, de `loudness.tsv`): min0 -14,8 · min1 -16,4 · min2 -16,7 · min3 -15,9 · min4 -16,1 · min5 -16,0 · min6 -17,9 · min7 -17,6 · min8 -18,2 · min9 -17,1 · min10 -16,3 · min11 -17,6 · min12 -15,6 · **min13 -12,3 · min14 -13,8 · min15 -12,7** · min16 -16,0 · min17 -20,5.
Lectura: gancho fuerte (-14,8), cuerpo estable en torno a -16/-18, picos de energía entre 13:00 y 16:00 (minutos 13–15) y fade final (-20,5) en créditos. [INDIRECTO]

## Habla y transcripción (Whisper, `voz.srt/json`)
- 266 segmentos; no hay etiquetas '(música)' ni '(risas)' en la transcripción: nada [TEXTO] de música. Aparecen '¡Oh!' repetidos 15:24–15:27 y '¡Un aplauso!' (voz de reacción/público) [TEXTO].
- No hay habla transcrita entre ~15:46 y 17:04 salvo una frase breve: tras 'Es ahí que se crean los recuerdos…' (945.9 s) el habla reaparece en 1024.8 s ('genial, conocí mucha gente…'); el montaje VHS (15:51–16:50) tiene por tanto sin voz (música/efectos) [INDIRECTO: no se escucha]. La despedida va de 17:04 a 17:39 ('Gracias por ver el video' 17:38.5).
- Voz directa (A-cam) vs voz en off: A-cam habla a cámara en sincronía con los labios; sobre B-roll se mantiene la voz de J Daniel como voz en off (narración continua, p. ej. 07:07–07:13, 08:01–08:23, 12:08–12:49) salvo en entrevistas, donde hay voz directa de interlocutores (subtítulos amarillos).

## Tabla de eventos
| TC | tipo | evidencia | qué pasa en imagen / diálogo |
|---|---|---|---|
| 00:00.40 | golpe/impacto (inicio) | `golpes.tsv` +112,2 LU (-8,5 LUFS) | arranque del vídeo; PPP de la cara y subtítulo 'en este video me voy a' [INDIRECTO] |
| 00:05.75–00:07.2 | silencio visual (negro 1,3 s) | pantalla negra en hojas; golpe 00:07.30 (+17,5 LU) al volver | tras AURA; vuelve J Daniel 'para descubrir' [INDIRECTO] |
| 00:01.0–00:21.2 | música/efectos continuos (bajo bajo la voz) | energía de graves en `espectro_00`, voz sobre ella | gancho a 36 cortes/min [INDIRECTO] |
| 01:02.00 | golpe | +8,3 LU | corte en vestidor |
| 01:06.40, 01:08.60 | golpe/risa | +9,7 / +10,8 LU | chicos se ríen en vestidor / 'a ver usted ciudadano' [INDIRECTO] |
| 01:25.8–01:26.2 | silencio 0,38 s | `silencios.txt` 85.84–86.22 | transición pantalla reducida y corte a A-cam (87.1); golpe 01:26.30 (+26,8 LU) [INDIRECTO] |
| 01:36.30 | golpe | +8,4 LU | HUD VS entra en 96.1 (golpe en el corte T40) |
| 02:13.40 | golpe/whoosh | +17,0 LU, nivel -27,2 | plaza tilt-shift 02:13 |
| 03:00.50 | golpe | +8,8 LU | entrada del gráfico de permisos (3:00) |
| 03:18.20 | golpe | +19,4 LU | brazos arriba 3:17–3:18 |
| 03:20.40, 03:21.20 | golpe | +13,5 / +8,1 LU | PPP de la cara 3:21 |
| 04:08.60 | golpe | +18,7 LU | corte a negro 4:11 inmediato |
| 04:11–04:13 | silencio visual | negro 2 s en hojas | no figura en `silencios.txt`: hay sonido mientras la pantalla es negra (voz/ambiente) [INDIRECTO] |
| 04:39.80–04:48 | golpes consecutivos / risa | golpes 04:39.8 (+26,3), 04:40.9 (+25,8), 04:41.8, 04:43.0 (+20,3), 04:45.1 (+36,3); silencios 04:39.2–04:47.5 fragmentados | escena con máscara oscura 'vamos a humillar a todos'; carcajadas y risas con picos [INDIRECTO + TEXTO: 'vamos a humillar' 04:36–04:41] |
| 05:57.70 | golpe | +8,6 LU a nivel -29,8 | cambio a captura IG con calendario 23 (05:58) |
| 06:12.40 | golpe | +18,2 LU | se pone la máscara de Thanos 6:09–6:13 [INDIRECTO] |
| 06:49.0 | whoosh/transición | flash blanco; candidato 06:49.71 | cambio de auto a selfie en calle |
| 07:20.20 | golpe | +8,3 LU | selfie con Thanos |
| 10:18.10 | golpe | +12,1 LU | efecto B/N+neón (10:20) |
| 10:32.20, 10:33.00, 10:34.20 | golpes | +9,2 / +8,6 / +15,7 LU | bracket y '$3.000MXN' |
| 11:12.99–11:13.66 | silencio 0,67 s | `silencios.txt` 672.997–673.664 | cuadro vacío desaturado 11:13 dentro de la misma toma; voz '…y se retiraron' (671.5–672.9) y 'Pero en este momento' (674.1) [TEXTO] |
| 12:06.9–12:07.4 | silencio 0,55 s | `silencios.txt` 726.85–727.41; golpe 12:07.50 (+20,6 LU) | negro de 12:06 y vuelta a A-cam 12:07 [INDIRECTO] |
| 13:00–16:00 | sube la energía / música densa | sonoridad media -12,3 a -13,8 LUFS (picos hasta -5,6), `espectro_03` bloque 900–934 s con graves fuertes continuos | batalla nocturna y música de batalla [INDIRECTO] |
| 14:05.50–14:07.10 | golpes | +8,7 / +8,2 / +8,1 LU a -10,6/-10,3/-8,0 LUFS | B/N de la máscara y corte a A-cam 14:07 |
| 14:23.50 | golpe | +9,3 LU a -7,5 LUFS (el más alto) | B-roll nocturno |
| 15:24.2–15:27.8 | voz de público/reacción | transcripción '¡Oh!' repetidos | crowd reacciona en batalla de 15:00–15:32 [TEXTO] |
| 15:34.00 | golpe/silencio→entrada | +12,2 LU desde -25,1 | negro 15:33 → J Daniel camisa negra |
| 15:46–15:51 | cambio de música / fondo | texto 'Vívelo hoy…' en negro | cambio a cierre emotivo [INDIRECTO] |
| 15:51–16:50 | música de montaje (nostalgia) bajo vídeo sin voz | sin habla transcrita; imagen VHS | recorrido de clips infantiles/juegos con cortes de 0,4–2 s [INDIRECTO] |
| 16:51.0–16:53.7 | silencio 2,69 s | `silencios.txt` 1011.03–1013.72; `espectro_03` hueco oscuro en ~110–113 s | marco VHS vacío/negro (16:50.5–16:53.6) [INDIRECTO] |
| 16:53.80 | golpe | +39,6 LU (mayor salto no inicial) | vuelve J Daniel A-cam 16:54 con voz |
| 17:04.8–17:39 | voz de despedida directa | transcripción 'genial, conocí mucha gente…' / 'Muchísimas gracias…' | A-cam final y B-roll breve [TEXTO] |
| 17:20.65–17:21.4 | silencios 0,33 / 0,29 s | `silencios.txt` 1040.65–1041.37 | corte a créditos con transición [INDIRECTO] |
| 17:21.5–17:39.9 | música de créditos | `espectro_03` (>140 s del bloque): pulsos armónicos regulares, menos energía en agudos, nivel -20 a -27 LUFS | créditos con texto rebotando; golpes pequeños 17:21.50, 17:23.20, 17:26.90, 17:29.00, 17:34.40, 17:36.50 coinciden con cambios de posición del bloque de texto [INDIRECTO] |

## Notas del espectro (`espectro_00..03`)
- Banda baja (20–300 Hz) con energía alta casi continua en los 4 bloques: base musical/graves y ambiente de multitud; no se distinguen pistas individuales. Los bloques ≥ 300 s (min 5–15) muestran zonas con energía en graves aún más alta (p. ej. ~05:05–05:35 y 05:25–05:36 en `espectro_01`, 10:00–10:15 en `espectro_02`) [INDIRECTO].
- Huecos oscuros (silencio) coinciden con los negros/transiciones: 12:06, 15:33, 16:51–16:53, y cortes bruscos en 04:08–04:13 (parte).
- No inventé nombres de pistas. No hay evidencia de ducking medible sin separar voz y música: la voz parece mantener el nivel (LRA 11 LU) mientras la música sube cuando no hay habla (13:00–16:00) [INDIRECTO].
- Silencios ≥0,4 s fuera de pausas de habla: 11:13 (0,67), 12:06.9 (0,55), 16:51 (2,69); 04:39–04:47 son pausas cortas de habla en entrevista.


---
# Video 07_pCmkB6wJzSI

## resumen_registro

# resumen_registro.md — 07_pCmkB6wJzSI

- Duración 19:41 (1181,11 s). tomas_v2: 212 filas; falsos positivos: 3 (T142, T157, T158); cortes ocultos añadidos: 23 (incluye el desenfoque radial de 8:51,3); tomas reales ≈ 232 (±5).
- Mediana de toma 3,74 s (metricas.json); ritmo más rápido en los primeros 30 s (T1-T16, 0-31,5 s) y en tramos de diálogo-pregunta; ritmo lento 8:57-19:30 con tomas largas (hasta 52,9 s en T177, 13:12-14:04).
- Gráficos catalogados: ~75 apariciones en `graficos.md`; los 10 principales (cadena de logos, ruleta, vaso, stickers, papelito, 'EL VIDEO SE ACABA DE INMEDIATO', $10,000, HUD, REGLAS, tarjeta final) a ±0,1 s con fotogramas a 10 fps en `evidencia/07_pCmkB6wJzSI/extra/`; el resto a ±1 s. Tipos: tarjetas verdes de dinero (>=35), HUD con logo, cadena de logos, rótulos PRODUCTO, nombres JDANIEL/VENDEDOR, REGLAS, ruleta, papelitos, meme, tarjeta final.
- Máscaras/recortes: 14 entradas en `roto.md`; no se observa persona delante de texto (verificado a 10 fps) ni persona recortada; solo stickers con borde blanco, fondo desenfocado y filtros B/N globales.
- Eventos de sonido: ~25 en `sonido.md`; 3 silencios; música de edición probable solo en la tarjeta final (19:30-19:41) por `cama.tsv`/espectro; ritmo en tramos cortos de coche (Carplay 7:28) = música diegética.
- Cobertura: revisadas las 7 hojas `tomas_*`, 20 hojas `min_*`, 4 `gancho_*`, 4 espectros, `cama.tsv` y `cama_cambios.tsv`. Pendiente: no se verificó uno a uno cada candidato suave de `candidatos.csv` (~190).
- Dudas: (1) tocino marcado con 'PRODUCTO EDULCOLORANTE' (2:31-2:38) parece rótulo reutilizado por error; (2) saltos de postura en planos largos a mano (1:00-1:26, 2:00-2:30, 13:12-14:04) pueden esconder cortes a 1 fps; (3) fecha del ticket 2026 visible; (4) pico de +3,0 dBFS reportado: revisar recorte; (5) música de fondo bajo la voz en 0-5 min: ambigua.
- Estructura vista: gancho 0-12 s (flash B-roll + cadena + ruleta) → promesa/reglas 12-43 s → 9 lugares con HUD/contador: McDonald's 0:43, Subway 1:45, Starbucks 3:00, Santa Clara 4:56, Carl's Jr 6:11, Little Caesars 7:27, OXXO 9:17, KFC 12:03, tacos 16:14 → pierden el reto a 19:06.

## tomas

# tomas.md — video 07_pCmkB6wJzSI

Fuente: `tomas_v2.csv` (212 filas) cruzada por TC con `tomas_001..007` (numeración de tomas.csv, 205 cortes duros) y `min_*` a 1 fps. Revisadas las 7 hojas de tomas y las 20 hojas min. La descripción de contenido se asigna por tramo; las filas añadidas se detectaron comparando fotogramas consecutivos a 1 fps y llevan ±1 s. TC en m:ss.

| T | inicio | fin | dur s | encuadre | movimiento | corte de entrada | contenido | rol |
|---|---|---|---|---|---|---|---|---|
| T1 | 0:00.00 | 0:00.20 | 0.20 | PPP | mano | inicio | Selfie en coche, ojo a cámara muy cerca (arranque) | A-cámara |
| T2 | 0:00.20 | 0:01.87 | 1.67 | PMC | mano | zoom-transición / whip | Selfie en coche, Daniel habla a cámara (gancho) [cierra el primer plano; selfie en coche] | A-cámara |
| T3 | 0:01.87 | 0:02.40 | 0.53 | detalle | mano | seco con flash blanco | Flash de B-roll de producto con logo de marca en esquina (Starbucks cookie straw / Santa Clara / Carl's Jr / Little Caesars / OXXO / KFC / tacos) | B-roll |
| T4 | 0:02.40 | 0:02.67 | 0.27 | detalle | mano | seco con flash blanco | Flash de B-roll de producto con logo de marca en esquina (Starbucks cookie straw / Santa Clara / Carl's Jr / Little Caesars / OXXO / KFC / tacos) | B-roll |
| T5 | 0:02.67 | 0:03.00 | 0.33 | detalle | mano | seco con flash blanco | Flash de B-roll de producto con logo de marca en esquina (Starbucks cookie straw / Santa Clara / Carl's Jr / Little Caesars / OXXO / KFC / tacos) | B-roll |
| T6 | 0:03.00 | 0:03.34 | 0.33 | detalle | mano | seco con flash blanco | Flash de B-roll de producto con logo de marca en esquina (Starbucks cookie straw / Santa Clara / Carl's Jr / Little Caesars / OXXO / KFC / tacos) | B-roll |
| T7 | 0:03.34 | 0:03.70 | 0.37 | detalle | mano | seco con flash blanco | Flash de B-roll de producto con logo de marca en esquina (Starbucks cookie straw / Santa Clara / Carl's Jr / Little Caesars / OXXO / KFC / tacos) | B-roll |
| T8 | 0:03.70 | 0:04.07 | 0.37 | detalle | mano | seco con flash blanco | Flash de B-roll de producto con logo de marca en esquina (Starbucks cookie straw / Santa Clara / Carl's Jr / Little Caesars / OXXO / KFC / tacos) | B-roll |
| T9 | 0:04.07 | 0:04.61 | 0.53 | detalle | mano | seco con flash blanco | Flash de B-roll de producto con logo de marca en esquina (Starbucks cookie straw / Santa Clara / Carl's Jr / Little Caesars / OXXO / KFC / tacos) | B-roll |
| T10 | 0:04.61 | 0:07.77 | 3.17 | gráfico completo | timelapse | seco | Fondo azul: cadena de logos con $20 x2, $40... $???? (gráfico animado) | gráfico |
| T11 | 0:07.77 | 0:12.38 | 4.60 | gráfico completo | zoom digital | seco | Ruleta de premios morada, gira y se acerca a $5 | gráfico |
| T12 | 0:12.38 | 0:16.62 | 4.24 | PMC | mano | seco | Selfie en terraza con el vaso/tacita; sacude el vaso | A-cámara |
| T13 | 0:16.62 | 0:17.40 | 0.78 | detalle | mano | seco | Mano sostiene papelito escrito 'Mcdonalds' | inserto |
| T14 | 0:17.40 | 0:19.35 | 1.95 | PG | desconocido | whip + humo VFX | Fachada de McDonald's con humo/polvo VFX [entrada de fachada McDonald's con polvo] | B-roll |
| T15 | 0:19.35 | 0:26.53 | 7.17 | PMC | mano | seco | Selfie con vaso verde/gris; entran stickers de logos y luego papelito 'tu mamá es hombre' | A-cámara |
| T16 | 0:26.53 | 0:31.50 | 4.97 | PMC | mano | seco | Daniel a cámara explica la nota (B/N en 0:29-0:31 con palabras) | A-cámara |
| T17 | 0:31.50 | 0:33.07 | 1.57 | PP | mano | seco | Selfie cerca, 'y hasta ahí llegamos' | A-cámara |
| T18 | 0:33.07 | 0:36.27 | 3.20 | PMC | mano | seco | A cámara; papelitos de lugares sobre imagen; 'pero si siguen saliendo' | A-cámara |
| T19 | 0:36.27 | 0:37.34 | 1.07 | PP | mano | seco | A cámara, 'podemos llegar a gastar hasta' | A-cámara |
| T20 | 0:37.34 | 0:43.41 | 6.07 | PMC | mano | seco | A cámara; tarjeta verde $10,000 (0:38); HUD $5 desde 0:40.7 | A-cámara |
| T21 | 0:43.41 | 0:46.45 | 3.04 | POV | mano | seco | POV mostrador McDonald's mirando al techo, pidiendo (nombre JDANIEL/VENDEDOR) | acción |
| T22 | 0:46.45 | 0:48.15 | 1.70 | PP | mano | seco | Selfie mirando hacia arriba en mostrador McD; 'gracias' | acción |
| T23 | 0:48.15 | 0:57.89 | 9.74 | PMC | mano | seco | Selfie en McD, risa tapándose la boca (B/N 0:48-0:50) | reacción |
| T24 | 0:57.89 | 0:58.33 | 0.43 | PMC | mano | seco | Selfie en McD con Jonathan; edulcolorante gratis; charla | A-cámara |
| T25 | 0:58.33 | 1:00.83 | 2.50 | PMC | mano | seco | Selfie en McD con Jonathan; edulcolorante gratis; charla | A-cámara |
| T26 | 1:00.83 | 1:01.96 | 1.14 | PMC | mano | seco | Selfie en McD con Jonathan; edulcolorante gratis; charla | A-cámara |
| T27 | 1:01.96 | 1:06.63 | 4.67 | PMC | mano | seco | Selfie en McD con Jonathan; edulcolorante gratis; charla | A-cámara |
| T28 | 1:06.63 | 1:07.10 | 0.47 | PMC | mano | seco | Selfie en McD con Jonathan; edulcolorante gratis; charla | A-cámara |
| T29 | 1:07.10 | 1:08.40 | 1.30 | PMC | mano | seco | Selfie en McD con Jonathan; edulcolorante gratis; charla | A-cámara |
| T30 | 1:08.40 | 1:12.87 | 4.47 | PMC | mano | seco | Selfie en McD con Jonathan; edulcolorante gratis; charla | A-cámara |
| T31 | 1:12.87 | 1:13.34 | 0.47 | PMC | mano | seco | Selfie en McD con Jonathan; edulcolorante gratis; charla | A-cámara |
| T32 | 1:13.34 | 1:26.65 | 13.31 | PMC | mano | seco | Selfie en McD con Jonathan; edulcolorante gratis; charla | A-cámara |
| T33 | 1:26.65 | 1:28.56 | 1.90 | PMC | mano | seco | Selfie en McD con Jonathan; edulcolorante gratis; charla | A-cámara |
| T34 | 1:28.56 | 1:31.62 | 3.07 | PMC | mano | seco | Selfie en McD con Jonathan; edulcolorante gratis; charla | A-cámara |
| T35 | 1:31.62 | 1:32.12 | 0.50 | PMC | mano | seco | Selfie en McD con Jonathan; edulcolorante gratis; charla | A-cámara |
| T36 | 1:32.12 | 1:32.79 | 0.67 | PMC | mano | seco | Selfie en McD con Jonathan; edulcolorante gratis; charla | A-cámara |
| T37 | 1:32.79 | 1:34.69 | 1.90 | PMC | mano | seco | Selfie en McD con Jonathan; edulcolorante gratis; charla | A-cámara |
| T38 | 1:34.69 | 1:39.80 | 5.11 | PMC | mano | seco | Conduciendo / en coche con Jonathan, saca papelito (Subway) | acción |
| T38b [AÑADIDO] | 1:36.50 | - | - | PM | mano | seco | Jonathan en coche (cabina iluminada) tras el POV oscuro del vaso (±1 s) | acción |
| T39 | 1:39.80 | 1:42.44 | 2.64 | PMC | mano | seco | Conduciendo / en coche con Jonathan, saca papelito (Subway) | acción |
| T40 | 1:42.44 | 1:44.87 | 2.43 | PMC | mano | seco | Conduciendo / en coche con Jonathan, saca papelito (Subway) | acción |
| T41 | 1:44.87 | 1:46.41 | 1.54 | PMC | mano | seco | Conduciendo / en coche con Jonathan, saca papelito (Subway) | acción |
| T42 | 1:46.41 | 2:00.05 | 13.65 | POV | mano | seco | POV mostrador Subway desde abajo (ventiladores), pide algo de 10 pesos | acción |
| T43 | 2:00.05 | 2:01.95 | 1.90 | PMC | mano | seco | Selfie en gasolinera con Jonathan, ticket/tocino de Subway | A-cámara |
| T44 | 2:01.95 | 2:02.99 | 1.03 | PMC | mano | seco | Selfie en gasolinera con Jonathan, ticket/tocino de Subway | A-cámara |
| T45 | 2:02.99 | 2:09.30 | 6.31 | PMC | mano | seco | Selfie en gasolinera con Jonathan, ticket/tocino de Subway | A-cámara |
| T46 | 2:09.30 | 2:10.43 | 1.13 | PMC | mano | seco | Selfie en gasolinera con Jonathan, ticket/tocino de Subway | A-cámara |
| T47 | 2:10.43 | 2:11.06 | 0.63 | PMC | mano | seco | Selfie en gasolinera con Jonathan, ticket/tocino de Subway | A-cámara |
| T48 | 2:11.06 | 2:12.03 | 0.97 | PMC | mano | seco | Selfie en gasolinera con Jonathan, ticket/tocino de Subway | A-cámara |
| T49 | 2:12.03 | 2:17.60 | 5.57 | PMC | mano | seco | Selfie en gasolinera con Jonathan, ticket/tocino de Subway | A-cámara |
| T49b [AÑADIDO] | 2:15.80 | - | - | PP | mano | zoom/whip | Jonathan acerca el ticket de Subway a cámara (±1 s) | acción |
| T50 | 2:17.60 | 2:20.94 | 3.34 | PMC | mano | disolvencia/desenfoque | Selfie en gasolinera con Jonathan, ticket/tocino de Subway [ticket Subway pasa de cerca a borroso] | A-cámara |
| T51 | 2:20.94 | 2:25.15 | 4.20 | PMC | mano | seco | Selfie en gasolinera con Jonathan, ticket/tocino de Subway | A-cámara |
| T52 | 2:25.15 | 2:25.71 | 0.57 | PMC | mano | seco | Selfie en gasolinera con Jonathan, ticket/tocino de Subway | A-cámara |
| T53 | 2:25.71 | 2:26.31 | 0.60 | PMC | mano | seco | Selfie en gasolinera con Jonathan, ticket/tocino de Subway | A-cámara |
| T54 | 2:26.31 | 2:29.82 | 3.50 | PMC | mano | seco | Selfie en gasolinera con Jonathan, ticket/tocino de Subway | A-cámara |
| T55 | 2:29.82 | 2:31.15 | 1.34 | PMC | mano | seco | Selfie en gasolinera con Jonathan, ticket/tocino de Subway | A-cámara |
| T56 | 2:31.15 | 2:39.43 | 8.27 | PMC | mano | seco | Exterior tienda, Jonathan prueba el tocino; Daniel cierra 'por 10 pesos' | A-cámara |
| T57 | 2:39.43 | 2:40.49 | 1.07 | PMC | mano | seco | Exterior tienda, Jonathan prueba el tocino; Daniel cierra 'por 10 pesos' | A-cámara |
| T58 | 2:40.49 | 2:41.50 | 1.00 | PMC | mano | seco | Exterior tienda, Jonathan prueba el tocino; Daniel cierra 'por 10 pesos' | A-cámara |
| T59 | 2:41.50 | 2:44.03 | 2.54 | PMC | mano | seco | Exterior tienda, Jonathan prueba el tocino; Daniel cierra 'por 10 pesos' | A-cámara |
| T60 | 2:44.03 | 2:45.83 | 1.80 | PMC | mano | seco | Exterior tienda, Jonathan prueba el tocino; Daniel cierra 'por 10 pesos' | A-cámara |
| T61 | 2:45.83 | 2:49.37 | 3.54 | PMC | mano | seco | Exterior tienda, Jonathan prueba el tocino; Daniel cierra 'por 10 pesos' | A-cámara |
| T62 | 2:49.37 | 2:49.80 | 0.43 | PMC | mano | seco | Dos en plano con texto 'SE BUSCAN (SE FUGARON)' B/N viñeteado | meme/clip |
| T63 | 2:49.80 | 2:52.24 | 2.44 | PMC | mano | seco | Dos en plano con texto 'SE BUSCAN (SE FUGARON)' B/N viñeteado | meme/clip |
| T64 | 2:52.24 | 3:01.48 | 9.24 | detalle | mano | seco | Mano saca papelito del vaso dentro del coche (Starbucks) | acción |
| T65 | 3:01.48 | 3:08.62 | 7.14 | detalle | mano | seco | Mano saca papelito del vaso dentro del coche (Starbucks) | acción |
| T66 | 3:08.62 | 3:11.59 | 2.97 | detalle | mano | seco | Mano saca papelito del vaso dentro del coche (Starbucks) | acción |
| T67 | 3:11.59 | 3:17.96 | 6.37 | PMC | mano | seco | Selfie en coche conduciendo; hacia Starbucks | A-cámara |
| T68 | 3:17.96 | 3:21.70 | 3.74 | POV | mano | seco | POV conduciendo, entrando a drive-thru | B-roll |
| T69 | 3:21.70 | 3:31.48 | 9.78 | POV | mano | seco | POV conduciendo, entrando a drive-thru | B-roll |
| T70 | 3:31.48 | 3:33.08 | 1.60 | PMC | mano | seco | Selfie en coche en drive-thru, diálogo con barista (rótulos JDANIEL/VENDEDORA) | acción |
| T71 | 3:33.08 | 3:34.08 | 1.00 | PP | mano | seco | Reacción en coche (cara de sorpresa), seguir pidiendo | reacción |
| T72 | 3:34.08 | 3:38.78 | 4.70 | PP | mano | seco | Reacción en coche (cara de sorpresa), seguir pidiendo | reacción |
| T73 | 3:38.78 | 3:50.66 | 11.88 | PP | mano | seco | Reacción en coche (cara de sorpresa), seguir pidiendo | reacción |
| T74 | 3:50.66 | 3:52.00 | 1.33 | PP | mano | seco | Reacción en coche (cara de sorpresa), seguir pidiendo | reacción |
| T75 | 3:52.00 | 3:55.40 | 3.40 | PMC | mano | seco | A cámara en coche, 'vamos a pagar' | A-cámara |
| T76 | 3:55.40 | 3:59.21 | 3.80 | PMC | mano | seco | A cámara en coche, 'vamos a pagar' | A-cámara |
| T77 | 3:59.21 | 4:02.24 | 3.04 | PMC | mano | seco | A cámara en coche, 'vamos a pagar' | A-cámara |
| T78 | 4:02.24 | 4:05.38 | 3.14 | detalle | mano | seco | Ticket / cookie straw Starbucks (PRODUCTO COOKIE STRAW) | inserto |
| T79 | 4:05.38 | 4:09.08 | 3.70 | detalle | mano | seco | Ticket / cookie straw Starbucks (PRODUCTO COOKIE STRAW) | inserto |
| T80 | 4:09.08 | 4:13.85 | 4.77 | detalle | mano | seco | Manos abren y muestran la cookie straw | acción |
| T81 | 4:13.85 | 4:17.86 | 4.00 | detalle | mano | seco | Manos abren y muestran la cookie straw | acción |
| T82 | 4:17.86 | 4:19.20 | 1.34 | detalle | mano | seco | Manos abren y muestran la cookie straw | acción |
| T83 | 4:19.20 | 4:23.26 | 4.06 | PG | desconocido | desenfoque | Fachada Starbucks con tarjeta REGLAS [entrada de fachada Starbucks con tarjeta REGLAS] | gráfico |
| T84 | 4:23.26 | 4:25.77 | 2.50 | PMC | mano | seco | Jonathan prueba la cookie straw, califica 8/10 | acción |
| T85 | 4:25.77 | 4:28.37 | 2.60 | PMC | mano | seco | Jonathan prueba la cookie straw, califica 8/10 | acción |
| T86 | 4:28.37 | 4:28.87 | 0.50 | PMC | mano | seco | Jonathan prueba la cookie straw, califica 8/10 | acción |
| T87 | 4:28.87 | 4:35.98 | 7.11 | PMC | mano | seco | Jonathan prueba la cookie straw, califica 8/10 | acción |
| T88 | 4:35.98 | 4:38.81 | 2.84 | PMC | mano | seco | Jonathan prueba la cookie straw, califica 8/10 | acción |
| T89 | 4:38.81 | 4:45.58 | 6.77 | PMC | mano | seco | Jonathan prueba la cookie straw, califica 8/10 | acción |
| T90 | 4:45.58 | 4:50.62 | 5.04 | PMC | mano | seco | Daniel prueba en coche; brillo/fuego en cara | acción |
| T91 | 4:50.62 | 4:53.09 | 2.47 | PMC | mano | seco | Coche: saca siguiente papelito (Santa Clara); papelito 'tu mamá es hombre' (4:51); filtro rojo (4:53) | acción |
| T92 | 4:53.09 | 4:55.66 | 2.57 | PMC | mano | seco | Coche: saca siguiente papelito (Santa Clara); papelito 'tu mamá es hombre' (4:51); filtro rojo (4:53) | acción |
| T93 | 4:55.66 | 4:59.83 | 4.17 | PMC | mano | seco | Coche: saca siguiente papelito (Santa Clara); papelito 'tu mamá es hombre' (4:51); filtro rojo (4:53) | acción |
| T94 | 4:59.83 | 5:03.44 | 3.60 | PMC | mano | seco | Llegando a Santa Clara; HUD $10 | B-roll |
| T95 | 5:03.44 | 5:17.05 | 13.61 | POV | mano | seco | POV mostrador Santa Clara mirando al techo, pide paleta | acción |
| T96 | 5:17.05 | 5:19.92 | 2.87 | PMC | mano | seco | Selfie exterior Santa Clara, ticket y paleta (PRODUCTO PALETA DE HIELO) | A-cámara |
| T97 | 5:19.92 | 5:22.19 | 2.27 | PMC | mano | seco | Selfie exterior Santa Clara, ticket y paleta (PRODUCTO PALETA DE HIELO) | A-cámara |
| T98 | 5:22.19 | 5:24.69 | 2.50 | PMC | mano | seco | Selfie exterior Santa Clara, ticket y paleta (PRODUCTO PALETA DE HIELO) | A-cámara |
| T99 | 5:24.69 | 5:27.13 | 2.44 | PMC | mano | seco | Selfie exterior Santa Clara, ticket y paleta (PRODUCTO PALETA DE HIELO) | A-cámara |
| T100 | 5:27.13 | 5:35.20 | 8.07 | PMC | mano | seco | Selfie exterior con Jonathan; tarjetas $40 → $1,000 | A-cámara |
| T101 | 5:35.20 | 5:39.54 | 4.34 | PMC | mano | seco | Selfie exterior con Jonathan; tarjetas $40 → $1,000 | A-cámara |
| T101b [AÑADIDO] | 5:35.90 | - | - | PMC | mano | whip (desenfoque) | Jonathan come la paleta tras panorámica borrosa de árboles (±1 s) | reacción |
| T102 | 5:39.54 | 5:40.24 | 0.70 | PMC | mano | seco | Jonathan come la paleta (B/N 5:40; meme gato 5:45; texto 5:50) | reacción |
| T103 | 5:40.24 | 5:45.28 | 5.04 | PMC | mano | seco | Jonathan come la paleta (B/N 5:40; meme gato 5:45; texto 5:50) | reacción |
| T104 | 5:45.28 | 5:49.62 | 4.34 | PMC | mano | seco | Jonathan come la paleta (B/N 5:40; meme gato 5:45; texto 5:50) | reacción |
| T105 | 5:49.62 | 5:52.38 | 2.77 | PMC | mano | seco | Jonathan come la paleta (B/N 5:40; meme gato 5:45; texto 5:50) | reacción |
| T106 | 5:52.38 | 5:55.89 | 3.50 | PMC | mano | seco | Coche: cup, siguiente lugar; contador $40→$160 | acción |
| T107 | 5:55.89 | 6:09.80 | 13.91 | PMC | mano | seco | Coche: cup, siguiente lugar; contador $40→$160 | acción |
| T107b [AÑADIDO] | 6:00.80 | - | - | detalle | mano | seco | Mano muestra papelito 'Carl's Jr' en el coche (±1 s) | inserto |
| T107c [AÑADIDO] | 6:03.80 | - | - | PMC | mano | seco | Jonathan en coche, 'manejo en el humito' (±1 s) | acción |
| T108 | 6:09.80 | 6:10.77 | 0.97 | PMC | mano | seco | Coche: cup, siguiente lugar; contador $40→$160 | acción |
| T109 | 6:10.77 | 6:20.85 | 10.08 | PMC | mano | seco | Coche: cup, siguiente lugar; contador $40→$160 | acción |
| T109b [AÑADIDO] | 6:16.90 | - | - | detalle | mano | seco | Jalapeño poppers en caja con salsa (PRODUCTO JALAPEÑO POPERS) (±1 s) | inserto |
| T110 | 6:20.85 | 6:21.92 | 1.07 | PMC | mano | seco | Mesa Carl's Jr: Daniel con papelito; PRODUCTO JALAPEÑO POPERS; captura Google Traductor (6:21) | A-cámara |
| T111 | 6:21.92 | 6:36.80 | 14.88 | PMC | mano | seco | Mesa Carl's Jr: Daniel con papelito; PRODUCTO JALAPEÑO POPERS; captura Google Traductor (6:21) | A-cámara |
| T112 | 6:36.80 | 6:40.37 | 3.57 | PMC | mano | seco | Mesa Carl's Jr: Daniel con papelito; PRODUCTO JALAPEÑO POPERS; captura Google Traductor (6:21) | A-cámara |
| T113 | 6:40.37 | 6:44.44 | 4.07 | PMC | mano | seco | Mesa Carl's Jr: Daniel con papelito; PRODUCTO JALAPEÑO POPERS; captura Google Traductor (6:21) | A-cámara |
| T114 | 6:44.44 | 6:51.68 | 7.24 | PMC | mano | seco | Mesa Carl's Jr: Daniel con papelito; PRODUCTO JALAPEÑO POPERS; captura Google Traductor (6:21) | A-cámara |
| T115 | 6:51.68 | 6:56.78 | 5.11 | PMC | mano | seco | Mesa Carl's Jr: Daniel con papelito; PRODUCTO JALAPEÑO POPERS; captura Google Traductor (6:21) | A-cámara |
| T116 | 6:56.78 | 6:58.55 | 1.77 | PMC | mano | seco | Mesa Carl's Jr: Daniel con papelito; PRODUCTO JALAPEÑO POPERS; captura Google Traductor (6:21) | A-cámara |
| T117 | 6:58.55 | 6:59.19 | 0.63 | PMC | mano | seco | Mesa Carl's Jr: Daniel con papelito; PRODUCTO JALAPEÑO POPERS; captura Google Traductor (6:21) | A-cámara |
| T118 | 6:59.19 | 7:06.86 | 7.68 | PMC | mano | seco | Mesa Carl's Jr: Daniel con papelito; PRODUCTO JALAPEÑO POPERS; captura Google Traductor (6:21) | A-cámara |
| T119 | 7:06.86 | 7:14.17 | 7.31 | PMC | mano | seco | Mesa Carl's Jr: sortean con Jonathan, sale Little Caesars | A-cámara |
| T120 | 7:14.17 | 7:26.61 | 12.45 | PMC | mano | seco | Mesa Carl's Jr: sortean con Jonathan, sale Little Caesars | A-cámara |
| T121 | 7:26.61 | 7:33.19 | 6.57 | PMC | mano | seco | Mesa Carl's Jr: sortean con Jonathan, sale Little Caesars | A-cámara |
| T122 | 7:33.19 | 7:36.12 | 2.94 | POV | mano | seco | Coche (pantalla Carplay) y llegada a Little Caesars | B-roll |
| T123 | 7:36.12 | 7:46.90 | 10.78 | POV | mano | seco | POV drive-thru Little Caesars (menú con precios), diálogo | acción |
| T124 | 7:46.90 | 7:49.97 | 3.07 | POV | mano | seco | POV drive-thru Little Caesars (menú con precios), diálogo | acción |
| T125 | 7:49.97 | 7:52.91 | 2.94 | POV | mano | seco | POV drive-thru Little Caesars (menú con precios), diálogo | acción |
| T126 | 7:52.91 | 7:54.21 | 1.30 | PMC | fija | seco | Terraza: Jonathan abre el paquete naranja y pizza (PRODUCTO PAQUETE NARANJA) | acción |
| T127 | 7:54.21 | 7:55.51 | 1.30 | PMC | fija | seco | Terraza: Jonathan abre el paquete naranja y pizza (PRODUCTO PAQUETE NARANJA) | acción |
| T128 | 7:55.51 | 7:56.74 | 1.24 | PMC | fija | seco | Terraza: Jonathan abre el paquete naranja y pizza (PRODUCTO PAQUETE NARANJA) | acción |
| T129 | 7:56.74 | 8:05.58 | 8.84 | PMC | fija | seco | Terraza: Jonathan abre el paquete naranja y pizza (PRODUCTO PAQUETE NARANJA) | acción |
| T130 | 8:05.58 | 8:07.92 | 2.34 | detalle | mano | seco | Pizza Little Caesars en caja, cenital | B-roll |
| T131 | 8:07.92 | 8:11.26 | 3.34 | detalle | mano | seco | Pizza Little Caesars en caja, cenital | B-roll |
| T132 | 8:11.26 | 8:12.20 | 0.94 | detalle | mano | seco | Pizza Little Caesars en caja, cenital | B-roll |
| T133 | 8:12.20 | 8:15.36 | 3.16 | detalle | mano | whip | Pizza Little Caesars en caja, cenital [giro rápido de cámara en la pizza] | B-roll |
| T134 | 8:15.36 | 8:16.66 | 1.30 | PMC | mano | seco | Terraza: Jonathan/Daniel comen pizza y palitos | A-cámara |
| T135 | 8:16.66 | 8:21.27 | 4.60 | PMC | mano | seco | Terraza: Jonathan/Daniel comen pizza y palitos | A-cámara |
| T136 | 8:21.27 | 8:23.57 | 2.30 | PMC | mano | seco | Terraza: Jonathan/Daniel comen pizza y palitos | A-cámara |
| T137 | 8:23.57 | 8:25.97 | 2.40 | PMC | mano | seco | Terraza: Jonathan/Daniel comen pizza y palitos | A-cámara |
| T138 | 8:25.97 | 8:29.71 | 3.74 | PMC | mano | seco | Terraza: Jonathan/Daniel comen pizza y palitos | A-cámara |
| T139 | 8:29.71 | 8:32.45 | 2.74 | PMC | mano | seco | Terraza: Jonathan/Daniel comen pizza y palitos | A-cámara |
| T140 | 8:32.45 | 8:38.78 | 6.34 | PMC | mano | seco | Terraza: Jonathan/Daniel comen pizza y palitos | A-cámara |
| T140b [AÑADIDO] | 8:36.90 | - | - | detalle | mano | seco | Mano de Jonathan con envoltura de los palitos (±1 s) | B-roll |
| T141 | 8:38.78 | 8:53.27 | 14.48 | PMC | mano | seco | Terraza: Jonathan/Daniel comen pizza y palitos | A-cámara |
| T141b [AÑADIDO] | 8:41.00 | - | - | PP | zoom digital | zoom-transición | Punch-in a Daniel con '+2,000 CAL' (±1 s) | A-cámara |
| T141c [AÑADIDO] | 8:42.00 | - | - | PM | fija | seco | Vuelve al plano abierto de la mesa en terraza (±1 s) | A-cámara |
| T141d [AÑADIDO] | 8:51.30 | - | - | PMC | zoom digital | zoom-transición (golpe 531,5 s) | Desenfoque radial: de la mesa de terraza a Daniel a cámara con fondo negro y tarjeta $320 x2 (±1 s) | A-cámara |
| T142 | 8:53.27 | 8:57.00 | 3.74 | PMC | zoom digital | falso positivo (FP) | Zoom-transición, Daniel a cámara con bg negro; tarjeta $320 x2 [cambio solo de tarjeta verde $320 x2 sobre el mismo plano (8:52-8:56)] | A-cámara |
| T143 | 8:57.00 | 9:16.96 | 19.95 | PM | mano | seco | Jonathan de pie con el vaso, saca papelito (OXXO) | acción |
| T143b [AÑADIDO] | 9:04.60 | - | - | PMC | mano | seco | Selfie cerca con Jonathan, HUD OXXO $320 (±1 s) | A-cámara |
| T144 | 9:16.96 | 9:23.76 | 6.81 | PMC | mano | seco | Selfie noche con Jonathan; HUD OXXO $320 | A-cámara |
| T145 | 9:23.76 | 9:29.54 | 5.77 | PG | mano | seco | Exterior OXXO de noche, Jonathan entra a la tienda | B-roll |
| T146 | 9:29.54 | 9:31.84 | 2.30 | PG | mano | seco | Exterior OXXO de noche, Jonathan entra a la tienda | B-roll |
| T147 | 9:31.84 | 9:42.32 | 10.48 | PMC | fija | seco | Mesa con Jonathan, snacks del OXXO | A-cámara |
| T148 | 9:42.32 | 9:43.62 | 1.30 | PMC | fija | seco | Dos en mesa; ticket del OXXO (9:44) | A-cámara |
| T149 | 9:43.62 | 9:49.52 | 5.91 | PMC | fija | seco | Dos en mesa; ticket del OXXO (9:44) | A-cámara |
| T150 | 9:49.52 | 9:50.32 | 0.80 | PMC | fija | seco | Dos en mesa; ticket del OXXO (9:44) | A-cámara |
| T151 | 9:50.32 | 9:51.29 | 0.97 | PMC | fija | seco | Reacciones: 'es un robo' (B/N 9:55) | reacción |
| T152 | 9:51.29 | 9:57.83 | 6.54 | PMC | fija | seco | Reacciones: 'es un robo' (B/N 9:55) | reacción |
| T153 | 9:57.83 | 10:20.62 | 22.79 | PMC | fija | seco | Reacciones: 'es un robo' (B/N 9:55) | reacción |
| T154 | 10:20.62 | 10:22.96 | 2.34 | PM | fija | seco | Dos en mesa, reparten snacks, cámara B fija | A-cámara |
| T155 | 10:22.96 | 10:59.86 | 36.90 | PP | mano | seco | Selfie cerca, 'tardar toda la noche' | A-cámara |
| T156 | 10:59.86 | 11:03.36 | 3.50 | PM | fija | seco | Dos en mesa comiendo dulces; $640 (10:25) | A-cámara |
| T157 | 11:03.36 | 11:05.63 | 2.27 | PP | mano | falso positivo (FP) | Selfie cerca con Jonathan; confeti (11:03) [flash blanco y confeti sobre mismo selfie (11:03)] | A-cámara |
| T158 | 11:05.63 | 11:07.03 | 1.40 | PP | mano | falso positivo (FP) | Selfie cerca con Jonathan; confeti (11:03) [fin del confeti, mismo selfie (11:05)] | A-cámara |
| T159 | 11:07.03 | 11:08.13 | 1.10 | detalle | mano | seco | Mesa: paquetes vacíos (cenital) | B-roll |
| T160 | 11:08.13 | 11:23.78 | 15.65 | detalle | mano | seco | Mesa: paquetes vacíos (cenital) | B-roll |
| T160b [AÑADIDO] | 11:14.60 | - | - | PMC | fija | seco | Jonathan sentado en silla, 'no te sientes muy acelerado' (±1 s) | reacción |
| T161 | 11:23.78 | 11:26.72 | 2.94 | PMC | fija | seco | Jonathan en silla (B/N 11:20) 'azúcar que un diabético' | reacción |
| T162 | 11:26.72 | 11:36.76 | 10.04 | PP | mano | seco | Daniel selfie, 'ya acabamos este'; $160 → $640 x2 | A-cámara |
| T163 | 11:36.76 | 11:51.48 | 14.71 | PP | mano | seco | Daniel selfie, 'ya acabamos este'; $160 → $640 x2 | A-cámara |
| T163b [AÑADIDO] | 11:48.50 | - | - | detalle | zoom digital | zoom-transición | Papelito 'KFC' en la mano, push-in (±1 s) | inserto |
| T164 | 11:51.48 | 12:03.06 | 11.58 | PMC | mano | seco | Sacan papelito: KFC (detalle 11:48) | acción |
| T165 | 12:03.06 | 12:11.50 | 8.44 | POV | mano | seco | Coche llegando a KFC | B-roll |
| T165b [AÑADIDO] | 12:08.80 | - | - | PMC | mano | seco | Jonathan en el coche (de noche), aplausos (±1 s) | reacción |
| T166 | 12:11.50 | 12:17.64 | 6.14 | PMC | mano | seco | Jonathan en coche, 640 pesos de pollo | A-cámara |
| T167 | 12:17.64 | 12:26.75 | 9.11 | PMC | mano | seco | Jonathan en coche, 640 pesos de pollo | A-cámara |
| T168 | 12:26.75 | 12:35.19 | 8.44 | POV | mano | seco | POV drive-thru KFC pidiendo 18 piezas (JDANIEL/VENDEDOR) | acción |
| T169 | 12:35.19 | 12:38.62 | 3.44 | POV | mano | seco | POV drive-thru KFC pidiendo 18 piezas (JDANIEL/VENDEDOR) | acción |
| T170 | 12:38.62 | 12:46.53 | 7.91 | POV | mano | seco | POV drive-thru KFC pidiendo 18 piezas (JDANIEL/VENDEDOR) | acción |
| T171 | 12:46.53 | 12:50.27 | 3.74 | PMC | mano | seco | Selfie Daniel con lentes en coche, 'esto se va a poner bueno' | A-cámara |
| T172 | 12:50.27 | 12:55.67 | 5.41 | PM | fija | seco | Jonathan con cubeta KFC en mesa; $640 (12:52) | A-cámara |
| T173 | 12:55.67 | 12:59.68 | 4.00 | PM | fija | seco | Jonathan con cubeta KFC en mesa; $640 (12:52) | A-cámara |
| T174 | 12:59.68 | 13:01.51 | 1.84 | detalle | mano | seco | Cubeta KFC, pollo con salsas (cenital) | B-roll |
| T175 | 13:01.51 | 13:04.35 | 2.84 | detalle | mano | seco | Cubeta KFC, pollo con salsas (cenital) | B-roll |
| T176 | 13:04.35 | 13:11.66 | 7.31 | detalle | mano | seco | Cubeta KFC, pollo con salsas (cenital) | B-roll |
| T177 | 13:11.66 | 14:04.58 | 52.92 | detalle | mano | seco | Cubeta KFC, pollo con salsas (cenital) | B-roll |
| T178 | 14:04.58 | 14:19.46 | 14.88 | PG | fija | seco | Dos en mesa con cubetas KFC, comiendo | acción |
| T178b [AÑADIDO] | 14:14.70 | - | - | PG | fija | seco | Jonathan solo en silla, plano abierto (±1 s) | reacción |
| T179 | 14:19.46 | 14:27.10 | 7.64 | PG | fija | seco | Dos en mesa con cubetas KFC, comiendo | acción |
| T180 | 14:27.10 | 14:33.74 | 6.64 | detalle | mano | seco | Cubeta KFC con pollo/salsas | B-roll |
| T181 | 14:33.74 | 14:48.92 | 15.18 | PG | fija | seco | Mesa con KFC casi terminado | B-roll |
| T181b [AÑADIDO] | 14:38.80 | - | - | PMC | fija | seco | Jonathan con brazos arriba, 'cómo te sientes' (±1 s) | reacción |
| T182 | 14:48.92 | 15:01.13 | 12.21 | PMC | fija | seco | Jonathan celebra con brazos arriba; resumen | reacción |
| T182b [AÑADIDO] | 14:50.70 | - | - | PM | fija | seco | Jonathan sentado en plano abierto (±1 s) | reacción |
| T182c [AÑADIDO] | 14:53.80 | - | - | detalle | mano | seco | Mesa con vasos y charolas KFC (±1 s) | B-roll |
| T182d [AÑADIDO] | 14:58.80 | - | - | PM | fija | seco | Jonathan sentado, 'ya estábamos hechos caca' (±1 s) | reacción |
| T183 | 15:01.13 | 15:07.67 | 6.54 | PMC | mano | seco | Selfie Daniel, 'me siento más gordo'; $1,280 (15:16) | A-cámara |
| T184 | 15:07.67 | 15:24.42 | 16.75 | PMC | mano | seco | Selfie Daniel, 'me siento más gordo'; $1,280 (15:16) | A-cámara |
| T185 | 15:24.42 | 15:37.00 | 12.58 | detalle | mano | seco | Cubeta vacía KFC | B-roll |
| T186 | 15:37.00 | 16:13.71 | 36.70 | PMC | mano | seco | Selfie con Jonathan, sacan papelito (tacos); $1,280 | A-cámara |
| T187 | 16:13.71 | 16:25.85 | 12.15 | PMC | mano | seco | Selfie con Jonathan, sacan papelito (tacos); $1,280 | A-cámara |
| T188 | 16:25.85 | 16:38.87 | 13.01 | PG | mano | seco | Puesto de tacos de noche, llegada | B-roll |
| T189 | 16:38.87 | 16:51.91 | 13.04 | POV | mano | seco | POV puesto de tacos mirando arriba (TAQUERO/JDANIEL); pide 80 tacos | acción |
| T190 | 16:51.91 | 16:53.95 | 2.04 | POV | mano | seco | POV puesto de tacos mirando arriba (TAQUERO/JDANIEL); pide 80 tacos | acción |
| T191 | 16:53.95 | 16:58.62 | 4.67 | PM | fija | seco | Bolsas de tacos sobre mesa; $1,280 | B-roll |
| T192 | 16:58.62 | 17:00.69 | 2.07 | PM | fija | seco | Bolsas de tacos sobre mesa; $1,280 | B-roll |
| T193 | 17:00.69 | 17:10.50 | 9.81 | PP | mano | seco | Daniel selfie con ticket $1,325, 'nos cobraron la comisión' | A-cámara |
| T194 | 17:10.50 | 17:15.20 | 4.70 | PP | mano | seco | Daniel selfie con ticket $1,325, 'nos cobraron la comisión' | A-cámara |
| T195 | 17:15.20 | 17:15.77 | 0.57 | PM | mano | whip | Desempacando tacos y salsas sobre mesa [mesa de madera de cerca] | acción |
| T196 | 17:15.77 | 17:22.47 | 6.70 | PM | mano | seco | Desempacando tacos y salsas sobre mesa | acción |
| T197 | 17:22.47 | 17:44.63 | 22.16 | PM | mano | seco | Desempacando tacos y salsas sobre mesa | acción |
| T197b [AÑADIDO] | 17:25.70 | - | - | PM | mano | seco | Jonathan de pie junto a la mesa abriendo los tacos (±1 s) | acción |
| T197c [AÑADIDO] | 17:34.70 | - | - | detalle | mano | seco | Bolsitas de salsas y limones (±1 s) | B-roll |
| T198 | 17:44.63 | 18:03.58 | 18.95 | PM | mano | seco | Desempacando tacos y salsas sobre mesa | acción |
| T198b [AÑADIDO] | 17:55.30 | - | - | PM | mano | seco | Jonathan de pie junto a las charolas (±1 s) | acción |
| T199 | 18:03.58 | 18:09.66 | 6.08 | detalle | mano | seco | Charolas de tacos | B-roll |
| T200 | 18:09.66 | 18:24.94 | 15.28 | detalle | mano | seco | Charolas de tacos | B-roll |
| T201 | 18:24.94 | 18:30.14 | 5.20 | PP | mano | seco | Daniel come los tacos, reacciones | A-cámara |
| T202 | 18:30.14 | 18:44.42 | 14.28 | PP | mano | seco | Daniel come los tacos, reacciones | A-cámara |
| T202b [AÑADIDO] | 18:32.80 | - | - | PMC | mano | seco | Daniel habla a cámara tras morder el taco (±1 s) | A-cámara |
| T203 | 18:44.42 | 18:46.63 | 2.21 | PP | mano | seco | Daniel come los tacos, reacciones | A-cámara |
| T204 | 18:46.63 | 18:50.76 | 4.13 | PP | mano | seco | Daniel come los tacos, reacciones | A-cámara |
| T205 | 18:50.76 | 19:00.94 | 10.18 | PP | mano | seco | Daniel come los tacos, reacciones | A-cámara |
| T206 | 19:00.94 | 19:06.04 | 5.10 | PMC | mano | seco | Dos en mesa: pierden el reto; despedida | A-cámara |
| T207 | 19:06.04 | 19:12.78 | 6.74 | detalle | mano | seco | Mesa con tacos sin terminar | B-roll |
| T208 | 19:12.78 | 19:13.40 | 0.62 | PMC | mano | seco | Selfie Daniel + Jonathan, cierre 'gracias por haber visto' | A-cámara |
| T209 | 19:13.40 | 19:24.20 | 10.80 | PMC | mano | whip/desenfoque | Selfie Daniel + Jonathan, cierre 'gracias por haber visto' [cara borrosa antes del cierre] | A-cámara |
| T210 | 19:24.20 | 19:27.77 | 3.57 | PMC | mano | seco | Selfie Daniel + Jonathan, cierre 'gracias por haber visto' | A-cámara |
| T211 | 19:27.77 | 19:31.14 | 3.37 | PMC | mano | seco | Selfie Daniel + Jonathan, cierre 'gracias por haber visto' | A-cámara |
| T212 | 19:31.14 | 19:41.11 | 9.97 | gráfico completo | fija | seco | Tarjeta final: fondo papel, círculo y rectángulo rojos, botón Suscríbete | gráfico |

## Resumen
- Filas en tomas_v2: 212. Falsos positivos (FP): 3 (T142 tarjeta verde sobre mismo plano; T157 y T158 confeti sobre el mismo selfie). Cortes ocultos añadidos [AÑADIDO]: 23 (la mayoría saltos secos dentro de tomas largas de v2 que el detector no marcó; incluyen la transición con desenfoque radial de 8:51,3).
- Nº de tomas reales corregido: 212 - 3 + 23 = 232. Margen ±5: tramos de 1:00-1:26, 2:00-2:30 y 13:12-14:04 son planos largos con cámara en mano donde un salto de postura puede pasar inadvertido a 1 fps.
- Las filas T3-T9 (1,87-4,61 s): flashes de B-roll con logo en esquina; cada una es un corte seco con destello blanco.
- Las hojas tomas_001-007 se revisaron todas. Sin tramos [NO REVISADO] en este archivo.

## Cambios suaves de candidatos.csv confirmados
| TC | qué es |
|---|---|
| 0:23.59-0:23.62 | salida de la pila de stickers (23,5-23,95) y entrada del papelito 'tu mamá es hombre' (24,1) |
| 0:29.26 | corte a plano B/N con la primera palabra gigante 'EL' (29,3) |
| 0:39.94 | aparece el HUD $5 de McDonald's abajo-izquierda (glow verde 39,95-40,6) |
| 0:40.67 | fin del brillo verde del HUD |
| 0:51.05 | salida del blanco y negro (0:48-0:51) |
| 5:45.31 | entra el meme del gato con lentes |
| 10:56.02 / 10:59.89 | cuenta 3-2-1 sobre el plano y cambio a selfie |
| 11:03-11:05 | flash blanco + confeti (marcados FP en T157/T158) |
| 19:00.67-19:03.58 y 19:13.35 | movimientos/desenfoque de cámara en selfies finales |
| resto de candidatos (~190) | coinciden en su mayoría con entrada/salida de tarjetas verdes $, HUD, rótulos PRODUCTO y nombres JDANIEL/VENDEDOR; no verificados uno a uno |

## graficos

# graficos.md — 07_pCmkB6wJzSI

Precisión: gancho a ±0,25 s (4 fps). Los 10 gráficos principales (marcados **[±0,1 s]**) se precisaron con fotogramas a 10 fps extraídos en `evidencia/07_pCmkB6wJzSI/extra/` (g_4.4, g_6.8, g_20.4, g_23.0, g_23.6, g_26.0, g_29.0, g_37.6, g_40.4, g_259.0, g_262.0, g_1170.4). El resto va a ±1 s (1 fps). Palabras citadas de `voz.json` con su TC.

## Estilos recurrentes (descritos una vez)
- **Subtítulos**: texto blanco, sans-serif bold muy pequeño (~3% de alto), centrado abajo, con borde/sombra negro fino, 2-4 palabras por bloque, sin fondo. En diálogos con terceros (desde ~0:44) se añade rótulo de nombre encima: "JDANIEL" (cian) / "VENDEDOR(A)/TAQUERO" (cian-verde), en la misma línea de subtítulo. Palabras resaltadas en amarillo desde ~4:15 (p. ej. "claro que sí", "8/10", "10/10") y de forma frecuente desde 6:36 hasta el final (frases de énfasis completas en amarillo). Aparecen censuras tipo "***" en lugar de groserías (3:48, 5:07, 5:13). Cambio de estilo: arranque sin subtítulos hasta ~4,7 s; desaparecen en 19:31-19:41 (tarjeta final salvo "no importa cuánto tiempo...").
- **Tarjeta de dinero (contador)**: número verde neón con "MXN" pequeño, contorno/brillo verde, el plano se tiñe de verde; con "x2" blanco abajo-centro cuando se duplica. Aparece al inicio de cada restaurante y cuando se habla de la cifra.
- **HUD de restaurante**: arriba-izquierda, cápsula amarilla/negra con logo de la marca y monto ($5.00, $10.0, $20.0, $40, $80.0, $160, $320, $640...). Abajo-izquierda, cadena horizontal de logos con montos que se va rellenando (siluetas negras de lo que falta).
- **Rótulo "PRODUCTO ..."**: caja azul con "PRODUCTO" pequeño y nombre blanco en negrita, abajo-derecha o abajo-centro.

## Gancho (0-31 s)
| entra | sale | dur | qué es | texto literal | posición | tamaño rel. | tipografía/rasgos | color | contorno/sombra | animación entrada/salida | sincronía |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1,75 | 2,45 | 0,7 | logo Starbucks | (logo) | arriba-derecha | 8% | logotipo | verde/blanco | ninguno | corte con la toma | corte T2 (1,87); voz "únicamente" 1,46 |
| 2,40 | 2,70 | 0,3 | logo Santa Clara | (logo) | arriba-derecha | 8% | logo | rosa/blanco | ninguno | corte seco | corte T3; "comida" 2,30 |
| 2,67 | 3,00 | 0,3 | logo Carl's Jr (estrella) | (logo) | arriba-derecha | 7% | logo | amarillo | ninguno | seco | corte T4; "rápida" 2,70 |
| 3,00 | 3,30 | 0,3 | logo Little Caesars | (logo) | arriba-derecha | 8% | logo | negro/naranja | cuadro blanco | seco | corte T5; "por" 3,20 |
| 3,25 | 3,70 | 0,45 | logo OXXO | OXXO | arriba-derecha | 9% | logo | rojo/blanco | ninguno | seco | corte T6 (3,34); "todo" 3,58 |
| 3,70 | 4,07 | 0,4 | logo KFC | KFC | arriba-derecha | 7% | logo circular | rojo/blanco | ninguno | seco | corte T7; "un" 4,02 |
| 4,07 | 4,61 | 0,5 | emoji/sticker taco | (taco) | arriba-derecha | 6% | emoji | amarillo | ninguno | seco | corte T8; "día" 4,30 |
| 4,60 | 7,77 | 3,17 | **[±0,1 s]** cadena de logos con montos | $20, $40, $80, $160, $320, $640, $???, $???? con 'x2' | centro, recorrido horizontal | logos 25% (hasta 8% de alto cada número) | números verde lima con brillo, negrita redondeada; fondo azul | verde lima | brillo exterior | McDonald's pop 4,60-4,70 ($20); Subway 4,90 ($40); Starbucks ~5,30 ($80); Santa Clara ~5,60 ($160); Carl's Jr ~5,90 ($320); Little Caesars 6,20 ($640); OXXO 6,50; KFC 6,70; '$???' 6,80 y '$????' 7,00; la cámara hace paneo a la derecha con desenfoque; sale por corte a ruleta en 7,77 | 'pero' 4,68 ~ McD (4,60); 'cada' 4,84 ~ Subway (4,90); 'presupuesto' 5,92 ~ Santa Clara/Carl's; 'se va a duplicar' 6,68-7,18 ~ '$???' (6,80) y '$????' (7,00); corte T9 en 4,61 |
| 4,60 | 5,50 | 0,9 | **[±0,1 s]** subtítulo inicia: 'pero cada hora' | pero cada hora | abajo-centro | 3% | ver estilo | blanco | borde negro | aparece en 4,60 | 'pero' 4,68; luego 'nuestro presupuesto' 5,50-6,70 y 'se va a duplicar' 6,80-7,70 |
| 7,77 | 12,38 | 4,6 | **[±0,1 s]** ruleta de premios | $0, $8,000, $50, $1,000, $5, $300 | centro, luego zoom hasta llenar | 50% → 150% | ruleta roja con luces doradas, números blancos | multicolor sobre fondo morado | brillo azul al detener | entra en 7,77 con escala creciente y giro (7,8 pequeña con desenfoque, 7,9 tamaño pleno); giro rápido 8,2-9,7; zoom-in al detenerse (10,25); sin salida (corte T11 12,38) | 'Empezando' 8,02 ; 'solo' 9,18 ; '5' 9,64 ; 'pesitos' 10,44 (la ruleta ya está detenida en $5 desde 10,25) |
| 16,62 | 17,40 | 0,8 | papelito de mano | Mcdonalds | centro | 40% | letra manuscrita roja en papel cuadriculado | rosa/blanco | sombra suave | está en cámara (no gráfico) | "McDonald's" 16,62 |
| 17,40 | 19,35 | 1,95 | humo/polvo VFX en fachada | (ninguno) | abajo-izquierda | 35% | nubes beige | beige | ninguno | entra con whip; cámara se acerca al letrero | "Si es que" 18,66 |
| 19,50 | 20,40 | 0,9 | **[±0,1 s]** aro/lupa de resalte y recoloreo del vaso | (ninguno) | izquierda | 12% | aro negro fino; vaso gris pasa a verde brillante | verde | contorno negro | vaso verde 19,50-20,35; vuelve a gris y el aro se desvanece ~20,5-21,0 | 'tacita' 20,22 |
| 20,60 | 23,95 | 3,35 | **[±0,1 s]** pila de stickers de logos | logos Starbucks, Subway, KFC, Carl's Jr, Santa Clara, McDonald's | alrededor de la persona (abajo y arriba) | 8-12% c/u | stickers con borde blanco grueso y sombra | marcas | borde blanco + sombra | pop con desenfoque uno a uno: Starbucks 20,60-20,70; Subway 20,90; KFC 21,00; Carl's Jr 21,20; Santa Clara 21,30; McDonald's cae desde arriba 21,40-21,60; salen 23,40-23,95 con blur (Santa Clara, KFC, Starbucks, Subway, McDonald's el último) | 'tengo' 20,70 ~ Starbucks (20,60); 'todos' 21,08 ; 'restaurantes' 21,60 ~ 6.º sticker; 'ciudad' 23,34 ; salida ~ 'Una' 23,60 |
| 24,10 | 26,45 | 2,35 | **[±0,1 s]** papelito 'tu mamá es hombre' | tu mamá es hombre | centro | 60% ancho | manuscrito azul en hoja rayada rasgada con esquina doblada | azul/blanco | sombra, fondo desenfocado y oscuro | entra desde arriba-izquierda girado/doblado 24,10-24,40 y se alisa; sale por corte en 26,5 (T14, golpe 27,0 s a +0,5 s) | 'nota' 23,90 ; 'dice' 24,40 ; 'tu' 24,82 ; 'hombre' 26,08 |
| 29,30 | 31,3 | 2,0 | **[±0,1 s]** palabras gigantes en B/N | EL / VIDEO / SE ACABA / DE / INMEDIATO | centro | 12% alto | bold sans con trazo cercano a Helvetica, cada palabra en mayúsculas | rosa (flash) → blanco | sombra suave; algunas con desenfoque de entrada | corte duro a B/N en 29,30 con 'EL' (29,30-29,55); 'VIDEO' 29,60-30,00; 'SE ACABA' 30,00-30,40 (entra desenfocada); 'DE' 30,50-30,80; 'INMEDIATO' 30,90-31,3; cada palabra: rosa 0,1 s y luego blanco | 'el' 29,32 (coincide); 'video' 29,46 (gráfico +0,14); 'acaba' 29,98 (coincide con SE ACABA 30,00); 'de' 30,34 (+0,16); 'inmediato' 30,76 (+0,14); candidato 29,26 |
| 33,0 | 36,0 | 3 | papelitos de lugares sobre la imagen | "carlos el peq...", "tu mamá es hombre", "mcdonald's", "tacos" | alrededor de la cara (izq./der./abajo) | 15% c/u | manuscrito azul en papel de cuaderno | azul/blanco | sombra | entran en pop sucesivo | "pero si siguen saliendo restaurantes de comida rápida" ~33,1-36 |
| 37,34 | 39,40 | 2,06 | **[±0,1 s]** tarjeta de dinero | $10,000 MXN | centro (cubre los ojos) | 30% alto | ver estilo | verde neón | brillo verde, plano teñido | card presente desde el corte T20 (37,34); tinte verde 37,80-39,35; card cae borrosa hacia abajo 38,70-38,90 | '10' 37,70 ; 'mil' 37,98 ; 'pesos' 38,22 |
| 39,95 | 43,41 | 3,5 | **[±0,1 s]** HUD inicial McDonald's | $5 + logo (con '-' de cadena) | abajo-izquierda | 5% | mini cápsula | verde/rojo | ninguno | pop con brillo verde 39,95-40,60; permanece hasta el corte a McD (43,41) | 'Así que' 40,04 ; 'bueno' 40,34 ; candidato 39,94 |

## Resto del video (±1 s)
| entra | sale | dur | qué es | texto literal | posición | tamaño rel. | tipografía/rasgos | color | contorno/sombra | animación entrada/salida | sincronía |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0:43 | 0:57 | 14 | HUD McDonald's | $5.00 / $0.00 | arriba-izquierda | 6% | cápsula azul con logo | azul/blanco | sombra | pop-in al entrar en McD | entrada al cambio de lugar |
| 0:44 | 1:00 | 16 | nombres en diálogo | JDANIEL / VENDEDOR | abajo-centro | 3% | cian | cian | negro | texto sobre subtítulo | cada réplica |
| 0:52.5 | 0:56 | 3,5 | rótulo producto | PRODUCTO EDULCOLORANTE | abajo-centro | 6% | caja azul | blanco/azul | sombra | slide-up | "ducolorante" 54,04 |
| 0:56 | 0:58 | 2 | tarjeta de dinero | $0 MXN | centro | 25% | neón | verde | brillo | zoom-in | "cero pesos" 56,44 |
| 1:17 | 1:19 | 2 | tarjeta | $15 MXN | centro/izquierda | 25% | neón | verde | brillo | slide | "café de 15" 1:17,9 |
| 1:26 | 1:28 | 2 | tarjeta + barra de progreso | $5 → $10 x2 + cadena de logos (siluetas) | centro y abajo | 20% | neón, cadena minimalista | verde/negro | brillo | actualiza el monto | "cinco pesos" 1:26 |
| 1:41.5 | 1:45 | 3 | HUD Subway + cadena | $5.00→$10.0 + siluetas | arriba-izq. y abajo | 6% | cápsula | amarillo/verde | sombra | transición del HUD | "10 pesos" 1:43 |
| 1:46 | 2:00 | 14 | HUD Subway + nombres | $10.0 | arriba-izq. | 6% | cápsula | amarillo | sombra | permanece | diálogo |
| 2:23 | 2:24 | 1 | tarjeta | $10 MXN | centro | 25% | neón | verde | brillo | pop | "10 pesos" 2:22 |
| 2:31 | 2:39 | 8 | rótulo producto | PRODUCTO EDULCOLORANTE (reutilizado, parece error de texto: el producto es tocino) | abajo-centro | 6% | caja azul | blanco | sombra | slide-up | "tocino" 2:26 |
| 2:42.5 | 2:45 | 2,5 | tarjeta + cadena | $10 → $20 x2 + logos | centro | 25% | neón | verde | brillo | cambia monto | "vamos" 2:44 |
| 2:49 | 2:51 | 2 | texto sobre B/N | SE BUSCAN (SE FUGARON) | arriba-centro | 5% | serif condensada bold, estilo cartel | blanco | sombra | corte | "Renace Guerreros" ~2:48 |
| 3:00 | 3:06 | 6 | HUD Starbucks + cadena | $10.0 → $20.0 | arriba-izq./abajo | 6% | cápsula verde | verde/blanco | sombra | transición | "Starbucks" 3:02 |
| 3:15 | 3:19 | 4 | tarjeta | $20 MXN → $5 → $10 x2 | centro | 25% | neón | verde | brillo | recuenta | "dar con 20 pesos" 3:15 |
| 3:22 | 3:50 | 28 | HUD Starbucks | $20.0 | arriba-derecha | 6% | cápsula verde | verde/blanco | sombra | permanece | diálogo en drive-thru |
| 4:00 | 4:01 | 1 | tarjeta | $20 MXN | centro | 30% | neón | verde | brillo | zoom | "y panas por 20 pesos" |
| 4:05 | 4:09 | 4 | rótulo producto | PRODUCTO COOKIE STRAW | abajo-centro | 6% | caja azul | blanco | sombra | slide-up | mostrar la cookie straw |
| 4:06 | 4:08 | 2 | HUD | $20.0 + logo Starbucks | arriba-izq. | 6% | cápsula | verde | sombra | pop | |
| 4:19,40 | 4:23,25 | 3,85 | **[±0,1 s]** tarjeta de reglas | REGLAS / comer todos los productos / entre los 2 participantes / o se termina el reto | centro | 25% alto | 'REGLAS' rojo grueso con borde; resto blanco bold 3 líneas; fila de 6 iconos de cubiertos (pixel-art) | rojo/blanco | contorno oscuro; fondo de fachada Starbucks desenfocado y oscurecido | tras whip (259,1-259,3) entra 'REGLAS' con glitch 259,4-259,9; líneas se escriben 259,7-260,4; iconos 259,9-260,2; uno a uno se vuelven grises (4:21,9-4:22,4); sale por corte a 4:23,26 (T84) | 'una regla' 259,08 ; 'es' 259,40 (REGLAS aparece) ; 'nos tenemos' 259,72 ; 'todo' 260,48 ; 'perdemos' ~262,0 ~ iconos grises |
| 4:25 | 4:26 | 1 | tarjeta | $1,000 MXN | centro | 30% | neón | verde | brillo | pop | "de 1000 pesos" 4:24-25 |
| 4:36 | 4:37 | 1 | puntuación | 8/10 | izquierda | 15% | blanco con contorno negro | blanco | contorno + sombra | pop | "ocho" ~4:37 |
| 4:51 | 4:53 | 2 | papelito | tu mamá es hombre | centro | 60% | manuscrito azul | azul/blanco | sombra, fondo desenfocado | reutiliza el del gancho | "sale la frase tu mamá es hombre" 4:51 |
| 4:56 | 5:03 | 7 | HUD Santa Clara + cadena | $10.0 → $20, $40 x2 | arriba-izq./abajo | 6% | cápsula rosa | rosa/blanco | sombra | transición | "Santa Clara" 4:56 |
| 4:59 | 5:01 | 2 | tarjeta | $20 → $40 x2 MXN | centro | 25% | neón | verde | brillo | zoom | |
| 5:22 | 5:25 | 3 | rótulo producto | PRODUCTO PALETA DE HIELO | abajo-izq. | 6% | caja azul | blanco | sombra | slide-up | "paleta" ~5:22 |
| 5:27 | 5:31 | 4 | tarjetas | $40 → $160 x2 → $640 x2 → $1,000 MXN | centro | 25% | neón | verde | brillo | cuenta que sube | "se va a ir duplicando", "1000 pesos" 5:29-31 |
| 5:45 | 5:48 | 3 | meme | gato con lentes (con dedo) | centro-izquierda | 22% | cuadro de imagen con glitch final | color | ninguno | pop-in, desvanece con pixelado | "Es chiquita" 345,50 (5:45,5) |
| 5:50 | 5:52 | 2 | texto + sello | "Es chiquita pero la recuerdas" (palabras amarillas) / EL JONHA 2026 | izquierda, abajo | 12% | serif/sans mixto, "RECUERDAS" mayúsculas amarillo; sello serif pequeño | blanco/amarillo | sombra | aparece letra a letra sobre fondo B/N | "pero" 346,22 |
| 5:55 | 6:00 | 5 | tarjetas | $40 → $80 x2 → $160 | centro | 25% | neón | verde | brillo | | "ya es de 80 pesos" 5:56 |
| 6:00 | 6:01 | 1 | tarjeta | $320 MXN (plano teñido) | centro | 30% | neón | verde | brillo | | |
| 6:01 | 6:10 | 9 | cadena de logos | $5, $10, $20, $40, $80 + siluetas | abajo-izq. | 6% | línea con logos | multicolor | ninguno | crece al sumar Carl's Jr | HUD Carl's Jr |
| 6:13 | 6:57 | 44 | HUD Carl's Jr | $80.0 | arriba-izq. | 6% | cápsula amarilla | amarillo/negro | sombra | intermitente | |
| 6:15 | 6:17 | 2 | tarjeta | $80 MXN | centro | 25% | neón | verde | brillo | | "80 pesos" ~6:16 |
| 6:17 | 6:21 | 4 | rótulo producto | PRODUCTO JALAPEÑO POPERS | abajo-der. | 6% | caja azul | blanco | sombra | slide-up | |
| 6:21 | 6:22 | 1 | captura de pantalla | Google Traductor: JALAPEÑO POPERS → Jalapeños rellenos | pantalla completa | 100% | UI de Google | blanco | ninguno | corte | "jalapeño poppers" ~6:21 |
| 6:31 | 6:36 | 5 | tarjetas | $160 → $320 → $640 → $1280 MXN | centro | 25% | neón | verde | brillo | doble cada segundo | "gastar miles de pesos" ~6:28-30 |
| 6:52 | 6:53 | 1 | puntuación | 10/10 | centro | 20% | neón verde | verde | brillo | pop | "diez de diez" 6:52 |
| 7:01 | 7:03 | 2 | cadena de logos | $5..$80 + siluetas | abajo-izq. | 6% | línea | multicolor | | | |
| 7:13 | 7:16 | 3 | tarjetas | $80 → $160 x2 MXN + cadena $160 Little Caesars | centro/abajo | 25% | neón | verde | brillo | | "160 pesos" ~7:15 |
| 7:18 | 7:21 | 3 | tarjetas | $160 → $320 MXN | centro | 25% | neón | verde | brillo | | "320" ~7:20 |
| 7:36 | 7:49 | 13 | HUD Little Caesars | $160 | arriba-izq. | 6% | cápsula naranja | naranja/blanco | sombra | permanece | |
| 7:53 | 7:55 | 2 | rótulo producto | PRODUCTO PAQUETE NARANJA | abajo-centro | 6% | caja azul | blanco | sombra | | |
| 8:13.5 | 8:15 | 1,5 | tarjeta | $320 MXN | centro | 25% | neón | verde | brillo | | "320 $" 8:13 |
| 8:41 | 8:43 | 2 | contador de calorías | +2,000 CAL | centro | 25% | neón verde | verde | brillo | | "calorías ingeridas" 8:41 |
| 8:52 | 8:56 | 4 | tarjetas | $160 → $320 x2 → $320 x2 | centro | 25% | neón | verde | brillo | | |
| 9:05 | 9:30 | 25 | HUD OXXO + cadena | $320 + logos | arriba-izq./abajo | 6% | cápsula amarilla con logo "ASÍ DE FÁCIL" | rojo/amarillo | sombra | permanece | "320 pesos" 9:07 |
| 9:07 | 9:09 | 2 | tarjeta | $320 MXN | centro | 25% | neón | verde | brillo | | |
| 9:32 | 9:33 | 1 | tarjeta | $320 MXN | centro | 25% | neón | verde | brillo | | |
| 9:58 | 10:21 | 23 | HUD OXXO | $320 | arriba-izq. | 6% | cápsula | rojo/amarillo | | | |
| 10:25 | 10:26 | 1 | tarjeta | $640 MXN | centro | 25% | neón | verde | brillo | | "640 pesos" 10:25 |
| 10:58 | 11:00 | 2 | cuenta regresiva | 3, 1 | centro | 15% | números en amarillo/blanco con borde negro, estilo cartoon | amarillo | contorno | pop | previa a 11:00 |
| 11:03 | 11:06 | 3 | confeti | (confeti) | pantalla completa | 100% | partículas multicolor | multicolor | | cae con flash blanco | ~11:03 |
| 11:29 | 11:32 | 3 | tarjetas | $160 → $640 x2 | centro | 25% | neón | verde | | | |
| 11:48 | 11:54 | 6 | cadena de logos | $5..$320 + $640 KFC | abajo | 6% | línea | multicolor | | | "KFC" 11:42-50 |
| 12:13 | 12:14 | 1 | tarjeta | $640 MXN | centro | 25% | neón | verde | | | "640 pesos de pollo" 12:13 |
| 12:52 | 12:54 | 2 | tarjeta | $640 MXN | centro | 25% | neón | verde | | | |
| 15:16 | 15:17 | 1 | tarjeta | $1,280 MXN | centro | 25% | neón | verde | | | "1280" |
| 15:52 | 15:54 | 2 | tarjeta | $1,280 MXN | centro | 25% | neón | verde | | | "1280 pesos de tacos" 15:52 |
| 16:55 | 16:56 | 1 | tarjeta | $1,280 MXN | centro | 30% | neón | verde | | | |
| 17:59 | 18:06 | 7 | tarjeta | $2,400 MXN | abajo-der. → centro | 30% | neón | verde | | se deforma al desaparecer (18:00) | "irnos al de 2400" 17:59 |
| 19:30,65 | 19:41,11 | 10,5 | **[±0,1 s]** tarjeta final | Suscríbete / no importa cuánto tiempo nos tome, lo lograremos | izquierda | 15% | fondo papel craft cuadriculado; botón 'Suscríbete' redondeado (blanco, luego rojo ~19:33); texto negro con 'lo lograremos' en rojo | rojo/negro | ninguno | corte seco en 19:30,65 (T212); rectángulo rojo 19:30,80; círculo crece 19:30,90-19:31,40; botón 19:31,00; texto aparece con efecto de letras revueltas 19:31,00-19:31,50; cursor hace clic sobre el botón ~19:31,5 | subtítulo 'a una reunión con el' continúa hasta ~19:31,4 sobre la tarjeta; voz termina ~19:30; golpe ninguno |

## Notas
- Marcos "REC/cámara": no se observaron.
- Pixelado/censura: se observa solo en el texto (***), no en imagen.
- Iconos/emojis 3D: logos con borde blanco (stickers) y taco emoji en el gancho; no se vieron emojis 3D.

## roto

# roto.md — rotoscopía, máscaras y recortes (07_pCmkB6wJzSI)

Basado en 1 fps (4 fps en gancho); por eso hay poco detalle de bordes. Columna "observado vs inferido" separa lo que se ve de lo que se supone.

| entra | sale | dur | qué se recorta | delante | detrás | cómo entra/sale | observado vs inferido |
|---|---|---|---|---|---|---|---|
| 0:19,75 | 0:20,75 | ~1 | vaso (tacita) con aro de resalte y color verde | vaso recoloreado | Daniel y fondo | aro negro aparece sobre el vaso; el vaso pasa de gris a verde y vuelve | OBS: aro y recoloreo del vaso. INF: máscara de seguimiento del vaso (tracker) |
| 0:20,75 | 0:23,6 | 2,85 | stickers de logos (Subway, Carl's Jr, Starbucks, KFC, Santa Clara, McDonald's) | stickers con borde blanco y sombra | Daniel y fondo | pop individual; salen con desvanecido | OBS: stickers entre/alrededor de la persona, el de KFC queda parcialmente tapado por la mano (0:23,5, mano delante). a 10 fps (20,4-23,95) los stickers siempre quedan delante de la persona y del vaso, sin recorte; el gesto de la mano (21,5-21,9) coincide en zona con el sticker KFC y no se distingue si queda delante o detrás [NO CONCLUYENTE]. INF: capas simples, sin roto |
| 0:24,0 | 0:26,5 | 2,5 | papelito 'tu mamá es hombre' | papelito | Daniel desenfocado y oscurecido | entra rotando; sale a corte | OBS: fondo desenfocado y más oscuro detrás del papel. INF: desenfoque aplicado a toda la capa de fondo (no hay recorte de persona observable) |
| 0:29,30 | 0:31,30 | 2,0 | B/N con palabras gigantes (EL / VIDEO / SE ACABA / DE / INMEDIATO) | palabras | Daniel en B/N (cuerpo/rostro) | corte duro a B/N en 29,30; palabras entran una a una | OBS (10 fps): el texto queda delante de la cara y el pecho en todos los fotogramas; la mano que cruza (30,6-31,0) no tapa el texto ('DE' 30,50-30,80 se ve completo). No se observa persona delante del texto. INF: capa de texto simple sobre filtro B/N; sin roto |
| 0:33,0 | 0:36,0 | 3 | papelitos de lugares | papelitos | Daniel | pop | OBS: papelitos delante de la cara/torso, sin recorte. INF: capas simples |
| 0:48,0 | 0:51,0 | 3 | B/N parcial | Daniel (B/N) | McD | corte | OBS: toda la imagen en B/N. INF: filtro global, no máscara |
| 2:49,0 | 2:51,0 | 2 | texto 'SE BUSCAN' sobre viñeta | texto | dos personas | corte | OBS: viñeta/borde oscuro y grano; INF: efecto de película global |
| 3:58 | 3:59 | 1 | marco del video rotado y reducido sobre negro | video encogido | fondo negro | transforma el plano completo (escala/rotación) | OBS: pantalla encogida e inclinada. INF: transición con transformación 2D, sin máscara de objeto |
| 4:20 | 4:23 | 3 | tarjeta REGLAS | tarjeta con texto | fachada Starbucks | pop | OBS: texto sobre fachada con oscurecimiento de fondo. INF: capa de gradiente oscuro |
| 4:39 | 4:46 | 7 | brillo/fuego sobre la cara de Daniel | efecto | Daniel | continuo | OBS: resplandor amarillo en cara. INF: overlay de luz, no recorte |
| 5:40 | 5:41 | 1 | B/N de Jonathan con fondo sobreexpuesto | Jonathan (B/N, alto contraste) | cielo blanco | corte | OBS: cielo quemado; INF: filtro de alto contraste global |
| 5:45 | 5:48 | 3 | meme del gato | cuadro del meme (rectangular) | Jonathan, calle | pop; sale con pixelado | OBS: imagen rectangular, sin recorte |
| 5:50 | 5:52 | 2 | texto "Es chiquita pero la recuerdas" | texto | Jonathan B/N | letra a letra | OBS: texto a la izquierda de la persona, sin cruces |
| 11:03 | 11:06 | 3 | confeti | confeti | Daniel | cae | OBS: partículas delante, algunas detrás del brazo (11:04). INF: confeti con máscara de persona [INDIRECTO] |
| 17:59 | 18:05 | 6 | "$2,400 MXN" deformado | texto | Jonathan de pie | texto se deforma al irse | OBS: palabra grande pasa por delante de la persona; en 18:00 el texto aparece detrás de la cabeza de Jonathan? No claro (borroso) [NO CONCLUYENTE] |
| 19:31 | 19:41 | 10 | tarjeta final | tarjeta | — | corte | OBS: gráfico a pantalla completa |

## Resumen
- Persona delante de texto gigante: NO observada (verificado a 10 fps en 'EL VIDEO SE ACABA DE INMEDIATO', 29,3-31,3: texto siempre delante). Las tarjetas verdes ($ MXN) también cubren la cara sin recorte (0:38, 4:00, 5:30, 6:31-6:35, 8:52-8:54, 12:13, 12:52).
- Persona recortada sobre fondo nuevo: no observada. Sticker con borde blanco: sí, solo los logos del gancho (0:20,75-0:23,5) y el emoji de taco (4,07 s).
- Pantallas divididas: ninguna. Congelados con recorte: ninguno observado.
- Desenfoque selectivo de fondo: 0:24-0:26 y 4:51-4:52 (fondo oscurecido/desenfocado tras el papelito).
- Zoom de impacto desenfocado: 8:51 (transición radial).

## sonido

# sonido.md — 07_pCmkB6wJzSI

Sin escuchar el audio: lo que sale de nivel/espectro va marcado [INDIRECTO]; de transcripción [TEXTO]. No se asigna nombre de pistas.

## Sonoridad (`loudness_resumen.txt`)
- Integrada: -14,2 LUFS; rango de sonoridad (LRA): 9,5 LU; pico: 3,0 dBFS (reportado en el resumen; valor positivo, posible recorte/true-peak).
- Media de sonoridad momentánea por minuto (calculada de `loudness.tsv`): min 0: -13,8 · 1: -14,7 · 2: -13,5 · 3: -14,2 · 4: -15,1 · 5: -16,5 · 6: -16,6 · 7: -16,7 · 8: -18,3 · 9: -17,5 · 10: -19,5 · 11: -17,1 · 12: -16,1 · 13: -19,3 · 14: -19,0 · 15: -17,6 · 16: -16,4 · 17: -17,7 · 18: -21,1 · 19: -17,7 LUFS. El inicio (0-4 min) es más fuerte y el tramo de mesa/KFC/comida (8-18) es 3-6 LU más bajo. [INDIRECTO]
- Silencios (`silencios.txt`, umbral del archivo): 3 en todo el video; 11:43,0 (0,85 s), 11:44,1 (0,41 s), 15:48,8 (1,06 s). Casi sin pausas de edición: video editado muy compacto.
- Espectros (`espectro_00..03`, bloques de 5 min, revisados): en todo el video hay energía continua <300 Hz y banda de voz hasta ~3 kHz, sin bandas rítmicas regulares claras. Rasgos [INDIRECTO]: (a) espectro_01 (5-10 min): ráfagas de graves anchos a ~5:48 y ~7:40; hueco oscuro a ~5:50; (b) espectro_02 (10-15 min): franja oscura vertical en ~11:45 (el silencio de 11:43), ráfagas de graves a ~11:50-12:00, ~14:00 y ~14:50; (c) espectro_03 (15-20 min): franjas oscuras a ~15:49 (silencio) y ~15:00; línea tonal fina ~2 kHz entre ~16:15 y ~16:55 (zumbido/ambiente del puesto de tacos); a partir de ~19:30 la energía se vuelve de banda ancha continua desde 20 Hz hasta ~3 kHz, compatible con música de cierre. Sin escuchar, esto no permite distinguir música de ruido de coche o ambiente.
- Cama entre palabras (`cama.tsv`, 238 ventanas de 5 s: fracción de voz, nivel en huecos entre palabras, ritmo): la mayoría de ventanas dice 'voz continua' (sin huecos medibles). Con huecos y nivel medido, 'cama alta sin ritmo' en ~60 ventanas (nivel de huecos entre -8 y -35 dBFS, típicamente ambiente o música suave), 'cama baja' en 2:25, 4:05, 6:45, 6:55, 10:45 y 11:40 (-35 a -39 dBFS: casi silencio ambiente), y 15:45 'huecos casi en silencio: sin música' (-70 dBFS). Cama con ritmo (ritmo_score >=0,35, bpm 86-200): 9:55 (-16 dBFS), 17:25 (-15,5), 18:05 (-13), 19:30 (-17,5) y 19:40 (-15); solo 19:40-19:41 aparece sin voz (fracción de voz 0,00): 'música probable'. `cama_cambios.tsv` (34 cambios): ritmo aparece y desaparece en tramos cortos de 5-10 s (2:40-3:00, 5:25-5:35, 7:35-7:40, 9:25-9:30, 9:55-10:00, 11:55-12:00, 12:45-12:55, 17:25-17:30, 17:40-17:45, 18:05-18:10) y se sostiene al final (19:30, 19:40). [INDIRECTO]
- Contraste con imagen: 7:27-7:29 se ve la pantalla Carplay con música y la voz dice 'estamos escuchando este' [TEXTO]; el cambio de ritmo de 7:35-7:40 sigue a ese momento, así que ese ritmo es música diegética del coche, no de edición. Lo mismo se puede decir de 2:40-3:00 y 12:45-12:55 (en coche). Las ventanas con ritmo en la mesa/KFC/tacos (9:55, 17:25, 18:05) coinciden con movimiento de manos/objetos y podrían ser golpeteo rítmico en la mesa; no se puede afirmar música de edición.
- Transcripción (Whisper): no contiene "(música)"; sí "¡Aplausos, aplausos!" hablado (12:10, [TEXTO]).

## Eventos
| TC | tipo | evidencia | qué pasa en imagen / diálogo |
|---|---|---|---|
| 0:00,4 | voz directa (entrada) | golpes.tsv 0,4 s (+108,6 LU desde silencio) | primer sonido: "En este video..." con selfie en coche |
| 0:01,9-4,6 | golpes/whoosh [INDIRECTO] | cortes de flash cada 0,3-0,5 s (T3-T9) | no hay golpes en golpes.tsv entre 0,4 y 27,0 (nivel casi continuo por voz): el audio de esos destellos no se distingue de la voz |
| 0:04,6-7,7 | voz en off (la cadena de logos) | voz sigue en "pero cada hora..." | whoosh visual del barrido de logos, sin golpe medido |
| 0:07,8-12,3 | gráfico/ruleta | voz "Empezando con tan solo 5 pesitos" | ruleta gira; no hay golpe detectado al detenerse (10,4 s) [INDIRECTO] |
| 0:27,0 | golpe | golpes.tsv 27,0 s (+9,1 LU, -10,4 LUFS) | corte T14 a Daniel (26,53) cuando termina el papelito; "Si sale" 26,40 |
| 0:29,3 | cambio | candidato visual | B/N + palabras: sin golpe medible; [INDIRECTO] se esperaría efecto |
| 1:08,8 / 1:11,6 | golpe | 68,8 (+8,5), 71,6 (+12,1) | picos de voz/risa en McD |
| 1:45-1:47, 1:48-1:50 | golpes | 105,0, 106,7, 108,5, 110,7 | entrada a Subway; risas y sorpresas [INDIRECTO] |
| 2:28,8 | golpe (el más fuerte del tramo) | +18,2 LU | Jonathan: "no, perdón" tras sacar el tocino; reacción/risa [INDIRECTO] |
| 2:39,7 | golpe | +15,4 LU | corte a Daniel con "pues bueno panas por 10 pesos" |
| 4:19,1 | golpe | +11,3 (258,0) | tarjeta REGLAS aparece (4:20) [INDIRECTO] |
| 5:40,6 | golpe | +16,1 LU | B/N de Jonathan "está buena" |
| 5:45,3 | golpe | 345,3 no listado; 344,5 +8,8 | meme gato: sin efecto medido |
| 6:58,8 | golpe | +17,0 LU | Daniel "santa padre" / risa (6:58) [INDIRECTO] |
| 9:16,6 | golpe | +16,7 LU | corte a letrero OXXO (9:17) |
| 10:48,3 | grito/risa | +22,1 LU | reacción en mesa OXXO (10:47-10:49) [INDIRECTO] |
| 11:44,6 | grito/risa | +19,8 LU | "KFC güey" (11:44) |
| 11:43,0-11:44,6 | silencio | silencios.txt (0,85 s y 0,41 s) | pausa breve antes del grito al ver el papelito KFC |
| 12:10 | risa/reacción | [TEXTO] "¡Aplausos, aplausos!" | Jonathan en coche aplaude, frase hablada |
| 12:38 | golpe | +15,2 LU | corte a selfie con lentes |
| 15:48,8 | silencio 1,06 s | silencios.txt | abren el papelito de tacos; "que lo vea la cámara primero" |
| 15:50,2 | golpe | +30,7 LU (el mayor del video) | reacción gritada al saber que serán tacos ("no" 15:50) |
| 16:05,2 | golpe | +21,8 LU | "pues bueno panas" a cámara |
| 18:23,3 | golpe | +15,2 LU | Daniel prueba tacos, grito de asco/risa |
| 19:30,65 | cambio a música (probable) | cama.tsv 19:30 'ritmo -17,5 dB', 19:40 'cama con ritmo: música probable' (fracción de voz 0,00); espectro_03 banda ancha desde ~19:30 | corte a tarjeta final (T212); voz termina ~19:30; la música entra o sube con la tarjeta [INDIRECTO] |

## Música / ducking
- No hay prueba directa de música en la transcripción. Con `cama.tsv`: música de edición probable solo en la tarjeta final (19:30-19:41). En 0-5 min las ventanas con huecos muestran cama alta (-9 a -18 dBFS en 0:10, 3:00, 4:55) sin ritmo: [INDIRECTO] compatible con ambiente intenso o música muy suave bajo la voz (ducking), no concluyente. La caída de ~4-6 LU a partir de 8:00 es compatible con cambio de equipo de grabación (cámara de mesa vs celular). El silencio de 11:43-11:44 (huecos a -39 dBFS) y 15:45 (-70 dBFS) indica que en esos puntos no hay música de fondo.
- Voz en off vs voz directa: solo hay voz directa grabada en escena + voz de Daniel a cámara en gancho; no se observa locución grabada aparte.

## Conteo
- Golpes en `golpes.tsv`: 159 filas; los >=15 LU: 0,4 s, 148,8, 159,7, 340,6, 418,8, 556,6, 648,3, 704,6, 758,0, 950,2, 965,2, 1103,3 (12 en total, casi todos gritos/risas o cortes).


---
# Video 08_Z4koWx6BAp4

## resumen_registro

# resumen_registro.md — 08_Z4koWx6BAp4 "Estuve 30 Horas Dentro de un Tinaco" (21:17)

- **Cobertura**: abiertas todas las hojas: `gancho_1-4`, `min_000-021` (22), `tomas_001-008` (8) y `espectro_00-04` (5), una vez cada una; más 17 hojas extra en `evidencia/08_Z4koWx6BAp4/extra/` (g01-g13, h1-h4 y `h_todos`). Sin tramos `[NO REVISADO]` por falta de imagen.
- **Tomas**: 216 filas v2; 6 falsos positivos (subcortes de 0,17 s dentro de barridos: T5, T10, T80-82, T120) → 210 reales + 25 cortes ocultos añadidos (`T<n>b`) = **235 tomas reales**. Hojas `min_*` descubrieron ocultos en: gancho (triple pantalla pixelada 2,2 s y barrido 5,5 s), insertos de 2-5 s dentro de tomas largas (7:41-7:46, 8:40-8:43, 9:01-9:09, 10:42-10:55, 12:09-12:21, 16:05, 19:32-19:46) y cambios de encuadre en las llamadas (14:38). Toma más larga real: T165 (63,7 s) con 1 cambio de encuadre añadido; sigue larga (14:38-14:57 = 19 s).
- **Gráficos**: 46 filas de gráficos/rótulos/stickers/HUD (más estilo de subtítulos único con 4 excepciones). 14 con entrada a ±0,1 s (★) con fotogramas extra: +24 HORAS (4,4), sticker Bee (18,1), Bob Esponja (24,7), A POCO SI? (40,7), Titanic (2:26,3), QUIERES/QUE ENGORDE/DE NUEVO (4:34,9/4:35,2/4:36,0), DANIEL NORTEÑO (6:01,0), WhatsApp (9:04,5), CENSURADO (13:36,6-13:38,55), @retojorjais (19:32,9), cronómetro 20:05:00 (20:50,0), tarjeta final (21:06,7) y triple pantalla (2,2). Salidas (≈) con ±0,5 s en Bee/Bob/Titanic/REC.
- **Máscaras/roto**: 18 filas; solo 5 con seguimiento/recorte (stickers Bob Esponja, mosaico en boca, rótulos sobre la tapa, CENSURADO); ninguna persona recortada delante de texto; sin fondos reemplazados.
- **Sonido**: 59 eventos/ filas; música continua **no** detectada (solo cierre desde 21:06,7); golpes medidos 36 ≥14 LU, los mayores 7:52,3/7:54,6 (+49-53 LU) y 0:00,4 (+108,7); silencios ≥0,4 s: 8 relevantes. Sonoridad -14,8 LUFS, LRA 8,9, pico +1,0 dBFS.
- **Dudas**: (1) entrada del contador REC (visible ya en 2:08,4; arranque ≈2:07,5-2:08); (2) ventanas de memes 7:48-7:59 (±1 s); (3) rol/rótulo "recorte" del texto sobre la tapa del tinaco: ¿tracking o máscara? no se ve la costura; (4) la transcripción Whisper tiene un hueco de 30 s en 1:24,6-1:53,6 (Daniel en el agua, sin voz transcrita); (5) cortes ocultos con TC ±1 s, no verificados fotograma a fotograma; (6) sin audio no se confirma sonido de transiciones ni efectos de memes.

## tomas

# tomas.md — video 08_Z4koWx6BAp4 (Estuve 30 Horas Dentro de un Tinaco, 21:17)

Fuente: `tomas_v2.csv` (216 filas v2) + 25 cortes ocultos añadidos (`T<n>b`, [AÑADIDO], TC ±1 s, hallados en hojas `min_*`/`gancho_*`). Hojas `tomas_001-008` (211 tomas duras) cotejadas por TC. Contenido de tramos largos de conversación se hereda del tramo observado (1 fps); encuadre/movimiento por tramo, no por toma. TC m:ss.cc.

| T | inicio | fin | dur s | encuadre | movimiento | corte de entrada | contenido | rol |
|---|---|---|---|---|---|---|---|---|
| T1 | 0:00.00 | 0:09.77 | 9.77 | PM/PP | mano | inicio | Selfie junto al tinaco, Daniel a cámara (gancho). Contiene 0-2.2 selfie, 2.2-5.5 triple pantalla pixelada con '+24 HORAS', 5.5-9.77 dolly/zoom hacia el agua del tinaco | A-cámara |
| T1b | 0:02.20 | 0:05.50 | 3.3 | gráfico completo (3 paneles) | timelapse/desconocido | glitch/pixelado [AÑADIDO] | Triple pantalla vertical pixelada (censura) con clips de Daniel comiendo pizza, Daniel en el tinaco y vaso de sopa; '+24 HORAS' 4.4-5.7 con desenfoque | gráfico |
| T1b | 0:05.50 | 0:09.77 | 4.3 | PG→detalle | dron/gimbal (empuje) | whip vertical [AÑADIDO] | Empuje desde el tinaco hasta el agua verde y la manguera naranja | B-roll |
| T2 | 0:09.77 | 0:17.77 | 8.00 | PM | mano | seco | Selfie junto al tinaco hablando; gesto de la mano a 'listos' (17.2 zoom a la cara) | A-cámara |
| T3 | 0:17.77 | 0:19.85 | 2.08 | detalle/PM | mano | seco | Parrilla con hamburguesas y humo; sticker Bee a 18.1-19.5 | B-roll |
| T4 | 0:19.85 | 0:20.02 | 0.17 | PG | mano | whip | Barrido borroso por mesa roja y patio (whip) | B-roll |
| T5 | 0:20.02 | 0:20.18 | 0.17 | PG | mano | whip (FP) | Barrido borroso por mesa roja y patio (whip) | B-roll |
| T6 | 0:20.18 | 0:21.42 | 1.23 | PG | mano | whip | Barrido borroso por mesa roja y patio (whip) | B-roll |
| T7 | 0:21.42 | 0:24.55 | 3.13 | PG | gimbal/zoom digital | seco | Tinaco forrado en plástico; empuje hacia etiqueta YAFED 1200 L | B-roll |
| T8 | 0:24.55 | 0:29.23 | 4.68 | PM | fija | seco | Pared blanca con manguera naranja cayendo al tinaco; sticker Bob Esponja 24.7-26.7 | B-roll |
| T9 | 0:29.23 | 0:29.67 | 0.43 | PG | mano | whip | Barrido borroso del patio hacia Dalí (whip) | B-roll |
| T10 | 0:29.67 | 0:29.83 | 0.17 | PG | mano | whip (FP) | Barrido borroso del patio hacia Dalí (whip) | B-roll |
| T11 | 0:29.83 | 0:31.00 | 1.17 | PM | mano | seco | Dalí con cubrebocas amarillo junto a otro joven; camina por el patio | reacción |
| T12 | 0:31.00 | 0:34.80 | 3.80 | PM | mano | seco | Dalí con cubrebocas amarillo junto a otro joven; camina por el patio | reacción |
| T12b | 0:33.40 | 0:34.80 | 1.4 | detalle | mano | seco [AÑADIDO] | Inserto de manguera dentro del agua del tinaco | B-roll |
| T13 | 0:34.80 | 0:36.55 | 1.75 | PM | mano | whip/desenfoque | Dalí (tras transición borrosa); manguera dentro del agua insertada ~33.4 | reacción |
| T14 | 0:36.55 | 0:38.98 | 2.43 | detalle | fija | seco | Gancho de manguera dentro del agua del tinaco | B-roll |
| T15 | 0:38.98 | 0:41.77 | 2.78 | PM | mano | seco | Dalí con cubrebocas; señor de camisa azul al fondo; 40.6-41.7 giro rápido al señor con 'A POCO SI?' | reacción |
| T16 | 0:41.77 | 0:42.53 | 0.77 | PM/PP | mano | seco | Dalí entrevistado, mano de Daniel con moneda como micrófono (POV) | reacción |
| T17 | 0:42.53 | 0:46.88 | 4.35 | PM/PP | mano | seco | Dalí entrevistado, mano de Daniel con moneda como micrófono (POV) | reacción |
| T18 | 0:46.88 | 0:49.03 | 2.15 | PM/PP | mano | seco | Dalí entrevistado, mano de Daniel con moneda como micrófono (POV) | reacción |
| T19 | 0:49.03 | 0:49.90 | 0.87 | PM/PP | mano | seco | Dalí entrevistado, mano de Daniel con moneda como micrófono (POV) | reacción |
| T20 | 0:49.90 | 0:50.30 | 0.40 | PM/PP | mano | seco | Dalí entrevistado, mano de Daniel con moneda como micrófono (POV) | reacción |
| T21 | 0:50.30 | 0:53.70 | 3.40 | PP | mano | seco | Dalí en blanco y negro (flash B/N ~50.3-50.9); meme perro 52.8 | reacción |
| T22 | 0:53.70 | 0:58.13 | 4.43 | PG/PM | mano | seco | Daniel de cuerpo entero junto al tinaco explica (1200 L) | A-cámara |
| T23 | 0:58.13 | 1:03.07 | 4.93 | PG/PM | mano | seco | Daniel de cuerpo entero junto al tinaco explica (1200 L) | A-cámara |
| T24 | 1:03.07 | 1:03.70 | 0.63 | PM/PP | mano | seco | Daniel sonríe a cámara | A-cámara |
| T25 | 1:03.70 | 1:11.37 | 7.67 | PM | mano | seco | Daniel explica reutilización del agua | A-cámara |
| T26 | 1:11.37 | 1:12.22 | 0.85 | PG | mano | seco | Daniel trepa y entra al tinaco (reacción meme 1:16, sticker Bob Esponja 1:24) | acción |
| T27 | 1:12.22 | 1:15.93 | 3.72 | PG | mano | seco | Daniel trepa y entra al tinaco (reacción meme 1:16, sticker Bob Esponja 1:24) | acción |
| T28 | 1:15.93 | 1:18.90 | 2.97 | PG | mano | seco | Daniel trepa y entra al tinaco (reacción meme 1:16, sticker Bob Esponja 1:24) | acción |
| T29 | 1:18.90 | 1:22.92 | 4.02 | PG | mano | seco | Daniel trepa y entra al tinaco (reacción meme 1:16, sticker Bob Esponja 1:24) | acción |
| T30 | 1:22.92 | 1:25.40 | 2.48 | PG | mano | seco | Daniel trepa y entra al tinaco (reacción meme 1:16, sticker Bob Esponja 1:24) | acción |
| T31 | 1:25.40 | 1:27.48 | 2.08 | PG | mano | seco | Daniel trepa y entra al tinaco (reacción meme 1:16, sticker Bob Esponja 1:24) | acción |
| T32 | 1:27.48 | 1:30.53 | 3.05 | PG | mano | seco | Daniel trepa y entra al tinaco (reacción meme 1:16, sticker Bob Esponja 1:24) | acción |
| T33 | 1:30.53 | 1:39.40 | 8.87 | PM | mano | seco | Daniel ya dentro con teléfono; Dalí a la derecha; meme 'mi compa la primera vez' 1:33 | acción |
| T34 | 1:39.40 | 1:41.03 | 1.63 | PM | mano | seco | Dalí tapándose la boca (reacción) y Daniel dentro del tinaco | reacción |
| T35 | 1:41.03 | 1:41.98 | 0.95 | PM | mano | seco | Dalí tapándose la boca (reacción) y Daniel dentro del tinaco | reacción |
| T36 | 1:41.98 | 1:57.20 | 15.22 | POV | mano | seco | POV interior: pies en agua, manguera llenando; corte oculto a ~1:56 a Dalí | acción |
| T36b | 1:56.00 | 1:57.20 | 1.2 | PM | mano | seco/blanco [AÑADIDO] | Dalí con cubrebocas tapándose boca (reacción) dentro del tramo POV | reacción |
| T37 | 1:57.20 | 1:59.03 | 1.83 | PM | mano | seco | Daniel dentro con teléfono, muestra hora 12:43 | A-cámara |
| T38 | 1:59.03 | 2:29.33 | 30.30 | PM/PP | fija | seco | Teléfono 12:43 en primer plano con viñeta, luego Daniel dentro del tinaco hablando; Titanic+nieve a 2:26 | A-cámara |
| T38b | 2:00.70 | 2:29.33 | 28.6 | PM | fija | desenfoque [AÑADIDO] | Daniel dentro del tinaco habla tras el teléfono 12:43 (la viñeta del teléfono termina ~2:00.7) | A-cámara |
| T39 | 2:29.33 | 2:38.53 | 9.20 | PM | fija | seco | Daniel dentro del tinaco con Dalí a la derecha (predicción de horas, risas) | A-cámara |
| T39b | 2:34.80 | 2:38.53 | 3.7 | PP | mano | seco [AÑADIDO] | Acercamiento a Dalí (mano que empuja cubrebocas) y Daniel riendo; cambio de encuadre ~2:34.8 | reacción |
| T40 | 2:38.53 | 2:40.40 | 1.87 | PM | fija | seco | Daniel señala, ríe; Dalí; 'OH / OTRA VEZ' 2:48 | reacción |
| T41 | 2:40.40 | 2:43.05 | 2.65 | PM | fija | seco | Daniel señala, ríe; Dalí; 'OH / OTRA VEZ' 2:48 | reacción |
| T42 | 2:43.05 | 2:48.20 | 5.15 | PM | fija | seco | Daniel señala, ríe; Dalí; 'OH / OTRA VEZ' 2:48 | reacción |
| T43 | 2:48.20 | 2:49.38 | 1.18 | detalle | fija | whip/desenfoque | Meme/glitch 'HHHH' y paso a interior del tinaco | meme/clip |
| T44 | 2:49.38 | 2:50.25 | 0.87 | detalle | fija | seco | Meme/glitch 'HHHH' y paso a interior del tinaco | meme/clip |
| T45 | 2:50.25 | 2:56.33 | 6.08 | POV | mano | seco | Vista cenital interior: agua subiendo, drenaje negro; Daniel sentado con teléfono | B-roll |
| T46 | 2:56.33 | 3:00.88 | 4.55 | POV | mano | seco | Vista cenital interior: agua subiendo, drenaje negro; Daniel sentado con teléfono | B-roll |
| T47 | 3:00.88 | 3:04.13 | 3.25 | PM | mano | seco | Selfie dentro del tinaco; Dalí asomándose con lente (POV) | A-cámara |
| T47b | 3:09.70 | 3:11.62 | 1.9 | detalle | mano | seco [AÑADIDO] | Pared amarilla/manguera roja tras mirar a Dalí (3:09.7) | B-roll |
| T48 | 3:04.13 | 3:05.63 | 1.50 | PM | mano | seco | Selfie dentro del tinaco; Dalí asomándose con lente (POV) | A-cámara |
| T49 | 3:05.63 | 3:11.62 | 5.98 | PM | mano | seco | Selfie dentro del tinaco; Dalí asomándose con lente (POV) | A-cámara |
| T50 | 3:11.62 | 3:13.92 | 2.30 | POV | mano | seco | Manguera roja y Daniel dentro; Dalí mira por el borde | reacción |
| T51 | 3:13.92 | 3:15.77 | 1.85 | POV | mano | seco | Manguera roja y Daniel dentro; Dalí mira por el borde | reacción |
| T52 | 3:15.77 | 3:17.93 | 2.17 | POV | mano | seco | Manguera roja y Daniel dentro; Dalí mira por el borde | reacción |
| T53 | 3:17.93 | 3:24.30 | 6.37 | PM | mano | seco | Selfie dentro del tinaco: pide agua caliente | A-cámara |
| T54 | 3:24.30 | 3:25.70 | 1.40 | PG | fija | seco | Tinaco en patio y reja (B-roll 3:24), pared de malla | B-roll |
| T55 | 3:25.70 | 3:27.63 | 1.93 | PG | fija | seco | Tinaco en patio y reja (B-roll 3:24), pared de malla | B-roll |
| T56 | 3:27.63 | 3:35.23 | 7.60 | PM | fija | seco | Daniel dentro del tinaco con teléfono 1:19 pm (REC) | A-cámara |
| T57 | 3:35.23 | 3:35.85 | 0.62 | POV | mano | seco | Interior verde/viñeta y patio con Dalí llevando cubetas | B-roll |
| T58 | 3:35.85 | 3:38.05 | 2.20 | POV | mano | seco | Interior verde/viñeta y patio con Dalí llevando cubetas | B-roll |
| T59 | 3:38.05 | 3:41.25 | 3.20 | POV | mano | seco | Interior verde/viñeta y patio con Dalí llevando cubetas | B-roll |
| T60 | 3:41.25 | 3:43.43 | 2.18 | POV | mano | seco | Interior verde/viñeta y patio con Dalí llevando cubetas | B-roll |
| T61 | 3:43.43 | 3:44.38 | 0.95 | PM | mano | seco | Dalí vierte cubeta; Daniel arriba del borde | acción |
| T62 | 3:44.38 | 3:46.28 | 1.90 | PM | mano | seco | Dalí vierte cubeta; Daniel arriba del borde | acción |
| T63 | 3:46.28 | 3:54.60 | 8.32 | POV | mano | seco | POV vertiendo cubeta, piernas en agua, vapor | acción |
| T64 | 3:54.60 | 3:56.18 | 1.58 | POV | mano | seco | POV vertiendo cubeta, piernas en agua, vapor | acción |
| T65 | 3:56.18 | 3:59.25 | 3.07 | POV | mano | seco | POV vertiendo cubeta, piernas en agua, vapor | acción |
| T66 | 3:59.25 | 4:15.72 | 16.47 | PM | fija | seco | Daniel dentro del tinaco a cámara (clima, lluvia, agua caliente) | A-cámara |
| T67 | 4:15.72 | 4:17.92 | 2.20 | PM | fija | seco | Daniel y Dalí: pide comida; 'QUIERES / QUE ENGORDE / DE NUEVO' sobre la tapa | A-cámara |
| T68 | 4:17.92 | 4:18.80 | 0.88 | PM | fija | seco | Daniel y Dalí: pide comida; 'QUIERES / QUE ENGORDE / DE NUEVO' sobre la tapa | A-cámara |
| T69 | 4:18.80 | 4:21.65 | 2.85 | PM | fija | seco | Daniel y Dalí: pide comida; 'QUIERES / QUE ENGORDE / DE NUEVO' sobre la tapa | A-cámara |
| T70 | 4:21.65 | 4:33.57 | 11.92 | PM | fija | seco | Daniel y Dalí: pide comida; 'QUIERES / QUE ENGORDE / DE NUEVO' sobre la tapa | A-cámara |
| T71 | 4:33.57 | 4:34.90 | 1.33 | PM | mano | seco | Dalí en patio, hablan (comida), 4:36.9 | reacción |
| T72 | 4:34.90 | 4:36.95 | 2.05 | PM | mano | seco | Dalí en patio, hablan (comida), 4:36.9 | reacción |
| T73 | 4:36.95 | 4:38.40 | 1.45 | PM | mano | seco | Dalí al volante en el coche (conversación sobre la broma picante) | reacción |
| T74 | 4:38.40 | 4:40.50 | 2.10 | PM | mano | desenfoque/barrido | Dalí al volante en el coche (conversación sobre la broma picante) | reacción |
| T75 | 4:40.50 | 4:43.87 | 3.37 | PM | mano | seco | Dalí al volante en el coche (conversación sobre la broma picante) | reacción |
| T76 | 4:43.87 | 4:46.60 | 2.73 | PM | mano | seco | Dalí al volante en el coche (conversación sobre la broma picante) | reacción |
| T77 | 4:46.60 | 5:07.20 | 20.60 | PM | mano | seco | Dalí al volante en el coche (conversación sobre la broma picante) | reacción |
| T78 | 5:07.20 | 5:09.92 | 2.72 | PM | fija | seco | Letrero del puesto del mercado | B-roll |
| T79 | 5:09.92 | 5:10.08 | 0.17 | PG | mano | seco | Barrido borroso del mercado (secuencia de 4 subcortes de 0,17 s = un solo whip) | B-roll |
| T80 | 5:10.08 | 5:10.25 | 0.17 | PG | mano | falso positivo (FP): subcorte de un mismo barrido | Barrido borroso del mercado (secuencia de 4 subcortes de 0,17 s = un solo whip) | B-roll |
| T81 | 5:10.25 | 5:10.42 | 0.17 | PG | mano | falso positivo (FP): subcorte de un mismo barrido | Barrido borroso del mercado (secuencia de 4 subcortes de 0,17 s = un solo whip) | B-roll |
| T82 | 5:10.42 | 5:10.58 | 0.17 | PG | mano | falso positivo (FP): subcorte de un mismo barrido | Barrido borroso del mercado (secuencia de 4 subcortes de 0,17 s = un solo whip) | B-roll |
| T83 | 5:10.58 | 5:14.18 | 3.60 | PM/PP | mano | seco | Dalí en el mercado hablando | reacción |
| T84 | 5:14.18 | 5:19.27 | 5.08 | PM/PP | mano | seco | Dalí en el mercado hablando | reacción |
| T85 | 5:19.27 | 5:25.47 | 6.20 | POV | mano | seco | POV pierna dentro del tinaco desde arriba (REC) | acción |
| T86 | 5:25.47 | 5:37.12 | 11.65 | PM | mano | seco | Daniel selfie dentro del tinaco hablando (descansar las piernas) | A-cámara |
| T87 | 5:37.12 | 5:40.08 | 2.97 | POV | mano | seco | Pie fuera del tinaco sobre el piso | acción |
| T88 | 5:40.08 | 5:45.10 | 5.02 | POV | mano | seco | POV pierna dentro del tinaco (REC) | acción |
| T89 | 5:45.10 | 5:45.67 | 0.57 | PP | mano | seco | Dalí en mercado pidiendo comida | reacción |
| T90 | 5:45.67 | 5:50.35 | 4.68 | PP | mano | seco | Dalí en mercado pidiendo comida | reacción |
| T91 | 5:50.35 | 5:57.07 | 6.72 | PP | mano | seco | Dalí en mercado hablando a cámara | reacción |
| T92 | 5:57.07 | 6:02.02 | 4.95 | PM | fija | seco | Daniel dentro del tinaco; 'DANIEL NORTEÑO' + Shrek 6:01 | A-cámara |
| T93 | 6:02.02 | 6:02.75 | 0.73 | PM/PP | mano | seco | Dalí camina con bolsas hacia el coche | B-roll |
| T94 | 6:02.75 | 6:05.13 | 2.38 | PM/PP | mano | seco | Dalí camina con bolsas hacia el coche | B-roll |
| T95 | 6:05.13 | 6:06.73 | 1.60 | PM/PP | mano | seco | Dalí camina con bolsas hacia el coche | B-roll |
| T96 | 6:06.73 | 6:10.72 | 3.98 | PM/PP | mano | seco | Dalí camina con bolsas hacia el coche | B-roll |
| T97 | 6:10.72 | 6:30.10 | 19.38 | PM/PP | mano | seco | Dalí en coche habla de la broma (cubrebocas bajado) | reacción |
| T98 | 6:30.10 | 6:50.00 | 19.90 | PM | mano | seco | Dalí entrega bolsas de comida al tinaco; Daniel las recibe | acción |
| T99 | 6:50.00 | 7:06.48 | 16.48 | PP | mano | seco | Daniel con bolsas; destapa comida (REC) | acción |
| T100 | 7:06.48 | 7:19.02 | 12.53 | PP | mano | seco | Daniel saca vaso unicel de sopa | acción |
| T101 | 7:19.02 | 7:30.28 | 11.27 | PM | fija | seco | Daniel con bolillo sobre el borde del tinaco (flash rosa 7:18) | A-cámara |
| T101b | 7:21.50 | 7:30.28 | 8.8 | PM | fija | seco [AÑADIDO] | Daniel con bolillo sobre el tinaco, plano más abierto (7:21.5) | A-cámara |
| T102 | 7:30.28 | 7:39.70 | 9.42 | PM | fija | seco | Daniel come bolillo; pixelado tipo censura 7:37 | acción |
| T103 | 7:39.70 | 7:56.00 | 16.30 | PG | fija | seco | Daniel se mete; tinaco solo con bolillo arriba; memes y subtítulos grandes 7:50-7:58 | meme/clip |
| T103b | 7:41.00 | 7:45.50 | 4.5 | PG | fija | seco [AÑADIDO] | Tinaco solo con bolillo arriba + meme de Dwayne Johnson (7:41) | meme/clip |
| T103b | 7:45.50 | 7:56.00 | 10.5 | PG | fija | zoom-transición [AÑADIDO] | Plano muy abierto del tinaco, luego zoom digital; memes 7:51-7:58 | meme/clip |
| T104 | 7:56.00 | 7:58.50 | 2.50 | PG | zoom digital | zoom-transición | Tinaco con bolillo; paso a cámara cercana | B-roll |
| T105 | 7:58.50 | 8:03.05 | 4.55 | PM | fija | seco | Daniel con bolillo comiendo | A-cámara |
| T106 | 8:03.05 | 8:13.83 | 10.78 | PM | fija | seco | Daniel con bolillo en el borde del tinaco | A-cámara |
| T107 | 8:13.83 | 8:18.60 | 4.77 | PM | fija | seco | Dalí pasa bolsa de bebida | acción |
| T107b | 8:40.85 | 8:43.40 | 2.5 | PM | mano | seco [AÑADIDO] | Inserto de Dalí en el patio con la cámara (8:40.8-8:43.4) | reacción |
| T108 | 8:18.60 | 8:21.13 | 2.53 | PP | fija | seco | Daniel toma agua en bolsa | acción |
| T109 | 8:21.13 | 8:22.98 | 1.85 | PP | fija | seco | Daniel con bolillo y bolsa | A-cámara |
| T110 | 8:22.98 | 8:36.28 | 13.30 | PM | fija | seco | Daniel ríe con Dalí fuera de cuadro (sopa) | A-cámara |
| T111 | 8:36.28 | 8:48.57 | 12.28 | POV | mano | seco | POV sopa en vaso desde dentro del tinaco; inserto Dalí 8:40-8:43 | acción |
| T112 | 8:48.57 | 9:19.40 | 30.83 | PG/PM | fija | seco | Daniel dentro del tinaco (wide) hablando; reporte de vecinos; captura WhatsApp 9:04.5 | A-cámara |
| T112b | 8:51.70 | 9:01.50 | 9.8 | PG | fija | zoom-transición [AÑADIDO] | Plano más abierto del tinaco con Daniel asomando (8:51.7) | A-cámara |
| T112b | 9:01.50 | 9:08.70 | 7.2 | PG | fija | seco [AÑADIDO] | Tinaco en plano abierto y captura WhatsApp desde 9:04.5 (9:01.5) | A-cámara |
| T112b | 9:08.70 | 9:19.40 | 10.7 | PM | fija | seco [AÑADIDO] | Daniel más cerca del borde (9:08.7) | A-cámara |
| T113 | 9:19.40 | 9:23.00 | 3.60 | PM | fija | seco | Daniel dentro del tinaco habla del live | A-cámara |
| T114 | 9:23.00 | 9:35.47 | 12.47 | PM | fija | seco | Daniel dentro del tinaco con manos en el borde | A-cámara |
| T115 | 9:35.47 | 10:00.87 | 25.40 | PP | fija | seco | Dalí contra pared de ladrillo: plan de la alerta sísmica | reacción |
| T116 | 10:00.87 | 10:06.00 | 5.13 | pantalla | fija | seco | Grabación de pantalla del live de TikTok con fondo difuminado | inserto |
| T117 | 10:06.00 | 10:08.73 | 2.73 | PM | mano | seco | Dalí prepara la alerta sísmica junto al tinaco | acción |
| T118 | 10:08.73 | 10:14.78 | 6.05 | PM/detalle | mano | seco | Dalí en patio con teléfono; PiP del live a la izquierda | acción |
| T119 | 10:14.78 | 10:15.45 | 0.67 | PG | mano | seco | Barrido borroso con PiP del live | B-roll |
| T120 | 10:15.45 | 10:15.62 | 0.17 | PG | mano | falso positivo (FP): subcorte de un mismo barrido | Barrido borroso | B-roll |
| T120b | 10:42.60 | 10:44.70 | 2.1 | PG | fija | seco [AÑADIDO] | Inserto del tinaco desde fuera (10:42.6-10:44.7) | B-roll |
| T121 | 10:15.62 | 10:22.90 | 7.28 | PG | mano | seco | Barrido con PiP del live | inserto |
| T122 | 10:22.90 | 10:24.52 | 1.62 | PM | fija | seco | Daniel dentro del tinaco ríe | reacción |
| T122b | 10:53.80 | 10:55.80 | 2.0 | detalle | mano | seco [AÑADIDO] | Hueco del tinaco (10:53.8-10:55.8) | B-roll |
| T123 | 10:24.52 | 10:38.93 | 14.42 | PM | fija | seco | Daniel con teléfono (live) y Dalí aparece | A-cámara |
| T124 | 10:38.93 | 10:46.67 | 7.73 | PM | mano | seco | Selfie dentro del tinaco: películas; oxígeno | A-cámara |
| T125 | 10:46.67 | 10:49.25 | 2.58 | POV | mano | seco | POV pie en agua | acción |
| T126 | 10:49.25 | 10:56.13 | 6.88 | PM | mano | seco | Selfie dentro del tinaco (manos arrugadas) | A-cámara |
| T127 | 10:56.13 | 10:58.77 | 2.63 | PG | fija | seco | Tinaco desde afuera (REC) | B-roll |
| T128 | 10:58.77 | 11:00.62 | 1.85 | detalle | mano | seco | Hueco circular de la tapa visto desde dentro | B-roll |
| T129 | 11:00.62 | 11:09.25 | 8.63 | PM | mano | seco | Selfie dentro del tinaco (REC) | A-cámara |
| T130 | 11:09.25 | 11:12.42 | 3.17 | PG | fija | seco | Tinaco exterior | B-roll |
| T131 | 11:12.42 | 11:19.80 | 7.38 | PM | mano | seco | Selfie dentro del tinaco (REC) | A-cámara |
| T132 | 11:19.80 | 11:22.13 | 2.33 | PG | fija | seco | Tinaco exterior (REC) | B-roll |
| T133 | 11:22.13 | 11:36.67 | 14.53 | PM | fija | seco | Daniel dentro del tinaco viendo película con teléfono | A-cámara |
| T134 | 11:36.67 | 11:40.92 | 4.25 | PM | mano | seco | Daniel pasa el teléfono a Dalí | acción |
| T135 | 11:40.92 | 11:50.28 | 9.37 | PP | mano | seco | Dalí con bolillo mordido; broma | reacción |
| T136 | 11:50.28 | 11:51.05 | 0.77 | PM | mano | seco | Dalí con bolillo; sopa | reacción |
| T137 | 11:51.05 | 11:54.12 | 3.07 | PG | mano | seco | Tinaco desde abajo/cámara en el tinaco | B-roll |
| T138 | 11:54.12 | 11:55.15 | 1.03 | explosión | fija | seco | Stock de explosión (meme) 11:56.98 | meme/clip |
| T139 | 11:55.15 | 11:56.98 | 1.83 | explosión | fija | seco | Stock de explosión (meme) 11:56.98 | meme/clip |
| T139b | 12:09.00 | 12:14.10 | 5.1 | POV | mano | seco [AÑADIDO] | Bolillo en mano sobre el agua (12:09) | acción |
| T139b | 12:14.10 | 12:15.20 | 1.1 | detalle | mano | seco [AÑADIDO] | Porthole (12:14.1) | B-roll |
| T139b | 12:15.20 | 12:20.00 | 4.8 | POV | mano | seco [AÑADIDO] | Bolillo flotando (12:15.2) | acción |
| T139b | 12:20.00 | 12:21.82 | 1.8 | POV | mano | seco [AÑADIDO] | Piernas bajo el agua (12:20) | acción |
| T140 | 11:56.98 | 11:57.58 | 0.60 | explosión | fija | seco | Stock de explosión (meme) 11:56.98 | meme/clip |
| T141 | 11:57.58 | 12:02.53 | 4.95 | POV | mano | seco | Interior del tinaco: bolillo flotando, Daniel nadando | acción |
| T142 | 12:02.53 | 12:04.63 | 2.10 | PM | mano | seco | Dalí ríe | reacción |
| T143 | 12:04.63 | 12:21.82 | 17.18 | POV/PM | mano | seco | Dalí ríe, inserto POV bolillo en agua y porthole (cortes ocultos ~12:09, 12:14, 12:15, 12:20) | reacción |
| T144 | 12:21.82 | 12:24.47 | 2.65 | POV | mano | seco | Daniel desde arriba sentado en el agua con bolillo y teléfono | acción |
| T145 | 12:24.47 | 12:27.47 | 3.00 | detalle | mano | seco | Porthole del tinaco | B-roll |
| T146 | 12:27.47 | 12:32.07 | 4.60 | PM | mano | seco | Dalí comiendo bolillo | reacción |
| T147 | 12:32.07 | 12:33.82 | 1.75 | POV | mano | seco | POV bolillo en mano sobre el agua | acción |
| T148 | 12:33.82 | 12:35.35 | 1.53 | PM | mano | seco | Daniel y Dalí con bolillo | acción |
| T149 | 12:35.35 | 12:39.63 | 4.28 | PM | mano | seco | Dalí come bolillo | reacción |
| T150 | 12:39.63 | 12:42.72 | 3.08 | PM | mano | seco | Daniel y Dalí (bolillo) | acción |
| T151 | 12:42.72 | 12:43.38 | 0.67 | PM | mano | seco | Dalí patio | reacción |
| T152 | 12:43.38 | 12:45.03 | 1.65 | PM | mano | seco | Dalí patio | reacción |
| T153 | 12:45.03 | 12:46.50 | 1.47 | PM | mano | seco | Daniel y Dalí (bolillo) | acción |
| T154 | 12:46.50 | 12:47.55 | 1.05 | PM | mano | seco | Daniel y Dalí (bolillo) | acción |
| T155 | 12:47.55 | 12:50.10 | 2.55 | PM | mano | seco | Daniel y Dalí (bolillo) | acción |
| T156 | 12:50.10 | 12:52.67 | 2.57 | PP | mano | seco | Dalí come bolillo | reacción |
| T157 | 12:52.67 | 12:55.92 | 3.25 | PP | mano | seco | Dalí come bolillo | reacción |
| T158 | 12:55.92 | 12:57.43 | 1.52 | PG | mano | seco | Patio con Dalí | reacción |
| T159 | 12:57.43 | 12:58.35 | 0.92 | PG | mano | seco | Patio con Dalí | reacción |
| T160 | 12:58.35 | 13:39.92 | 41.57 | PM/PP | fija | seco | Daniel dentro del tinaco llamando por teléfono a pizzería (1ª llamada); CENSURADO 13:36.6 | A-cámara |
| T161 | 13:39.92 | 13:41.10 | 1.18 | PP | zoom digital | seco | Daniel cara dramática (zoom + desaturado) 'ahorita, caballero' | A-cámara |
| T162 | 13:41.10 | 13:45.18 | 4.08 | PM | fija | seco | Daniel con teléfono, ríe | A-cámara |
| T163 | 13:45.18 | 13:49.92 | 4.73 | PM | fija | seco | Daniel con teléfono, ríe | A-cámara |
| T164 | 13:49.92 | 13:53.65 | 3.73 | PM | fija | seco | Daniel con teléfono, ríe | A-cámara |
| T165 | 13:53.65 | 14:57.35 | 63.70 | PM/PP | fija | seco | 2ª llamada a pizzería (Daniel dentro del tinaco, teléfono en altavoz); cronómetro 14:49-14:53 | A-cámara |
| T165b | 14:38.00 | 14:57.35 | 19.4 | PM | zoom digital | seco/zoom [AÑADIDO] | Daniel sin teléfono, plano más cerrado tras colgar (14:38) | A-cámara |
| T166 | 14:57.35 | 14:59.80 | 2.45 | POV | mano | seco | Interior del tinaco con REC: porthole | B-roll |
| T167 | 14:59.80 | 15:02.70 | 2.90 | POV | mano | seco | Interior del tinaco con REC: porthole | B-roll |
| T168 | 15:02.70 | 15:04.72 | 2.02 | POV | mano | seco | Daniel con lámpara en el celular dentro del tinaco | acción |
| T169 | 15:04.72 | 15:07.92 | 3.20 | POV | mano | seco | Daniel con lámpara en el celular dentro del tinaco | acción |
| T170 | 15:07.92 | 15:10.93 | 3.02 | detalle | mano | seco | Porthole oscuro | B-roll |
| T171 | 15:10.93 | 15:19.47 | 8.53 | POV | mano | seco | Interior del tinaco con linterna | acción |
| T172 | 15:19.47 | 15:33.03 | 13.57 | PM | fija | seco | Daniel con brazos sobre el tinaco; 'Dalí' pone la tapa | A-cámara |
| T173 | 15:33.03 | 15:35.10 | 2.07 | detalle | mano | seco | Porthole nocturno | B-roll |
| T174 | 15:35.10 | 15:37.08 | 1.98 | PG | fija | seco | Tinaco de noche (patio) | B-roll |
| T175 | 15:37.08 | 15:39.67 | 2.58 | PM | mano | seco | Daniel mira hacia arriba por el hueco; repartidor llega | acción |
| T176 | 15:39.67 | 15:41.25 | 1.58 | PM | mano | seco | Repartidor con casco entrega pizza | acción |
| T177 | 15:41.25 | 15:43.15 | 1.90 | PM | mano | seco | Daniel recibe pizza | acción |
| T177b | 16:05.50 | 16:16.18 | 10.7 | PM | mano | seco [AÑADIDO] | Daniel come pizza, plano más abierto (16:05.5) | acción |
| T178 | 15:43.15 | 15:44.78 | 1.63 | PG | mano | seco | Repartidor y tinaco | acción |
| T179 | 15:44.78 | 15:46.62 | 1.83 | PM | mano | seco | Daniel se despide | acción |
| T180 | 15:46.62 | 16:04.38 | 17.77 | PM | fija | seco | Daniel con caja de pizza sobre el tinaco; luces rosa/violeta 16:00 | acción |
| T181 | 16:04.38 | 16:16.18 | 11.80 | detalle/PM | mano | seco | Pizza hawaiana en caja y Daniel comiendo (corte oculto ~16:05.5) | B-roll |
| T182 | 16:16.18 | 16:31.67 | 15.48 | POV | mano | seco | POV desde dentro del tinaco: Daniel come pizza | acción |
| T183 | 16:31.67 | 16:44.93 | 13.26 | PG/PM | fija | seco | Daniel dentro del tinaco (noche) pasan cubetas (REC) | acción |
| T184 | 16:44.93 | 16:55.62 | 10.69 | POV | mano | seco | POV desde dentro con cubeta (REC) | acción |
| T185 | 16:55.62 | 17:12.23 | 16.61 | PM/PP | fija | seco | Daniel habla a cámara de noche con REC | A-cámara |
| T186 | 17:12.23 | 17:17.37 | 5.14 | PM | fija | seco | Daniel habla (más baño) | A-cámara |
| T187 | 17:17.37 | 17:43.12 | 25.75 | PM | fija | seco | Daniel de noche habla; teléfono 11:47 | A-cámara |
| T188 | 17:43.12 | 17:44.47 | 1.35 | PM | mano | seco | Luz LED y Dalí | reacción |
| T189 | 17:44.47 | 17:51.35 | 6.88 | PM | mano | seco | Dalí y luz LED (neumonía) | reacción |
| T190 | 17:51.35 | 17:54.05 | 2.70 | PP | mano | seco | Daniel iluminado por LED ('Como neumonía') | A-cámara |
| T191 | 17:54.05 | 17:57.27 | 3.22 | PM | fija | seco | Daniel dentro del tinaco de noche | A-cámara |
| T192 | 17:57.27 | 18:05.82 | 8.55 | PM | fija | seco | Daniel y teléfono 1:52 | A-cámara |
| T193 | 18:05.82 | 18:14.65 | 8.83 | POV | mano | seco | POV interior de noche (agua verde) | acción |
| T194 | 18:14.65 | 18:16.25 | 1.60 | detalle | mano | seco | Hueco del tinaco | B-roll |
| T195 | 18:16.25 | 18:19.98 | 3.73 | PM | mano | seco | Dalí cubre el tinaco con toalla (LED amarillo) | acción |
| T196 | 18:19.98 | 18:22.43 | 2.45 | detalle | mano | seco | Toalla amarilla sobre el hueco | B-roll |
| T197 | 18:22.43 | 18:38.13 | 15.70 | PM | mano | seco | Selfie en tinaco (madrugada) | A-cámara |
| T198 | 18:38.13 | 18:39.08 | 0.95 | PG | fija | seco | Patio de día con cubetas | B-roll |
| T199 | 18:39.08 | 18:39.80 | 0.72 | PG | fija | seco | Patio de día con cubetas | B-roll |
| T200 | 18:39.80 | 18:41.85 | 2.05 | detalle | mano | desenfoque/barrido | Interior del tinaco: pared blanca | B-roll |
| T201 | 18:41.85 | 18:44.30 | 2.45 | detalle | mano | seco | Porthole con cielo | B-roll |
| T202 | 18:44.30 | 18:49.13 | 4.83 | PM | mano | seco | Selfie con camiseta gris: ya es de día | A-cámara |
| T203 | 18:49.13 | 19:05.17 | 16.04 | PM | mano | seco | Selfie camiseta gris | A-cámara |
| T204 | 19:05.17 | 19:14.33 | 9.16 | POV | mano | seco | Pierna en agua con espuma (POV) | acción |
| T205 | 19:14.33 | 19:35.00 | 20.67 | PM | mano | seco | Selfie camiseta gris: 'estoy hecho papilla'. Insertos @retojorjais 19:32.9-19:35.9 y 19:44-19:46 (cortes ocultos) | A-cámara |
| T205b | 19:32.90 | 19:35.00 | 2.1 | inserto | fija | slide-wipe [AÑADIDO] | @retojorjais clip 1 sobre Daniel (19:32.9) | meme/clip |
| T205b | 19:35.90 | 19:44.32 | 8.4 | PM | mano | seco [AÑADIDO] | Vuelve Daniel (19:35.9) con grade frío 19:39-19:43 | A-cámara |
| T206 | 19:35.00 | 19:44.32 | 9.32 | inserto | fija | seco | Clip del creador original del reto (@retojorjais) y Daniel | meme/clip |
| T207 | 19:44.32 | 19:45.43 | 1.11 | inserto | fija | seco | Clip del creador del reto en la cajuela (camiseta amarilla) | meme/clip |
| T207b | 19:46.00 | 19:53.45 | 7.5 | PM | mano | seco [AÑADIDO] | Vuelve Daniel (19:46.0) | A-cámara |
| T208 | 19:45.43 | 19:53.45 | 8.02 | inserto | fija | seco | Clip del creador del reto (camiseta amarilla) con tarjeta redondeada | meme/clip |
| T209 | 19:53.45 | 20:00.50 | 7.05 | PM | mano | seco | Selfie camiseta gris / POV pie fuera del tinaco | acción |
| T210 | 20:00.50 | 20:08.13 | 7.63 | PM | mano | seco | Daniel sale del tinaco: cielo y plano contrapicado (REC) | acción |
| T211 | 20:08.13 | 20:14.25 | 6.12 | PM | mano | seco | Daniel sale del tinaco, cielo contrapicado (REC) | acción |
| T212 | 20:14.25 | 20:31.40 | 17.15 | POV | mano | seco | POV piernas saliendo del tinaco (REC) | acción |
| T213 | 20:31.40 | 20:36.23 | 4.83 | POV | mano | seco | POV piernas y pies sobre el borde | acción |
| T214 | 20:36.23 | 20:44.85 | 8.62 | PM | mano | seco | Daniel fuera, cielo contrapicado | acción |
| T215 | 20:44.85 | 21:06.70 | 21.85 | PM/PP | mano | seco | Selfie al sol: agradece; cronómetro 20:05:00 a 20:50.1 | A-cámara |
| T216 | 21:06.70 | 21:16.63 | 9.93 | gráfico completo | fija | seco | Tarjeta final 'Suscríbete / no importa cuánto tiempo nos tome, lo lograremos' con círculo y rectángulo para video | gráfico |

**Añadidos:** 25 filas `Tnb` (cortes ocultos, TC ±1 s).

## Cierre
- Filas v2: 216. Falsos positivos: 6 (T5, T10, T80, T81, T82, T120: subcortes de 0,17 s dentro de barridos; T79-82 y T119-120 son un mismo whip). Tomas v2 reales = 210. Más 25 añadidas = **235 tomas reales corregidas**.
- Tomas largas posiblemente con más cortes ocultos no resueltos: T165 (63,7 s) 13:53-14:57 solo se vio 1 cambio de encuadre; T160 (41,6 s) llamada; T38 (30 s) charla; T112 (30,8 s).

### Cambios suaves de `candidatos.csv` confirmados
| TC | qué es |
|---|---|
| 0:00.02 (0,268) | arranque selfie, ajuste de encuadre |
| 0:02.2-0:05.5 | triple pantalla pixelada + desenfoque de fondo bajo '+24 HORAS' (cambio gráfico, cientos de candidatos 0,12-0,30 en 0-60 s) |
| 0:17.5 | zoom digital en la cara antes del corte a parrilla |
| 0:18.0-0:19.5 | sticker Bee (cambio gráfico) |
| 0:24.7-0:26.7 | sticker Bob Esponja (cambio gráfico) |
| 0:40.6-0:41.7 | giro rápido de cámara + 'A POCO SI?' |
| 2:00.88 (0,134) | fin de viñeta del teléfono 12:43 (corte oculto T38b) |
| 2:26.3-2:28 | overlay Titanic + nieve |
| 2:35.10 (0,265) | corte oculto T39b |
| 3:08.78 (0,223) | corte oculto T47b |
| 7:20.62-7:21.67 | flash rosa y corte oculto T101b |
| 7:41.45 (0,201) / 7:45.83 (0,297) | cortes ocultos T103b |
| 8:40.85 (0,265) / 8:43.38 (0,238) | inserto Dalí T107b |
| 10:53.58 (0,213) | corte oculto T122b (hueco) |
| 12:14.12 / 12:15.18 | porthole en T139 (cortes ocultos) |
| 14:36.83 (0,269) / 14:38.80 | cambio de encuadre en T165 |
| 16:05.03-16:05.10 (0,244) | corte oculto T177b |
| 19:32.9 / 19:44.3 | insertos @retojorjais (tarjeta redondeada) |
| 20:50.0-20:52 | cronómetro 20:05:00 (cambio gráfico) |
| 21:06.7 | tarjeta final (cambio gráfico completo) |

## graficos

# graficos.md — video 08_Z4koWx6BAp4

**Precisión.** Gancho (0-30 s) ±0,25 s (hoja a 4 fps). Los 14 gráficos marcados con ★ se precisaron a **±0,1 s** con fotogramas extra a 10 fps (`evidencia/08_Z4koWx6BAp4/extra/g01…g13`, `h_todos`): la entrada es ±0,1 s; las salidas marcadas "(≈)" solo ±0,5 s porque la ventana extra no las cubrió. El resto: ±1 s (hojas `min_*` a 1 fps). Palabras citadas de `voz.json` con su TC (Whisper; a veces erróneo, p. ej. "¡Tienes que engorda de nuevo!" = rótulo real "QUIERES / QUE ENGORDE / DE NUEVO"). Golpes de `golpes.tsv`.

## Estilos recurrentes (descritos una vez)
- **Subtítulos** (desde ~0:46,3): sans-serif geométrica bold muy pequeña (~2,5 % de alto), blanca, contorno negro fino, sin fondo, centrada abajo (en planos con cara baja sube ligeramente), 2-4 palabras por bloque, ~0,6-1,2 s cada uno, minúscula inicial salvo nombres; **sin palabras resaltadas en color en ningún momento** (todo blanco). No hay subtítulos en: 0:00-0:46, 2:00-2:49, 3:25-4:40, 5:19-6:10, 6:30-7:45, 8:00-9:34, 11:22-11:37, 14:48-15:12, 15:47-17:42, 17:57-19:13 y 20:00-21:06 (monólogos a cámara/POV sin terceros; tramos aproximados ±1 s). Sí hay en: diálogos con Dalí o con terceros (0:46-0:59 y 0:54-1:25, 2:50-3:24, 4:41-5:06, 6:11-6:29, 9:35-10:06, 10:15-11:21, 11:38-12:03, 13:11-14:46, 15:13-15:46, 17:43-17:53, 19:14-19:52) y llamadas. Cambio de estilo: **7:46-7:59 y 1:33-1:34** el subtítulo pasa a "rótulo meme" grande (blanco, contorno negro grueso, 4-6 % de alto, centrado sobre la imagen, a veces con imagen meme al lado; p. ej. "mmm", "MMMMM", "Esta buenis…", "A la maquina güey,", "Yo como mucho", "Me encanta el chile,", "pero…"); a 13:36,6 y 17:52,3 aparece **CENSURADO** (caja negra, texto blanco mayúsculas) en lugar de la palabra [TEXTO: Whisper escribe "p***"/"b****" en 8:33 y 10:34 y 17:51]; 10:18-10:20 "JAJAJAJAJAJA." completo; 11:38 etiqueta gris "*C VA*" (caja gris redondeada).
- **Contador REC rojo (HUD)**: cápsula roja oscura con borde rojo brillante, esquina superior izquierda (~9 % de ancho), dígitos 7 segmentos rojos "HH:MM:SS" con brillo; es el reloj del reto, que sube a lo largo del video. Visible ya en 2:08,4 (cuenta 00:00:01 en 2:08,7 → arranque ≈2:07,5-2:08; la entrada exacta queda **[NO PRECISADO: antes de 2:08,4]**). Aparece sobre los planos "dentro del tinaco": 2:08-2:29,3 (se oculta bajo el overlay Titanic y reaparece a 2:29,3), 3:28-4:02 (≈), 5:19-5:37 (≈), 6:50-7:30 (≈), 10:55-11:21 (≈), 12:59-13:36 (≈), 14:48-15:35 (≈), 16:32-17:05 y 17:54-18:20 (≈), 19:54-20:47. Los valores corren más rápido que el video (compresión de tiempo): 00:00:03 a 2:11,0; 00:00:06 a 2:13,0; 00:00:20 a 2:25,5; 00:00:25 a 2:27,0; 00:00:34 a 2:30; "00:36:…" a ~3:35.
- **Memes/stickers**: recortes con contorno blanco grueso (tipo sticker) o cajas cuadradas con borde fino claro y desvanecido de 0,1-0,2 s (Bob Esponja, Bee, Shrek, Dwayne Johnson, Kevin Hart, perro, minion, ardilla explosiva, emoji, señor de audífonos, Dafoe azul).

## Gancho y tramo 0-60 s
| entra | sale | dur | qué es | texto literal | posición | tamaño rel. | tipografía/rasgos | color | contorno/sombra | animación entrada/salida | sincronía |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ★2,2 | ≈5,6 | 3,4 | Triple pantalla vertical pixelada (3 clips: Daniel comiendo pizza, Daniel en el tinaco, vaso de sopa) con mosaico de censura/pixelado fuerte | (sin texto) | pantalla completa, 3 columnas con filete blanco | 100 % | mosaico de bloques grandes; el pixelado se suaviza a 3,5-4,2 s y pasa a desenfoque gaussiano a 4,4 s | color natural | filete blanco entre paneles | entra con corte duro a 2,2 (selfie→panel); desenfoque creciente a 4,4; sale con barrido vertical hacia el tinaco 5,5-5,9 | entra en 2,2 sin palabra Whisper clara (voz "intentar sobrevivir"); cierre ligado a "narrarles" 5,80 |
| ★4,4 | 5,7 (≈, última aparición 5,7 en la franja baja) | 1,3 | Palabras gigantes sobre el desenfoque | "+24 HORAS" | centro-bajo (y 45-55 %), baja ligeramente a y 60 % hacia el final | ~75 % del ancho | sans condensada ultra-bold itálica, bevel brillante | degradado verde (claro arriba, oscuro abajo) | contorno blanco fino + contorno negro + sombra | aparece de golpe a 4,4 ya grande (leve zoom-out 4,4→4,5), deriva hacia abajo y sale con el barrido a 5,5-5,7 | "24" Whisper 4,32 → entra 0,08 s después; "horas" 4,88 queda dentro; sin golpe en golpes.tsv; coincide con el desenfoque, no con corte T |
| 17,5 | 17,8 | 0,3 | Zoom a la cara de Daniel (empuje) y corte | — | — | — | zoom digital + borroso | — | — | whip de entrada a T3 (17,77) | "Estamos" 17,86 |
| ★18,1 | 19,5 (fade 19,3-19,5) | 1,4 | Sticker/caja meme (Bee de la película, boca abierta) sobre la parrilla | (imagen) | abajo-izquierda, x 3-15 %, y 55-80 % | ~14 % ancho | cuadro con borde rosa claro fino | naranja/rojo | borde claro | fade-in 18,0-18,2 (opacidad parcial a 18,0), sube un poco; fade-out 19,3-19,5 | "listos" 18,04 (entra +0,06 s); sale antes de "un" 19,54; dentro de T3 (17,77-19,85) |
| ★24,7 | 26,7 (fade 26,4-26,7) | 2,0 | Sticker Bob Esponja con contorno blanco (pose "estás ahí") sobre pared | (sticker) | izquierda, x 3-20 % → deriva a x 15-25 %, y 30-65 % | ~15 % ancho | sticker recortado con contorno blanco grueso | amarillo | contorno blanco + ligera sombra | entra deslizándose desde el borde izquierdo (24,7), se asienta 25,0, deriva lento a la derecha; fade-out 26,4-26,7 | "¡Estamos" 24,66 (diferencia 0,04 s); sale con "vecino!" 26,80; dentro de T8 (24,55-29,23); sin golpe |
| 28,6 | 29,0 | 0,4 | Whip hacia Dalí (barrido) | — | — | — | desenfoque direccional | — | — | — | "¡Claro" 28,60 |
| ★40,7 | 41,7 (fade 41,6-41,8) | 1,0 | Rótulo gráfico "A POCO SI?" con giro rápido de cámara al señor de azul | "A POCO SI?" | arriba-derecha sobre el señor, x 55-90 %, y 15-30 % | ~20 % ancho | sans bold, girada ≈ -12° | blanco | contorno negro grueso | aparece pequeño (40,7) y crece (pop) a 40,8; fade-out 41,6-41,8; cierra con corte T16 41,77 | "Así" 40,78 (+0,08) / "Dalí" 41,24; corte T16 (41,77) |

## Resto del video (±1 s salvo ★)
| entra | sale | dur | qué es | texto literal | posición | tamaño rel. | tipografía/rasgos | color | contorno/sombra | animación entrada/salida | sincronía |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0:50,3 | 0:50,9 | 0,6 | Flash en blanco y negro sobre Dalí con moneda | — | pantalla completa | 100 % | desaturado | B/N | — | corte seco | T20 (50,30); "Sí" 50,06-50,2 |
| 0:52,8 | 0:53,2 | 0,4 | Meme perro (cuadro) | (imagen) | izquierda-centro | ~25 % | cuadro | marrón | — | corte | "sífilis" subtítulo 0:53; voz 52,82-53,28 |
| 1:16,0 | 1:17,0 | 1,0 | Caja meme: hombre sonriente con audífonos | (imagen) | abajo-izquierda | ~28 % | cuadro | color | borde fino | pop | "Imagínense que me quedo atrapado" 1:12,9-1:15,8 / "¿Parado?" 1:16,1 |
| 1:24,0 | 1:25,0 | 1,0 | Sticker Bob Esponja con contorno blanco sobre el tinaco | (sticker) | abajo-izquierda | ~25 % | sticker | amarillo | contorno blanco | pop | "No manches" 1:23,1; golpe 1:24,10 (+18 LU) |
| 1:33,0 | 1:34,6 | 1,6 | Caja meme gris con rostro + subtítulo grande "mi compa la primera vez" | "mi compa la primera vez" | centro-bajo | ~15 % / texto 5 % | texto blanco bold con caja | blanco | contorno negro | pop | golpes 1:29,50 y 1:32,40 (Daniel trepa) |
| 3:06,7 | 3:08,9 | 2,2 | Caja meme: rostro azul (hombre mirando arriba) | (imagen) | abajo-izquierda | ~20 % | cuadro semitransparente | azul | — | fade-in | "como este hombre a acostarme" 3:04-3:08 |
| ★2:26,3 | 2:29,3 | 3,0 | Overlay Titanic (Jack congelado, azul) + copos de nieve que crecen desde bordes | (sin texto) | izquierda (Jack, x 0-35 %) y marcos con nieve | 100 % | tinte azul claro sobre todo el cuadro | azul/blanco | — | entra con corte a 2:26,3 (cambio de color), nieve desde 2:26,9, sale con el corte T (2:29,33) | "moriré" 146,32 → entra 0,02 s antes de "congelado" 146,80; "Titanic" 148,60; sale con el corte 149,33 |
| 2:48,0 | 2:49,0 | 1,0 | Texto "OH" en degradado sobre Dalí + "OTRA VEZ" gris | "OH" / "OTRA VEZ" | centro-izquierda / abajo | ~12 % | bold con brillo; "OTRA VEZ" gris | blanco-azul / gris | contorno claro | pop | "Nos demanda otra vez" 2:47,6-2:48,3 |
| 2:49,0 | 2:50,0 | 1,0 | Pared de letras "HHHH" glitch (aberración cromática) | "HHHH…" | pantalla completa | 100 % | repetición diagonal, canales RGB separados | blanco/magenta/cian | — | corte duro T42 (2:49,38) | silencio breve en la voz |
| 4:34,9 | 4:35,2 | 0,3 | Rótulo 1 "QUIERES" sobre la tapa del tinaco | "QUIERES" | sobre el tinaco, x 38-50 %, y 55 % | ~8 % ancho | sans bold, girada y con perspectiva | blanco | contorno negro | pop; ★entra a 4:34,9 (cuadro cuando entra el corte T70) | "¡Tienes" 274,94 (+0,04) |
| ★4:35,2 | 4:36,0 | 0,8 | Rótulo 2 "QUE ENGORDE" (aparece pequeño y crece) | "QUE ENGORDE" | sobre el tinaco, x 50-75 %, y 60 % | ~14 % | igual, girado -10° y seguido al tinaco | blanco | contorno negro | pop 4:35,2-4:35,3 | "que" 275,22 (+0,02), "engorda" 275,36 |
| ★4:36,0 | 4:36,4 (≈) | 0,4+ | Rótulo 3 "DE NUEVO" | "DE NUEVO" | sobre el tinaco, abajo | ~12 % | igual | blanco | contorno negro | cambia el texto sin corte | "de" 275,90 / "nuevo" 276,04 (+0,0 a +0,1); corte T71 (4:36,95) |
| 4:50,0 | 4:51,5 | 1,5 | Emoji sticker malicioso (con dedo) | (emoji) | abajo-derecha | ~12 % | sticker 3D | amarillo | — | pop | "bromita" 4:49-4:51 |
| 5:31,5 | 5:33,0 | 1,5 | Emoji sticker malicioso | (emoji) | derecha | ~10 % | sticker | amarillo | — | pop | "No voy a salir de aquí" 5:32,4 |
| ★6:01,0 | ≈6:02,0 | 1,0 | Rótulo de nombre "DANIEL NORTEÑO" + cuadro Shrek sonriendo | "DANIEL NORTEÑO" | abajo-izquierda, y 80 %, x 5-45 % | ~18 % ancho texto | sans bold condensada | blanco | contorno negro + sombra | texto entra a 6:01,0 (sin pop), Shrek a 6:01,1; ambos salen entre 6:01,9 y 6:02,0 | "Como mi primo." 360,44-360,78 → entra +0,2 s tras "primo" 360,78; "No, no es cierto" 361,10 |
| 7:17,5 | 7:19,0 | 1,5 | Flash/tinte rosa en toma | — | pantalla completa | 100 % | tinte rojo-rosa | rosa | — | corte | "Pinche maño" 7:18,3 |
| 7:37,0 | 7:38,9 | 1,9 | Pixelado/mosaico de censura sobre la boca | (mosaico) | boca de Daniel | ~8 % | bloques amarillos/verdes | — | — | seguimiento de cara | masticando; no hay palabra Whisper |
| 7:41,0 | 7:42,3 | 1,3 | Meme Dwayne Johnson (ceja) en la esquina | (imagen) | abajo-derecha | ~16 % | cuadro | color | — | pop | "Ok, delicioso" 7:13,9-7:14,6 no; entra tras "Ya me mojé el trasero" 7:42,8 ±1 |
| 7:48,0 | 7:50,0 | 2,0 | Rótulos meme "mmm"/"MMMMM"/"Esta buenis…" | "mmm" / "MMMMM" / "Esta buenis…" | centro del tinaco | ~4 % texto | bold blanco | blanco | contorno negro | pop por palabra | voz 7:47,4-7:50,9 |
| 7:51,0 | 7:52,0 | 1,0 | Meme perro (cuadro) | (imagen) | izquierda | ~15 % | cuadro | gris | — | pop | "Un manche, está buenísimo" 7:49,7 |
| 7:52,0 | 7:54,0 | 2,0 | Meme ardilla explosiva + "A la maquina güey," / "Hijo de…" | "A la maquina güey," / "Hijo de…" | izquierda + centro | 15 % / 4 % | bold blanco | blanco | contorno negro | pop | golpes 7:52,30 (+49,7 LU) y 7:54,60 (+53,4 LU); "A la máquina" 7:52,1 |
| 7:55,0 | 7:56,0 | 1,0 | Meme cara de terror + "más picante o qué?" | "mas picante o que?" | izquierda / centro | 15 % | bold | blanco | contorno negro | pop | "pediste la opción más picante" 7:54,0-7:56,0 |
| 7:56,0 | 7:57,0 | 1,0 | Minion + "Yo como mucho" | "Yo como mucho" | izquierda / centro | 15 % | bold | amarillo/blanco | contorno | pop | "Yo como mucho chile" 7:56,0 |
| 7:57,0 | 7:59,0 | 2,0 | Kevin Hart pensativo + "Me encanta el chile," / "pero…" | "Me encanta el chile," / "pero…" | centro-izquierda | 18 % | bold | blanco | contorno | pop | "Me encanta el chile, pero" 7:57,3-7:58,7 |
| ★9:04,5 | ≈9:08,9 | 4,4 | Captura de WhatsApp del grupo vecinal (se desliza desde la izquierda, luego ampliada) | "Disculpen que hace un joven en un tinaco?" / "Acaso van a hacer un evento??" (nombres difuminados) | izquierda → ampliada a media pantalla | 35-45 % | UI WhatsApp, burbuja beige, hora 17:15/17:16 | beige/blanco | sombra suave | entra deslizando desde la izquierda 9:04,5; zoom a las burbujas 9:06-9:07; sale con fade 9:08,6-9:09,0 | "foto del tinaco y pusieron" 9:03,06-9:04; "Disculpen, ¿saben qué hace un joven en un tinaco?" 9:04,3; corte oculto a ~9:09,0 |
| 10:01,0 | 10:05,0 | 4,0 | Grabación de pantalla del live (vertical) con fondo difuminado del mismo plano | (UI TikTok/Instagram live, corazones) | centro-derecha | 45 % | pantalla de celular | color | — | corte | "Ahorita, panas, voy a hacer un live" 9:23,0 |
| 10:11,0 | 10:15,5 | 4,5 | PiP del live (vertical) a la izquierda | (UI de live) | izquierda x 0-25 % | 25 % ancho | pantalla | color | — | corte | "No, manches" 10:20,0 no; "Vamos a ponerlo" 10:07,0 |
| 11:38,0 | 11:39,0 | 1,0 | Etiqueta gris "*C VA*" | "*C VA*" | centro | 8 % | texto blanco sobre caja gris redondeada | blanco/gris | — | corte | "Ese güey, ese güey." 11:39,1 |
| 11:56,98 | 11:57,6 | 0,6 | Clip stock de explosión (pantalla completa) | (video) | 100 % | — | sepia | sepia | — | corte duro T136 | "¡Adiós, chico!" 11:58,0 (la voz); sin golpe medido |
| ★13:36,6 | ≈13:38,55 | 1,9 | Caja de censura "CENSURADO" sobre la boca/teléfono | "CENSURADO" | centro, baja de y 40 % a y 55 % mientras él mueve el teléfono (seguimiento) | ~11 % ancho | sans bold geométrica, mayúsculas | blanco | caja negra opaca sin contorno | aparece de golpe a 13:36,6 (primer fotograma con caja), seguimiento de movimiento; sale de golpe a 13:38,6 | "en..." 816,46; el silencio que sigue enmascara la dirección; subtítulo "Aquí en…" 13:36,1 termina cuando entra la caja |
| ★13:39,9 | 13:40,4 | 0,5 | Cara dramática (zoom + saturación baja) | — | pantalla | 120 % | zoom digital + desaturado | gris | — | corte T161 (13:39,92) | "ahorita, caballero" subtítulo; voz 13:40,0 |
| 14:49,0 | 14:53,5 | 4,5 | Cronómetro del celular (UI iOS) en pantalla | "00:01.88 → 00:05.18" | derecha, grande | 25 % | UI iOS | blanco/negro | — | — | "Pues a apuntar el tiempo" 14:49,0-14:50,3 |
| 17:51,0 | 17:53,6 | 2,6 | Rótulos "Como" / "neumonía" / "CENSURADO" que giran | "Como" / "neumonía" / "CENSURADO" | centro, inclinados | 8 % | bold | blanco / gris | contorno | pop | "¿Cómo que una neumonía…?" 17:51,3-17:53,9; "p***" Whisper 17:53,9 |
| ★19:32,9 | ≈19:35,9 | 3,0 | Clip del creador original del reto, tarjeta blanca de esquinas redondeadas con sombra | "@retojorjais" (script bold blanco con trazo claro sobre foto) | centro, tarjeta ~65 % del alto, texto abajo-centro | 65 % | tarjeta redondeada; el clip cambia a las 19:35,0 (segundo clip); tipografía manuscrita redondeada | blanco | sombra de tarjeta | entra con slide-wipe horizontal 19:32,8-19:33,1; sale a 19:35,9 | "para el creador original de este reto" 1173,18-1174,80 (entrada 0,28 s antes de "para"); "Reto Jorgeis." 1175,26-1175,98 |
| 19:39,0 | 19:43,0 | 4,0 | Grade frío/azulado sobre Daniel | — | pantalla | 100 % | desaturado azul | azul | — | cambio gradual | "Yo he hecho cosas extremas" 19:38,1 |
| 19:44,3 | 19:46,0 | 1,7 | Clip del creador (camiseta amarilla) en tarjeta redondeada | (video) | centro | 60 % | tarjeta | color | sombra | corte | "Me he metido en la cajuela de camiones" 19:43,5-19:45,3 |
| ★20:50,0 | ≥20:51,8 (hasta ≈20:52,3 por hoja) | ≥1,8 | Cronómetro final "20:05:00" | "20:05:00" | centro-abajo, x 40-60 %, y 65-80 % | ~16 % ancho | dígitos 7 segmentos | rojo brillante sobre capa roja oscura | brillo rojo | sube desde el borde inferior 20:50,0-20:50,5 con rebote; sale con fade ≈20:52,3 | "Aquí" 1250,20 / "está el número de horas" 1250,48-1251,04 (entra 0,2 s antes de "Aquí"); coincide con "Logramos estar un total de..." 1248,38-1249,68 |
| ★21:06,7 | 21:17,0 | 10,3 | Tarjeta final: fondo kraft cuadriculado, círculo rojo (avatar), rectángulo rojo (video) y botón "Suscríbete" + "no importa cuánto tiempo nos tome, lo lograremos" | "Suscríbete" / "no importa cuanto tiempo nos tome, lo lograremos" ("lo lograremos" en rojo) | círculo izquierda, rectángulo derecha, botón y texto abajo-izquierda | pantalla completa | sans bold negra pequeña; botón blanco con texto rojo que pasa a rojo con campana; cursor de mano | negro/rojo/kraft | — | rectángulo aparece 21:06,7 y crece, círculo 21:06,9, botón 21:07,0, texto con efecto de máquina de escribir 21:07,1-21:07,6; cursor hace clic a 21:07,5 y el botón se vuelve rojo con campana | corte de cierre 21:06,7 (T216); "panas." 1266,04-1266,5; "YouTube cree que este video" 1268,28 |

## Resumen de cobertura
Gráficos/ rótulos/ stickers/ HUD listados: 55 apariciones (más subtítulos, estilo único + 4 excepciones). ★ con ±0,1 s: 14. Entrada del REC: **[NO PRECISADO: antes de 2:08,4]**; salidas (≈) en 4 ★ (±0,5 s). Dudas: ventana temporal de memes 7:48-7:59 (±1 s), horas exactas de otros apariciones del REC (±1 s).

## roto

# roto.md — rotoscopía, máscaras y recortes — video 08_Z4koWx6BAp4

Evidencia: hojas `min_*`, `gancho_*` y fotogramas `extra/`. Todo lo "inferido" es hipótesis de técnica; no hay metadatos del proyecto.

| entra | sale | dur | qué se recorta | delante | detrás | cómo entra/sale | observado vs inferido |
|---|---|---|---|---|---|---|---|
| 0:18,1 | 0:19,5 | 1,4 | Sticker/caja Bee (rectángulo con borde claro) | caja Bee | parrilla | fade 0,1-0,2 s | Observado: caja cuadrada con borde, no hay recorte de silueta. Inferido: imagen colocada con opacidad animada |
| 0:24,7 | 0:26,7 | 2,0 | Bob Esponja con contorno blanco grueso (sticker) | sticker | pared + manguera | entra deslizando desde la izquierda, fade-out | Observado: silueta con contorno blanco y deriva lenta. Inferido: PNG de sticker con keyframes de posición/opacidad |
| 0:02,2 | 0:05,6 | 3,4 | Triple pantalla vertical (3 clips) con pixelado/desenfoque | 3 paneles | (sin fondo) | corte a pantalla partida; barrido vertical de salida | Observado: filetes blancos entre paneles, mosaico → desenfoque. Inferido: efecto mosaico + desenfoque gaussiano animado con texto "+24 HORAS" encima |
| 0:40,7 | 0:41,7 | 1,0 | Rótulo "A POCO SI?" | texto | señor con camisa azul | pop/fade | Observado: texto girado delante de la persona. Sin máscara (el texto no pasa detrás de nadie) |
| 1:16,0 | 1:17,0 | 1,0 | Caja con hombre con audífonos | caja | Daniel junto al tinaco | pop | Observado: cuadro plano con borde. No hay rotoscopía |
| 1:24,0 | 1:25,0 | 1,0 | Bob Esponja sticker sobre el tinaco, "sentado" en el borde | sticker | Daniel que trepa | pop | Observado: el sticker está delante de Daniel. Inferido: sin máscara |
| 2:26,3 | 2:29,3 | 3,0 | Fotograma Titanic (Jack) a la izquierda + copos de nieve en marcos | nieve y Jack (capa translúcida de fusión) | Daniel (A-cámara) | corte/fusión de color; sale con el corte T (2:29,33) | Observado: Jack ocupa el tercio izquierdo con tinte azul y la nieve rodea el encuadre; la cara de Daniel NO está recortada (queda nítida debajo). Inferido: modo de fusión "pantalla/lighten" sobre el clip |
| 4:34,9 | 4:36,4 | 1,5 | Rótulos "QUIERES / QUE ENGORDE / DE NUEVO" pegados a la superficie del tinaco | texto | tinaco (Daniel con manos en la cabeza) | pop y cambio de texto | Observado: el texto sigue el borde y la perspectiva del tinaco (girado, escalado) y no tapa a Daniel (que está por encima del borde). Inferido: seguimiento de movimiento (tracker) de la tapa, posiblemente máscara de la tapa para que Daniel quede delante: **[INFERIDO, no se ve la costura]** |
| 6:01,0 | 6:02,0 | 1,0 | "DANIEL NORTEÑO" + cuadro Shrek | texto y cuadro | Daniel dentro del tinaco | fade del texto + pop Shrek | Observado: el texto queda sobre el borde del tinaco; Shrek es un cuadrado. Sin máscara |
| 7:37,0 | 7:38,9 | 1,9 | Mosaico de censura sobre la boca | mosaico | cara de Daniel | seguimiento de cara | Observado: bloques pequeños que siguen la boca mientras mastica. Inferido: máscara con seguimiento de cara (mosaico) |
| 7:41,0 | 7:42,3 | 1,3 | Meme Dwayne Johnson | cuadro | tinaco | pop | Observado: cuadro plano |
| 7:51,0 | 7:59,0 | 8,0 | Memes (perro, ardilla explosiva, cara de terror, minion, Kevin Hart) + texto grande | cuadros + texto | tinaco vacío | pop por palabra | Observado: cuadros planos y rótulos; no se recorta a nadie |
| 9:04,5 | 9:08,9 | 4,4 | Captura de WhatsApp | captura | Daniel/tinaco | desliza desde la izquierda; fade-out | Observado: la captura cubre la mitad izquierda; después se amplía a las burbujas. Sin máscara |
| 10:01,0 | 10:05,0 | 4,0 | Pantalla vertical de live sobre fondo difuminado | pantalla vertical | copia difuminada del mismo plano ampliada | corte | Observado: relleno de bandas verticales con desenfoque. Inferido: duplicado desenfocado como fondo |
| 10:11,0 | 10:15,5 | 4,5 | PiP vertical del live a la izquierda | PiP | patio con Dalí | corte | Observado: pantalla partida (25 % izquierda) |
| 13:36,6 | 13:38,55 | 1,9 | Caja negra "CENSURADO" sobre teléfono y boca | caja | Daniel hablando por teléfono | aparece de golpe, desaparece de golpe | Observado: sigue el movimiento (baja con la mano). Inferido: tracking |
| 17:51,0 | 17:53,6 | 2,6 | Rótulos inclinados "Como neumonía CENSURADO" sobre la lámpara LED | texto | Daniel iluminado | pop | Observado: texto girado delante; sin máscara |
| 19:32,9 | 19:35,9 | 3,0 | Clip @retojorjais en tarjeta de esquinas redondeadas con sombra | tarjeta | Daniel (A-cámara) | slide-wipe horizontal de entrada; salida corte | Observado: tarjeta redondeada con sombra, fondo blanco/gris detrás (pantalla de fondo cambia a blanco). Sin recorte de persona |
| 19:39,0 | 19:43,0 | 4,0 | Grade frío sobre Daniel | corrección de color | Daniel | gradual | Observado: tono azul/desaturado solo sobre el rostro y la pared. Inferido: capa de ajuste |
| 20:50,0 | 20:52,3 | 2,3 | Cronómetro 20:05:00 sobre el pecho | HUD rojo | Daniel, selfie | sube desde abajo con rebote; fade-out | Observado: el HUD queda delante de la mano de Daniel (mentón) y NO se esconde detrás: sin rotoscopía |
| 0:00 | 21:06 | — | Daniel sentado dentro del tinaco con el cuerpo oculto (efecto "cabeza saliendo") | — | — | real: Daniel realmente dentro del tinaco; no es una máscara | Observado: la cabeza sale por la boca del tinaco; el resto está sumergido en el barril. **Sin rotoscopía** (efecto real) |

**Resumen de máscaras/recortes:** 4 que parecen seguimiento o recorte (sticker Bob Esponja ×2, mosaico en la boca, rótulos sobre la tapa, CENSURADO), 0 casos de persona recortada delante de texto gigante, 0 pantallas con persona sobre fondo nuevo (salvo el fondo difuminado 10:01-10:05), 1 pantalla partida/triple (0:02,2-0:05,6), 1 PiP (10:11-10:15,5), 0 congelados con recorte. Desenfoque selectivo de fondo: no observado (solo desenfoque total en 4,4-5,6 s y en el relleno del live).

## sonido

# sonido.md — video 08_Z4koWx6BAp4

Sin escuchar el audio: toda lectura de música/efectos es **[INDIRECTO]** (nivel, espectro, ritmo de `cama.tsv`) salvo lo marcado **[TEXTO]** (transcripción Whisper, `voz.json`/`voz.srt`). No se nombran pistas.

## Sonoridad (`loudness_resumen.txt`)
Integrada **-14,8 LUFS**; LRA **8,9 LU**; pico **1,0 dBFS** (por encima de 0: posible recorte/true-peak). Es una mezcla alta y bastante comprimida para YouTube (referencia habitual -14), con rango dinámico medio por el contraste voz directa / susurros de noche.

## Panorama general (espectrogramas `espectro_00…04`, bloques de 5 min; el último de 76 s)
- **Voz directa permanente**: energía continua en 100-700 Hz con formantes hasta ~3 kHz en los cinco bloques; no hay bandas armónicas horizontales sostenidas ni pulsos regulares que sugieran **cama musical continua** en 0:00-21:06 **[INDIRECTO]**. `cama_cambios.tsv` marca solo ventanas cortas de "ritmo" (80-85 s, 120-135 s, 205-210 s, 230-235 s, 695-700 s, 1070-1080 s): ver tabla; ninguna dura más de 15 s.
- Ambiente: lluvia/ruido de patio en 3:25-4:20 (más ruido de banda ancha, 4:03 Whisper "Está lloviendo muy fuerte" **[TEXTO]**), tinaco vacío con eco/reverb corto en las tomas "dentro del tinaco", y viento/tráfico en 18:38-21:00 (espectro_03: banda ancha más alta desde ~1122 s) **[INDIRECTO]**.
- **Música de cierre**: en `espectro_04` (1200-1276 s) aparecen bandas armónicas horizontales (500-2500 Hz) y pulsos desde ≈66-67 s del bloque = **≈1266,7 s** (corte T216, tarjeta de suscripción) **[INDIRECTO]**; la voz termina en 1266,5 ("panas.") y el locutor de YouTube-like (voz: "YouTube cree que este video…", 1268,28 **[TEXTO]**) habla encima.

## Tabla de eventos
| TC | tipo | evidencia | qué pasa en imagen / diálogo |
|---|---|---|---|
| 0:00,40 | golpe/impacto | `golpes.tsv` +108,7 LU (arranque tras silencio digital) | Primer fotograma: selfie y primera palabra "En este video…" **[TEXTO]** |
| 0:20-0:21 | cambio de cama | `cama_cambios` ritmo→sin_ritmo | Whip a tinaco; pasada a B-roll |
| 0:30,5 / 0:39,7 / 0:45,7 | golpes (+8 a +10 LU) | `golpes.tsv` | Dalí habla; cortes T12/T15 [INDIRECTO] |
| 1:20-1:25 | posible música/efecto bajo | `cama_cambios` sin_ritmo→ritmo -34 dB, luego -21 dB | Daniel dice "huele a patas", sube al tinaco (1:19-1:25) |
| 1:24,10 / 1:26,80 / 1:29,50 / 1:32,40 | golpes (+16 a +20 LU) | `golpes.tsv` | Daniel trepa/entra; Bob Esponja sticker 1:24 (golpe coincide) [INDIRECTO] |
| 1:35 / 1:45 | cambio de nivel de huecos | `cama_cambios` -28→-15 dB y -14→-25 dB | Daniel dentro del tinaco; agua llenándose [INDIRECTO] |
| 1:53,6-1:55,0 | hueco en la transcripción | `voz.srt` salta de 1:24,6 a 1:53,6 | 30 s sin voz transcrita: Daniel en agua/chapoteo y manguera [TEXTO]/[INDIRECTO] |
| 2:00-2:15 | posible música/efecto | `cama_cambios` ritmo | Teléfono 12:43 y charla a cámara [INDIRECTO] |
| 2:26-2:29,3 | efecto de sonido probable (Titanic) | sin evidencia de espectro; **[NO REVISADO por audio]** | Overlay Titanic + nieve |
| 2:40,60 | golpe +16 LU | `golpes.tsv` | Daniel señala a Dalí ("Si pierdo, tienes que regresar") |
| 2:48-2:50 | efecto/ruido glitch | corte T42 "HHHH" 2:49,38 | Pared de letras glitch; probable "risa"/grito de meme **[INDIRECTO]** |
| 3:25,70-3:30 | broadband +8 dB (lluvia/viento) | `cama_cambios` -8→ritmo -14 dB; espectro_00 franja brillante ~205-210 s | Tinaco con reja y lluvia (B-roll) [INDIRECTO] |
| 3:50-3:55 | ritmo breve | `cama_cambios` | Cubetas llenando; chapoteo [INDIRECTO] |
| 4:55,80 | golpe +15,6 LU | `golpes.tsv` | Dalí en coche; hace gesto de "dos cosas" |
| 5:18,60 | golpe +19,8 LU | `golpes.tsv` | Entra al mercado/POV pierna (corte T82 5:19,27: golpe 0,7 s antes) |
| 5:51,30 / 5:55,80 | golpes (+16,5 / +22,8) | `golpes.tsv` | Dalí al hablar de comida; reacciones |
| 6:00,9-6:02 | risa de Daniel + rótulo Shrek | voz "Como mi primo" 360,44-360,78 **[TEXTO]** | Daniel ríe; "DANIEL NORTEÑO" |
| 6:50,30 | golpe +20,2 LU | `golpes.tsv` | Corte T96 (6:50,00) a plano cerrado con bolsas |
| 7:05,00 / 7:13,70 / 7:38,80 | golpes +16-17 LU | `golpes.tsv` | Abre vaso unicel; mordiscos |
| 7:52,30 y 7:54,60 | golpes grandes (+49,7 y +53,4 LU) | `golpes.tsv` | Memes sonoros ("A la máquina güey" / "Hijo de…") **[INDIRECTO]**; coinciden con ardilla explosiva y cara de terror |
| 7:40-7:50 | cambio de nivel | `cama_cambios` 7:40 -32→-21, 7:50 -20→-67 dB | Daniel se mete al agua; luego plano vacío del tinaco (casi silencio) [INDIRECTO] |
| 7:46-7:50 | silencio/ambiente mínimo | cama -67 dB en huecos | Tinaco solo con bolillo mientras Daniel está dentro |
| 8:23,30 | golpe +14,7 LU | `golpes.tsv` | "¿Cómo voy a comer esto?" |
| 8:33,0 | censura de palabra **[TEXTO]** | Whisper "p***" | "Alguien desayunó, p*** de payaso." |
| 9:57,60 | golpe +26,7 LU | `golpes.tsv` | Dalí "voy a ponerle la alerta"; ruido de alerta [INDIRECTO] |
| 10:07,40 / 10:08,70 / 10:09,60 | golpes +14/+26/+14 LU | `golpes.tsv` | Dalí coloca el teléfono sobre el tinaco: la alerta sísmica suena (voz "Alerta císnica" 10:12,8-10:15,5 **[TEXTO]**) |
| 10:05-10:10 | cambio de cama | `cama_cambios` -18→-32→-23 dB | Transición de Dalí a la broma [INDIRECTO] |
| 10:20,0 | reacción | voz "No, manches" **[TEXTO]** | Daniel se asusta |
| 11:20,00 | golpe +14 LU | `golpes.tsv` | "Se siente que falta el aire" |
| 11:35-11:40 | ritmo (película/sonido del teléfono) | `cama_cambios` -37 dB ritmo | Daniel ve una película con el teléfono; Dalí escucha **[TEXTO]** ("hasta que se escucha") |
| 11:54,70 / 12:01,30 / 12:20,20 | golpes +14-20 LU | `golpes.tsv` | Dalí lanza el bolillo al tinaco (11:58); chapoteo |
| 11:56,98-11:57,6 | clip stock (explosión) | corte T136 0,6 s | Efecto/meme [INDIRECTO] |
| 12:37-12:55 | risas | voz **[TEXTO]** ("¡Qué asco!", "Qué rico") | Dalí come el bolillo mojado |
| 13:05,00 | cambio de cama | `cama_cambios` -9→-33 dB | Daniel sube la voz/llamada telefónica (voz del vendedor tras el altavoz) |
| 13:43,40 | golpe +20,8 LU | `golpes.tsv` | "¿Por qué no lo dijo antes, güey?" |
| 13:10-14:46 | voz telefónica (altavoz) | texto de dos voces en `voz.srt` **[TEXTO]** | Llamadas a pizzería |
| 14:48-14:53 | tictac/cronómetro del celular | imagen (UI) | No hay evidencia de sonido [NO REVISADO] |
| 15:00,70 | golpe +33,9 LU | `golpes.tsv` | Dalí golpea/abre la tapa; "Ay qué pedo" 15:01,7 **[TEXTO]** |
| 15:09-15:12 | golpes de tapa | espectro_01 (franjas anchas) | Tapa del tinaco cerrada, Daniel pide aire [INDIRECTO] |
| 16:19,00 / 16:20,50 | golpes +25,5 / +19,7 | `golpes.tsv` | Daniel come pizza, "Se rifaron" |
| 16:20 | cambio de cama | `cama_cambios` -27→-17 dB | Ruido de pizza vapor [INDIRECTO] |
| 17:50-18:00 | ritmo breve | `cama_cambios` | Lámpara LED; "neumonía" |
| 17:54,40 | golpe +16,9 LU | `golpes.tsv` | Daniel muestra el teléfono 1:52 |
| 18:40 | cambio de nivel | `cama_cambios` -20→-10 dB | De noche a día: más ruido de fondo (espectro_03 sube desde 1122 s) [INDIRECTO] |
| 19:33-19:36 | cambio de voz/ambiente | voz "mis respetos para el creador" **[TEXTO]** | Clip externo: sonido propio del clip @retojorjais [INDIRECTO] |
| 20:00-20:05 | cambios de nivel | `cama_cambios` -32→-17→-34 dB | Daniel sale del tinaco |
| 20:05,40 / 20:14,40 / 20:17,80 / 20:27,60 / 20:30,00 | golpes (+19 a +36 LU) | `golpes.tsv` | Pasos/pies, "Oh shit", "Por fin" (20:28-20:31) **[TEXTO]**; 20:14,40 coincide con corte T207 (20:14,25) |
| 21:06,7 | entra música de cierre | espectro_04 bandas armónicas | Corte a tarjeta final; "YouTube cree…" 1268,28 **[TEXTO]** |

### Silencios (`silencios.txt`, ≥0,25 s; los ≥0,4 s fuera de pausas normales)
| TC | dur | contexto |
|---|---|---|
| 2:40,2-2:40,5 | 0,30 | Pausa en la frase "Si pierdo, tienes que regresar con…" (pausa normal) |
| 7:51,2-7:52,2 | 0,95 | Pausa y golpe del meme "Esta buenis…" → "A la máquina güey" (silencio de 0,95 s previo al golpe +49,7 LU) |
| 7:53,7-7:54,4 | 0,77 | Pausa justo antes de "Hijo de…" (golpe +53,4 LU) |
| 7:59,4-8:00,0 | 0,59 | Cierre del bloque de memes y corte T105 (7:58,5) |
| 9:56,9-9:57,3 | 0,41 | Pausa antes de la alerta/golpe 9:57,6 |
| 10:05,4-10:09,5 | 0,34-0,52 | Pausas de la preparación de la broma (Dalí) |
| 13:01,2-13:01,5 | 0,31 | Pausa de la llamada |
| 14:59,9-15:00,4 | 0,47 | Antes del golpe 15:00,7 (Dalí pone la tapa) |
| 15:11,2-15:11,8 | 0,56 | Tapa cerrada |
| 16:18,3-16:18,7 | 0,30 | Pausa al comer pizza |
| 20:11,7-20:14,1 | 0,34-0,84 | Pausas al intentar salir; 0,84 s a 20:13,25 justo antes del golpe de corte T207 (20:14,25) |
| 20:26,3-20:27,5 | 0,27-0,38 | Pausas "Oh shit… Oh…" |

(Nota: las marcas de `silencios.txt` en minutos 471-481 s equivalen a **7:51-8:01**; en la tabla anterior se usan los mismos instantes.)

### Voz en off vs voz directa
Toda la voz es **directa/grabación in-situ**; no se detecta voz en off de locución separada **[INDIRECTO]**. Los saltos de nivel de voz coinciden con el cambio de micrófono: A-cámara en selfie (≈ -15 a -17 LUFS), llamada telefónica por altavoz (voz del vendedor más baja y con banda estrecha), Dalí en coche y mercado (más ruido). Hueco de transcripción 1:53,6 (arriba) y 8:14-8:20 (8:14,7→8:20,9) sin voz transcrita: Dalí/Daniel callados o ruido de mercado.

### Ducking
No se observa ducking de música bajo diálogo (no hay música sostenida). Solo la música de cierre (21:06,7) convive con la voz de YouTube **[TEXTO]**.


---
# Video 09_V5wsTwEhUGI

## resumen_registro

# Resumen del registro - 09_V5wsTwEhUGI

- Tomas v2: 399 filas (387 duros, 11 graduales, 1 inicio); 1 falso positivo confirmado (T8, cierre del iris). 18 cortes ocultos añadidos [AÑADIDO] -> aprox. 416 tomas reales (+-10).
- Mediana 2.99 s; toma más larga 18:06.25-18:45.16 (38.91 s). Gancho 0-30 s: 13 tomas, 24 cortes/min; desarrollo 14.5 cortes/min.
- Gráficos: unos 38 filas en `graficos.md` (emojis x3, título A PUNTO DE QUEBRAR x3, vidrio, iPhone, iris + 3 tarjetas, flecha, logo + chef, contador $, corazón, maletín, 3 tarjetas de reseña, 3 flechas/marcos REC, 10 tags de canal, B/N 4:27, glitch). Los 10 principales medidos a +-0.1 s con fotogramas extra (extra/g01-g19, h01-h07).
- Máscaras/recortes: 13 filas en `roto.md` (sombrero/chaqueta chef, iPhone, iris/lente, vidrio, fachada rosa selectiva, censuras pixeladas).
- Sonido: 264 golpes en golpes.tsv, ~45 eventos documentados; I -12.2 LUFS, LRA 6.5, pico +2.7 dBFS; sin silencios >=0.4 s; ~14 tramos con ritmo en cama; sin música continua claro. Todo indirecto (no se escuchó).
- Cobertura: abiertas todas las hojas (gancho_1-4, min_000-025, tomas_001-013, espectro_00-05), cada una una vez.
- Sin revisar fotograma a fotograma: 1:06-1:30 (whips y tomas rápidas), 2:34-3:15 (POV), tomas largas de más de 10 s (T58, T119, T136, T148) por posibles cortes ocultos.
- Dudas: el encuadre/contenido por bloque de tomas.md es aproximado fuera del gancho (descripciones de lo visto en hojas, +-1 s en límites); los TC de v2 son exactos. Las tomas 4:27 (B/N) y marco REC (2:08.46-2:23.3, 9:13-9:36, 18:56-19:09) son +-0.1 s solo en la entrada.
- Numeración: tomas_*.jpg usa tomas.csv (388), no v2 (399): cruzar por TC.
- Cambios suaves de candidatos.csv (345): ~45 identificados como gráfico/zoom digital; el resto no clasificado uno a uno.

## tomas

# Registro de tomas - 09_V5wsTwEhUGI (Llevé 100 Clientes a Negocios al Borde de la Quiebra, 25:58)

Fuente de numeración: `tomas_v2.csv` (399 filas: 387 duros, 11 graduales, 1 inicio). Las hojas `tomas_001-013.jpg` usan la numeración de `tomas.csv` (388 cortes duros), que difiere de v2 (v2 = csv + graduales previos); se cruza siempre por TC. Los TC de v2 son exactos; encuadre, movimiento y contenido vienen de mi lectura de las hojas (tomas_*, min_*, gancho_*) y de fotogramas extra, y son descriptivos por bloque (±1 s en los límites de bloque). Las tomas consecutivas con mismo encuadre/rol se agrupan en rangos `Ta–Tb` (suma <10 s, "seco (xN)" = N cortes secos). Filas `T<n>b` marcadas [AÑADIDO] son cortes ocultos (flash, glitch, barrido, rebanadas) no presentes en v2.

Leyenda corte de entrada: seco / flash blanco / glitch / whip / zoom-transición / disolvencia / match / FP.

| T | inicio | fin | dur s | encuadre | movimiento | corte de entrada | contenido | rol |
|---|---|---|---|---|---|---|---|---|
| T1 | 0:00.00 | 0:00.63 | 0.63 | PM | mano | seco(inicio) | Daniel selfie riendo, calle con árboles; subtítulo 'En este vídeo' | A-cámara |
| T2 | 0:00.63 | 0:01.44 | 0.80 | PG | fija | flash blanco+glitch (0:0.55-0.65) | exterior dulcería morada con censura pixelada y emoji 3D caramelo | gráfico/B-roll |
| T3 | 0:01.44 | 0:02.17 | 0.73 | PG | fija | flash blanco+glitch (1:1.40) | exterior pizzería con toldo rojo pixelado + emoji pizza 3D (mujer con sombrero a la izq.) | gráfico/B-roll |
| T4 | 0:02.17 | 0:03.00 | 0.83 | PG | fija | flash/desenfoque (2.17-2.20) | fachada rosa de heladería pixelada + emoji helado 3D | gráfico/B-roll |
| T5 | 0:03.00 | 0:03.67 | 0.67 | gráfico completo | fija | gradual (la helado cae y se oscurece 2.9-3.1) | fachada en B/N oscurecida con texto 'A PUNTO' -> 'DE' (3.0-3.65) | gráfico |
| T6 | 0:03.67 | 0:08.60 | 4.93 | gráfico completo + PM | fija / mano | seco (flash+vidrios rotos 3.65-3.75) | 'QUEBRAR' rojo con billetes y vidrio roto (3.7-4.95); rompe el vidrio y revela selfie de Daniel a 5.0-5.1 [corte oculto T6b]; selfie con iPhone 3D hasta 8.3 | gráfico + A-cámara |
| T6b | 0:05.00 | 0:05.10 | 0.10 | PM | mano | glitch/cristal roto (4.95-5.10) | [AÑADIDO] Daniel selfie con trozos de vidrio, rompe el título y entra con 'Y es que panas'; ±0.1 | A-cámara |
| T7 | 0:08.60 | 0:10.44 | 1.84 | gráfico completo | fija | gradual (iris/círculo blanco 8.3-8.5) | fondo blanco topográfico con 3 tarjetas de negocios (Sugar Bunker, Pizzas Arezzo, Saboréalo7) 8.5-10.35 | gráfico |
| T8 | 0:10.44 | 0:10.68 | 0.23 | PM | mano | FP (cierre del iris/lente 10.35-10.65; es transición del gráfico, no corte) | regresa a selfie con lente de aumento sobre cara | FP |
| T9 | 0:10.68 | 0:14.95 | 4.27 | PM | mano | seco(10.68; flash al 10.7-10.8) | Daniel selfie sonriendo con flecha roja neón (10.6-12.5), logo YouTube 3D (12.65-14.85) y gorro/chaqueta de chef (13.05-14.85) | A-cámara |
| T10 | 0:14.95 | 0:15.78 | 0.83 | PG | mano | flash blanco (14.9) | mujer camina por calle hacia cámara (B-roll tiendas) | B-roll |
| T11 | 0:15.78 | 0:16.78 | 1.00 | PG | mano | seco | clientes haciendo fila frente a pizzería (toldo rojo) | B-roll |
| T12 | 0:16.78 | 0:18.22 | 1.43 | PG | mano | seco | fachada morada Sugar Bunker con fila afuera | B-roll |
| T13 | 0:18.22 | 0:26.46 | 8.24 | PM -> gráfico -> PM | mano | seco (18.22; flash/blur previo) | jóvenes comiendo pizza; contador $ verde 18.4-21.75 sobre fondo de dinero (cambio de fondo 19.15 [T13b]); transición de rebanadas verticales a selfie 21.8-22.1 [T13c]; selfie con corazón y maletín 22.7-26.3 | B-roll + gráfico + A-cámara |
| T13b | 0:19.15 | 0:21.80 | 2.65 | gráfico completo | fija | seco/whip (19.1-19.2) | [AÑADIDO] fondo cambia de la escena al fondo B/N de billetes con $10000 (ver graficos) | gráfico |
| T13c | 0:21.85 | 0:26.46 | 4.61 | PM | mano | corte en rebanadas verticales (21.8-22.1) | [AÑADIDO] selfie nuevo lugar con escaleras; corazón 22.7-26.3, maletín 23.95-26.3; ±0.1 | A-cámara |
| T14 | 0:26.46 | 0:29.80 | 3.34 | PM | mano | seco + zoom digital (26.46, punch-in con desenfoque 26.5-26.8) | selfie nuevo lugar, árboles; pasa a 'ahorita ya estamos llegando' | A-cámara |
| T15 | 0:29.80 | 0:45.88 | 16.08 | PG/PM/gráfico | gimbal/mano | seco | interior Sugar Bunker (29.8-31.8); selfie leyendo mensaje (31.8-33.4) [T15b]; tarjeta reseña SUGAR BUNKER 33.45-40.9 [T15c]; selfie (40.9-45.9) con punch-in 44.38 [T15d] | B-roll + gráfico + A-cámara |
| T15b | 0:31.80 | 0:33.40 | 1.60 | PM | mano | seco | [AÑADIDO] selfie mirando abajo (lee mensaje) ±1 | A-cámara |
| T15c | 0:33.45 | 0:40.90 | 7.45 | gráfico (overlay) | fija | fade a oscuro + letras entrando | [AÑADIDO] tarjeta reseña SUGAR BUNKER sobre selfie oscurecido; no hay cambio de plano debajo; ±0.1 | gráfico |
| T15d | 0:40.90 | 0:45.88 | 4.98 | PM | mano | corte en rebanadas/blur horizontal (40.5-41.0) | [AÑADIDO] selfie 'Así que bueno'; punch-in/zoom digital 0:44.38 | A-cámara |
| T16 | 0:45.88 | 0:50.05 | 4.17 | PM | mano | seco | selfie en esquina con coches blancos; adelanta que irán a negocios que necesitan apoyo | A-cámara |
| T17 | 0:50.05 | 1:01.30 | 11.25 | gráfico completo | fija | seco | fachada rosa en blanco y negro selectivo con flecha roja neón y censura pixelada (ver graficos.md) | gráfico |
| T17b | 0:52.65 | 0:59.33 | 6.68 | PM | mano | rebanadas verticales (52.65-53.0) | [AÑADIDO] selfie sonriendo estacionamiento; ±0.1 | A-cámara |
| T17c | 0:59.33 | 1:01.30 | 1.97 | PM | mano | seco (candidato 0.251) | [AÑADIDO] selfie más cercano, sonríe; ±0.5 | A-cámara |
| T18 | 1:01.30 | 1:04.70 | 3.40 | PM | caminando | seco | vlog caminando junto a valla verde, se come un dulce; tag Sugar Bunker arriba-izq 1:01.4-1:06.5 | A-cámara |
| T19 | 1:04.70 | 1:06.20 | 1.50 | PG | mano | seco | fachada morada de Sugar Bunker con coches | B-roll |
| T20 | 1:06.20 | 1:14.94 | 8.74 | PM/PG | caminando/mano | gradual (desenfoque/barrido detectado a 5 fps) | Daniel camina por la calle hacia la tienda (de espaldas, con mochila), se cruza con gente; whip 1:13.6-1:14.8 | acción |
| T20b | 1:07.00 | 1:09.00 | 2.00 | PM | caminando | seco | [AÑADIDO] vlog caminando de espaldas con mochila; ±1 | acción |
| T20c | 1:09.20 | 1:11.00 | 1.80 | PM | caminando | seco (candidato 1:09.20, 0.280) | [AÑADIDO] Daniel caminando de frente comiendo dulce; ±0.5 | A-cámara |
| T20d | 1:11.00 | 1:13.20 | 2.20 | PM | mano/POV | seco | [AÑADIDO] brazo con dulce en primer plano y chicos; ±1 | acción |
| T20e | 1:13.20 | 1:14.94 | 1.74 | PM/PG | whip | whip/desenfoque 1:13.6-1:14.8 | [AÑADIDO] Daniel con chico de camisa blanca; whip hacia calle 1:14; ±1 | acción |
| T21 | 1:14.94 | 1:17.41 | 2.47 | PG | fija | seco | grupo grande de fans saludando en la calle (esquina #49) | B-roll |
| T22 | 1:17.41 | 1:19.81 | 2.40 | PG | mano | seco | Daniel de espaldas con mochila frente a grupo de chicos ('¿Qué pensará la gente?') | acción |
| T23 | 1:19.81 | 1:20.65 | 0.83 | PM | mano | seco | Daniel de perfil junto a valla verde, bromea (Claudia Sheinbaum) | acción |
| T24 | 1:20.65 | 1:22.45 | 1.80 | PM | mano | seco | Daniel de espaldas caminando, grupo al fondo | acción |
| T25–T28 | 1:22.45 | 1:26.89 | 4.44 | PG | mano | seco (x4) | grupo de fans con camarógrafo, Daniel de espaldas saludando | acción |
| T29 | 1:26.89 | 1:28.60 | 1.71 | PG | mano | seco | fachada morada de Sugar Bunker desde lejos | B-roll |
| T30 | 1:28.60 | 1:31.06 | 2.46 | PM | mano | gradual (desenfoque/barrido detectado a 5 fps) | Daniel con micrófono entrevistando/pidiendo a chicos y niños que actúen como clientes (frente a Barbacoa El Carrizal); varios planos PM/PG | acción |
| T31–T34 | 1:31.06 | 1:40.53 | 9.48 | PM | mano | seco (x4) | Daniel con micrófono entrevistando/pidiendo a chicos y niños que actúen como clientes (frente a Barbacoa El Carrizal); varios planos PM/PG | acción |
| T35–T37 | 1:40.53 | 1:48.61 | 8.08 | PM | mano | seco (x3) | Daniel con micrófono entrevistando/pidiendo a chicos y niños que actúen como clientes (frente a Barbacoa El Carrizal); varios planos PM/PG | acción |
| T38–T43 | 1:48.61 | 1:58.02 | 9.40 | PM | mano | seco (x6) | Daniel con micrófono entrevistando/pidiendo a chicos y niños que actúen como clientes (frente a Barbacoa El Carrizal); varios planos PM/PG | acción |
| T44 | 1:58.02 | 2:00.42 | 2.40 | PM | mano | seco | Daniel con micrófono entrevistando/pidiendo a chicos y niños que actúen como clientes (frente a Barbacoa El Carrizal); varios planos PM/PG | acción |
| T45 | 2:00.42 | 2:02.82 | 2.40 | PG | mano/POV | seco | calle desde POV bajo, mano en cuadro ('Okey panas miren') | acción |
| T46 | 2:02.82 | 2:08.46 | 5.64 | PM contrapicado | mano | seco | Daniel visto desde abajo (cámara en el suelo/pecho) mirando al cielo | A-cámara |
| T46b | 2:06.00 | 2:06.90 | 0.90 | detalle | mano/POV | seco (candidato 2:06.56) | [AÑADIDO] mano y auto/moto; ±0.5 | B-roll |
| T46c | 2:06.90 | 2:08.46 | 1.56 | PG | fija | seco | [AÑADIDO] fans esperando en la calle (PG, saludan); ±0.5 | B-roll |
| T47 | 2:08.46 | 2:10.63 | 2.17 | PM contrapicado | fija | seco | Daniel contrapicado con marco REC 'CTFID CHANNEL 04' y aberración cromática; saluda a la dueña | A-cámara |
| T48 | 2:10.63 | 2:23.34 | 12.71 | PM contrapicado | fija | seco | Daniel contrapicado con marco REC 'CTFID CHANNEL 04' y aberración cromática; saluda a la dueña | A-cámara |
| T49 | 2:23.34 | 2:25.78 | 2.44 | detalle | mano/POV | seco | POV de estantes de dulces con barrido rápido | B-roll |
| T50 | 2:25.78 | 2:34.49 | 8.71 | PG | mano | seco | interior Sugar Bunker (pared de pines, mostrador, estantes); tag chico arriba-izq 2:26-2:31 | B-roll |
| T50b | 2:27.00 | 2:28.00 | 1.00 | detalle | mano | seco | [AÑADIDO] dulces; ±1 | B-roll |
| T50c | 2:28.00 | 2:30.00 | 2.00 | PG | mano | seco | [AÑADIDO] pasillo con Red Bull; ±1 | B-roll |
| T50d | 2:30.00 | 2:32.00 | 2.00 | PG | mano | seco | [AÑADIDO] mostrador y logo SUGAR BUNKER; ±1 | B-roll |
| T50e | 2:32.00 | 2:34.49 | 2.49 | PM | mano | seco | [AÑADIDO] mano señala el logo de pared; ±1 | B-roll |
| T51–T52 | 2:34.49 | 2:40.06 | 5.57 | detalle | mano/POV | seco (x2) | estantes de dulces, ICEE y mostrador verde lima | B-roll |
| T53 | 2:40.06 | 2:48.24 | 8.18 | detalle | mano/POV | seco | estantes de dulces, ICEE y mostrador verde lima | B-roll |
| T53b | 2:41.70 | 2:44.80 | 3.10 | detalle | mano/POV | seco | [AÑADIDO] foto del mapache de cerca (Pancha); ±1 | B-roll |
| T54 | 2:48.24 | 2:54.44 | 6.21 | PM/detalle | mano/POV | seco | mascota Pancha (foto de mapache enmarcada), mostrador, dueñas al fondo | B-roll |
| T55–T56 | 2:54.44 | 2:59.98 | 5.54 | detalle | mano/POV | seco (x2) | papas importadas (Cheetos, Takis) en estante; mano señala | B-roll |
| T57 | 2:59.98 | 3:03.72 | 3.74 | detalle | mano/POV | seco | bebidas PRIME y latas importadas; Daniel toma una botella amarilla | B-roll |
| T58 | 3:03.72 | 3:15.23 | 11.51 | detalle | mano/POV | seco | bebidas PRIME y latas importadas; Daniel toma una botella amarilla | B-roll |
| T59 | 3:15.23 | 3:22.00 | 6.77 | PM | mano | seco | Daniel dentro de la tienda con botella PRIME conversando con dueña (fuera de cuadro); subtítulos amarillos = otra voz | acción |
| T60 | 3:22.00 | 3:30.78 | 8.77 | PM | mano | seco | Daniel dentro de la tienda con botella PRIME conversando con dueña (fuera de cuadro); subtítulos amarillos = otra voz | acción |
| T61 | 3:30.78 | 3:34.91 | 4.14 | PMC | mano | seco | Daniel más cercano, sigue conversación en tienda | acción |
| T62 | 3:34.91 | 3:46.53 | 11.61 | PM | mano | seco | Daniel en tienda bebiendo PRIME y hablando | acción |
| T63 | 3:46.53 | 3:52.90 | 6.37 | PM | mano | seco | Daniel en tienda bebiendo PRIME y hablando | acción |
| T64–T66 | 3:52.90 | 3:59.47 | 6.57 | PM | mano | seco (x3) | Daniel en tienda bebiendo PRIME y hablando | acción |
| T67 | 3:59.47 | 4:03.01 | 3.54 | PM | mano | seco | fans/niños en la calle ('¿Quién va a ser el primero en querer pasar?') | acción |
| T68 | 4:03.01 | 4:05.38 | 2.37 | PG | mano | seco | niño de espaldas camina hacia la tienda (valla verde) | acción |
| T69–T70 | 4:05.38 | 4:12.38 | 7.01 | detalle | mano/POV | seco (x2) | POV de gomitas y dulces en la mano de Daniel | B-roll |
| T71 | 4:12.38 | 4:15.92 | 3.54 | detalle | mano/POV | seco | POV de gomitas y dulces en la mano de Daniel | B-roll |
| T72–T73 | 4:15.92 | 4:20.99 | 5.07 | PM | mano | seco (x2) | primeros clientes entran a la tienda (niño camina; 'ya empiezan a llegar') | acción |
| T74 | 4:20.99 | 4:27.13 | 6.14 | PM | mano | seco | primeros clientes entran a la tienda (niño camina; 'ya empiezan a llegar') | acción |
| T75 | 4:27.13 | 4:32.94 | 5.81 | PM | mano | seco | niño sale de la tienda; desde 4:27.1 imagen en blanco y negro (desaturado) 'Se fue…' | acción |
| T76–T80 | 4:32.94 | 4:41.11 | 8.17 | PM/PG | mano | seco (x5) | más clientes llegan, mostrador; Daniel observa; amigo Axel en calle | acción |
| T81 | 4:41.11 | 4:44.18 | 3.07 | PM/PG | mano | seco | más clientes llegan, mostrador; Daniel observa; amigo Axel en calle | acción |
| T82 | 4:44.18 | 4:48.79 | 4.60 | PMC | mano | seco | amigo Axel (gorra NY) entrevistado en la calle | acción |
| T83 | 4:48.79 | 4:51.59 | 2.80 | PM | mano | seco | Daniel con celular en la mano: 'Todavía no tiene ni idea' (señora de la tienda) | A-cámara |
| T84 | 4:51.59 | 4:57.43 | 5.84 | PG | mano | seco | tienda con clientes entrando y Daniel afuera | B-roll |
| T85–T86 | 4:57.43 | 5:06.74 | 9.31 | PG | mano | seco (x2) | mostrador de la tienda lleno de clientes; dueña (gorra azul) al fondo | B-roll |
| T87–T88 | 5:06.74 | 5:10.91 | 4.17 | PG | mano | seco (x2) | mostrador de la tienda lleno de clientes; dueña (gorra azul) al fondo | B-roll |
| T89 | 5:10.91 | 5:13.51 | 2.60 | PM | mano | seco | dueña en mostrador responde 'no la verdad no' (sorprendida) | acción |
| T90–T91 | 5:13.51 | 5:18.12 | 4.61 | PG | mano | seco (x2) | tienda llena de jóvenes comprando | B-roll |
| T92 | 5:18.12 | 5:23.72 | 5.61 | PG | mano | seco | tienda llena de jóvenes comprando | B-roll |
| T93 | 5:23.72 | 5:29.30 | 5.57 | PG | mano | seco | tienda llena de jóvenes comprando | B-roll |
| T94 | 5:29.30 | 5:34.37 | 5.07 | PG | mano | seco | tienda llena de jóvenes comprando | B-roll |
| T95–T96 | 5:34.37 | 5:40.24 | 5.87 | PM | mano | seco (x2) | chico con cadena (camiseta gris) entrevistado: 'ya me conocen' / 'Engordando con Daniel' | acción |
| T97–T98 | 5:40.24 | 5:49.48 | 9.24 | PM | mano | seco (x2) | chico con cadena (camiseta gris) entrevistado: 'ya me conocen' / 'Engordando con Daniel' | acción |
| T99–T101 | 5:49.48 | 5:56.82 | 7.34 | PM | mano | seco (x3) | chico con cadena (camiseta gris) entrevistado: 'ya me conocen' / 'Engordando con Daniel' | acción |
| T102 | 5:56.82 | 6:00.83 | 4.00 | PM | mano | seco | chico con cadena (camiseta gris) entrevistado: 'ya me conocen' / 'Engordando con Daniel' | acción |
| T103–T104 | 6:00.83 | 6:05.70 | 4.87 | PM | mano | seco (x2) | dueñas de la tienda conversando con Daniel (sonríen) | acción |
| T105–T108 | 6:05.70 | 6:13.40 | 7.69 | PM | mano | seco (x4) | youtuber invitado con gorra NY y cámara llega a la tienda | acción |
| T109 | 6:13.40 | 6:18.78 | 5.38 | PM | mano | gradual (desenfoque/barrido detectado a 5 fps) | youtuber invitado con gorra NY y cámara llega a la tienda | acción |
| T110–T112 | 6:18.78 | 6:26.02 | 7.23 | PM | mano | seco (x3) | youtuber invitado con gorra NY y cámara llega a la tienda | acción |
| T113–T114 | 6:26.02 | 6:28.29 | 2.27 | PM | mano | seco (x2) | Daniel con celular grabando frente a la tienda | A-cámara |
| T115 | 6:28.29 | 6:37.16 | 8.88 | PM | mano | seco | Daniel graba al youtuber en la tienda | acción |
| T116–T117 | 6:37.16 | 6:41.10 | 3.94 | PM | mano | seco (x2) | interior con dueñas y youtuber; Daniel con celular | acción |
| T118 | 6:41.10 | 6:47.97 | 6.87 | PM | mano | seco | interior con dueñas y youtuber; Daniel con celular | acción |
| T119–T120 | 6:47.97 | 6:54.85 | 6.88 | PM | mano | seco (x2) | interior con dueñas y youtuber; Daniel con celular | acción |
| T121 | 6:54.85 | 7:00.45 | 5.60 | PM | mano | seco | interior con dueñas y youtuber; Daniel con celular | acción |
| T122–T123 | 7:00.45 | 7:07.19 | 6.74 | PM | mano | seco (x2) | dueñas felicitan a Daniel, apretón de manos, hablan de Pancha la gerente | acción |
| T124 | 7:07.19 | 7:24.91 | 17.72 | PM | mano | seco | dueñas felicitan a Daniel, apretón de manos, hablan de Pancha la gerente | acción |
| T125 | 7:24.91 | 7:35.15 | 10.24 | PM | mano | seco | dueñas felicitan a Daniel, apretón de manos, hablan de Pancha la gerente | acción |
| T126–T129 | 7:35.15 | 7:41.59 | 6.43 | PM | mano | seco (x4) | chicos fuera (valla verde) prueban Nerds/Peelerz | B-roll |
| T130–T133 | 7:41.59 | 7:50.54 | 8.95 | PM | mano | seco (x4) | chicos fuera (valla verde) prueban Nerds/Peelerz | B-roll |
| T134 | 7:50.54 | 7:57.48 | 6.94 | PM | mano | seco | chicos fuera (valla verde) prueban Nerds/Peelerz | B-roll |
| T135 | 7:57.48 | 8:01.78 | 4.30 | PM | mano | seco | chicos fuera (valla verde) prueban Nerds/Peelerz | B-roll |
| T136 | 8:01.78 | 8:04.22 | 2.44 | PM | mano | seco | chico explica 'están muy ricos' | B-roll |
| T137–T139 | 8:04.22 | 8:12.73 | 8.51 | detalle/PM | mano | seco (x3) | estantes y dueñas; Daniel cuenta que gastó $1,640 | B-roll |
| T140 | 8:12.73 | 8:15.73 | 3.00 | PPP/PP | mano | seco | Daniel selfie en calle (otro negocio: pizzería) presenta mensaje | A-cámara |
| T141 | 8:15.73 | 8:43.52 | 27.79 | PM | mano | seco | Daniel selfie junto a muro blanco; tarjeta Pizzas Arezzo 8:20.1-8:31.0 como overlay (misma toma de 27.8 s) | A-cámara |
| T142–T143 | 8:43.52 | 8:52.20 | 8.67 | PM | mano | seco (x2) | Daniel en calle con celulares/tiendas, indica 'carril compartido'; hay fans | acción |
| T144–T145 | 8:52.20 | 8:59.54 | 7.34 | PM | mano | seco (x2) | Daniel de espaldas instruyendo al grupo de fans | acción |
| T146–T148 | 8:59.54 | 9:09.15 | 9.61 | PM | mano | seco (x3) | grupo de fans con Daniel antes de entrar a pizzería | acción |
| T149 | 9:09.15 | 9:13.69 | 4.54 | PG | mano | seco | calle caminando hacia la pizzería con tag Pizzas Arezzo arriba-izq 9:09-9:13 | B-roll |
| T150–T152 | 9:13.69 | 9:22.20 | 8.51 | PM contrapicado | fija | seco (x3) | Daniel contrapicado bajo toldo rojo DIDI Food con marco REC; presenta idea al pizzero | A-cámara |
| T153 | 9:22.20 | 9:36.80 | 14.60 | PM contrapicado | fija | seco | Daniel contrapicado bajo toldo rojo DIDI Food con marco REC; presenta idea al pizzero | A-cámara |
| T154 | 9:36.80 | 9:38.51 | 1.71 | PM contrapicado | fija | gradual (desenfoque/barrido detectado a 5 fps) | Daniel contrapicado bajo toldo rojo DIDI Food con marco REC; presenta idea al pizzero | A-cámara |
| T155 | 9:38.51 | 9:44.62 | 6.11 | detalle | mano/POV | seco | vitrina de pizzas 'Rebanada Jumbo / Chicken Bake' | B-roll |
| T156 | 9:44.62 | 9:55.70 | 11.08 | detalle | mano/POV | seco | vitrina de pizzas 'Rebanada Jumbo / Chicken Bake' | B-roll |
| T157 | 9:55.70 | 10:03.64 | 7.94 | PG | mano | seco | puesto de pizzas en la banqueta del puente | B-roll |
| T158 | 10:03.64 | 10:07.04 | 3.40 | PG | mano | seco | puesto de pizzas en la banqueta del puente | B-roll |
| T159 | 10:07.04 | 10:13.85 | 6.81 | detalle/PM | mano/POV | seco | pizzero detrás del mostrador; Daniel pregunta si las hacen a mano | acción |
| T160 | 10:13.85 | 10:19.45 | 5.61 | detalle/PM | mano/POV | seco | pizzero detrás del mostrador; Daniel pregunta si las hacen a mano | acción |
| T161–T163 | 10:19.45 | 10:26.80 | 7.35 | PM | mano | seco (x3) | dueño de pizzería (Abraham) explica ingredientes | acción |
| T164 | 10:26.80 | 10:29.76 | 2.96 | PM | mano | gradual (desenfoque/barrido detectado a 5 fps) | dueño de pizzería (Abraham) explica ingredientes | acción |
| T165–T166 | 10:29.76 | 10:34.60 | 4.84 | PM | mano | seco (x2) | Daniel come pizza hawaiana bajo toldo rojo | A-cámara |
| T167 | 10:34.60 | 10:39.00 | 4.40 | PM | mano | seco | dueño ofrece refresco; plano a mostrador | acción |
| T168 | 10:39.00 | 10:48.98 | 9.98 | PM | mano | seco | Daniel come y conversa con dueño | A-cámara |
| T169 | 10:48.98 | 11:00.83 | 11.85 | PM | mano | seco | Daniel come y conversa con dueño | A-cámara |
| T170–T171 | 11:00.83 | 11:08.57 | 7.74 | PM | mano | seco (x2) | Daniel come y conversa con dueño | A-cámara |
| T172 | 11:08.57 | 11:16.24 | 7.67 | PM | mano | seco | dueño de pizzería habla de clientes | acción |
| T173 | 11:16.24 | 11:22.22 | 5.97 | PG | mano | seco | interior pizzería: dueño y horno | B-roll |
| T174 | 11:22.22 | 11:33.59 | 11.38 | PG/detalle | mano/POV | seco | horno con pizza de pepperoni (11:23-11:25 y 11:33 detalle) | B-roll |
| T175 | 11:33.59 | 11:38.40 | 4.81 | PG/detalle | mano/POV | seco | horno con pizza de pepperoni (11:23-11:25 y 11:33 detalle) | B-roll |
| T176 | 11:38.40 | 11:39.43 | 1.03 | PM | mano | seco | dueño y empleada en cocina; calor | acción |
| T177 | 11:39.43 | 11:51.58 | 12.15 | PM | mano | seco | dueño y empleada en cocina; calor | acción |
| T178 | 11:51.58 | 11:54.11 | 2.54 | PM | fija | seco | dueño habla a cámara de lo difícil del negocio (plano cerrado) | acción |
| T179 | 11:54.11 | 12:01.62 | 7.51 | PM | fija | seco | dueño habla a cámara de lo difícil del negocio (plano cerrado) | acción |
| T180 | 12:01.62 | 12:08.43 | 6.81 | PM | fija | seco | dueño habla a cámara de lo difícil del negocio (plano cerrado) | acción |
| T181 | 12:08.43 | 12:16.07 | 7.64 | PM | fija | seco | dueño habla a cámara de lo difícil del negocio (plano cerrado) | acción |
| T182–T183 | 12:16.07 | 12:25.88 | 9.81 | PM | mano/POV | seco (x2) | mostrador, preguntas al dueño sobre el puente | acción |
| T184 | 12:25.88 | 12:35.36 | 9.48 | PM | mano/POV | seco | mostrador, preguntas al dueño sobre el puente | acción |
| T185 | 12:35.36 | 12:38.49 | 3.14 | PM | mano | seco | chicos (fans) en fila: 'van a pasar cada 20 segundos' | acción |
| T186–T187 | 12:38.49 | 12:45.20 | 6.71 | PG | mano | seco (x2) | fans llegan a puesto y piden rebanada | B-roll |
| T188–T189 | 12:45.20 | 12:52.00 | 6.81 | detalle/PM | mano | seco (x2) | clientes piden pizza; pizzero atiende | acción |
| T190 | 12:52.00 | 13:01.15 | 9.14 | detalle/PM | mano | seco | clientes piden pizza; pizzero atiende | acción |
| T191–T193 | 13:01.15 | 13:08.75 | 7.61 | PM | mano | seco (x3) | cliente pide hawaiana; menú; tag Pizzas Arezzo arriba-izq 13:15-13:19 | acción |
| T194–T195 | 13:08.75 | 13:17.23 | 8.48 | PM | mano | seco (x2) | cliente pide hawaiana; menú; tag Pizzas Arezzo arriba-izq 13:15-13:19 | acción |
| T196–T197 | 13:17.23 | 13:24.04 | 6.80 | PM | mano | seco (x2) | cliente pide hawaiana; menú; tag Pizzas Arezzo arriba-izq 13:15-13:19 | acción |
| T198–T199 | 13:24.04 | 13:30.88 | 6.84 | PM | mano | seco (x2) | cliente pide hawaiana; menú; tag Pizzas Arezzo arriba-izq 13:15-13:19 | acción |
| T200–T201 | 13:30.88 | 13:36.65 | 5.78 | PM | mano | seco (x2) | cliente pide hawaiana; menú; tag Pizzas Arezzo arriba-izq 13:15-13:19 | acción |
| T202 | 13:36.65 | 13:39.18 | 2.54 | PG | mano | seco | llegan clientes reales (glitch 13:36.7); fila | B-roll |
| T203–T205 | 13:39.18 | 13:46.19 | 7.01 | PM | mano | seco (x3) | dueño sirve a clientes (fila crece) | acción |
| T206–T208 | 13:46.19 | 13:55.10 | 8.91 | PM | mano | seco (x3) | dueño sirve a clientes (fila crece) | acción |
| T209–T211 | 13:55.10 | 14:03.38 | 8.27 | PM | mano | seco (x3) | dueño sirve a clientes (fila crece) | acción |
| T212–T214 | 14:03.38 | 14:11.82 | 8.44 | PM/PG | mano | seco (x3) | clientes pidiendo en fila; pizzero apurado | acción |
| T215–T219 | 14:11.82 | 14:20.89 | 9.07 | PM/PG | mano | seco (x5) | clientes pidiendo en fila; pizzero apurado | acción |
| T220 | 14:20.89 | 14:23.80 | 2.90 | PG | mano | seco | dueño ocupado, refrigerador con refrescos | B-roll |
| T221 | 14:23.80 | 14:37.28 | 13.48 | PG | mano | seco | dueño ocupado, refrigerador con refrescos | B-roll |
| T222 | 14:37.28 | 14:42.40 | 5.12 | PG | mano | seco | dueño ocupado, refrigerador con refrescos | B-roll |
| T223 | 14:42.40 | 14:45.99 | 3.59 | PG | mano | gradual (desenfoque/barrido detectado a 5 fps) | dueño ocupado, refrigerador con refrescos | B-roll |
| T224 | 14:45.99 | 14:53.29 | 7.31 | PG | mano | seco | fila de clientes en banqueta | B-roll |
| T225–T229 | 14:53.29 | 15:00.50 | 7.20 | PM | mano | seco (x5) | clientes comiendo pizza y opinando | acción |
| T230–T231 | 15:00.50 | 15:05.00 | 4.50 | PM | mano | seco (x2) | clientes comiendo pizza y opinando | acción |
| T232 | 15:05.00 | 15:06.61 | 1.61 | PM | mano | gradual (desenfoque/barrido detectado a 5 fps) | clientes comiendo pizza y opinando | acción |
| T233–T234 | 15:06.61 | 15:14.85 | 8.24 | PM | mano | seco (x2) | clientes comiendo pizza y opinando | acción |
| T235–T237 | 15:14.85 | 15:23.76 | 8.91 | PM | mano | seco (x3) | pizzero: se acabó la pizza; hornea; cobra Didi con celular | acción |
| T238–T239 | 15:23.76 | 15:32.80 | 9.04 | PM | mano | seco (x2) | pizzero: se acabó la pizza; hornea; cobra Didi con celular | acción |
| T240–T242 | 15:32.80 | 15:39.07 | 6.27 | PM | mano | seco (x3) | pizzero: se acabó la pizza; hornea; cobra Didi con celular | acción |
| T243–T244 | 15:39.07 | 15:45.04 | 5.97 | PM | mano | seco (x2) | pizzero: se acabó la pizza; hornea; cobra Didi con celular | acción |
| T245 | 15:45.04 | 15:50.95 | 5.91 | PM | mano | seco | pizzero: se acabó la pizza; hornea; cobra Didi con celular | acción |
| T246 | 15:50.95 | 15:57.59 | 6.64 | PM | mano | seco | pizzero: se acabó la pizza; hornea; cobra Didi con celular | acción |
| T247–T249 | 15:57.59 | 16:03.43 | 5.84 | PM | mano | seco (x3) | mostrador con clientes; Daniel con cámara; youtuber NY | acción |
| T250–T252 | 16:03.43 | 16:13.41 | 9.98 | PM | mano | seco (x3) | cliente (gorra NY con cámara) opina de la pizza | acción |
| T253–T256 | 16:13.41 | 16:22.78 | 9.37 | PM | mano | seco (x4) | cliente (gorra NY con cámara) opina de la pizza | acción |
| T257–T259 | 16:22.78 | 16:29.39 | 6.61 | PM | mano | seco (x3) | cliente (gorra NY con cámara) opina de la pizza | acción |
| T260–T262 | 16:29.39 | 16:37.76 | 8.38 | PM | mano | seco (x3) | cliente (gorra NY con cámara) opina de la pizza | acción |
| T263 | 16:37.76 | 16:41.67 | 3.91 | PG | mano | seco | interior vacío de la pizzería; dueño al fondo | B-roll |
| T264–T265 | 16:41.67 | 16:49.58 | 7.91 | PG | mano | seco (x2) | interior vacío de la pizzería; dueño al fondo | B-roll |
| T266–T267 | 16:49.58 | 16:56.95 | 7.37 | detalle | mano/POV | seco (x2) | vitrina de pizzas; Daniel 'roba' rebanada (POV) | acción |
| T268–T269 | 16:56.95 | 17:01.92 | 4.97 | detalle | mano/POV | seco (x2) | vitrina de pizzas; Daniel 'roba' rebanada (POV) | acción |
| T270 | 17:01.92 | 17:10.40 | 8.48 | detalle | mano/POV | seco | vitrina de pizzas; Daniel 'roba' rebanada (POV) | acción |
| T271 | 17:10.40 | 17:12.63 | 2.23 | detalle | mano/POV | seco | vitrina de pizzas; Daniel 'roba' rebanada (POV) | acción |
| T272–T274 | 17:12.63 | 17:21.84 | 9.21 | PM | mano | seco (x3) | dueño regresa; entrevista cierre | acción |
| T275–T277 | 17:21.84 | 17:27.21 | 5.37 | PM | mano | seco (x3) | dueño regresa; entrevista cierre | acción |
| T278 | 17:27.21 | 17:29.05 | 1.84 | PG | mano | seco | fila de clientes (misma toma del gancho 0:15-0:16) | B-roll |
| T279–T280 | 17:29.05 | 17:33.05 | 4.00 | detalle | fija | seco (x2) | pizza completa de pepperoni ($870) | B-roll |
| T281–T283 | 17:33.05 | 17:38.99 | 5.94 | PG | mano | seco (x3) | exterior pizzería con clientes comiendo | B-roll |
| T284 | 17:38.99 | 17:49.10 | 10.11 | PM | mano | seco | dueño y Daniel; tag Pizzas Arezzo arriba-izq 17:39-17:43; apretón de manos | acción |
| T285 | 17:49.10 | 17:58.54 | 9.44 | PM | mano | seco | Daniel selfie frente a pizzería: 'ya vaciamos la pizzería' | A-cámara |
| T286 | 17:58.54 | 18:06.25 | 7.71 | PPP/PP | mano | seco | Daniel selfie en calle de paletería (carros, OXXO) | A-cámara |
| T287 | 18:06.25 | 18:45.16 | 38.91 | PM | mano | seco | Daniel selfie con tarjeta SABORÉALO7 overlay 18:07.9-18:33.2 (misma toma de 38.9 s, toma más larga del video) | A-cámara |
| T288 | 18:45.16 | 18:47.29 | 2.13 | PM | mano | seco | Daniel selfie con tarjeta SABORÉALO7 overlay 18:07.9-18:33.2 (misma toma de 38.9 s, toma más larga del video) | A-cámara |
| T289–T290 | 18:47.29 | 18:52.40 | 5.11 | PG | mano | seco (x2) | calle/carro pasa; Daniel camina hacia paletería | B-roll |
| T291 | 18:52.40 | 18:55.60 | 3.20 | PG | mano | gradual (desenfoque/barrido detectado a 5 fps) | calle/carro pasa; Daniel camina hacia paletería | B-roll |
| T292–T293 | 18:55.60 | 19:04.38 | 8.78 | PM contrapicado | fija | seco (x2) | Daniel contrapicado con marco REC en paletería rosa | A-cámara |
| T294 | 19:04.38 | 19:09.40 | 5.02 | PM contrapicado | fija | seco | Daniel contrapicado con marco REC en paletería rosa | A-cámara |
| T295 | 19:09.40 | 19:15.25 | 5.85 | PM contrapicado | fija | gradual (desenfoque/barrido detectado a 5 fps) | Daniel contrapicado con marco REC en paletería rosa | A-cámara |
| T296 | 19:15.25 | 19:21.43 | 6.18 | detalle | mano/POV | seco | congelador de paletas ($10 bolis) con tag Saboréalo7 arriba-izq 19:11-19:17 | B-roll |
| T297 | 19:21.43 | 19:48.72 | 27.29 | detalle | mano/POV | seco | congelador de paletas ($10 bolis) con tag Saboréalo7 arriba-izq 19:11-19:17 | B-roll |
| T298–T299 | 19:48.72 | 19:57.43 | 8.71 | PM | mano | seco (x2) | dueñas de la paletería atienden/explican sabores | acción |
| T300–T301 | 19:57.43 | 20:04.97 | 7.54 | PM | mano | seco (x2) | dueñas de la paletería atienden/explican sabores | acción |
| T302–T305 | 20:04.97 | 20:14.58 | 9.61 | PM | mano | seco (x4) | Daniel prueba helados y hace reacciones | A-cámara |
| T306–T307 | 20:14.58 | 20:24.09 | 9.51 | PM | mano | seco (x2) | Daniel prueba helados y hace reacciones | A-cámara |
| T308–T309 | 20:24.09 | 20:30.30 | 6.21 | PM | mano | seco (x2) | Daniel prueba helados y hace reacciones | A-cámara |
| T310 | 20:30.30 | 20:35.33 | 5.03 | PM | mano | seco | Daniel prueba helados y hace reacciones | A-cámara |
| T311–T313 | 20:35.33 | 20:45.18 | 9.85 | PM | fija | seco (x3) | dueñas (madre e hija) plano fijo hablando | acción |
| T314–T315 | 20:45.18 | 20:53.19 | 8.01 | PM | fija | seco (x2) | dueñas (madre e hija) plano fijo hablando | acción |
| T316–T317 | 20:53.19 | 21:01.33 | 8.14 | PM | fija | seco (x2) | dueñas (madre e hija) plano fijo hablando | acción |
| T318 | 21:01.33 | 21:04.56 | 3.23 | PM | fija | seco | dueñas (madre e hija) plano fijo hablando | acción |
| T319 | 21:04.56 | 21:15.04 | 10.48 | PM | fija | seco | entrevista a dueñas: perdieron congeladores | acción |
| T320 | 21:15.04 | 21:21.28 | 6.24 | PM | fija | seco | entrevista a dueñas: perdieron congeladores | acción |
| T321–T323 | 21:21.28 | 21:29.22 | 7.94 | PM | fija | seco (x3) | entrevista a dueñas: perdieron congeladores | acción |
| T324–T325 | 21:29.22 | 21:38.50 | 9.28 | PM | fija | seco (x2) | entrevista a dueñas: perdieron congeladores | acción |
| T326 | 21:38.50 | 21:41.90 | 3.40 | PM | fija | seco | entrevista a dueñas: perdieron congeladores | acción |
| T327 | 21:41.90 | 21:49.24 | 7.34 | PM | fija | seco | entrevista a dueñas: perdieron congeladores | acción |
| T328 | 21:49.24 | 21:55.18 | 5.94 | PM | fija | seco | entrevista a dueñas: perdieron congeladores | acción |
| T329 | 21:55.18 | 22:00.02 | 4.84 | PM | fija | seco | dueña cuenta que llegó sola a Querétaro | acción |
| T330 | 22:00.02 | 22:02.72 | 2.70 | PG | fija | seco | fachada de la paletería 'Saboréalo7' | B-roll |
| T331–T334 | 22:02.72 | 22:12.36 | 9.64 | PM | mano | seco (x4) | dueñas, felicitación a mamás; Daniel entrega helado | acción |
| T335 | 22:12.36 | 22:16.07 | 3.71 | PM | mano | seco | dueñas, felicitación a mamás; Daniel entrega helado | acción |
| T336 | 22:16.07 | 22:24.24 | 8.17 | PM | mano | seco | dueñas, felicitación a mamás; Daniel entrega helado | acción |
| T337 | 22:24.24 | 22:30.82 | 6.58 | PM | mano | seco | dueñas, felicitación a mamás; Daniel entrega helado | acción |
| T338 | 22:30.82 | 22:33.52 | 2.70 | PG | mano | seco | chico camina por la calle hacia la paletería | B-roll |
| T339 | 22:33.52 | 22:41.23 | 7.71 | PM | mano | seco | dueñas explican ventas por temporada | acción |
| T340 | 22:41.23 | 22:50.17 | 8.94 | PM | mano | seco | dueñas explican ventas por temporada | acción |
| T341 | 22:50.17 | 22:53.91 | 3.74 | PG | mano | seco | personas caminan en la calle hacia la paletería | B-roll |
| T342 | 22:53.91 | 22:59.71 | 5.80 | PM | mano | seco | dueñas atendiendo clientes | acción |
| T343 | 22:59.71 | 23:06.72 | 7.01 | PG | mano | seco | cartel Saboréalo7 y calle; tag Saboréalo7 23:00-23:05 | B-roll |
| T344 | 23:06.72 | 23:08.25 | 1.53 | PM | mano | seco | dueña habla de clientes que cruzan de 3B | acción |
| T345–T348 | 23:08.25 | 23:16.73 | 8.48 | PG | mano/whip | seco (x4) | personas caminando por la calle (whip 23:02-23:03) | B-roll |
| T349–T351 | 23:16.73 | 23:24.84 | 8.11 | PM | mano | seco (x3) | clientes con helados en la tienda | acción |
| T352 | 23:24.84 | 23:30.51 | 5.67 | PM | mano | seco | clientes con helados en la tienda | acción |
| T353–T354 | 23:30.51 | 23:38.85 | 8.34 | PM | mano | seco (x2) | clientes con helados en la tienda | acción |
| T355 | 23:38.85 | 23:40.92 | 2.07 | PG | mano | seco | calle con transeúntes llegando | B-roll |
| T356–T357 | 23:40.92 | 23:48.49 | 7.57 | PM | mano | seco (x2) | clientes comiendo helado dentro de la paletería | acción |
| T358 | 23:48.49 | 23:52.26 | 3.77 | PM | mano | seco | clientes comiendo helado dentro de la paletería | acción |
| T359–T361 | 23:52.26 | 24:01.37 | 9.11 | PM | mano | seco (x3) | clientes y Daniel en la paletería llena | acción |
| T362–T363 | 24:01.37 | 24:08.85 | 7.48 | PM | mano | seco (x2) | clientes y Daniel en la paletería llena | acción |
| T364 | 24:08.85 | 24:16.46 | 7.61 | PM | mano | seco | dueños atendiendo; llegan más | acción |
| T365 | 24:16.46 | 24:19.52 | 3.06 | PG | mano | seco | chavales llegan por la calle | B-roll |
| T366–T367 | 24:19.52 | 24:25.36 | 5.84 | PM | mano | seco (x2) | paletería llena | acción |
| T368 | 24:25.36 | 24:28.47 | 3.11 | PG | mano | seco | pareja llega en carro | B-roll |
| T369–T372 | 24:28.47 | 24:36.71 | 8.24 | PM | mano | seco (x4) | pareja de novios con ramo ('pronto la boda') | acción |
| T373 | 24:36.71 | 24:42.15 | 5.44 | PM | mano | seco | pareja de novios con ramo ('pronto la boda') | acción |
| T374–T378 | 24:42.15 | 24:51.12 | 8.97 | PM | mano | seco (x5) | Daniel y fans en paletería con celular | acción |
| T379–T380 | 24:51.12 | 24:56.23 | 5.11 | PM | mano | seco (x2) | Daniel y fans en paletería con celular | acción |
| T381–T383 | 24:56.23 | 25:02.23 | 6.00 | PM | mano | seco (x3) | gente comiendo helados | acción |
| T384 | 25:02.23 | 25:04.24 | 2.01 | detalle | mano/POV | seco | botes de helado | B-roll |
| T385–T386 | 25:04.24 | 25:11.31 | 7.07 | PM | mano | seco (x2) | dueña sirve helados | acción |
| T387 | 25:11.31 | 25:16.11 | 4.80 | PM | mano | seco | dueña sirve helados | acción |
| T388–T389 | 25:16.11 | 25:24.56 | 8.45 | PM | fija | seco (x2) | hija de la dueña habla (tag Saboréalo7 arriba-izq 25:12-25:16) | acción |
| T390–T391 | 25:24.56 | 25:30.80 | 6.24 | PM | fija | seco (x2) | hija de la dueña habla (tag Saboréalo7 arriba-izq 25:12-25:16) | acción |
| T392 | 25:30.80 | 25:33.03 | 2.23 | PM | fija | seco | hija de la dueña cuenta que la hija vio los videos | acción |
| T393 | 25:33.03 | 25:36.07 | 3.04 | detalle | mano/POV | seco | paletas en congelador ($525 pesos) | B-roll |
| T394 | 25:36.07 | 25:38.47 | 2.40 | detalle | fija | seco | cartel 'BOLIS $10' (sobreexpuesto) | B-roll |
| T395 | 25:38.47 | 25:41.47 | 3.00 | PM | mano | seco | Daniel con helado en paletería (sobreexposición al inicio) | acción |
| T396 | 25:41.47 | 25:44.68 | 3.21 | PM | mano | seco | clientes pasan con helados afuera | acción |
| T397 | 25:44.68 | 25:46.71 | 2.03 | PG | fija | seco | mostrador de la paletería | B-roll |
| T398 | 25:46.71 | 25:52.28 | 5.57 | PM | fija | seco | Daniel selfie camisa verde, fondo oscuro: cierre y pedido de comentarios | A-cámara |
| T399 | 25:52.28 | 25:57.78 | 5.50 | PG | fija/zoom lento | seco | foto grupal frente a Saboréalo7 'Muchísimas gracias'; fundido a negro al final | B-roll |

## Cierre del recuento

- Filas v2: 399. Falsos positivos confirmados: 1 (T8, 10.44-10.68, cierre del iris/lente del gráfico, no es corte de cámara). Los graduales T5 y T7 son transiciones de gráfico (cristal/iris) y se cuentan como gráficos, no como cambio de plano. Resto de graduales (T20, T30, T109, T154, T164, T223, T232, T291, T295) son desenfoques/whips con cortes ocultos en su interior (T20 los desglosa como T20b-e).
- Cortes añadidos [AÑADIDO]: 18 filas (T6b, T13b, T13c, T15b, T15d, T17b, T17c, T20b-e, T46b-c, T50b-e, T53b) + T15c, que es un overlay (tarjeta de reseña) sin cambio de plano.
- Tomas reales corregidas: 399 - 1 FP + 18 añadidos = 416 aprox. (rango de incertidumbre +-10: faltan por refinar cortes ocultos en tomas largas de más de 10 s, p.ej. T58 3:34.9, T119 7:07.2, T136 8:15.7, T148 9:22.2).
- Toma más larga: 18:06.25-18:45.16 (38.91 s, selfie con tarjeta SABORÉALO7). 

## Cambios suaves de candidatos.csv (345) confirmados

Confirmados con fotogramas (zoom digital / cambio de gráfico, no corte):
- 0:00.70 y 0:01.50: aparición de emojis 3D candy y pizza (cambio de gráfico).
- 0:02.24 y 0:10.48-0:10.51: cierre y apertura de gráficos (lente/iris) ya cubiertos por T4/T8.
- 0:19.19 y 0:19.25: cambio de fondo del contador de dólares (T13b).
- 0:44.38: punch-in digital en selfie (T15d).
- 0:50.12 y 0:54.79: entrada y salida de la fachada rosa en B/N con flecha roja (gráfico) y entrada de selfie (T17b).
- 1:01.33 y 1:04.73-1:04.77: aparición del tag Sugar Bunker (arriba-izq) y cambio a fachada.
- 1:09.20: corte oculto T20c; 1:14.74: whip.
- 2:06.56: T46b; 2:21.11-2:23.38: final del marco REC y barrido.
- 4:27.17: paso a blanco y negro (T71) sin corte de cámara; 4:28.74-4:28.77 ídem fin.
- 8:15.76-8:15.80: tarjeta Pizzas Arezzo (zoom de letras); 8:37.92 y 8:50.16: cambio de gráfico.
- 9:37.64-9:44.68: salida marco REC / tag Pizzas Arezzo 9:39-9:43.
- 13:14.53 y 13:36.68: tag y glitch RGB.
- 18:02.35, 18:07.55: entrada tarjeta SABORÉALO7; 18:35.11-18:40.75: salida tarjeta y zoom digital en selfie.
- 18:55.63 y 19:10.22-19:10.52: marco REC y tag Saboréalo7 arriba-izq (19:11-19:17).
- 22:59.75-22:59.78: tag Saboréalo7 (23:00-23:05); 25:38.54: sobreexposición; 25:52.32: foto grupal con zoom lento.
- Resto (aprox. 300): cambios de exposición, movimiento de cámara en mano o zoom digital leve dentro de la misma toma; no reclasificados uno a uno (ver resumen_registro.md, dudas).

## graficos

# Gráficos - 09_V5wsTwEhUGI

Precisión de tiempos: +-0.25 s en el gancho (0-30 s) en general; +-1 s en el resto del video; +-0.1 s en los 10 gráficos principales (marcados con asterisco *, medidos con fotogramas extra a 10 fps en `evidencia/09_V5wsTwEhUGI/extra/`). TC en min:seg. Palabras citadas de `audio/voz.json` (inicio de palabra), golpes de `golpes.tsv` (TC, LU), cortes por número de v2.

## Estilo de subtítulos (una sola vez)

Sans redondeada negrita, 3-6 palabras por línea (una línea), centrado abajo (aprox. 8-10% del alto sobre el borde), tamaño medio (~4% del alto), relleno blanco con contorno/sombra negra fina, sin resaltado palabra a palabra, aparecen con la frase (corte seco). Cambios de estilo: 
- 0:00-0:03.0 blancos (gancho); 0:03.0-0:05.2 NO hay subtítulos (título "A PUNTO DE QUEBRAR"); reaparecen a 0:05.2. 
- Durante las tarjetas de reseña (0:33.45-0:40.9, 8:20.1-8:31.0, 18:07.9-18:33.2) no hay subtítulos de Daniel (se lee la tarjeta).
- Amarillo = voz de otra persona (dueños/clientes): visto desde 1:52 ("No, se van a poder contentos"), 2:22.2 ("pues lo que necesites"), 3:11, 4:44 y adelante; blanco = Daniel. Desde 2:21.6 amarillo a 2:23.2 y vuelve a blanco a 2:23.3 ("Bueno pues voy a empezar a grabar").
- Sin subtítulos tras 25:56 (negro final).

## Tabla de gráficos

| entra | sale | dur | qué es | texto literal | posición | tamaño rel. | tipografía/rasgos | color | contorno/sombra | animación entrada/salida | sincronía |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0:00.65* | 0:01.35* | 0.70 | emoji 3D caramelo (gancho) | - | centro-izq sobre fachada Sugar Bunker | ~25% alto | caramelo rayado azul/blanco 3D | azul/blanco | brillo suave | crece de punto (0.7) a lleno (0.9); desaparece ~1.35 | "salvar" 1.20, "negocios" 1.68 (negocios aparece con corte T3 a 1.40; flash+glitch del corte 1.40) |
| 0:01.50* | 0:02.15* | 0.65 | emoji pizza 3D | - | centro sobre pizzería pixelada | ~25% | pizza 3D | naranja/rojo | brillo | pop 1.5-1.7; sale 2.15 | "negocios" 1.68-2.22 (T3 1.40-2.20); golpe 1.47 candidato soft |
| 0:02.20* | 0:03.00* | 0.80 | emoji helado rosa 3D | - | centro | ~25% | helado 3D | rosa | brillo | aparece pequeño 2.2, grande 2.3; cae 2.9-3.0 | "que" 2.22, "están" 2.44; corte T4 a 2.20; golpe 2.24 soft |
| 0:00.65 | 0:03.00 | 2.35 | censura pixelada/mosaico sobre fachadas (rótulos) | - | sobre rótulo de cada B-roll | ~30% ancho | bloques cuadrados desenfocados | color de cada fachada | ninguno | fija durante cada toma | T2 0.65, T3 1.40, T4 2.20 |
| 0:02.90* | 0:03.35* | 0.45 | título 1: "A PUNTO" | A PUNTO | centro | ~15% alto | sans negrita mayúsculas | blanco | contorno ligero | aparece pequeño 2.9, escala 3.0; fondo pasa a B/N desenfocado ~3.1; se desvanece ~3.3 | "a" 2.78, "punto" 3.14-3.46 |
| 0:03.40* | 0:04.95* | 1.55 | título 2: "DE" | DE | centro-izq arriba | ~12% alto | misma sans | blanco | ligero | pequeño 3.4, crece 3.5-3.6; sale con el vidrio ~4.95 | "de" 3.46-3.66 |
| 0:03.70* | 0:04.95* | 1.25 | título 3: "QUEBRAR" | QUEBRAR | centro | ~25% alto | sans negrita extra-gruesa mayúsculas | rojo | contorno grueso + brillo rojo | entra con flash blanco y fragmentos de vidrio a 3.7; billetes y grietas/relámpagos 3.8-4.9 | "quebrar" 3.66-4.0 (entrada a 3.70, 0.04 s tras inicio de palabra); T6 empieza 3.67 |
| 0:04.70* | 0:05.30* | 0.60 | transición de vidrio roto (shatter) | - | pantalla completa | 100% | fragmentos de cristal | blanco/transparente | - | fragmentos vuelan 4.7-5.05; barrido a selfie 5.0-5.1; restos hasta 5.3 | "Y" 4.60-5.16 ("y es que panas" 4.6-5.78) |
| 0:05.70* | 0:08.25* | 2.55 | iPhone 3D con perfil Instagram "jdanielyt" | jdanielyt | entra por la derecha, centro-der | ~45% alto | modelo 3D de iPhone | negro con pantalla IG | sombra suave | entra de la derecha 5.7 (cámara trasera), gira 6.0-6.3 mostrando la pantalla estable 6.3-8.0, se inclina y cae por la derecha 8.0-8.3 | "puse" 5.92, "Instagram" 6.46-6.74 (pantalla visible 6.3), "recomendaran" 7.08 |
| 0:08.30* | 0:10.65* | 2.35 | círculo/iris blanco con mapa topográfico + 3 tarjetas de negocio + lente | SUGAR BUNKER / PIZZAS AREZZO / SABORÉALO7 | centro | 100% (fondo) ; tarjetas ~20% alto c/u | tarjetas oscuras con borde azul, texto sans negrita | fondo blanco; magenta (Sugar Bunker), rojo (Arezzo), cian (Saboréalo7) | borde brillante azul | punto en mejilla 8.3, se expande a pantalla completa 8.5; Sugar Bunker cae arriba 8.55-8.8; Arezzo entra por izquierda 8.9-9.0; Saboréalo7 sube abajo 9.3-9.5; estables hasta 10.3; lente de refracción 10.4 reduce a burbuja 10.6, sale 10.65 | "negocios" 7.94-8.56, "que" 8.56, "estén" 8.8, "punto" 9.46, "quebrar" 9.92; T7 gradual 8.60-10.44; golpe 8.64 soft |
| 0:10.60* | 0:12.50* | 1.90 | flecha roja neón apuntando a la derecha | - | centro-izq a media altura | ~15% ancho | flecha 3D con contorno blanco | rojo | resplandor blanco/rojo | pequeña 10.6, grande 10.7 con flash blanco; reduce y sale ~12.5 | "Para" 10.2, "yo" 10.66, "llegue" 10.82, "fingiendo" 11.24-11.94 ("ser" 11.94 hasta flecha sale 12.5) |
| 0:12.65* | 0:14.85* | 2.20 | logo YouTube 3D + sombrero y chaqueta de chef sobre Daniel | - | logo izquierda a media altura; sombrero sobre cabeza | logo ~20% ancho | logo 3D rojo/blanco; sombrero gris que pasa a blanco | rojo/blanco | sombra suave | logo cae de arriba-izq 12.65-13.05 y se inclina; sombrero/chaqueta aparecen 13.05-13.1 (cara desenfocada un instante); logo blanquea 14.5-14.8; sale ~14.85 con flash | "youtuber" 12.56-12.92, "videos" 13.52, "de comida" 14.02-14.76; corte T10 a 14.95 |
| 0:18.40* | 0:21.75* | 3.35 | contador de dólares con fondo de billetes | $96 > $325 > $749 > $1473 > $2735 > $5312 > $9265 > $10000 (18.5-19.2) | centro sobre cara | ~20% alto | fuente 3D gruesa verde con brillo blanco interior | verde brillante | contorno oscuro | tiny 18.4; cuentas a 0.1 s: 18.5 $96, 18.6 $325, 18.7 $749, 18.8 $1473, 18.9 $2735, 19.0 $5312, 19.1 $9265, 19.2 $10000 con estallido; lluvia de billetes 19.3-21.7; fondo pasa a B/N desenfocado con montón de billetes (19.1-19.2); salida: número se desliza/zoomea abajo con barrido en rebanadas verticales 21.8; cara de Daniel entra desde arriba 21.8-22.1 | "compremos" 18.44-18.94 (empieza el contador 18.40), "muchas" 18.94, "cosas" 19.56; T13 desde 18.22; golpe 18.0 (8.7 LU) justo antes |
| 0:22.70* | 0:26.30* | 3.60 | corazón 3D | - | izquierda, a media altura | ~18% alto | corazón 3D rosa/rojo | rosa/rojo | resplandor rosa | aparece pequeño 22.7, lleno 22.8; sale 26.3 reduciéndose | "empujoncito" 22.92-23.76, "un poco a conocer" 24.38-25.44; golpe 22.0 (10.3 LU) 0.7 s antes |
| 0:23.95* | 0:26.30* | 2.35 | maletín 3D con flecha verde ascendente (crecimiento) | - | derecha | ~18% alto | maletín 3D | verde/marrón | sombra | pequeño 23.95, lleno 24.10; sale 26.3 con el corazón | "y" 23.76-24.16, "dar" 24.16, "conocer su negocio" 24.96-26.36; T14 cortes a 26.46 |
| 0:33.45* | 0:40.90* | 7.45 | tarjeta de reseña SUGAR BUNKER (overlay sobre selfie oscurecido) | SUGAR BUNKER; Usuario: SECRETO; 3 de 5 estrellas; "Somos 3 amigos que arriesgaron todo por este sueño y ahora necesitamos mantenerlo a flote. Somos unos conocidos de la dulcería." | centro, ocupa ~70% alto | título ~10% alto | título mayúsculas negrita blanca; cuerpo light; "SECRETO" rojo; estrellas amarillas | blanco / rojo / amarillo sobre negro semitransparente | ninguno | fondo se oscurece; letras del título vuelan en arco y se asientan 33.5-34.2; estrellas se llenan una a una 34.2-35.0; líneas de texto con interletraje ancho que se cierra; sale con rebanadas horizontales/blur 40.5-40.9 | "mensaje" 32.90, "somos" 33.40, "tres" 33.78, "arriesgaron" 34.74, "dulcería" 41.24 (la voz sigue leyendo bajo la tarjeta, T15 29.80-45.88) |
| 0:50.10* | 0:52.65* | 2.55 | flecha roja neón sobre fachada rosa B/N selectivo | - | flecha izquierda del local, centro-izq | ~12% ancho | flecha neón | rojo con borde blanco | resplandor | selfie corta a fachada a 50.1 (T17 50.05); flecha ya presente; fachada con resplandor rosa; salida: rebanadas verticales 52.65-53.0 hacia selfie a 52.9 | "lugares" 50.66, "necesitan" 51.24, "apoyo" 52.22, "así" 52.54, "quédense" 53.18; golpe 53.0 (8.5 LU) |
| 1:01.40 | 1:06.50 | 5.1 | tag arriba-izquierda Sugar Bunker | SUGAR BUNKER / SUGAR BUNKER QRO. (con icono TikTok) | arriba-izquierda | ~5% alto | letras magenta, subtítulo amarillo; icono morado | magenta/amarillo | placa oscura translúcida | glitch-in 1:01.3-1:01.8 (letras se completan: "SUGA..." > "SUGAR BU..." > "SUGAR BUNKER"); fade out | "miren" 61.22, "panas" 61.60, "ahorita ya estamos llegando" 61.92-62.66 |
| 2:08.46* | 2:23.30* | 14.84 | marco de cámara REC "CTFID CHANNEL 04" | CTFID CHANNEL 04; REC; CH 1 / CH 2 | borde completo (esquinas, cruz centro) | 100% | tipografía mono fina tipo cámara; punto rojo REC | blanco + punto rojo | aberración cromática arcoíris en bordes | aparece de golpe a 2:08.46 tras whip 2:08.3-2:08.4 (T43 inicia 2:08.46); termina 2:23.3 cuando la toma corta (candidato 2:23.38) | "hola" 128.22, "qué tal" 128.90, "picote" 130.88, "Bueno, voy" 143.24 |
| 2:26 | 2:31 | 5 | tag Sugar Bunker (pequeño) | SUGAR BUNKER | arriba-izq | 5% | idem | idem | idem | idem | dentro de interior de tienda |
| 4:27.1 | 4:32.9 | 5.8 | blanco y negro (desaturación) con subtítulo | "Se fue..." | pantalla completa | 100% | - | escala de grises | - | corte seco a B/N a 4:27.1 (candidato 4:27.17), vuelve a color ~4:32.9 | "Se" 266.96, "fue" 267.32 |
| 7:09 | 7:13 | 4 | tag Sugar Bunker | SUGAR BUNKER | arriba-izq | 5% | idem | idem | idem | idem | - |
| 8:20.10* | 8:31.00* | 10.9 | tarjeta de reseña PIZZAS AREZZO | PIZZAS AREZZO; Usuario: SECRETO; 4 de 5 estrellas; "Llevo aproximadamente 2 años. Es una pizzería, aún estoy luchando por sacarlo adelante. No tengo para comer, hay solo una mesita afuera y me gustaría que más gente conozca mis pizzas, estan muy ricas." | centro | idem | idem | idem | idem | letras vuelan en arco 8:20.1-8:20.5; fondo se oscurece; salida con blur horizontal 8:30.7-8:31.1 | "mensaje." 499.54, "Llevo" 500.08, "aproximadamente" 500.30, "ricas." 510.68 |
| 9:09 | 9:13 | 4 | tag Pizzas Arezzo | PIZZAS AREZZO | arriba-izq | 5% | idem | rojo | idem | idem | - |
| 9:13.7 | 9:36 | 22 | marco REC (DiDi Food) | CTFID CHANNEL 04 | borde | 100% | idem | idem | idem | idem | - |
| 9:39 | 9:43 | 4 | tag Pizzas Arezzo | PIZZAS AREZZO | arriba-izq | 5% | idem | rojo | idem | idem | - |
| 13:15 | 13:19 | 4 | tag Pizzas Arezzo | PIZZAS AREZZO | arriba-izq | 5% | idem | rojo | idem | idem | - |
| 13:36.65 | 13:36.8 | 0.15 | glitch RGB | - | franja superior | 100% | split cromático | RGB | - | 1-2 fotogramas | T195 |
| 17:39 | 17:43 | 4 | tag Pizzas Arezzo | PIZZAS AREZZO | arriba-izq | 5% | idem | rojo | idem | idem | - |
| 18:07.90* | 18:33.20* | 25.3 | tarjeta de reseña SABORÉALO7 | SABORÉALO7; Usuario: SECRETO; 4 de 5 estrellas; texto largo (paletería, a $10 pesos de fruta, "pero no vendemos.") | centro | idem | idem | idem | idem | letras vuelan 18:07.6-18:08.2 (S, B, O, R, E, A, L, O, 7 giran y se asientan); estrellas se llenan 18:08.2-18:08.6; salida con rebanadas horizontales y blur 18:32.7-18:33.3; la toma (T278, 18:06.25-18:45.16) no corta debajo | "mensaje." 1086.98, "Empezamos" 1088.94, "ganas" 1111.96, "vendemos." 1112.74 |
| 18:56 | 19:09 | 13 | marco REC en paletería rosa | CTFID CHANNEL 04 | borde | 100% | idem | idem | idem | idem | - |
| 19:11 | 19:17 | 6 | tag Saboréalo7 | SABORÉALO7 | arriba-izq | 5% | idem | cian | idem | idem | - |
| 23:00 | 23:05 | 5 | tag Saboréalo7 | SABORÉALO7 | arriba-izq | 5% | idem | cian | idem | idem | - |
| 25:12 | 25:16 | 4 | tag Saboréalo7 | SABORÉALO7 | arriba-izq | 5% | idem | cian | idem | idem | - |

Las filas de tags 1:01.4, 2:26, 7:09, 9:09, 9:39, 13:15, 17:39, 19:11, 23:00 y 25:12 son +-1 s (salvo 1:01.4, medido a 10 fps). Los 10 gráficos principales con +-0.1 s son: (1) emojis, (2) título A PUNTO DE QUEBRAR + vidrio, (3) iPhone Instagram, (4) iris + 3 tarjetas, (5) flecha roja, (6) logo YouTube + chef, (7) contador $, (8) corazón + maletín, (9) tarjetas de reseña, (10) marco REC (entrada exacta; salida a 2:23.3). Sin tarjeta final ni de suscripción (negro 25:56-25:57.8).

Notas: los tags de canal usan misma placa translúcida con glitch-in; no hay lower thirds adicionales. Otros golpes de sonido del gancho: 12.2 (8.7 LU, flecha sale/YouTube cae), 22.0 (10.3, corazón), 30.0 (8.5, corte a interior de tienda a 29.80), 39.7 (9.7, dentro de la tarjeta de reseña: no se ve gráfico, sólo la lectura), 53.0 (8.5, corte a selfie).

## roto

# Rotoscopia / recortes - 09_V5wsTwEhUGI

Pocos recortes reales: el video es vlog sin rotoscopia de personas, salvo los gráficos del gancho. TC +-0.25 s en el gancho, +-1 s después; los marcados * son +-0.1 s. Columna final: OBS = observado en fotogramas; INF = inferido.

| entra | sale | dur | qué se recorta | delante | detrás | cómo entra/sale | observado vs inferido |
|---|---|---|---|---|---|---|---|
| 0:12.65* | 0:14.85* | 2.20 | Daniel (cabeza/torso) para vestirlo con sombrero y chaqueta de chef | chaqueta y sombrero de chef (sobre Daniel) | fondo selfie en calle | aparecen a 13.05-13.10 (cara desenfocada un instante); sombrero gris pasa a blanco 13.1-13.2; salen ~14.85 con flash | OBS: sombrero y chaqueta ajustados a cabeza y hombros; INF: máscara/seguimiento de cabeza (tracking) aplicado a un recurso 3D/PNG |
| 0:05.70* | 0:08.25* | 2.55 | iPhone 3D entre Daniel y fondo | iPhone 3D (derecha) | Daniel selfie y calle | entra por la derecha 5.7, gira 6.0-6.3, cae por la derecha 8.0-8.3 | OBS: el teléfono tapa parte del hombro de Daniel; INF: no hay rotoscopia de Daniel, el teléfono va encima |
| 0:08.30* | 0:10.65* | 2.35 | Daniel (cara) enmarcado por iris/círculo blanco | círculo blanco con mapa + tarjetas | Daniel selfie | punto en mejilla 8.3, se expande a pantalla completa 8.5; reaparece como lente 10.4, burbuja 10.6, sale 10.65 | OBS: máscara circular animada; la lente refracta la imagen (distorsión); INF: máscara circular con efecto de lente |
| 0:03.70* | 0:05.10* | 1.40 | texto "DE QUEBRAR" y vidrio roto frente a fondo desaturado | texto rojo/blanco y fragmentos de vidrio | fachada B/N desenfocada y luego selfie de Daniel | vidrio estalla a 3.7; barrido de fragmentos 4.7-5.05 revela selfie a 5.0-5.1 | OBS: fragmentos de vidrio con transparencia sobre la toma; INF: textura de vidrio como máscara de transición animada |
| 0:18.40* | 0:21.75* | 3.35 | contador $ delante de niños, sobre fondo de billetes | contador verde 3D y billetes que caen | niños comiendo; luego fondo B/N de billetes | contador pequeño 18.4; fondo cambia a 19.15; sale 21.75 con rebanadas verticales; cara de Daniel entra por arriba 21.8-22.1 | OBS: contador y billetes por encima; no se aísla a las personas; INF: fondo de billetes sustituye al B-roll (corte oculto T13b) |
| 0:22.70* | 0:26.30* | 3.60 | corazón y maletín 3D a los lados de Daniel | corazón izq. y maletín der. | selfie de Daniel | corazón 22.7-22.8 aparece; maletín 23.95-24.10; salen 26.3 | OBS: recursos 3D colocados sin ocultar cara; INF: capas por encima, sin máscara |
| 0:00.65 | 0:03.00 | 2.35 | censura pixelada de rótulos de negocios | mosaico de píxeles | fachadas B-roll | fija en cada toma | OBS: bloques pixelados sobre rótulos (Sugar Bunker, Pizzas, heladería); INF: máscara rectangular o seguimiento de rótulo |
| 0:33.45* | 0:40.90* | 7.45 | oscurecimiento del selfie bajo la tarjeta | tarjeta de reseña | selfie oscurecido (se ve la cara tenue) | fondo se oscurece mientras entran letras | OBS: la toma sigue visible detrás; INF: capa negra con opacidad |
| 8:20.10* | 8:31.00* | 10.9 | idem tarjeta Pizzas Arezzo | tarjeta | selfie oscurecido | idem | OBS idem |
| 18:07.90* | 18:33.20* | 25.3 | idem tarjeta Saboréalo7 | tarjeta | selfie oscurecido (T278) | idem | OBS idem |
| 2:08.46* | 2:23.30* | 14.84 | marco REC sobre toma contrapicada | marco REC | toma contrapicada de Daniel | aparece de golpe tras whip | OBS: no hay rotoscopia; INF: overlay con aberración cromática |
| 0:50.10* | 0:52.65* | 2.55 | fachada rosa conservada en color y fondo en B/N | fachada rosa resplandeciente + flecha roja | muro/calle en blanco y negro | selectivo desde 50.1; sale con rebanadas verticales 52.65-53.0 | OBS: la fachada mantiene color y brillo rosa mientras el resto es gris; INF: máscara de color por croma/rotoscopia de la fachada |
| 4:27.1 | 4:32.9 | 5.8 | toma completa en B/N con subtítulo "Se fue..." | - | - | corte seco a B/N | OBS: no hay recorte, solo desaturación global |
| 25:46.71 | 25:51 | 4.3 | selfie camisa verde sobre fondo oscuro | - | fondo oscuro | entra desde desenfoque (blur-in) | OBS: sin máscara visible |

Sin evidencia de otras rotoscopias; zonas con +-1 s sin revisar fotograma a fotograma: 1:06-1:30 (varias tomas rápidas con whips), 2:34-3:15 (POV).

## sonido

# Sonido - 09_V5wsTwEhUGI

No he escuchado el audio; todo es indirecto (loudness.tsv, golpes.tsv, cama.tsv, cama_cambios.tsv, espectros, voz.json) o texto. No invento nombres de pistas. [INDIRECTO] = deducido de métricas/espectro; [TEXTO] = leído de voz.json/voz.srt.

## Resumen de loudness
- Integrado -12.2 LUFS, LRA 6.5 LU, pico 2.7 dBFS (supera 0 dBFS: posible clipping). 
- Media corto plazo por minuto: min0 -14.4, 1 -15.0, 2 -15.7, 3 -15.3, 4 -16.6, 5 -14.4, 6 -14.1, 7 -13.7, 8 -12.8, 9 -12.5, 10 -13.6, 11 -12.5, 12 -13.5, 13 -12.6, 14 -12.5, 15 -12.3, 16 -12.1, 17 -11.3, 18 -11.4, 19 -11.5, 20 -11.0, 21 -12.8, 22 -11.6, 23 -11.9, 24 -10.3, 25 -11.3. Sube de forma progresiva hacia el final (unos 4-5 LU).
- silencios.txt vacío: no hay silencios de 0.4 s o más; voz continua.
- golpes.tsv: 264 subidas bruscas; 0:00.40 (+111.2 LU) es artefacto de inicio de audio.

## Cama / ritmo (cama_cambios.tsv) [INDIRECTO]
Sin música continua clara; hay tramos cortos con pulso rítmico sobre ambiente y voz: 6:10-6:20, 7:40-7:50, 8:00-8:05, 8:10-8:15, 8:50-8:55, 12:35-12:40, 13:35-13:45, 14:10-14:15, 14:55-15:10, 16:50-17:10, 21:10-21:20, 23:35-23:45, 24:05-24:20, 25:00-25:05. Caída de nivel de -19 a -27 dB sin ritmo a 4:30 (270 s). Cama a -13...-8 dB sin ritmo en 13:45 y 23:20. A 0:55 "cama alta sin ritmo claro: ambiente/música suave".

## Tabla de eventos

| TC | tipo | evidencia | qué pasa en imagen / diálogo |
|---|---|---|---|
| 0:00.40 | artefacto inicio | golpes.tsv +111.2 LU | arranque del audio; selfie "En este vídeo" [TEXTO] |
| 0:00.55-0:00.65 | whoosh/impacto probable [INDIRECTO] | espectro 00 graves fuertes 0-8 s | flash blanco + glitch; transición a B-roll Sugar Bunker |
| 0:12.20 | golpe | golpes.tsv 8.7 LU | flecha roja sale y logo YouTube entra (12.65); "un youtuber" 12.56 |
| 0:18.00 | golpe | golpes.tsv 8.7 LU | previo al contador $; corte T13 a 18.22; "compremos" 18.44 |
| 0:22.00 | golpe | golpes.tsv 10.3 LU | selfie nuevo; corazón entra 22.7; "darles" 22.04 |
| 0:30.00 | golpe | golpes.tsv 8.5 LU | corte a interior Sugar Bunker (29.80); "un negocio" 30.00 [TEXTO] |
| 0:39.70 | golpe | golpes.tsv 9.7 LU | dentro de tarjeta de reseña ("son conocidos" 39.46) |
| 0:53.00 | golpe | golpes.tsv 8.5 LU | corte a selfie sonriente 52.9; "quédense" 53.18 |
| 1:16-1:20 | tonal [INDIRECTO] | espectro 00 racimo de armónicos | escena de multitud ("Claudia Sheinbaum" [TEXTO]) |
| 2:19.30 | golpe | golpes.tsv 11.4 LU | marco REC activo; "pues lo que necesites" 2:22 |
| 3:11.60 | golpe | golpes.tsv 11.4 LU, nivel -7.5 LUFS | voz de otra persona, subtítulos amarillos |
| 4:19.00-4:27.30 | golpes | golpes.tsv 12.6, 11.5, 11.2 LU | clientes llegan; paso a B/N 4:27.1 con "Se fue..." 4:26.96 [TEXTO] |
| 4:30 | cambio de cama | cama_cambios sin ritmo -19 a -27 dB | cambio de escena en tienda |
| 6:10-6:20 | ritmo -14 | cama_cambios | llegada del youtuber invitado |
| 6:27.60 | golpe | golpes.tsv 14.5 LU | Daniel con celular |
| 7:45.60 | golpe | golpes.tsv 14.0 LU | chicos prueban dulces |
| 8:20.10-8:31 | tarjeta | sin evento de audio específico (T15 no corta) | tarjeta Pizzas Arezzo; "Llevo aproximadamente 2 años" 500.08 [TEXTO] |
| 11:03.20 | golpe | 13.7 LU | interior pizzería, horno |
| 12:35.50 | golpe + ritmo | 14.7 LU; cama ritmo -21 | fila de clientes |
| 13:28.90 | golpe fuerte | 17.3 LU | llegan clientes a pizzería |
| 13:36.65 | glitch visual | candidato soft 13:36.68 | glitch RGB (sin evento de audio claro) |
| 14:52-15:00 | graves fuertes [INDIRECTO] | espectro 02, ritmo -14 a 14:55 | atención de clientes; pizzas se agotan |
| 15:29.40 | golpe | 15.0 LU, -9.2 LUFS | pizzero cobra Didi |
| 16:13.60 | golpe fuerte | 16.8 LU | cliente opina |
| 16:34.80 | golpe fuerte | 17.7 LU | interior vacío pizzería |
| 17:06.90 | golpe más fuerte | 18.1 LU | dueño regresa; cierre |
| 17:21.30 | golpe fuerte | 17.2 LU | fila final |
| 18:06.50 | golpe | 11.5 LU | llega mensaje: "Me llegó este mensaje" 1086.30 [TEXTO]; tarjeta SABORÉALO7 entra 18:07.9 |
| 18:56-19:09 | marco REC | espectro/imagen | paletería rosa |
| 20:33.50 | golpe | 13.3 LU | dueñas hablan |
| 22:41.50 | golpe | 14.6 LU, -9.5 LUFS | dueñas |
| 22:24-23:08 | banda alta 5-8 kHz [INDIRECTO] | espectro 04 | ambiente de calle |
| 23:08-23:18 | bloque brillante <200 Hz [INDIRECTO] | espectro 04 | clientes con helados |
| 23:20 | cama sin ritmo -8 a -21 dB | cama_cambios | - |
| 25:00-25:05 | bajo periódico [INDIRECTO] | espectro 05, ritmo -16 | dueña sirve helados |
| 25:52-25:56 | bajo brillante [INDIRECTO] | espectro 05 | foto grupal; "Muchísimas gracias por haber visto el video" [TEXTO] |
| 25:56-25:57.8 | fade a silencio | espectro 05 | negro final |

Límites: golpes y tendencias no distinguen música de efecto; sin escucha no se afirma qué suena. Candidatos a revisar por oído: 4:30, 6:10, 14:55, 16:50-17:10.
