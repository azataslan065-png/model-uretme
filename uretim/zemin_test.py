import sys;sys.path[:0]=['/root/fab']
from ur import *
for kar,har in(('saha_hakem','h_hakem_kart'),('isci','kalp_masaji'),('doktor','bankta_otur'),('yasli_kadin','bankta_otur'),('turist','panik_kosu'),('itfaiyeci','panik_kosu'),('polis_kadin','teslim_ol')):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    k0='saha' if kar.startswith('saha') else 'yalikent';h0='saha' if har.startswith('h_') else 'yalikent'
    bpy.ops.import_scene.gltf(filepath=f'cikti/{k0}/{kar}.glb');A=next(o for o in bpy.data.objects if o.type=='ARMATURE');ob=[o for o in bpy.data.objects if o.type=='MESH' and o.parent==A]
    v=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'cikti/hareket/{h0}/{har}.glb');n=[o for o in bpy.data.objects if o not in v];B=next(o for o in n if o.type=='ARMATURE');act=B.animation_data.action
    hA=(A.matrix_world@A.data.bones['Hips'].head_local).z;hB=(B.matrix_world@B.data.bones['Hips'].head_local).z
    L=act.frame_range[1];bpy.context.scene.frame_set(int(L*.4));hz=(B.matrix_world@B.pose.bones['Hips'].head).z
    A.animation_data_create();A.animation_data.action=act;A.animation_data.action_slot=act.slots[0]
    r=[]
    for f in(0,.4,.8):
        bpy.context.scene.frame_set(int(L*f));hb=A.pose.bones['Hips'];hb.location=hb.location*(hA/hB);d=bpy.context.evaluated_depsgraph_get();d.update();m=9
        for o in ob:
            e=o.evaluated_get(d);me=e.to_mesh();m=min(m,min((o.matrix_world@x.co).z for x in me.vertices));e.to_mesh_clear()
        r.append(round(m*100,1))
    print('ZEMIN',kar,har,'kalça',round(hA,3),round(hB,3),'manken kalça .4te',round(hz,3),'en alt cm',r)
