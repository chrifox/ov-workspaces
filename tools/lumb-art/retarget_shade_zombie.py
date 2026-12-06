import math,sys
import bpy
from mathutils import Matrix,Quaternion,Vector
tgt_path,src_path,dst=sys.argv[sys.argv.index("--")+1:][:3]
MX="mixamorig:"
MAP={"Hips":"pelvis","Spine":"spine_01","Spine1":"spine_02","Spine2":"spine_03","Neck":"neck_01","Head":"head"}
for s,g in(("Left","l"),("Right","r")):
    MAP.update({s+"Shoulder":"clavicle_"+g,s+"Arm":"upperarm_"+g,s+"ForeArm":"lowerarm_"+g,s+"Hand":"hand_"+g,
        s+"UpLeg":"thigh_"+g,s+"Leg":"calf_"+g,s+"Foot":"foot_"+g,s+"ToeBase":"ball_"+g})
    for f,n in(("Thumb","thumb"),("Index","index"),("Middle","middle"),("Ring","ring"),("Pinky","pinky")):
        for i in(1,2,3): MAP["%sHand%s%d"%(s,f,i)]=("%s_%02d_%s"%(n,i,g))
CLIPS={"shade_walk":"Zombie_Walk","shade_walk_2":"Zombie_Walk_2","shade_walk_3":"Zombie_Walk_3","shade_attack":"Zombie_Scratch",
       "shade_idle":"Zombie_Idle","shade_crouch":"Zombie_Idle_Crouch","shade_hit":"Hit_Chest","shade_death":"Death_A"}
def wq(obj,pb): return (obj.matrix_world@pb.matrix).to_quaternion()
def wrest(obj,bone): return (obj.matrix_world@bone.matrix_local).to_quaternion()
def depth(b): return 0 if b.parent is None else 1+depth(b.parent)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=tgt_path)
tgt=next(o for o in bpy.data.objects if o.type=="ARMATURE")
tmeshes=[o for o in bpy.data.objects if o.type=="MESH"]
for a in list(bpy.data.actions): bpy.data.actions.remove(a)
before=set(bpy.data.objects)
bpy.ops.import_scene.fbx(filepath=src_path)
src=next(o for o in bpy.data.objects if o.type=="ARMATURE" and o not in before)
for o in set(bpy.data.objects)-before:
    if o.type=="MESH": o.hide_viewport=True
for m in tmeshes: m.hide_viewport=True
def sname(n): return MAP.get(n[len(MX):]) if n.startswith(MX) else None
def fwd(arm,foot,ball):
    f=arm.data.bones[foot]; b=arm.data.bones[ball]
    d=arm.matrix_world.to_3x3()@(b.head_local-f.head_local); d.z=0; return d.normalized()
fs=fwd(src,"foot_l","ball_l"); ft=fwd(tgt,MX+"LeftFoot",MX+"LeftToeBase")
ang=math.atan2(fs.x*ft.y-fs.y*ft.x,fs.dot(ft))
qa=Quaternion((0,0,1),ang)
print("ALIGN deg",math.degrees(ang),flush=True)
tw=tgt.matrix_world.to_quaternion()
order=sorted(tgt.pose.bones,key=lambda pb:depth(pb.bone))
for pb in order: pb.rotation_mode="QUATERNION"
src_rest={b.name:wrest(src,b) for b in src.data.bones}
tgt_rest={pb.name:wrest(tgt,pb.bone) for pb in order}
hs=(src.matrix_world@src.data.bones["pelvis"].head_local).z
ht=(tgt.matrix_world@tgt.data.bones[MX+"Hips"].head_local).z
scale=ht/hs
loc_rest=src.matrix_world@src.data.bones["pelvis"].head_local
for clip,aname in CLIPS.items():
    act=[a for a in bpy.data.actions if a.name.endswith("|"+aname)][0]
    src.animation_data_create().action=act
    f0,f1=int(act.frame_range[0]),int(act.frame_range[1])
    out=bpy.data.actions.new(clip); out.use_fake_user=True
    tgt.animation_data_create().action=None
    rec=[]
    for f in range(f0,f1+1):
        bpy.context.scene.frame_set(f)
        delta={}
        for pb in order:
            s=sname(pb.name)
            if s is not None and s in src.pose.bones:
                qd=wq(src,src.pose.bones[s])@src_rest[s].inverted()
                qd=qa@qd@qa.inverted()
            else:
                qd=delta[pb.parent.name] if pb.parent else Quaternion()
            delta[pb.name]=qd
            want=tw.inverted()@(qd@tgt_rest[pb.name])
            if pb.parent:
                pm=pb.parent.matrix
                head=pm@(pb.parent.bone.matrix_local.inverted()@pb.bone.head_local)
            else:
                head=pb.bone.head_local.copy()
            if pb.name==MX+"Hips":
                moved=src.matrix_world@src.pose.bones["pelvis"].head-loc_rest
                moved.x=0.0
                moved.y=0.0
                head=pb.bone.head_local.copy()+tgt.matrix_world.inverted().to_3x3()@(qa@moved)*scale
            pb.matrix=Matrix.LocRotScale(head,want,None)
            bpy.context.view_layer.update()
            rec.append((f-f0+1,pb.name,pb.rotation_quaternion.copy(),pb.location.copy()))
    tgt.animation_data.action=out
    for fr,nm,q,loc in rec:
        p=tgt.pose.bones[nm]; p.rotation_quaternion=q; p.location=loc if nm==MX+"Hips" else Vector()
        p.keyframe_insert("rotation_quaternion",frame=fr)
        if nm==MX+"Hips": p.keyframe_insert("location",frame=fr)
    tgt.animation_data.action=None
    print("CLIP",clip,f1-f0+1,flush=True)
for a in list(bpy.data.actions):
    if a.name not in CLIPS: bpy.data.actions.remove(a)
for pb in tgt.pose.bones:
    pb.rotation_quaternion=(1,0,0,0); pb.location=(0,0,0)
for o in list(bpy.data.objects):
    if o not in [tgt]+tmeshes: bpy.data.objects.remove(o)
for m in tmeshes: m.hide_viewport=False
bpy.ops.object.select_all(action="DESELECT")
for o in [tgt]+tmeshes: o.select_set(True)
bpy.context.view_layer.objects.active=tgt
bpy.ops.export_scene.fbx(filepath=dst,use_selection=True,object_types={"MESH","ARMATURE"},add_leaf_bones=False,
    bake_anim=True,bake_anim_use_all_actions=True,bake_anim_use_nla_strips=False,bake_anim_simplify_factor=0.0,
    mesh_smooth_type="OFF",path_mode="STRIP",embed_textures=False)
print("OK")
