import os
import re
import shutil
import subprocess
import sys
import uuid

REFS = "B:/Users/confo/ov-workspace/projects/lumb/refs/T-550"
ART = "Assets/Art/Player"
TOOLS = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = open(os.path.join(TOOLS, "unity_mat_template.yaml"), encoding="utf-8").read().replace("\r\n", "\n")
TEX_META = open(os.path.join(TOOLS, "unity_mats.py"), encoding="utf-8").read().split('TEX_META = """')[1].split('"""')[0]
MAT_META = "fileFormatVersion: 2\nguid: {guid}\nNativeFormatImporter:\n  externalObjects: {{}}\n  mainObjectFileID: 2100000\n  userData:\n"


def guid():
    return uuid.uuid4().hex


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def sub(text, key, value):
    return re.sub(r"(- %s: ).*" % key, lambda m: m.group(1) + value, text)


for sex, label in (("m", "Male"), ("f", "Female")):
    folder = "%s/%s" % (ART, label)
    subprocess.run(["git", "rm", "-r", "-q", "--ignore-unmatch", folder], check=True)
    os.makedirs(folder, exist_ok=True)
    shutil.copyfile("%s/%s/Player%s.fbx" % (REFS, sex, label), "%s/Player%s.fbx" % (ART, label))
    low = label.lower()
    g = {}
    for kind in ("albedo", "normal", "mask"):
        dst = "%s/%s_%s.png" % (folder, low, kind)
        shutil.copyfile("%s/%s/%s_%s.png" % (REFS, sex, low, kind), dst)
        g[kind] = guid()
        write(dst + ".meta", TEX_META.format(guid=g[kind], srgb=1 if kind == "albedo" else 0, ttype=1 if kind == "normal" else 0))
    name = "Player%s_Body" % label
    text = TEMPLATE.replace("@NAME@", name).replace("@BASE@", g["albedo"]).replace("@NORMAL@", g["normal"])
    text = re.sub(r"(- _MetallicGlossMap:\n        m_Texture: )\{[^}]*\}", lambda m: m.group(1) + "{fileID: 2800000, guid: %s, type: 3}" % g["mask"], text)
    text = text.replace("  - _NORMALMAP\n", "  - _METALLICSPECGLOSSMAP\n  - _NORMALMAP\n")
    text = sub(text, "_Cull", "2")
    text = sub(text, "_SmoothnessTextureChannel", "0")
    text = sub(text, "_Smoothness", "1")
    text = sub(text, "_GlossMapScale", "1")
    text = sub(text, "_Metallic", "1")
    mg = guid()
    write("%s/%s.mat" % (folder, name), text)
    write("%s/%s.mat.meta" % (folder, name), MAT_META.format(guid=mg))
    meta = "%s/Player%s.fbx.meta" % (ART, label)
    t = open(meta, encoding="utf-8").read().replace("\r\n", "\n")
    ext = "  externalObjects:\n  - first:\n      type: UnityEngine:Material\n      assembly: UnityEngine.CoreModule\n      name: %s\n    second: {fileID: 2100000, guid: %s, type: 2}\n" % (name, mg)
    t = re.sub(r"  externalObjects:.*?\n(?=  materials:)", lambda _: ext, t, count=1, flags=re.S)
    write(meta, t)
    print("OK", label)
