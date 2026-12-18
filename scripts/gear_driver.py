#!/usr/bin/env python3
"""Gear drivers: the driven gear's rotation follows the driver gear by tooth ratio,
reversing for external meshes, with a half-tooth phase offset so teeth interleave.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["gear_driver"]("Gear_A", 20, "Gear_B", 40, axis="Z", external=True)
Check:       python gear_driver.py --selftest
"""
import math
import sys

try:
    import bpy
except ImportError:
    bpy = None


def ratio(n_driver, n_driven, external=True):
    return (-1 if external else 1) * n_driver / n_driven


def phase(n_driven):
    return math.pi / n_driven  # half a tooth


def gear_driver(driver, n_driver, driven, n_driven, axis="Z", external=True, add_phase=True):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    a = bpy.data.objects[driver]
    b = bpy.data.objects[driven]
    i = "XYZ".index(axis)
    b.driver_remove("rotation_euler", i)
    fc = b.driver_add("rotation_euler", i)
    d = fc.driver
    d.type = "SCRIPTED"
    v = d.variables.new()
    v.name, v.type = "src", "TRANSFORMS"
    v.targets[0].id = a
    v.targets[0].transform_type = f"ROT_{axis}"
    v.targets[0].transform_space = "LOCAL_SPACE"
    k = ratio(n_driver, n_driven, external)
    ph = phase(n_driven) if add_phase else 0.0
    d.expression = f"src*{k!r}+{ph!r}"
    return {"driven": driven, "ratio": k, "phase_rad": round(ph, 5), "expression": d.expression}


def selftest():
    assert ratio(20, 40) == -0.5 and ratio(20, 40, external=False) == 0.5
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    for n in ("A", "B"):
        o = bpy.data.objects.new(n, None); sc.collection.objects.link(o)
    gear_driver("A", 20, "B", 40, add_phase=False)
    A = bpy.data.objects["A"]
    A.rotation_euler.z = 0; A.keyframe_insert("rotation_euler", index=2, frame=1)
    A.rotation_euler.z = 2 * math.pi; A.keyframe_insert("rotation_euler", index=2, frame=25)
    sc.frame_set(25)
    B = bpy.data.objects["B"]
    assert abs(B.rotation_euler.z + math.pi) < 1e-4, B.rotation_euler.z
    print("selftest ok: 20T driving 40T — one turn in, half a turn out, reversed — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
