# arka yüz denetimi: kameraya arkasını dönen (oyunda görünmez olacak) yüzler kırmızı. Kullanım: python3 tersgor.py ad...
import sys;sys.path.insert(0,'/root/fab')
import bpy,numpy as np,cv2,os,math,glob
from mathutils import Vector as V
def coz(p):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=p);sc=bpy.context.scene
    for m in bpy.data.materials:
        cift=not m.use_backface_culling;m.use_nodes=True;t=m.node_tree
        if 'cam' in m.name and len(m.name)<9: 
            m['yok']=1
        al=None
        for n in t.nodes:
            if n.type=='BSDF_PRINCIPLED' and n.inputs['Alpha'].links: al=n.inputs['Alpha'].links[0].from_socket
        o=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL');g=t.nodes.new('ShaderNodeNewGeometry');e1=t.nodes.new('ShaderNodeEmission');e2=t.nodes.new('ShaderNodeEmission');e1.inputs[0].default_value=(0,.5,0,1) if not cift else (0,0,.5,1);e2.inputs[0].default_value=(1,0,0,1) if not cift else (0,0,.5,1);mx=t.nodes.new('ShaderNodeMixShader');t.links.new(g.outputs['Backfacing'],mx.inputs[0]);t.links.new(e1.outputs[0],mx.inputs[1]);t.links.new(e2.outputs[0],mx.inputs[2]);s=mx.outputs[0]
        if m.get('yok') or al is not None:
            tr=t.nodes.new('ShaderNodeBsdfTransparent');m2=t.nodes.new('ShaderNodeMixShader');m2.inputs[0].default_value=0.
            if al is not None and not m.get('yok'): t.links.new(al,m2.inputs[0])
            t.links.new(tr.outputs[0],m2.inputs[1]);t.links.new(s,m2.inputs[2]);s=m2.outputs[0]
        t.links.new(s,o.inputs[0])
    ob=[o for o in sc.objects if o.type=='MESH'];C=np.array([list(o.matrix_world@V(c)) for o in ob for c in o.bound_box]);lo,hi=C.min(0),C.max(0);m=(lo+hi)/2;r=np.linalg.norm(hi-lo)/2
    sc.render.engine='CYCLES';sc.cycles.samples=1;sc.cycles.use_denoising=False;sc.view_settings.view_transform='Raw';sc.render.resolution_x=sc.render.resolution_y=420;sc.world=bpy.data.worlds.new('w');c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;c.lens=50;c.clip_end=2000;c.clip_start=.001;L=[]
    for az,el in((30,12),(210,12),(120,35),(300,-20)):
        a,e=math.radians(az),math.radians(el);d=V((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)));co.location=V(m)+d*r*2.9;co.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();f='/root/fab/tmp/_tg.png';sc.render.filepath=f;sc.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True);L.append(cv2.imread(f))
    i=np.hstack(L);k=(i[...,2]>200)&(i[...,1]<80);dol=(i.max(2)>60).sum();return i,k.sum()/max(1,dol)
R=[]
for a in sys.argv[1:]:
    p=(glob.glob(f'/root/fab/cikti/saha/{a}.glb')+glob.glob(f'/root/fab/cikti/yalikent/{a}.glb'))[0];i,o=coz(p);print('TERS',a,f'{o*100:.2f}%',flush=True)
    if o>.0015: cv2.putText(i,f'{a} {o*100:.2f}%',(6,18),0,.55,(255,255,255),1);R.append(i)
if R: cv2.imwrite('/root/fab/tmp/ters.jpg',np.vstack(R))
