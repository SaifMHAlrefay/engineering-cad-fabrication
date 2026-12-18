# CAD to visualisation

- Blender has **no native STEP import**. Routes: FreeCAD (open STEP → export glTF/OBJ with mesh
  settings), the CAD tool's own glTF/OBJ/FBX export, CAD Sketcher/STEP add-ons (check maintenance),
  or Unreal **Datasmith** (CAD formats with tessellation control, keeps hierarchy and metadata).
- Tessellation: chordal deviation 0.01–0.1 mm and angular deviation 5–15° are typical; tighten for
  close-ups on curved surfaces.
- Units: most CAD is mm; scale 0.001 into metres and apply.
- Keep part names and the assembly tree; merge only what never moves separately.
- Normals: CAD meshes often need Shade Auto Smooth / weighted normals; avoid custom-normal loss on edits.
- Materials: assign by part family (steel, aluminium, rubber, plastic) from the BOM.
