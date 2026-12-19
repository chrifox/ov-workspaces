import bpy, sys, os, math
from mathutils import Vector, Matrix

fbx, out_dir, model, tag = sys.argv[sys.argv.index("--") + 1:][:4]
os.makedirs(out_dir, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=fbx)
arm = [o for o in bpy.data.objects if o.type == "ARMATURE"][0]
FINGERS = ["Index", "Middle", "Ring", "Pinky"]
CURL = math.radians(55)

scene = bpy.context.scene
scene.render.engine = "BLENDER_WORKBENCH"
scene.render.resolution_x = scene.render.resolution_y = 720
scene.display.shading.light = "STUDIO"
scene.display.shading.color_type = "SINGLE"
scene.display.shading.single_color = (0.8, 0.62, 0.52)
scene.display.shading.show_cavity = True
scene.render.film_transparent = False
world = bpy.data.worlds.new("w")
world.color = (0.18, 0.18, 0.2)
scene.world = world
cam_data = bpy.data.cameras.new("c")
cam_data.clip_start = 0.01
cam_data.clip_end = 5
cam_data.lens = 85
cam = bpy.data.objects.new("c", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam


def world_head(name):
    return arm.matrix_world @ arm.data.bones[name].head_local


def frame(side):
    hand = "mixamorig:%sHand" % side
    h = world_head(hand)
    mid = world_head(hand + "Middle1")
    idx = world_head(hand + "Index1")
    pnk = world_head(hand + "Pinky1")
    fwd = (mid - h).normalized()
    across = (pnk - idx)
    across = (across - fwd * across.dot(fwd)).normalized()
    normal = fwd.cross(across).normalized()
    centre = (h + world_head(hand + "Middle3")) / 2
    return centre, fwd, across, normal


def shoot(path, centre, fwd, normal):
    cam.location = centre + normal * 0.32
    direction = centre - cam.location
    cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    up = fwd
    q = direction.to_track_quat("-Z", "Y")
    m = q.to_matrix()
    ang = math.atan2(up.dot(m.col[0]), up.dot(m.col[1]))
    cam.rotation_euler = (q.to_matrix() @ Matrix.Rotation(-ang, 3, "Z")).to_euler()
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)


def curl(side, sign):
    centre, fwd, across, normal = frame(side)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="POSE")
    for finger in FINGERS:
        for i in (1, 2, 3):
            pb = arm.pose.bones["mixamorig:%sHand%s%d" % (side, finger, i)]
            head = arm.matrix_world.inverted() @ (arm.matrix_world @ pb.head)
            axis = (arm.matrix_world.inverted().to_3x3() @ across) * sign
            rot = Matrix.Translation(head) @ Matrix.Rotation(CURL, 4, axis) @ Matrix.Translation(-head)
            pb.matrix = rot @ pb.matrix
            bpy.context.view_layer.update()
    bpy.ops.object.mode_set(mode="OBJECT")


def reset():
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="POSE")
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    bpy.ops.object.mode_set(mode="OBJECT")
    bpy.context.view_layer.update()


for side in ("Left", "Right"):
    s = side.lower()
    for pose in ("rest", "fist"):
        reset()
        if pose == "fist":
            curl(side, 1 if side == "Left" else -1)
        centre, fwd, across, normal = frame(side)
        for view, n in (("back", normal), ("palm", -normal)):
            shoot(os.path.join(out_dir, "%s_%s_%s_%s_%s.png" % (model, s, pose, view, tag)), centre, fwd, n)
