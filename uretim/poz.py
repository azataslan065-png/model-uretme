# Dinlenme duruşundaki iskeletli kişiyi sabit poza sok, modifikatörü uygula
from kisi import *
from scipy.spatial.transform import Rotation as Ro
bA=lambda v:np.array([v[0],-v[2],v[1]],float)     # mh → blender
class Poz:
    def __init__(s,k): s.k=k;s.arm=next(o for o in bpy.data.objects if o.type=='ARMATURE');s.g=lambda:bpy.context.view_layer.update()
    def pb(s,a): return s.arm.pose.bones[a]
    def bas(s,a): return np.array(s.arm.matrix_world@s.pb(a).head)
    def don(s,a,R):
        """dünya ekseninde dönme (3×3), kemik başı etrafında"""
        p=s.pb(a);h=Vc(s.bas(a));M=Mt.Translation(h)@Mt([list(r) for r in R]).to_4x4()@Mt.Translation(-h);p.matrix=s.arm.matrix_world.inverted()@M@s.arm.matrix_world@p.matrix;s.g()
    def e(s,a,x=0,y=0,z=0): s.don(a,Ro.from_euler('xyz',(x,y,z),degrees=True).as_matrix())
    def yon(s,a,c,d,burk=0):
        """a kemiğini (çocuğu c'ye doğru) d yönüne çevir"""
        u=s.bas(c)-s.bas(a);u/=np.linalg.norm(u);d=np.array(d,float);d/=np.linalg.norm(d);w=np.cross(u,d);n=np.linalg.norm(w);R=Ro.from_rotvec(w/n*math.atan2(n,u@d)) if n>1e-7 else Ro.identity();s.don(a,(Ro.from_rotvec(d*math.radians(burk))*R).as_matrix())
    def ik(s,a,b,c,hed,kutup):
        A,B,C=s.bas(a),s.bas(b),s.bas(c);l1,l2=np.linalg.norm(B-A),np.linalg.norm(C-B);d=np.array(hed)-A;l=min(np.linalg.norm(d),(l1+l2)*.998);d/=np.linalg.norm(d);k=np.array(kutup,float);k-=d*(k@d);k/=np.linalg.norm(k);t=math.acos(np.clip((l1*l1+l*l-l2*l2)/(2*l1*l),-1,1));s.yon(a,b,d*math.cos(t)+k*math.sin(t));s.yon(b,c,np.array(hed)-s.bas(b))
    def parmak(s,t,x,bas=(20,12,8),yay=0):
        """eli yumruk yap: parmak eklemlerini avuç içine x derece bük"""
        el=s.bas(t+'Hand');m=s.bas(t+'HandMiddle1');i=s.bas(t+'HandIndex1');p=s.bas(t+'HandPinky1');ek=(i-p)/np.linalg.norm(i-p);ek=ek*(1 if t=='Left' else -1)
        for f in('Index','Middle','Ring','Pinky'):
            for j in(1,2,3): 
                e_=f'{t}Hand{f}{j}'
                if e_ in s.arm.pose.bones: s.don(e_,Ro.from_rotvec(ek*math.radians(-x*(1 if j<3 else .7)*(1. if isinstance(x,(int,float)) else 1))).as_matrix())
    def nokta(s,a,p):
        """dinlenmedeki dünya noktası p, a kemiğiyle nereye gitti"""
        r=s.arm.matrix_world@s.arm.data.bones[a].matrix_local;return np.array((s.arm.matrix_world@s.pb(a).matrix)@r.inverted()@Vc(p))
    def uygula(s,ob):
        for o in ob: sec(o);bpy.context.view_layer.objects.active=o;[bpy.ops.object.modifier_apply(modifier=m.name) for m in list(o.modifiers)];o.parent=None
        bpy.data.objects.remove(s.arm)
