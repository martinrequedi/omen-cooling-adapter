# OMEN Cooling Adapter

A 3D-printed adapter to bolt a Sanyo Denki San Ace B97 blower (9BMB24P2K01) onto the rear vents of an HP OMEN 15-dc1xxx laptop, replacing the stock "vent support brackets" (HP L24361-001). The parts are modelled in Python with build123d, so every dimension lives in one parameters file.

Status: work in progress. The v0 test plates and the blower flange are printed for fit checks; the actual duct isn't designed yet.

![Blower flange v0](media/blower-flange-v0.png)

## What's here

- `cad/params.py`: all measurements, each marked as measured, from a datasheet, or still a guess.
- `cad/marco_prueba.py`: v0 test plates (USB and SSD sides) to check the two M2 screws and the locating pins.
- `cad/brida_soplador.py`: flange that sits on the blower inlet face.
- `salida/`: generated STL, STEP and 3MF files plus ready-to-print G-code for a Prusa MK3S.
- `fotos/`: caliper photos of the laptop and the original vent brackets.
- `referencias/`: HP service manual and the Sanyo blower drawings and STEP model.
- `NOTAS.md`, `MEDIDAS.md`, `DISENO_MARCO.md`: verified measurements and design notes (Spanish).

## Usage

Regenerate the models after changing a value:

```
uv venv && uv pip install build123d matplotlib
.venv/bin/python cad/marco_prueba.py
.venv/bin/python cad/brida_soplador.py
```

Printing (from the included G-code, 0.2 mm layers, 2 perimeters, no supports):

- Test plates: PLA 210/60 °C or PETG 250/90 °C, 100% infill, about 20 min for both. Print with the flat face (z=0) on the bed; that face sits against the chassis. The SSD plate is mirrored.
- Blower flange: PETG 250/90 °C, 15% infill, about 36 min.
- Gasket: `junta_soplador_TPU.stl` in TPU, or cut one from foam.

The flange is fixed with two M4 bolts through the blower's A and C holes, nuts on the back face. The test plates use the laptop's original M2 screws.

## Built with

Python, build123d, PrusaSlicer.
