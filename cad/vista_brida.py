"""Dibujo de la brida sobre la cara de entrada del soplador (STEP oficial)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle as Circ
from build123d import import_step, GeomType
import params as P
from brida_soplador import brida, OUT

s = import_step(str(OUT.parent / "referencias/turbina_sanyo_9BMB/SanAce_9BMB_97x33_BLW.STEP"))
cara = max((f for f in s.faces() if f.geom_type == GeomType.PLANE and abs(f.center().Z - 33) < 1e-3),
           key=lambda f: f.area)
fig, ax = plt.subplots(figsize=(8, 8))
w = cara.outer_wire(); pts = [w.position_at(t/600) for t in range(601)]
ax.fill([p.X for p in pts], [p.Y - 1.5 for p in pts], color="#bbb", alpha=0.5, label="soplador (cara de entrada)")
b = brida()
f0 = max((f for f in b.faces() if f.normal_at().Z < -0.99), key=lambda f: f.area)
for i, w in enumerate([f0.outer_wire()] + list(f0.inner_wires())):
    pts = [w.position_at(t/400) for t in range(401)]
    ax.plot([p.X for p in pts], [p.Y for p in pts], color="C0", lw=1.6, label="brida" if i == 0 else None)
ax.add_patch(Circ((0, 0), P.JUNTA_D_EXT/2, fill=False, ls="--", color="C2", label="junta Ø61–75"))
ax.add_patch(Circ((0, 0), P.JUNTA_D_INT/2, fill=False, ls="--", color="C2"))
ax.add_patch(Circ((0, 0), P.BOCA_D/2, fill=False, ls=":", color="k", label="boca Ø56"))
for (x, y), n in ((P.AGUJERO_A, "A"), (P.AGUJERO_C, "C")):
    ax.text(x + 5, y, f"{n}: M4 pasante\n({x:g}, {y:g})", fontsize=9, va="center")
ax.text(-49, 0, "salida\ndel aire ←", fontsize=9, ha="left", va="center")
ax.set_aspect("equal"); ax.grid(alpha=0.25); ax.legend(loc="upper left", fontsize=8)
ax.set_title("Brida del soplador v0 (4 mm), vista desde la cara de entrada", fontsize=11)
f = OUT / "brida_soplador_v0_vista.png"; plt.savefig(f, dpi=120, bbox_inches="tight"); print(f)
