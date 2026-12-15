"""Brida del lado del soplador (sirve para v0 de prueba y para la pieza final).
Se apoya en la cara de entrada (plana alrededor de la boca abocinada), con una
junta plana, y se atornilla con 2 M4 pasantes por los tubos A y C (tuerca en la
cara de atrás). Los dos tornillos en agujeros de Ø4,5 la centran (±0,3).
Uso: .venv/bin/python cad/brida_soplador.py -> salida/brida_soplador_v0.*"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build123d import *
import params as P

OUT = pathlib.Path(__file__).parent.parent / "salida"

def contorno_brida():
    """Envolvente de la boca + los dos agujeros (forma de rombo en diagonal)."""
    R = P.BOCA_D_CARA / 2 + 3.0
    r = P.BRIDA_MARGEN + P.BRIDA_PASO_M4 / 2
    pts = []
    import math
    for cx, cy, rr in ((0, 0, R), (*P.AGUJERO_A, r), (*P.AGUJERO_C, r)):
        for k in range(72):
            a = 2 * math.pi * k / 72
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    # Envolvente convexa (Andrew)
    pts = sorted(set((round(x, 4), round(y, 4)) for x, y in pts))
    def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return make_face(Polyline(*(lo[:-1] + up[:-1]), close=True))

def brida():
    """z=0 = cara que toca la junta/soplador."""
    pieza = extrude(contorno_brida(), P.BRIDA_GROSOR)
    pieza -= Cylinder(P.BRIDA_BOCA_D / 2, 50)
    for x, y in (P.AGUJERO_A, P.AGUJERO_C):
        pieza -= Pos(x, y) * Cylinder(P.BRIDA_PASO_M4 / 2, 50)
    return pieza

if __name__ == "__main__":
    b = brida()
    b_imp = b                                  # cara del soplador sobre la cama
    base = OUT / "brida_soplador_v0"
    junta = extrude(Circle(P.JUNTA_D_EXT/2) - Circle(P.JUNTA_D_INT/2), P.JUNTA_GROSOR)
    export_stl(junta, str(OUT / "junta_soplador_TPU.stl"), tolerance=0.01, angular_tolerance=0.1)
    export_step(b_imp, str(base) + ".step")
    export_stl(b_imp, str(base) + ".stl", tolerance=0.01, angular_tolerance=0.1)
    bb = b_imp.bounding_box()
    print("caja %.1f x %.1f x %.1f" % (bb.size.X, bb.size.Y, bb.size.Z),
          "vol %.0f" % b_imp.volume, "válido", b_imp.is_valid, "sólidos", len(b_imp.solids()))
    # Comprobación contra el STEP oficial: colocar la brida sobre la cara de
    # entrada (z=33, boca en (0,1,5)) y medir interferencias.
    s = import_step(str(pathlib.Path(__file__).parent.parent /
                        "referencias/turbina_sanyo_9BMB/SanAce_9BMB_97x33_BLW.STEP"))
    colocada = b.translate((0, 1.5, P.SOPLADOR_GROSOR))
    print("la junta cabe en la cara plana:", P.JUNTA_D_INT > 59.4)
    inter = colocada & s
    print("interferencia con el soplador: %.3f mm3" % inter.volume)
    for x, y in (P.AGUJERO_A, P.AGUJERO_C):
        eje = Pos(x, y + 1.5, -5) * Cylinder(1.9, 50, align=(Align.CENTER, Align.CENTER, Align.MIN))
        print("tornillo M4 en (%g,%g): choca con el soplador %.3f mm3" % (x, y, (eje & s).volume))
