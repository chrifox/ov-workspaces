import json
import os
import re
import shutil
import sys
import uuid

MAT_TEMPLATE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "unity_mat_template.yaml"), encoding="utf-8").read()
TEX_META = """fileFormatVersion: 2
guid: {guid}
TextureImporter:
  serializedVersion: 13
  mipmaps:
    mipMapMode: 0
    enableMipMap: 1
    sRGBTexture: {srgb}
  textureFormat: 1
  maxTextureSize: 2048
  textureSettings:
    filterMode: 1
    aniso: 8
    wrapU: 0
    wrapV: 0
    wrapW: 0
  textureType: {ttype}
  textureShape: 1
  spriteMode: 0
  alphaUsage: 1
  userData:
"""
MAT_META = """fileFormatVersion: 2
guid: {guid}
NativeFormatImporter:
  externalObjects: {{}}
  mainObjectFileID: 2100000
  userData:
"""
FLAT_COLOR = "{r: 0.17, g: 0.12, b: 0.09, a: 1}"


def guid():
    return uuid.uuid4().hex


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def texture(src, dst_dir, prefix, kind):
    name = "%s_%s%s" % (prefix, kind, os.path.splitext(src)[1].lower())
    dst = os.path.join(dst_dir, name)
    shutil.copyfile(src, dst)
    g = guid()
    write(dst + ".meta", TEX_META.format(guid=g, srgb=0 if kind == "normal" else 1, ttype=1 if kind == "normal" else 0))
    return g


def material(name, base, normal, flat=False):
    text = MAT_TEMPLATE.replace("@NAME@", name)
    if flat:
        text = re.sub(r"(_BaseMap|_MainTex|_BumpMap):\n        m_Texture: \{[^}]*\}", r"\1:\n        m_Texture: {fileID: 0}", text)
        text = re.sub(r"- _BaseColor: \{[^}]*\}", "- _BaseColor: " + FLAT_COLOR, text)
        text = re.sub(r"- _Color: \{[^}]*\}", "- _Color: " + FLAT_COLOR, text)
        return text
    text = text.replace("@BASE@", base).replace("@NORMAL@", normal)
    return text


def externals(mats):
    lines = ["  externalObjects:"]
    for name, g in mats.items():
        lines += ["  - first:", "      type: UnityEngine:Material", "      assembly: UnityEngine.CoreModule", "      name: " + name,
                  "    second: {fileID: 2100000, guid: %s, type: 2}" % g]
    return "\n".join(lines) + "\n"


def main():
    mapjson, fbx, texdir, prefix = sys.argv[1:5]
    flats = sys.argv[5:]
    m = json.load(open(mapjson))
    os.makedirs(texdir, exist_ok=True)
    mats = {}
    for i, (name, imgs) in enumerate(sorted(m.items())):
        tag = "%s_%s" % (prefix, re.sub(r"[^A-Za-z0-9]+", "_", name))
        base = texture(imgs["base"], texdir, tag, "albedo")
        normal = texture(imgs["normal"], texdir, tag, "normal") if imgs.get("normal") else None
        text = material(tag, base, normal or "")
        if not normal:
            text = re.sub(r"(_BumpMap:\n        m_Texture: )\{[^}]*\}", r"\1{fileID: 0}", text)
        mg = guid()
        write(os.path.join(texdir, tag + ".mat"), text)
        write(os.path.join(texdir, tag + ".mat.meta"), MAT_META.format(guid=mg))
        mats[name] = mg
    for name in flats:
        tag = "%s_%s" % (prefix, name)
        mg = guid()
        write(os.path.join(texdir, tag + ".mat"), material(tag, "", "", flat=True))
        write(os.path.join(texdir, tag + ".mat.meta"), MAT_META.format(guid=mg))
        mats[name] = mg
    meta = fbx + ".meta"
    if os.path.exists(meta):
        t = open(meta, encoding="utf-8").read().replace("\r\n", "\n")
        t = re.sub(r"  externalObjects:.*?\n(?=  materials:)", lambda _: externals(mats), t, count=1, flags=re.S)
        write(meta, t)
    else:
        print("NO META", meta)
    print("DONE", len(mats))


main()
