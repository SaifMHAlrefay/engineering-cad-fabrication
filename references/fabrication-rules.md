# Fabrication rules of thumb (heuristics — confirm against your machine and material)

## FDM
- Clearance per side: press 0.0–0.1 mm, snug 0.15–0.2, sliding 0.25–0.3, free 0.4–0.5.
- Holes print small: oversize by ~0.1–0.2 mm or drill/ream.
- Overhangs up to ~45° without support; bridges short.
- Walls ≥ 2–3 perimeters (≈ 0.8–1.2 mm at 0.4 mm nozzle); min feature ~ nozzle width.
- Strength: weakest across layers (Z); orient so tensile loads run along layers.
- Large parts: split with flat faces, dowels (pins ~ 3–6 mm) or dovetails; glue faces flat to bed.

## Resin (SLA/MSLA)
- Clearances ~0.05–0.15 mm per side; hollow with drain holes (≥ 2–3 mm); angle parts 30–45°.
- Brittle in thin sections; post-cure changes size slightly.

## CNC / laser
- CNC: internal corners have tool radius (dog-bone for square fits); avoid deep narrow pockets.
- Laser: kerf ~0.1–0.3 mm; compensate for press-fit tabs.
