import bpy, math
from pathlib import Path
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
orange=bpy.data.materials.new('Vibrant orange'); orange.diffuse_color=(1,.25,.055,1); orange.use_nodes=True; orange.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(1,.25,.055,1); orange.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.38
dark=bpy.data.materials.new('Dark plinth'); dark.diffuse_color=(.05,.13,.09,1); dark.use_nodes=True; dark.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.05,.13,.09,1)
verts=[]
for y in (-.08,.08):
    for i in range(10):
        a=math.pi/2+i*math.pi/5; r=.5 if i%2==0 else .23; verts.append((r*math.cos(a),y,.78+r*math.sin(a)))
faces=[tuple(range(9,-1,-1)),tuple(range(10,20))]
for i in range(10): j=(i+1)%10; faces.append((i,j,j+10,i+10))
mesh=bpy.data.meshes.new('Star'); mesh.from_pydata(verts,[],faces); mesh.update(); obj=bpy.data.objects.new('Star sculpture',mesh); bpy.context.collection.objects.link(obj); obj.data.materials.append(orange)
bevel=obj.modifiers.new('Soft edges','BEVEL'); bevel.width=.018; bevel.segments=3
bpy.context.view_layer.objects.active=obj; obj.select_set(True); bpy.ops.object.modifier_apply(modifier=bevel.name)
bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=.33,depth=.16,location=(0,0,.08)); bpy.context.object.name='Plinth'; bpy.context.object.data.materials.append(dark)
bpy.ops.export_scene.gltf(filepath=str(Path(__file__).resolve().parent/'assets'/'concept.glb'),export_format='GLB',export_yup=True)
