#!/usr/bin/env python3
"""Fit clearances for printed/cut parts (rules of thumb — print a test coupon on YOUR machine).

    python print_tolerance_calc.py --process fdm --fit sliding --shaft 8
    python print_tolerance_calc.py --selftest
"""
import argparse
import json
import sys

# per-side clearance ranges in mm
FITS = {
    "fdm":   {"press": (0.0, 0.1), "snug": (0.15, 0.2), "sliding": (0.25, 0.3), "free": (0.4, 0.5)},
    "resin": {"press": (0.0, 0.05), "snug": (0.05, 0.1), "sliding": (0.1, 0.15), "free": (0.2, 0.3)},
    "laser": {"press": (-0.1, 0.0), "snug": (0.0, 0.05), "sliding": (0.1, 0.15), "free": (0.2, 0.3)},
}
HOLE_SHRINK = {"fdm": 0.15, "resin": 0.05, "laser": 0.0}


def fit(process, kind, shaft):
    lo, hi = FITS[process][kind]
    mid = (lo + hi) / 2
    hole = shaft + 2 * mid + HOLE_SHRINK[process]
    return {"process": process, "fit": kind, "shaft_mm": shaft,
            "clearance_per_side_mm": [lo, hi], "model_hole_diameter_mm": round(hole, 3),
            "note": "Includes typical small-hole shrink compensation. Heuristic: print a coupon with ±0.1 mm steps."}


def selftest():
    r = fit("fdm", "sliding", 8)
    assert abs(r["model_hole_diameter_mm"] - (8 + 0.55 + 0.15)) < 1e-9
    assert fit("resin", "press", 5)["model_hole_diameter_mm"] < fit("fdm", "press", 5)["model_hole_diameter_mm"]
    print("selftest ok: 8 mm shaft, FDM sliding -> model hole 8.70 mm")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--process", choices=list(FITS), default="fdm")
    ap.add_argument("--fit", choices=["press", "snug", "sliding", "free"], default="sliding")
    ap.add_argument("--shaft", type=float, default=8.0)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    print(json.dumps(fit(a.process, a.fit, a.shaft), indent=2))


if __name__ == "__main__":
    sys.exit(main())
