import bpy,json,math
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parent.parent
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
d=json.loads((root/'mesh.json').read_text())
mesh=bpy.data.meshes.new('Plate mesh')
mesh.from_pydata([[v*0.1 for v in p] for p in d['vertices']],[],d['triangles'])
mesh.update()
obj=bpy.data.objects.new('Black PETG plate',mesh)
bpy.context.collection.objects.link(obj)
mat=bpy.data.materials.new('Black plastic')
mat.diffuse_color=(0.028,0.032,0.039,1)
mat.use_nodes=True
bs=mat.node_tree.nodes.get('Principled BSDF')
bs.inputs['Base Color'].default_value=(0.028,0.032,0.039,1)
bs.inputs['Roughness'].default_value=0.3
obj.data.materials.append(mat)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-0.025))
ground=bpy.context.object
gm=bpy.data.materials.new('Backdrop')
gm.diffuse_color=(0.72,0.74,0.77,1)
ground.data.materials.append(gm)
for name,location,energy,size in [
 ('Key',(-3,-5,9),1500,7),('Fill',(6,2,6),1000,5),('Rim',(-1,7,8),1800,5)]:
 light=bpy.data.lights.new(name,'AREA');light.energy=energy;light.shape='DISK';light.size=size
 ob=bpy.data.objects.new(name,light);bpy.context.collection.objects.link(ob);ob.location=location
 ob.rotation_euler=(Vector((0,1,0.2))-ob.location).to_track_quat('-Z','Y').to_euler()
camera_data=bpy.data.cameras.new('Camera')
camera=bpy.data.objects.new('Camera',camera_data)
bpy.context.collection.objects.link(camera)
camera.location=(2.8,-7.8,10.0)
camera.rotation_euler=(Vector((0,1,0.15))-camera.location).to_track_quat('-Z','Y').to_euler()
camera_data.type='ORTHO';camera_data.ortho_scale=10.4
scene=bpy.context.scene;scene.camera=camera
scene.render.engine='CYCLES';scene.cycles.samples=64
scene.cycles.use_denoising=False
scene.world.color=(0.4,0.4,0.4)
scene.render.resolution_x=1500;scene.render.resolution_y=650;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.render.filepath=str(root/'Preview.png')
bpy.ops.wm.save_as_mainfile(filepath=str(root/'preview.blend'))
bpy.ops.render.render(write_still=True)
