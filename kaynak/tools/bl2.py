import bpy,bmesh,math,mathutils
D='/root/app/out/ex/'
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.wm.stl_import(filepath=D+'m_stl.stl');m=bpy.context.selected_objects[0];b=bmesh.new();b.from_mesh(m.data);bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5)
print('STL ucgen',len(b.faces),'acik kenar',sum(1 for e in b.edges if len(e.link_faces)==1),'manifold olmayan',sum(1 for e in b.edges if len(e.link_faces)>2),'hacim',round(b.calc_volume(signed=True)),'mm3 boyut',[round(x) for x in m.dimensions])
def cam(o,t,l=50):
    c=bpy.data.cameras.new('c');c.lens=l;x=bpy.data.objects.new('c',c);bpy.context.scene.collection.objects.link(x);x.location=o;x.rotation_euler=(mathutils.Vector(t)-mathutils.Vector(o)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.camera=x
def ren(f,k=1):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=20;s.cycles.use_denoising=False;s.render.resolution_x=360;s.render.resolution_y=560
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.38,.42,1)
    l=bpy.data.lights.new('l','SUN');l.energy=3;q=bpy.data.objects.new('l',l);q.rotation_euler=(.8,.3,.5);s.collection.objects.link(q);s.render.filepath=f;bpy.ops.render.render(write_still=True)
cam((250,-420,120),(0,0,75));ren('/root/app/out/b1.png')
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.fbx(filepath=D+'m_fbx.fbx');a=[x for x in bpy.data.objects if x.type=='ARMATURE'][0];ac=[x for x in bpy.data.actions if '|Walk|' in x.name][0];a.animation_data.action=ac;a.animation_data.action_slot=ac.slots[0];bpy.context.scene.frame_set(12);a.hide_render=True
cam((2.2,-4,1.4),(0,0,.9));ren('/root/app/out/b2.png')
