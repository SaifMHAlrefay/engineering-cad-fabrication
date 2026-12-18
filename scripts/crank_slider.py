#!/usr/bin/env python3
"""Exact crank-slider kinematics. Piston position x(θ) = r·cosθ + sqrt(l² − r²·sin²θ) along the
cylinder axis from the crank centre. Bakes keyframes for crank rotation, piston travel and rod angle.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["crank_slider"]("Crank", "Piston", rod="Rod", r=0.04, l=0.14, rpm=60, frames=(1, 48), axis="Z")
Check:       python crank_slider.py --selftest
"""
import math
import sys

try:
    import bpy
except ImportError:
    bpy = None


def piston_x(theta, r, l):
    if l <= r:
        raise ValueError("rod length must exceed crank radius")
    return r * math.cos(theta) + math.sqrt(l * l - (r * math.sin(theta)) ** 2)


def rod_angle(theta, r, l):
    return math.asin(r * math.sin(theta) / l)


def crank_slider(crank, piston, rod=None, r=0.04, l=0.14, rpm=60.0, frames=(1, 48), axis="Z", step=1):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    sc = bpy.context.scene
    fps = sc.render.fps / sc.render.fps_base
    c, p = bpy.data.objects[crank], bpy.data.objects[piston]
    rd = bpy.data.objects[rod] if rod else None
    ai = "XYZ".index(axis)
    base = c.location[ai]
    # crank rotates about the axis perpendicular to the cylinder axis and the plane of motion: use Y for Z/X cylinders
    rot_i = 1 if axis in "ZX" else 0
    for f in range(frames[0], frames[1] + 1, step):
        t = (f - frames[0]) / fps
        th = 2 * math.pi * rpm / 60 * t
        c.rotation_euler[rot_i] = -th if axis == "Z" else th
        c.keyframe_insert("rotation_euler", index=rot_i, frame=f)
        p.location[ai] = base + piston_x(th, r, l)
        p.keyframe_insert("location", index=ai, frame=f)
        if rd:
            # rod pivots at the piston pin: place at pin, angle from geometry
            rd.location[ai] = base + piston_x(th, r, l)
            rd.keyframe_insert("location", index=ai, frame=f)
            rd.rotation_euler[rot_i] = rod_angle(th, r, l)
            rd.keyframe_insert("rotation_euler", index=rot_i, frame=f)
    return {"stroke_m": 2 * r, "top_dead_centre": round(r + l, 5), "bottom_dead_centre": round(l - r, 5),
            "keys_per_object": len(range(frames[0], frames[1] + 1, step)), "l_over_r": round(l / r, 2)}


def selftest():
    r, l = 0.04, 0.14
    assert abs(piston_x(0, r, l) - (r + l)) < 1e-12 and abs(piston_x(math.pi, r, l) - (l - r)) < 1e-12
    mid = piston_x(math.pi / 2, r, l)
    assert mid < l and abs(mid - math.sqrt(l * l - r * r)) < 1e-12  # finite rod: not the sine midpoint
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.fps = 24
    for n in ("Crank", "Piston", "Rod"):
        o = bpy.data.objects.new(n, None); sc.collection.objects.link(o)
    res = crank_slider("Crank", "Piston", "Rod", r, l, rpm=60, frames=(1, 25))
    P = bpy.data.objects["Piston"]
    sc.frame_set(1); top = P.location.z
    sc.frame_set(13); bottom = P.location.z
    assert abs(top - (r + l)) < 1e-6 and abs(bottom - (l - r)) < 1e-6, (top, bottom)
    print(f"selftest ok: 60 rpm @24 fps, TDC {top:.3f} m at f1, BDC {bottom:.3f} m at f13, stroke {res['stroke_m']} m — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
