import bpy,sys,math
from mathutils import Quaternion,Vector
src,dst=sys.argv[sys.argv.index('--')+1:][:2]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=src)
arm=[o for o in bpy.data.objects if o.type=="ARMATURE"][0]
meshes=[o for o in bpy.data.objects if o.type=="MESH"]
for a in list(bpy.data.actions):
    if a.name.split("|")[-1]=="sit": bpy.data.actions.remove(a)
Rm=arm.matrix_world.to_quaternion()
rest={b.name:Rm@b.matrix_local.to_quaternion() for b in arm.data.bones}
for pb in arm.pose.bones: pb.rotation_mode="QUATERNION"
AX={"x":Vector((1,0,0)),"y":Vector((0,1,0)),"z":Vector((0,0,1))}
FRONT={s:["tripo::0_%s_Limb_%d"%(s,i) for i in range(4)] for s in("Left","Right")}
BACK={s:["tripo::1_%s_Limb_%d"%(s,i) for i in range(5)] for s in("Left","Right")}
SPINE=["tripo::Spine_%d"%i for i in range(5)]
TAIL=["bone_9","bone_10","bone_11","bone_12"]
HEAD=["bone_2"]
JAW="bone_35"
EARS=["bone_25","bone_26"]
ROOT="tripo::Root"
class Pose:
    def __init__(s): s.d={};s.loc=Vector()
    def rot(s,name,axis,deg):
        q=Quaternion(AX[axis],math.radians(deg))
        s.d[name]=q@s.d.get(name,Quaternion())
    def move(s,v): s.loc+=Vector(v)
def key(pose,frame):
    for pb in arm.pose.bones:
        d=pose.d.get(pb.name,Quaternion())
        r=rest[pb.name]
        pb.rotation_quaternion=r.inverted()@d@r
        pb.location=(r.inverted()@pose.loc) if pb.name==ROOT else Vector()
        pb.keyframe_insert("rotation_quaternion",frame=frame)
        pb.keyframe_insert("location",frame=frame)
def make(name,frames,fn,loop=True):
    act=bpy.data.actions.new(name); act.use_fake_user=True
    arm.animation_data_create().action=act
    n=frames+(1 if loop else 0)
    for i in range(n):
        t=i/frames
        p=Pose(); fn(p,t); key(p,i+1)
S=lambda t:math.sin(2*math.pi*t)
C=lambda t:math.cos(2*math.pi*t)
def smooth(x):
    x=max(0.0,min(1.0,x)); return x*x*(3-2*x)
def leg(p,chain,t,amp,lift,back):
    sw=amp*S(t); up=lift*max(0.0,-C(t))
    p.rot(chain[0],"x",sw)
    p.rot(chain[1],"x",up*(1.3 if not back else 1.0))
    p.rot(chain[3] if back else chain[2],"x",-(sw+up)*0.5)
def gait(p,t,amp,lift,bob,flex,back_offset,sway=3.0,drop=0.0,head=0.0):
    leg(p,FRONT["Left"],t,amp,lift,False); leg(p,FRONT["Right"],t+0.5,amp,lift,False)
    leg(p,BACK["Right"],t+back_offset,amp,lift,True); leg(p,BACK["Left"],t+back_offset+0.5,amp,lift,True)
    for i,b in enumerate(SPINE):
        p.rot(b,"x",flex*S(2*t+0.1*i)); p.rot(b,"z",sway*S(t+0.08*i))
    p.rot(HEAD[0],"x",-flex*1.5*S(2*t+0.4)+head)
    for i,b in enumerate(TAIL): p.rot(b,"z",14*S(t-0.1*i))
    p.move((0,0,bob*abs(S(t))*0+bob*C(2*t)-drop))
def idle(p,t):
    for i,b in enumerate(SPINE): p.rot(b,"x",1.2*S(t+0.05*i))
    p.rot(HEAD[0],"x",1.5*S(t+0.3)); p.rot(HEAD[0],"z",2*S(t*2))
    for i,b in enumerate(TAIL): p.rot(b,"z",8*S(t*2-0.15*i))
    p.move((0,0,0.004*S(t)))
def alert(p,t):
    idle(p,t)
def sit(p,t):
    p.move((0,0,-0.05))
    for s in("Left","Right"):
        h=BACK[s]; p.rot(h[0],"x",30); p.rot(h[1],"x",-45); p.rot(h[3],"x",20)
    p.rot(HEAD[0],"x",-8+1.5*S(t))
    for i,b in enumerate(TAIL): p.rot(b,"z",6*S(t-0.1*i))
def bark(p,t):
    beat=max(0.0,S(t*2+0.25))
    p.rot(SPINE[0],"x",-10*beat)
    p.rot(JAW,"x",-30*beat)
    for i,b in enumerate(TAIL): p.rot(b,"z",10*S(t*4-0.1*i))
    p.move((0,0,0.03*beat))
def death(p,t):
    k=smooth(t/0.7)
    p.rot(ROOT,"y",85*k); p.move((0,0,-0.38*k))
    for s in("Left","Right"):
        for c in (FRONT[s],BACK[s]):
            p.rot(c[0],"x",-25*k); p.rot(c[1],"x",15*k)
    p.rot(HEAD[0],"z",20*k); p.rot(HEAD[0],"x",15*k)
make("sit",40,sit)
for pb in arm.pose.bones:
    pb.rotation_quaternion=(1,0,0,0); pb.location=(0,0,0)
arm.animation_data.action=None
bpy.ops.object.select_all(action="DESELECT")
for o in [arm]+meshes: o.select_set(True)
bpy.context.view_layer.objects.active=arm
bpy.ops.export_scene.fbx(filepath=dst,use_selection=True,object_types={"MESH","ARMATURE"},add_leaf_bones=False,
    bake_anim=True,bake_anim_use_all_actions=True,bake_anim_use_nla_strips=False,bake_anim_simplify_factor=0.0,
    mesh_smooth_type="FACE",path_mode="STRIP",embed_textures=False)
print("P exported",[a.name for a in bpy.data.actions])
