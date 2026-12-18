# Mechanisms

## Gears
Speed ratio = N_driver / N_driven; external meshes reverse direction, internal (ring) gears don't.
Phase: offset the driven gear by half a tooth (180°/N) so teeth interleave. Planetary: use the
Willis equation (ω_s − ω_c)/(ω_r − ω_c) = −N_r/N_s.

## Crank–slider (engines, pumps)
Piston position x = r cosθ + √(l² − r² sin²θ) from the crank centre; stroke = 2r. Connecting rod
angle φ = asin(r sinθ / l). Rig: crank rotates (driver), rod copies location from crank pin and
tracks the piston pin, piston driven by x(θ).

## Four-bar linkages and cams
Four-bar: solve with constraints or a driver on angle (Grashof condition for full rotation).
Cams: follower displacement from a profile table; use a driver reading a curve.

## Belts and chains
Linear speed equal on both pulleys: ω₁r₁ = ω₂r₂; chain links follow a curve via Follow Path offset.
