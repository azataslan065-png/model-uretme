# gerçek kullanım: hareket GLB'sini karakter GLB'sine oynat
import sys;sys.path[:0]=['/root/fab']
from ur import *
R=[]
for kar,har,fr in(l.split(':') for l in sys.argv[1:]):
    yeni() if 'yeni' in globals() else None
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    k0='saha' if kar.startswith('saha') else 'yalikent';h0='saha' if har.startswith('h_') else 'yalikent'
    bpy.ops.import_scene.gltf(filepath=f'/root/fab/cikti/{k0}/{kar}.glb');A=next(o for o in bpy.data.objects if o.type=='ARMATURE');ob=[o for o in bpy.data.objects if o.type=='MESH' and o.parent==A]
    for o in [o for o in bpy.data.objects if o.type=='MESH' and o not in ob]: bpy.data.objects.remove(o)
    v=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'/root/fab/cikti/hareket/{h0}/{har}.glb');n=[o for o in bpy.data.objects if o not in v];B=next(o for o in n if o.type=='ARMATURE');act=B.animation_data.action or bpy.data.actions[-1]
    A.animation_data_create();A.animation_data.action=act
    try: A.animation_data.action_slot=act.slots[0]
    except Exception as e: print(e)
    for o in n: bpy.data.objects.remove(o)
    fs=[float(x) for x in fr.split(',')];dunya(1.);studyo();D=[];L=act.frame_range[1]
    for f in fs:
        bpy.context.scene.frame_set(int(round(f*L)));hb=A.pose.bones['Hips'];hb.location=hb.location*((A.matrix_world@hb.bone.head_local).z/.9857);bpy.context.view_layer.update();P=[A.matrix_world@b.head for b in A.pose.bones];c=np.array(P).mean(0);kamera((35,8),30,ob,hedef=(c[0],c[1],max(c[2],.55)),boy=1.02);y='/root/fab/tmp/g.jpg';ciz(y,380,380,10);i=cv2.imread(y);cv2.putText(i,f'{kar} {har}',(6,16),0,.42,(20,20,20),1);D.append(i)
    R.append(np.hstack(D))
cv2.imwrite('/root/fab/tmp/giy.jpg',np.vstack(R))
