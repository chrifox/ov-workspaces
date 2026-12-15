"""Copy a built character (Body + Head) into the Unity project IN PLACE so FBX/texture .meta files (GUIDs, humanoid settings, isReadable, material mapping) survive.
Creates the head material + texture metas (cloned from the body ones with fresh GUIDs) and the FBX externalObjects entry once.
Usage: python install_to_unity.py <male|female>"""
import sys, re, shutil, uuid, os
sex = sys.argv[1]; label = "Male" if sex == "male" else "Female"
B = "B:/Users/confo/ov-workspace/projects/lumb/refs/player_v2/build/" + sex
U = "B:/Users/confo/repos/lumb/Assets/Art/Player"; D = f"{U}/{label}"
rd = lambda p: open(p, encoding="utf-8", newline="").read()
wr = lambda p, t: open(p, "w", encoding="utf-8", newline="").write(t)
shutil.copyfile(f"{B}/Player{label}.fbx", f"{U}/Player{label}.fbx")
for k in ("albedo", "normal", "mask"):
    shutil.copyfile(f"{B}/{sex}_{k}.png", f"{D}/{sex}_{k}.png")
    shutil.copyfile(f"{B}/{sex}_head_{k}.png", f"{D}/{sex}_head_{k}.png")
guid = lambda p: re.search(r"guid: (\w+)", rd(p)).group(1)
newg = {}
for k in ("albedo", "normal", "mask"):
    mb = f"{D}/{sex}_{k}.png.meta"; mh = f"{D}/{sex}_head_{k}.png.meta"
    if k != "mask": wr(mb, re.sub(r"(maxTextureSize: )2048", r"\g<1>4096", rd(mb)))
    if not os.path.exists(mh):
        newg[k] = uuid.uuid4().hex; wr(mh, rd(mb).replace(guid(mb), newg[k]))
    else: newg[k] = guid(mh)
mat_b = f"{D}/Player{label}_Body.mat"; mat_h = f"{D}/Player{label}_Head.mat"; meta_h = mat_h + ".meta"
if not os.path.exists(meta_h):
    gh = uuid.uuid4().hex; wr(meta_h, rd(mat_b + ".meta").replace(guid(mat_b + ".meta"), gh))
else: gh = guid(meta_h)
t = rd(mat_b).replace(f"Player{label}_Body", f"Player{label}_Head")
for k in ("albedo", "normal", "mask"): t = t.replace(guid(f"{D}/{sex}_{k}.png.meta"), newg[k])
wr(mat_h, t)
fm = f"{U}/Player{label}.fbx.meta"; t = rd(fm)
if f"Player{label}_Head" not in t:
    nl = "\r\n" if "\r\n" in t else "\n"
    entry = nl.join(["  - first:", "      type: UnityEngine:Material", "      assembly: UnityEngine.CoreModule", f"      name: Player{label}_Head", f"    second: {{fileID: 2100000, guid: {gh}, type: 2}}"]) + nl
    t = t.replace("  materials:" + nl, entry + "  materials:" + nl, 1); wr(fm, t)
print("installed", label, "head mat guid", gh)
