import sys, bpy

SRC = sys.argv[sys.argv.index("--") + 1]
OUT = sys.argv[sys.argv.index("--") + 2]
STEEL = {"Gold": "Steel", "LightGold": "LightSteel"}
COLORS = {"Steel": (0.301010, 0.321582, 0.351726, 1.0), "LightSteel": (0.369662, 0.392817, 0.431584, 1.0)}

bpy.ops.wm.open_mainfile(filepath=SRC)
for gold, steel in STEEL.items():
    gm = bpy.data.materials.get(gold)
    if gm is None:
        continue
    sm = bpy.data.materials.get(steel)
    if sm is None:
        gm.name = steel
        gm.diffuse_color = COLORS[steel]
        if gm.use_nodes:
            for n in gm.node_tree.nodes:
                if n.type == "BSDF_PRINCIPLED":
                    n.inputs["Base Color"].default_value = COLORS[steel]
        continue
    for ob in bpy.data.objects:
        for slot in ob.material_slots:
            if slot.material == gm:
                slot.material = sm
    bpy.data.materials.remove(gm)

print("MATERIALS", sorted(m.name for m in bpy.data.materials))
bpy.ops.export_scene.fbx(filepath=OUT, use_selection=False, object_types={"MESH"}, path_mode="AUTO")
print("EXPORTED", OUT)
