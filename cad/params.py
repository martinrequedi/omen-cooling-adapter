"""Medidas del adaptador. TODAS en mm. Fuente y seguridad en MEDIDAS.md.
Lo marcado SUPOSICIÓN no está medido: se comprueba con la pieza de prueba."""

# --- Tornillos y pasadores del chasis -------------------------------------
TORNILLO_PASO = 2.4          # agujero de paso M2 impreso (rosca 1,82: M13/M15)
PASADOR_D = 2.2              # agujero para pasador Ø1,3-1,4 (M09-M12) con ±0,4 de juego

# Distancia entre centros de los 2 tornillos de cada lado (M23/M24, nonio)
ENTRE_TORNILLOS = {"USB": 84.9, "SSD": 88.5}   # ±0,15 / ±0,2

# --- Rejilla original del lado SSD (calco M22 + foto de la pieza) ----------
# Ejes: x a lo largo, desde la punta de la orejeta bisagra; y desde el borde
# trasero (pliegue con la cara de lamas) hacia el peine. Calco en bruto:
CALCO_SSD_ARRIBA = [
    (21.5,0),(87.9,0),(99.8,14.2),(98.5,14.8),(95,16.3),(91,17.1),(87.3,16.5),
    (86.6,12.4),(85.5,12.3),(83.2,10.4),(79.3,10.3),(79.3,13.8),(75.5,13.8),
    (75.5,9.1),(72.7,9.1),(72.7,13.9),(70.5,13.9),(70.5,9.3),(67.7,9.3),
    (67.7,13.4),(58.1,13.4),(58.1,8.0),(54.4,8.0),(54.4,13.5),(51.6,13.5),
    (51.6,8.9),(48.2,8.9),(48.2,13.0),(35.8,13.0),(35.8,8.3),(32.8,8.3),
    (32.8,12.8),(28.0,12.8),(27.0,11.5),(27.0,8.8),(21.0,8.8),(13.3,18.0),
    (10,19.8),(5,20.0),(1.4,18.0),(0,15.7),(1.5,13.2),(5,12.0),(10.4,11.7),
    (10.4,4.1),(15.8,2.0)]
CALCO_LAPIZ = 0.4            # el lápiz va 0,3-0,5 por fuera de la pieza
CALCO_ESCALA = 1.016         # corrección de altura de la regla (calcos)
LARGO_TOTAL = 100.64         # F03, nonio: comprueba la escala del calco

# Orejeta bisagra (foto M22 normalizada al largo total, ±0,3 en x)
BISAGRA_TORNILLO_X = 5.71
BISAGRA_PASADOR_X = 2.04     # pasador 3,7 por fuera del tornillo (ruler: 3,4-3,6)
BISAGRA_Y = 15.85            # SUPOSICIÓN: centro de la orejeta en el calco (±1)
ESQUINA_Y = 12.8             # SUPOSICIÓN: centro de la orejeta esquina (±1)

# --- Pieza de prueba v0 ---------------------------------------------------
GROSOR = 1.6                 # SUPOSICIÓN: con M2x3 deja 1,4 de rosca
RECORTE_PEINE_Y = 8.5        # se quitan los dedos del peine (apoyan en el marco)
RANURA_MARGEN = 2.0          # la ranura de la esquina cubre ENTRE_TORNILLOS ±2
RANURA_ANCHO = 3.6           # ±0,9 de tolerancia en y
MARCA_ANCHO = 0.5            # rayas grabadas cada 1 mm junto a la ranura
MARCA_PROF = 0.4

# --- Soplador Sanyo San Ace B97 9BMB24P2K01 (plano TR27 + STEP oficial) ----
# Coordenadas mirando la cara de ENTRADA, salida a la izquierda, origen en el
# centro de la boca. En el STEP la cara de entrada es z=33 y la boca está en
# (0, 1,5). La boca es abocinada: Ø59,2 en la cara, Ø57,4 a 0,5 mm de fondo,
# Ø56,6 a 1 mm y Ø56 más adentro (sondeo del STEP). Cara plana desde Ø59,2.
SOPLADOR_GROSOR = 33.0
BOCA_D_CARA = 60.0
BOCA_D = 56.0                # ±1 según el plano
AGUJERO_A = (39.0, 39.0)     # pasante (tubo de 32 mm), Ø4,5
AGUJERO_C = (-32.0, -32.0)   # pasante, Ø4,5
AGUJERO_SOPLADOR_D = 4.5

# --- Brida de prueba del soplador ----------------------------------------
BRIDA_GROSOR = 4.0
BRIDA_PASO_M4 = 4.5          # paso para M4
BRIDA_BOCA_D = 58.0          # paso de aire: entre la garganta (56) y la cara (59,2)
JUNTA_D_INT = 61.0           # junta plana (TPU o goma espuma) alrededor de la boca
JUNTA_D_EXT = 75.0
JUNTA_GROSOR = 1.5
BRIDA_MARGEN = 5.0           # material alrededor de los agujeros
CABEZA_M4_D = 7.5            # alojamiento de cabeza Allen M4 (DIN 912: 7,0)
