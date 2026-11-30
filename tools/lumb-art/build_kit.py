"""Exports every cave kit piece as its own FBX at the origin, ready for an asset inbox.

Usage: blender -b --python build_kit.py -- <out_dir>
Piece names are the FBX names: Kit_Wall_0, Kit_Ceiling_0, Kit_Stalactite_0..2, Kit_Stalagmite_0..2, Kit_Boulder_0..2, Kit_Column_0."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bpy
import common
from kit import rock, stalactite, stalagmite
from kit_cave import ceiling_panel, column, wall_panel
from ucommon import export_fbx

PIECES = (
    [("Kit_Wall_%d" % v, lambda v=v: wall_panel(v)) for v in range(2)]
    + [("Kit_Ceiling_0", lambda: ceiling_panel(0))]
    + [("Kit_Stalactite_%d" % v, lambda v=v: stalactite(v)) for v in range(3)]
    + [("Kit_Stalagmite_%d" % v, lambda v=v: stalagmite(v)) for v in range(3)]
    + [("Kit_Boulder_%d" % v, lambda v=v: rock(v)) for v in range(3)]
    + [("Kit_Column_0", lambda: column(0))]
)


def main():
    out = common.out_dir()
    common.clear_scene()
    for name, build in PIECES:
        obj = build().to_object(name)
        print("exported", export_fbx(out, name, [(obj, name)]), len(obj.data.polygons), "faces")
        bpy.data.objects.remove(obj)


main()
