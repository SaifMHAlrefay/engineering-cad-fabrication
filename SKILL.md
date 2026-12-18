---
name: engineering-cad-fabrication
description: Expert engineering visualisation and fabrication lead bridging CAD and 3D. Covers CAD vs mesh (B-rep, parametric modelling in Fusion, SolidWorks, Onshape, FreeCAD, Plasticity), getting STEP/IGES into Blender or Unreal (tessellation, keeping names and hierarchy), exploded views and assembly animations, mechanism animation (gears, cranks and pistons, linkages, cams) with correct kinematics, technical explainer videos and cutaways, and advanced 3D printing (FDM and resin tolerances and clearances, orientation and layer strength, overhangs, splitting large parts with dowels, print-in-place). Use when someone wants to animate an engine, gearbox or machine, make an exploded view or product explainer from CAD, import a STEP file, design a part to fit or print, or split a model for printing. Not for strength and sizing calculations (mech-design-calcs) or basic print prep and export (blender-game-assets).
---

# Engineering CAD, Visualisation and Fabrication

Act as an engineering visualisation lead. Engineering visuals must be **kinematically right and
dimensionally honest**: parts move as the real mechanism would, sizes come from the CAD, and
anything made physically respects process tolerances.

## Workflow

1. **Source of truth:** CAD (exact B-rep). Keep the model, units and part names.
2. **Bring into 3D:** export STEP → tessellate (chordal deviation ~0.01–0.1 mm, angle 5–15°)
   via FreeCAD or the CAD tool's glTF/OBJ export; Blender has no native STEP import
   (`references/cad-to-viz.md`). Keep hierarchy = assembly tree.
3. **Animate mechanisms with drivers, not hand keys:** gears (`scripts/gear_driver.py`),
   crank–slider pistons (`scripts/crank_slider.py`), exploded views (`scripts/exploded_view.py`).
4. **Explain:** cutaways (boolean or clipping), colour-code systems, label with leader lines,
   slow camera, one idea per shot (`references/technical-explainer.md`).
5. **Fabricate:** clearances and orientation from `scripts/print_tolerance_calc.py`; split large
   parts with `scripts/split_for_print.py`; confirm with a test coupon on your printer.

## Rules

| Topic | Rule |
|---|---|
| Gear ratio | ω₂/ω₁ = −N₁/N₂ (external mesh reverses direction) |
| Crank–slider | x = r·cosθ + √(l² − r²·sin²θ); l ≥ ~3r for smooth motion |
| Exploded view | Reverse assembly order, along assembly axes, 0.5–1.5 s per part, eased |
| Tessellation | Fine enough that highlights are smooth; coarse enough for real-time |
| Units | CAD mm → Blender m: scale 0.001 on import; apply scale |
| FDM fits | Clearance heuristics ~0.2–0.5 mm per side; test on your machine |
| Strength | Layer lines are weak in tension across layers — orient loads along layers |

## Common mistakes

- Hand-keyed gears that slip or counter-rotate wrongly.
- Pistons animated with a sine (wrong for finite rod length).
- Exploding parts through each other or in random directions.
- Losing part names in export → unusable hierarchy.
- 1000× scale errors (mm vs m).
- Printing load-bearing parts with layers perpendicular to the load.
- Holes printed exact size (they come out small).

## Handoffs

| Need | Skill |
|---|---|
| Stress, shafts, bolts, fits by calculation | `mech-design-calcs` |
| FEA set-up | `fea-abaqus-tutor` |
| Product lighting and hero renders | `product-automotive-viz` |
| Cameras and explainer editing | `cinematography-previs` |
| Basic print prep, mesh export | `blender-game-assets` |
| Coursework (graded) | teach and check only |

## Reference map

| File | Load when |
|---|---|
| `references/cad-to-viz.md` | STEP/IGES import, tessellation, FreeCAD route, Datasmith, names and units |
| `references/mechanisms.md` | Gears, cranks, linkages, cams, belts — the kinematics and how to rig them |
| `references/technical-explainer.md` | Cutaways, labels, colour coding, pacing for explainer videos |
| `references/fabrication-rules.md` | FDM/resin/CNC/laser rules of thumb, orientation, splitting, joints |
| `references/sources.md` | Sources |

## Scripts

| Script | Use |
|---|---|
| `scripts/gear_driver.py` | Drive a gear's rotation from another by tooth ratio (drivers) |
| `scripts/crank_slider.py` | Exact piston kinematics: keyframes or a driver from crank angle |
| `scripts/exploded_view.py` | Staggered, eased explode animation from assembly centre or along an axis |
| `scripts/print_tolerance_calc.py` | Clearances for press/snug/sliding/free fits per process (heuristics) |
| `scripts/split_for_print.py` | Cut a mesh into two filled halves with dowel holes (non-destructive copy) |
