# Blender yardımcıları: sahne, malzeme, çizim, ölçü, dışa aktarma
import bpy,bmesh,math,numpy as np,os,sys,json
from mathutils import Vector as Vc,Matrix as Mt,Euler
HDR=os.environ.get('HDR','/root/fab/gok.hdr')
def temiz():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.render.threads_mode='AUTO';return s
def ag(ad,V,F,uv=None,fuv=None,mat=None,yum=True):
    """V: n×3 (y yukarı, metre) → Blender (z yukarı, ön -Y)"""
    V=np.asarray(V,float);m=bpy.data.meshes.new(ad);m.from_pydata(np.stack([V[:,0],-V[:,2],V[:,1]],1).tolist(),[],[list(map(int,f)) for f in F]);
    if uv is not None:
        l=m.uv_layers.new(name='UVMap');k=np.concatenate([np.asarray(f) for f in fuv]);l.data.foreach_set('uv',np.asarray(uv)[k].astype(np.float32).ravel())
    m.validate(clean_customdata=False);m.update();o=bpy.data.objects.new(ad,m);bpy.context.collection.objects.link(o)
    if yum: m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    if mat: m.materials.append(mat)
    return o
def res(p,renk=True):
    i=bpy.data.images.load(p,check_existing=True);i.colorspace_settings.name='sRGB' if renk else 'Non-Color';return i
def dokulu(ad,renk=None,norm=None,rough=.6,rmap=None,metal=0,alfa=False,cift=False,carp=None,ng=1.,sheen=0,coat=0,spec=.5):
    m=bpy.data.materials.new(ad);m.use_nodes=True;t=m.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Specular IOR Level'].default_value=spec
    if isinstance(renk,str):
        n=t.nodes.new('ShaderNodeTexImage');n.image=res(renk)
        if carp is not None:
            x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;t.links.new(n.outputs[0],x.inputs[6]);x.inputs[7].default_value=(*carp,1);t.links.new(x.outputs[2],b.inputs['Base Color'])
        else: t.links.new(n.outputs[0],b.inputs['Base Color'])
        if alfa:
            e=t.nodes.new('ShaderNodeMath');e.operation='GREATER_THAN' if alfa=='kes' else 'MULTIPLY';e.inputs[1].default_value=.42 if alfa=='kes' else 1
            t.links.new(n.outputs[1],e.inputs[0]);t.links.new(e.outputs[0],b.inputs['Alpha']) if alfa=='kes' else t.links.new(n.outputs[1],b.inputs['Alpha'])
    elif renk is not None: b.inputs['Base Color'].default_value=(*renk,1)
    if norm:
        n=t.nodes.new('ShaderNodeTexImage');n.image=res(norm,False);q=t.nodes.new('ShaderNodeNormalMap');q.inputs[0].default_value=ng;t.links.new(n.outputs[0],q.inputs[1]);t.links.new(q.outputs[0],b.inputs['Normal'])
    if rmap:
        n=t.nodes.new('ShaderNodeTexImage');n.image=res(rmap,False);s=t.nodes.new('ShaderNodeSeparateColor');t.links.new(n.outputs[0],s.inputs[0]);t.links.new(s.outputs[1],b.inputs['Roughness'])
        if metal=='map': t.links.new(s.outputs[2],b.inputs['Metallic'])
    m.use_backface_culling=not cift;return m
def ucgen(obs=None):
    n=0;d=bpy.context.evaluated_depsgraph_get()
    for o in (obs or bpy.context.scene.objects):
        if o.type=='MESH':
            e=o.evaluated_get(d);m=e.to_mesh();m.calc_loop_triangles();n+=len(m.loop_triangles);e.to_mesh_clear()
    return n
def kutu(obs=None):
    d=bpy.context.evaluated_depsgraph_get();L=[]
    for o in (obs or bpy.context.scene.objects):
        if o.type=='MESH' and not o.get('stüdyo'):
            e=o.evaluated_get(d);m=e.to_mesh();a=np.empty(len(m.vertices)*3);m.vertices.foreach_get('co',a);a=a.reshape(-1,3)
            if len(a): M=np.array(o.matrix_world);a=a@M[:3,:3].T+M[:3,3];L+=[a.min(0),a.max(0)]
            e.to_mesh_clear()
    L=np.array(L);return L.min(0),L.max(0)
def dunya(guc=1.,don=0):
    s=bpy.context.scene;w=bpy.data.worlds.new('d');s.world=w;w.use_nodes=True;t=w.node_tree
    bg=next((n for n in t.nodes if n.type=='BACKGROUND'),None) or t.nodes.new('ShaderNodeBackground')
    if not any(n.type=='OUTPUT_WORLD' for n in t.nodes):
        o=t.nodes.new('ShaderNodeOutputWorld');t.links.new(bg.outputs[0],o.inputs[0])
    e=t.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(HDR,check_existing=True);mp=t.nodes.new('ShaderNodeMapping');mp.inputs[2].default_value[2]=don;tc=t.nodes.new('ShaderNodeTexCoord');t.links.new(tc.outputs[0],mp.inputs[0]);t.links.new(mp.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=guc
def studyo(gri=.17):
    m=dokulu('zemin_s',(gri,gri,gri*1.02),rough=.8);bpy.ops.mesh.primitive_plane_add(size=400);o=bpy.context.object;o['stüdyo']=1;o.data.materials.append(m);return o
def kamera(yon=(35,12),fov=30,obs=None,oran=1.,pay=1.1,hedef=None,boy=None):
    a,b=kutu(obs);c=Vc((a+b)/2) if hedef is None else Vc(hedef);r=(np.linalg.norm(b-a)/2 if boy is None else boy)*pay
    k=bpy.data.cameras.new('k');o=bpy.data.objects.new('k',k);bpy.context.collection.objects.link(o);k.angle=math.radians(fov);k.clip_end=2000;k.clip_start=.01
    y,p=map(math.radians,yon);d=Vc((math.sin(y)*math.cos(p),-math.cos(y)*math.cos(p),math.sin(p)));u=r/math.sin(math.radians(fov)/2)/min(1,oran);o.location=c+d*u;o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();bpy.context.scene.camera=o;return o
def ciz(yol,en=640,boy=640,orn=24,seffaf=False):
    s=bpy.context.scene;s.render.resolution_x=en;s.render.resolution_y=boy;s.render.resolution_percentage=100;s.cycles.samples=orn;s.cycles.use_denoising=True
    try: s.cycles.denoiser='OPENIMAGEDENOISE'
    except Exception: pass
    s.cycles.max_bounces=5;s.cycles.transparent_max_bounces=12;s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception: pass
    s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=93;s.render.filepath=yol;bpy.ops.render.render(write_still=True)
def glb(yol,obs=None,anim=False,jpg=True):
    bpy.ops.object.select_all(action='DESELECT')
    for o in (obs or bpy.context.scene.objects):
        if not o.get('stüdyo') and o.type in('MESH','ARMATURE','EMPTY'): o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=yol,export_format='GLB',use_selection=True,export_apply=not any(o.type=='ARMATURE' for o in bpy.context.selected_objects),export_yup=True,export_animations=anim,export_image_format='JPEG' if jpg else 'AUTO',export_jpeg_quality=90,export_tangents=False,export_skins=True,export_morph=False,export_cameras=False,export_lights=False)
