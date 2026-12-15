"""Dibujo acotado de las plantillas v0 (vista desde arriba = lado de la tapa)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from build123d import Axis
import params as P
from marco_prueba import placa, OUT

def contornos(pieza):
    """Cara de apoyo (z=0, la que toca el chasis): contorno y agujeros."""
    abajo = max((f for f in pieza.faces() if f.normal_at().Z < -0.99 and abs(f.center().Z) < 1e-3),
                key=lambda f: f.area)
    for w in [abajo.outer_wire()] + list(abajo.inner_wires()):
        pts = [w.position_at(t/400) for t in range(401)]
        yield [p.X for p in pts], [p.Y for p in pts]

def grabados(pieza):
    """Fondos de las rayas y del rótulo (z = grosor - profundidad)."""
    zf = P.GROSOR - P.MARCA_PROF
    for f in pieza.faces():
        if f.normal_at().Z > 0.99 and abs(f.center().Z - zf) < 1e-3:
            for i, w in enumerate([f.outer_wire()] + list(f.inner_wires())):
                pts = [w.position_at(t/60) for t in range(61)]
                yield [p.X for p in pts], [p.Y for p in pts], i == 0

fig, axs = plt.subplots(2, 1, figsize=(13, 7.5))
for ax, lado in zip(axs, ("SSD", "USB")):
    pieza, largo = placa(lado)
    for xs, ys in contornos(pieza):
        ax.fill(xs, ys, color="#3a3a3a" if xs is not None else None, alpha=0.08)
        ax.plot(xs, ys, color="#222", lw=1)
    for xs, ys, fuera in grabados(pieza):
        ax.fill(xs, ys, color="C0" if fuera else "#eeeeee", alpha=1 if not fuera else 0.6, lw=0)
    E = P.ENTRE_TORNILLOS[lado]
    xb = P.BISAGRA_TORNILLO_X; xe = xb + E
    if lado == "SSD":
        xb, xe = largo - xb, largo - xe
    ax.annotate("", (xb, 21.5), (xe, 21.5), arrowprops=dict(arrowstyle="<->", color="C3"))
    ax.text((xb+xe)/2, 22.2, f"{E:.1f} entre tornillos (medido)", color="C3", ha="center", fontsize=10)
    for x in (xb, xe):
        ax.plot([x, x], [P.BISAGRA_Y if x == xb else P.ESQUINA_Y, 21.5], color="C3", lw=0.6, ls=":")
    ax.text(xb, -3.2, "tornillo + pasador\norejeta bisagra", ha="center", fontsize=8, va="top")
    ax.text(xe, -3.2, f"ranura: {E-2:.0f} … {E+2:.0f} mm\n(raya larga = {E:.1f})", ha="center", fontsize=8, va="top")
    ax.set_title(f"Lado {lado} — plantilla v0, 1,6 mm de grosor, vista con el portátil boca abajo (cara con texto hacia ti)", fontsize=11)
    ax.set_aspect("equal"); ax.set_xlim(-4, 105); ax.set_ylim(-9, 25)
    ax.grid(alpha=0.25); ax.set_xticks(range(0, 101, 10))
plt.tight_layout(); f = OUT / "plantilla_v0_vista.png"; plt.savefig(f, dpi=130); print(f)
