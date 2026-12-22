import bpy,sys,mathutils
def rep(f,t=None):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if f.endswith(('glb','gltf')):bpy.ops.import_scene.gltf(filepath=f)
    elif f.endswith('fbx'):bpy.ops.import_scene.fbx(filepath=f)
    elif f.endswith('usdz'):bpy.ops.wm.usd_import(filepath=f)
    elif f.endswith('stl'):bpy.ops.wm_stl.stl_import(filepath=f)
    o=bpy.data.objects;ms=[x for x in o if x.type=='MESH'];ar=[x for x in o if x.type=='ARMATURE']
    mn=[1e9]*3;mx=[-1e9]*3;dg=bpy.context.evaluated_depsgraph_get()
    for m in ms:
        for c in m.bound_box:
            w=m.matrix_world@mathutils.Vector(c)
            for k in range(3):mn[k]=min(mn[k],w[k]);mx[k]=max(mx[k],w[k])
    print(f.split('.')[-1],'mesh',len(ms),'ucgen',sum(len(m.data.polygons) for m in ms),'kemik',[len(a.data.bones) for a in ar],'anim',len(bpy.data.actions),'doku',[(i.name[:22],i.size[0],i.has_data or i.packed_file is not None) for i in bpy.data.images if i.size[0]][:9],'boyut',[round(b-a,3) for a,b in zip(mn,mx)],'agirlik',[len(m.vertex_groups) for m in ms][:3])
    return ms,ar
def joints(ar,act,fr):
    a=ar[0];a.animation_data_create();ac=[x for x in bpy.data.actions if act in x.name][0];a.animation_data.action=ac
    try:
        if ac.slots:a.animation_data.action_slot=ac.slots[0]
    except Exception as e:print(e)
    s,e=ac.frame_range;bpy.context.scene.frame_set(int(s+(e-s)*fr));bpy.context.view_layer.update()
    return {n:tuple(round(v,3) for v in (a.matrix_world@a.pose.bones[n].head)) for n in('head','hand_l','hand_r','foot_l','foot_r','pelvis')},(ac.name,s,e)
D='/root/app/out/ex/'
for f in('m_glb.glb','m_fbx.fbx'):
    ms,ar=rep(D+f);print([x.name for x in bpy.data.actions][:30]);print(joints(ar,'Walk',.3))
rep(D+'m_usdz.usdz');ms,_=rep(D+'m_stl.stl')
