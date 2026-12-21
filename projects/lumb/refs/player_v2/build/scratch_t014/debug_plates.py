import json
import os
import sys

import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, args[0])
from unity_tools.blender_lib import character_head as H, character_head_proof as P, character_head_shell as S

out = args[2]
with open(args[1], encoding="utf-8") as f:
    cfg = json.load(f)
head = H.head_object(cfg)
shell = S.shell_objects()[0]


def shot(name, blink):
    P.clear_scene_extras()
    frame = P.head_frame(cfg)
    P.pose(cfg, blink)
    P.render_settings(cfg)
    P.camera(cfg, frame["centre"], frame["eyes"] + Vector((0.0, -cfg["eyes"]["radius"] * cfg["eyes"]["fill"], 0.0)), 0.0, 2.0)
    P.lights("studio", frame["centre"], frame["size"])
    bpy.context.view_layer.update()
    P.crop_to_eyes(cfg, frame)
    bpy.context.scene.render.filepath = os.path.join(out, name + ".png")
    bpy.ops.render.render(write_still=True)


def flat(name, rgb):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    e = t.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*rgb, 1.0)
    e.inputs["Strength"].default_value = 0.3
    t.links.new(e.outputs[0], t.nodes.new("ShaderNodeOutputMaterial").inputs["Surface"])
    return m


closed = P.FINAL_SHOTS["eyes_closed"]
saved = P.skin_roughness(cfg)
P.show_tint(cfg, True)
shot("debug_softening_on", closed)
P.show_tint(cfg, False)
soften = cfg["tint"]["overhang_soften"]
cfg["tint"]["overhang_soften"] = 0.0
P.show_tint(cfg, True)
shot("debug_softening_off", closed)
P.show_tint(cfg, False)
cfg["tint"]["overhang_soften"] = soften
P.show_tint(cfg, True)

skin = head.data.color_attributes[cfg["tint"]["skin_attribute"]].data
alpha = [d.color[3] for d in skin]
plate = [p for p in head.data.polygons if any(alpha[i] > 0.0 for i in p.vertices)]
members = {i for p in plate for i in p.vertices if alpha[i] > 0.0}
names = {g.index: g.name for g in head.vertex_groups}
count = {}
for i in members:
    for g in head.data.vertices[i].groups:
        if names[g.group].startswith("Lid_"):
            count[names[g.group]] = count.get(names[g.group], 0) + 1
print("PLATE mesh %s: %d faces, %d of %d vertices with alpha > 0, lid groups %s" % (head.name, len(plate), len(members), len(alpha), count))
print("PLATE alpha min %.4f max %.4f" % (min(alpha[i] for i in members), max(alpha[i] for i in members)))

head.data.materials.append(flat("DebugHeadPlate", (0.0, 1.0, 0.0)))
slot = len(head.data.materials) - 1
for p in plate:
    p.material_index = slot
shell.data.materials.append(flat("DebugShell", (1.0, 0.0, 0.0)))
for i, p in enumerate(shell.data.polygons):
    p.material_index = 1
shot("debug_green_head_red_shell", closed)
