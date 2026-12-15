"""Pieza de prueba v0 (paso 5a): placa plana con la huella de la orejeta y el
peine de la rejilla original, para comprobar tornillos y pasadores en el chasis.
Uso:  .venv/bin/python cad/marco_prueba.py   -> salida/plantilla_v0_{USB,SSD}.*"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build123d import *
import params as P

OUT = pathlib.Path(__file__).parent.parent / "salida"
OUT.mkdir(exist_ok=True)

def huella_ssd():
    """Contorno del calco SSD corregido (lápiz y escala), origen en la punta
    de la orejeta bisagra y el borde trasero."""
    cara = make_face(Polyline(*P.CALCO_SSD_ARRIBA, close=True))
    cara = offset(cara, -P.CALCO_LAPIZ)
    # Escala: la que hace que el largo total sea el del nonio (F03). Sale
    # ≈1,02, igual que la corrección de los calcos (1,016).
    k = P.LARGO_TOTAL / cara.bounding_box().size.X
    cara = scale(cara, k)
    bb = cara.bounding_box()
    cara = cara.translate((-bb.min.X, -bb.min.Y, 0))
    return cara

def placa(lado):
    E = P.ENTRE_TORNILLOS[lado]
    cara = huella_ssd()
    largo = cara.bounding_box().size.X
    # Quitar los dedos del peine: se queda la banda trasera y las 2 orejetas
    zona = (Pos(-5, -5) * Rectangle(118, 5 + P.RECORTE_PEINE_Y, align=Align.MIN)
            + Pos(-5, -5) * Rectangle(5 + 22.0, 40, align=Align.MIN)
            + Pos(83.5, -5) * Rectangle(40, 40, align=Align.MIN))
    cara = cara & zona
    # Refuerzo alrededor de la ranura de la esquina: deja una lengüeta de
    # 1,8 mm por encima y un puente a la izquierda, para que la ranura no
    # suelte un trozo de orejeta (pasaba en el lado USB, ranura más corta)
    r = P.RANURA_ANCHO / 2
    x0 = P.BISAGRA_TORNILLO_X + E - P.RANURA_MARGEN
    x_corte = P.BISAGRA_TORNILLO_X + E + P.RANURA_MARGEN + 1.5
    cara = cara + Pos(x0 - r - 1.6, P.ESQUINA_Y - r) * Rectangle(
        x_corte - (x0 - r - 1.6), 2 * r + 1.8, align=Align.MIN)
    pieza = extrude(cara, P.GROSOR)

    # Orejeta bisagra: tornillo y pasador
    pieza -= Pos(P.BISAGRA_TORNILLO_X, P.BISAGRA_Y) * Cylinder(P.TORNILLO_PASO/2, 10)
    pieza -= Pos(P.BISAGRA_PASADOR_X, P.BISAGRA_Y) * Cylinder(P.PASADOR_D/2, 10)

    # Orejeta esquina: ranura abierta hacia la punta (tornillo + pasador),
    # que cubre ENTRE_TORNILLOS ± RANURA_MARGEN
    pieza -= Pos(x0, P.ESQUINA_Y) * Cylinder(r, 10)
    pieza -= Pos(x0, P.ESQUINA_Y - r) * Box(40, P.RANURA_ANCHO, 10,
                                            align=(Align.MIN, Align.MIN, Align.CENTER))
    # Quitar la lengüeta fina que queda sobre la ranura más allá del recorrido
    # del tornillo (se afilaría hasta 0 mm en la punta)
    pieza -= Pos(x_corte, P.ESQUINA_Y + r - 0.01) * Box(40, 20, 10,
                                            align=(Align.MIN, Align.MIN, Align.CENTER))
    # Rayas cada 1 mm bajo la ranura; la del centro (medida) más larga
    for k in range(-int(P.RANURA_MARGEN), int(P.RANURA_MARGEN) + 1):
        x = P.BISAGRA_TORNILLO_X + E + k
        L = 2.4 if k == 0 else 1.4
        ytop = P.ESQUINA_Y - r - 0.5
        pieza -= Pos(x, ytop - L/2, P.GROSOR) * Box(P.MARCA_ANCHO, L, 2*P.MARCA_PROF)

    # El calco del SSD está visto desde el lado del chasis (comprobado con L06
    # y L08: portátil boca abajo). La cara de arriba (z = grosor, con el texto)
    # tiene que mirar a la tapa inferior, así que el SSD va en espejo y el USB
    # (pieza espejo del SSD) queda tal cual. La cara z = 0 apoya en el chasis.
    if lado == "SSD":
        pieza = mirror(pieza, Plane.YZ).translate((largo, 0, 0))
    # Rótulo grabado arriba
    txt = Pos(largo/2, P.RECORTE_PEINE_Y/2 - 0.3, P.GROSOR) * extrude(
        Text(f"{lado} {E:.1f}", 3.6, align=(Align.CENTER, Align.CENTER)), -P.MARCA_PROF)
    pieza -= txt
    return pieza, largo

if __name__ == "__main__":
    for lado in ("SSD", "USB"):
        pieza, largo = placa(lado)
        base = OUT / f"plantilla_v0_{lado}"
        export_step(pieza, str(base) + ".step")
        export_stl(pieza, str(base) + ".stl", tolerance=0.01, angular_tolerance=0.1)
        m = Mesher(); m.add_shape(pieza); m.write(str(base) + ".3mf")
        bb = pieza.bounding_box()
        print(lado, "largo calco %.2f (nonio 100,64)" % largo,
              "caja %.1f x %.1f x %.1f" % (bb.size.X, bb.size.Y, bb.size.Z),
              "volumen %.0f mm3" % pieza.volume, "válido", pieza.is_valid,
              "sólidos", len(pieza.solids()))
