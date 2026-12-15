# Adaptador de refrigeración OMEN 15-dc1xxx — notas verificadas

## Turbina Sanyo Denki San Ace B97 · 9BMB24P2K01 (VERIFICADO)
Fuentes: plano del informe técnico TR27 (`referencias/sanyo_TR27_B97.pdf`, pág. 2)
y STEP oficial (`referencias/turbina_sanyo_9BMB/SanAce_9BMB_97x33_BLW.STEP`,
bajado de products.sanyodenki.com).

Coordenadas en mm, mirando la cara de ENTRADA, con la salida a la IZQUIERDA.
Origen = centro de la entrada redonda.

| Dato | Valor | Fuente | Seguridad |
|---|---|---|---|
| Tamaño total | 97,1 × 95 × 33 (±1) | plano + STEP (97,19 × 96,58 × 33,0; incluye pestaña de 1,5 de la etiqueta) | alta |
| Bordes del cuerpo | izq −50 · der +47,1 · arriba +52 · abajo −43 | plano + STEP | alta |
| Entrada | Ø56 ±1, solo en una cara (la de atrás es cerrada) | plano + STEP | alta |
| Agujeros | 4 × Ø4,5 ±0,3 | plano + STEP | alta |
| Agujero A (pasante, tubo de 32 mm) | (+39, +39) | plano + STEP | alta |
| Agujero C (pasante, tubo de 32 mm) | (−32, −32) | plano + STEP | alta |
| Agujero B (orejeta corta 4,5 mm, cara trasera) | (+31,5, +45) | plano + STEP | alta |
| Agujero D (orejeta corta 4,5 mm, cara trasera) | (−26, −39) | plano + STEP | alta |
| Salida (rectangular, lado izquierdo) | aprox. 29 (grosor) × 53 (alto) por dentro; paredes 2,4 y 1,5 | STEP, sondeo grueso | media |
| PWM | a 0 % se para; ~6.850 rpm al 100 % | informe TR27 | alta |

Corrección al dato de la familia: los 4 agujeros NO forman un cuadrado de 71 × 71.
Solo A y C están a 71 × 71 (en diagonal). Desde la cara de entrada solo se
llega a A y C (atraviesan la turbina); B y D son orejetas en la cara de atrás.

## Rejilla HP «Vent support brackets» L24361-001 (manual de servicio, pág. 48)
- Se sujetan con «Phillips 3 mm flat large head screws». El texto dice 4 en total;
  el dibujo parece mostrar 4 por pieza → CONTAR en el portátil.
- Rosca del tornillo: no la da el manual. SUPOSICIÓN: M2 (habitual en HP) → MEDIR.
- Se sacan girándolas hacia abajo tras quitar la tapa inferior.

## Medidas de la rejilla y del chasis
PENDIENTES: faltan las fotos con calibre.

## Estado (10-12-2026, tarde)
- Fotos de la rejilla suelta con calibre: `fotos/rejilla_calibre/F01–F24.jpg` (lectura del nonio en curso).
- Fotos del portátil (vista exterior con calibre, esquinas con y sin rejilla, calibre como regla):
  `fotos/portatil_calibre/L01–L14.jpg` (lectura en curso).
- Visto en L06/L08: cada rejilla lleva 2 tornillos avellanados → 4 en total (cuadra con el texto del manual).
- AÚN FALTA: pasador metálico (Ø y cuánto sobresale), un tornillo (largo, rosca, cabeza),
  y los 3 calcos del contorno (arriba, frente, extremo) con el calibre al lado.
- Entorno listo: `.venv` (Python 3.12, build123d 0.14, trimesh, matplotlib); uv en ~/Library/Python/3.9/bin/uv.

## Lecturas de la rejilla (F01–F24), nonio leído con recortes · ±0,05–0,1 mm
Extremos: «extremo en ángulo» (chaflán, placa con agujero de tornillo) y «extremo recto» (lengüeta estampada, pasador fino y gancho).

| Foto | Qué mide | mm | Seguridad |
|---|---|---|---|
| F01 | Largo del cuerpo sin lengüeta (punta del ángulo → cara del extremo recto) | 89,82 | media |
| F03 | Largo total con lengüeta | 100,64 | media-alta |
| F01/F03 | → la lengüeta sobresale ≈ 10,8 | 10,8 | derivada |
| F17 | Largo interior del canal (entre caras interiores de las paredes de los extremos) | 83,63 | media-alta |
| F02 | En el extremo en ángulo: punta de la placa → resalte tras su agujero | 10,63 | media-baja |
| F04 | Agujero del tornillo (placa del extremo en ángulo) | 2,22 | baja-media (puede leer corto) |
| F10 | Agujero grande de la lengüeta | 2,87 | media |
| F11 | Agujero pequeño en la punta de la lengüeta | 1,48 | baja-media |
| F05–F09 | Huecos del borde superior de la pared larga | 4,02 · 4,29 · 4,55 · 5,00 · 4,17 | NO cuadran entre sí |
| F13 | Algo del canto del marco (no claro) | 5,28 | baja |
| F14=F15 | Canal entre nervios interiores | 1,43 | baja (qué es) |
| F16 | Pared cerca del extremo en ángulo (en diagonal → sobrestima) | 4,56 | baja |
| F18 | Borde del peine junto a la orejeta | 6,61 | baja (qué es) |
| F19–F21 | Raíz de los dedos del peine | 1,88–1,90 | baja (qué es) |
| F22–F23 | Ranura junto al bloque del peine | 4,34–4,36 | baja-media |
| F24 | Hueco junto a la orejeta del tornillo | 4,19 | baja (qué es) |
| F12 | Sin medida: pasador fino (~1 mm a ojo), gancho en J, muelle; rejilla de 7 huecos y 6 barras | — | — |

FALTA en la rejilla: fondo y alto exteriores, grosor de pared fiable, ángulo/tamaño del chaflán, pasador, gancho, grosor y ancho de la lengüeta, distancias entre agujeros.

## Tabla completa de medidas y comprobaciones
Ver `MEDIDAS.md` (rejilla F01–F24, portátil L01–L14, comprobaciones y lo que falta).

## DECISIÓN DE DISEÑO (usuario, 10-12-2026)
- El adaptador se atornilla **directamente a los tornillos del chasis**. Las rejillas originales NO se usan para nada.
- Las dos rejillas/huecos **no son idénticos** (izquierda ≠ derecha): hay que diseñar cada lado con sus propias medidas, no un simple espejo.
- Fotos extra con calibre (agujeros del chasis, tornillo, rejilla): `fotos/medidas_extra/M01–M16.jpg` (lectura en curso). El usuario va a mandar más.
- Calco M19/M20 = rejilla del **lado del SSD**. El del lado USB llega en unos minutos.
- Calcos buenos: **M21 = lado USB**, **M22 = lado SSD rehecho** (sustituye a M19/M20). Cada foto: vista de arriba (peine) + vista de frente (cuerpo con rejilla) + la pieza al lado.
- M23 = entre tornillos lado USB (bordes de fuera), M24 = lo mismo lado SSD. Lectura en curso.
- Entre centros de tornillos: USB 84,9 · SSD 88,5 (ver MEDIDAS.md §7).
- Pieza de prueba v0 hecha (ver DISENO_MARCO.md). Incoherencia: chasis 88,5 frente a rejilla ≈86,5 entre tornillos (SSD); la resuelve la ranura con rayas.
