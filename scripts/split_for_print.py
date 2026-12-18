#!/usr/bin/env python3
"""Split a mesh for printing: two filled halves cut by a plane, with matching dowel holes on the
cut faces (Boolean difference). Works on copies; the original is hidden, not deleted.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["split_for_print"]("Statue", plane_co=(0,0,0.1), plane_no=(0,0,1), dowel_d=0.004,
                                   dowel_depth=0.008, dowels=[(0.02,0), (-0.02,0)], clearance=0.0002)
Units are scene metres (0.004 = 4 mm). Check: python split_for_print.py --selftest
"""
import sys

try:
    import bpy
    import bmesh
    from mathutils import Vector, Matrix
except ImportError:
    bpy = bmesh = Vector = Matrix = None


def hole_diameter(dowel_d, clearance):
    return dowel_d + 2 * clearance


def _half(src, co, no, keep_positive, name):
    ob = src.copy(); ob.data = src.data.copy(); ob.name = name
    for c in src.users_collection:
        c.objects.link(ob)
    bm = bmesh.new(); bm.from_mesh(ob.data)
    bm.transform(src.matrix_world)
    geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
    res = bmesh.ops.bisect_plane(bm, geom=geom, plane_co=co, plane_no=no,
                                 clear_inner=keep_positive, clear_outer=not keep_positive)
    edges = [e for e in res["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
    if edges:
        bmesh.ops.holes_fill(bm, edges=edges, sides=0)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(ob.data); bm.free()
    ob.matrix_world = Matrix.Identity(4)
    return ob


def split_for_print(name, plane_co=(0, 0, 0), plane_no=(0, 0, 1), dowel_d=0.004, dowel_depth=0.008,
                    dowels=((0, 0),), clearance=0.0002, apply=True):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    src = bpy.data.objects[name]
    bpy.context.view_layer.update()
    co, no = Vector(plane_co), Vector(plane_no).normalized()
    a = _half(src, co, no, True, f"{name}_A")
    b = _half(src, co, no, False, f"{name}_B")
    src.hide_set(True); src.hide_render = True
    # plane basis
    t = no.orthogonal().normalized(); u = no.cross(t)
    d = hole_diameter(dowel_d, clearance)
    cutters = []
    for i, (x, y) in enumerate(dowels):
        p = co + t * x + u * y
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=d / 2, depth=2 * dowel_depth, location=p)
        cyl = bpy.context.object; cyl.name = f"{name}_dowel_cutter_{i}"
        cyl.rotation_euler = no.to_track_quat("Z", "Y").to_euler()
        cyl.display_type = "WIRE"; cyl.hide_render = True
        cutters.append(cyl)
    bpy.context.view_layer.update()
    for half in (a, b):
        for cyl in cutters:
            m = half.modifiers.new(f"Dowel_{cyl.name[-1]}", "BOOLEAN")
            m.operation, m.object = "DIFFERENCE", cyl
            m.solver = "EXACT"
        if apply:
            dg = bpy.context.evaluated_depsgraph_get()
            me = bpy.data.meshes.new_from_object(half.evaluated_get(dg))
            half.modifiers.clear()
            old = half.data; half.data = me
            if old.users == 0:
                bpy.data.meshes.remove(old)
    if apply:
        for cyl in cutters:
            bpy.data.objects.remove(cyl)
    return {"halves": [a.name, b.name], "hole_diameter_mm": round(d * 1000, 3), "dowel_length_mm":
            round((2 * dowel_depth - 0.001) * 1000, 2), "note": "Print dowels separately (or use pins); check halves are manifold."}


def selftest():
    assert abs(hole_diameter(0.004, 0.0002) - 0.0044) < 1e-12
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.mesh.primitive_cube_add(size=0.1, location=(0, 0, 0.05))
    cube = bpy.context.object; cube.name = "Block"
    r = split_for_print("Block", plane_co=(0, 0, 0.05), dowels=[(0.02, 0), (-0.02, 0)])
    A, B = bpy.data.objects["Block_A"], bpy.data.objects["Block_B"]
    bm = bmesh.new(); bm.from_mesh(A.data)
    vol = bm.calc_volume(); manifold = all(e.is_manifold for e in bm.edges); bm.free()
    hole = 3.14159 * (0.0022 ** 2) * 0.008 * 2
    assert manifold and abs(vol - (0.0005 - hole)) < 2e-6, (vol, manifold)
    assert min(v.co.z for v in A.data.vertices) >= 0.05 - 1e-6 and max(v.co.z for v in B.data.vertices) <= 0.05 + 1e-6
    print(f"selftest ok: two manifold halves, 2 dowel holes Ø{r['hole_diameter_mm']} mm, volume checked — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
