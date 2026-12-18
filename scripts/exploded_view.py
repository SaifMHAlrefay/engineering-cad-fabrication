#!/usr/bin/env python3
"""Exploded-view animation: parts move away from the assembly centre (radial) or along an axis,
in reverse assembly order, staggered and eased, then optionally return (collapse).

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["exploded_view"](["Cover", "Gear", "Shaft", "Housing"], mode="axis", axis=(0,0,1),
                                 distance=0.15, start=1, per_part=18, stagger=8, collapse=True)
             # list in ASSEMBLY order (first-installed first); explodes last-installed first.
Check:       python exploded_view.py --selftest
"""
import sys

try:
    import bpy
    from mathutils import Vector
except ImportError:
    bpy = Vector = None


def schedule(n, start, per_part, stagger):
    """(start, end) frames for parts exploding in reverse order (index n-1 moves first)."""
    out = [None] * n
    for k, i in enumerate(reversed(range(n))):
        s = start + k * stagger
        out[i] = (s, s + per_part)
    return out


def exploded_view(parts, mode="radial", axis=(0, 0, 1), distance=0.1, start=1, per_part=18, stagger=8,
                  hold=24, collapse=False):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    obs = [bpy.data.objects[p] for p in parts]
    bpy.context.view_layer.update()
    centre = sum((o.matrix_world.translation for o in obs), Vector()) / len(obs)
    ax = Vector(axis).normalized()
    sched = schedule(len(obs), start, per_part, stagger)
    last = 0
    moves = []
    for idx, (o, (s, e)) in enumerate(zip(obs, sched)):
        home = o.location.copy()
        if mode == "axis":
            rank = len(obs) - idx  # later-installed parts travel further
            offset = ax * distance * rank
        else:
            d = o.matrix_world.translation - centre
            offset = (d.normalized() if d.length > 1e-6 else ax) * distance
        o.location = home; o.keyframe_insert("location", frame=s)
        o.location = home + offset; o.keyframe_insert("location", frame=e)
        o.location = home
        moves.append((o, home, offset))
        last = max(last, e)
    if collapse:
        base = last + hold
        for k, (o, home, offset) in enumerate(moves):  # assembly order: first installed returns first
            cs = base + k * stagger
            o.location = home + offset; o.keyframe_insert("location", frame=cs)
            o.location = home; o.keyframe_insert("location", frame=cs + per_part)
            last = max(last, cs + per_part)
    for o in obs:
        ad = o.animation_data
        act = ad.action
        fcs = []
        if hasattr(act, "layers") and act.layers:
            for layer in act.layers:
                for strip in layer.strips:
                    cb = strip.channelbag(ad.action_slot)
                    if cb:
                        fcs += list(cb.fcurves)
        else:
            fcs = list(act.fcurves)
        for fc in fcs:
            for kp in fc.keyframe_points:
                kp.interpolation = "BEZIER"
                kp.easing = "AUTO"
    sc = bpy.context.scene
    sc.frame_end = max(sc.frame_end, last + 12)
    return {"parts": len(obs), "explode_order": [parts[i] for i in reversed(range(len(parts)))], "last_frame": last}


def selftest():
    s = schedule(3, 1, 10, 5)
    assert s[2] == (1, 11) and s[0] == (11, 21)
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    names = ["Housing", "Shaft", "Gear", "Cover"]
    for i, n in enumerate(names):
        o = bpy.data.objects.new(n, None); o.location = (0, 0, i * 0.02); sc.collection.objects.link(o)
    r = exploded_view(names, mode="axis", distance=0.1, start=1, per_part=10, stagger=5, hold=10, collapse=True)
    C = bpy.data.objects["Cover"]; H = bpy.data.objects["Housing"]
    sc.frame_set(11)
    assert C.location.z > 0.06 + 0.05 and abs(H.location.z) < 1e-6
    sc.frame_set(r["last_frame"])
    assert abs(C.location.z - 0.06) < 1e-6
    print(f"selftest ok: cover leaves first, housing stays, all home by frame {r['last_frame']} — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
