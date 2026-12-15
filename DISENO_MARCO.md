# Pieza de prueba v0 (paso 5a) — 10-12-2026

Placa plana de 1,6 mm por lado (USB y SSD).
- Su forma es la del plano de las orejetas y el peine de la rejilla original, sin los dedos del peine.
- Sirve para comprobar en el chasis los dos tornillos M2 y los pasadores.
- Aún no lleva conducto.

**Ficheros:**
- `cad/params.py`: todas las medidas.
- `cad/marco_prueba.py`: el modelo, que genera `salida/plantilla_v0_{SSD,USB}.{step,stl,3mf}`.
- `cad/vista_previa.py`: el dibujo acotado, `salida/plantilla_v0_vista.png`.
- `salida/plantillas_v0_PETG_MK3S.gcode` y `salida/plantillas_v0_proyecto_PrusaSlicer.3mf`: las dos placas juntas.

## Cómo es
- **Orejeta bisagra:** agujero de tornillo Ø2,4 y agujero de pasador Ø2,2, a 3,67 mm por fuera del tornillo. Es la referencia.
- **Orejeta esquina:** una ranura abierta hacia la punta, de 3,6 mm de ancho.
  - El tornillo puede quedar entre −2 y +2 mm de la medida (SSD 86–90 y USB 83–87). Por la misma ranura pasa el pasador.
  - Debajo lleva rayas grabadas cada 1 mm. La raya larga es la medida M23/M24.
- **Cara de apoyo:** la cara z=0, lisa, apoya en el chasis y va contra la cama al imprimir. La cara con el texto mira a la tapa inferior.
  - Se comprobó con las fotos L06 y L08 (portátil boca abajo). El calco del SSD estaba visto desde el lado del chasis, así que el SSD va en espejo.

## Por qué la ranura (incoherencia que resuelve la prueba)
Las dos fuentes no coinciden:
- **Nonio sobre el chasis (M24):** 88,5 entre tornillos.
- **Foto de la rejilla SSD (M22), normalizada al largo total de 100,64:** sus agujeros grandes están a 86,5 (±1), y la regla daba ≈86.
- Además, con 88,5 el pasador de la esquina caería fuera de la orejeta original.

Con la pieza puesta, la raya en la que queda el tornillo da la distancia real.

## SUPOSICIONES de v0
- La altura de los agujeros (y) dentro de cada orejeta sale del calco (±1). Por eso la ranura tiene ±0,9 de holgura.
- Grosor de 1,6 mm. Con el M2×3 original quedan 1,4 mm de rosca. El Torx negro, más corto, sujeta poco.
- Las orejetas y la banda trasera del peine están en un mismo plano, como se ve en L06, L08 y M22.

## PrusaSlicer (5d, para v0)
- MK3S+ con «0.20mm QUALITY @MK3» y «Prusament PETG» (250 °C / 85 °C).
- Relleno al 100 % rectilíneo, sin soportes ni borde.
- Cara lisa contra la cama.
- Las dos placas juntas tardan **20 min** y gastan **3,5 g**.

## Decisiones del usuario (10-12-2026)
- **El soplador va pegado al portátil:** atornillado a la pieza impresa con un conducto rígido corto, uno en cada esquina trasera. Sin tubo flexible.
- **El portátil está tumbado en la mesa:** cerrado y apoyado en sus patas.

## Brida del soplador v0 (`cad/brida_soplador.py`)
Es una placa de 4 mm que se apoya en la cara de entrada del soplador.
- **Boca:** paso de aire de Ø58, entre la garganta de Ø56 y la boca abocinada, que mide Ø59,2 en la cara.
- **Tornillos:** 2 M4 pasantes por los tubos A (39,39) y C (−32,−32), con tuerca en la cara de atrás. Los dos tornillos la centran.
- **Junta:** plana, Ø61–75 × 1,5 (`salida/junta_soplador_TPU.stl`, o goma espuma).
- **Comprobado contra el STEP oficial de Sanyo:**
  - La brida no choca con el soplador (interferencia 0 mm³).
  - Los ejes M4 pasan limpios por los dos tubos.
  - La cara es plana en toda la zona de la junta (648 puntos).
- **Tornillo:** M4×45 Allen (4 + 33 + arandela y tuerca).
- **PrusaSlicer:** PETG, 0,20 QUALITY, cara del soplador contra la cama. Tarda 36 min y gasta 7,1 g (`salida/brida_soplador_v0_PETG_MK3S.gcode`).
- Será la base del extremo del soplador en la pieza final (5b).
