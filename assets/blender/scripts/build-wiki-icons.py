"""make wiki icons from the client models."""
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paintkit as kit

assets = Path(__file__).resolve().parents[2]
rootPath = assets.parent
source = rootPath / 'frontend/public/models/toy'


def toonMaterials(objects, light):
    materials = {mat for obj in objects for mat in obj.data.materials if mat}
    for mat in materials:
        nodes = mat.node_tree.nodes
        principled = next((node for node in nodes if node.type == 'BSDF_PRINCIPLED'), None)
        if not principled:
            continue
        colour = tuple(principled.inputs['Base Color'].default_value)
        nodes.clear()
        out = nodes.new('ShaderNodeOutputMaterial')
        normal = nodes.new('ShaderNodeNewGeometry')
        dot = nodes.new('ShaderNodeVectorMath')
        dot.operation = 'DOT_PRODUCT'
        dot.inputs[1].default_value = light
        ramp = nodes.new('ShaderNodeValToRGB')
        ramp.color_ramp.interpolation = 'CONSTANT'
        ramp.color_ramp.elements[0].position = 0
        ramp.color_ramp.elements[0].color = tuple(v * .58 for v in colour[:3]) + (1,)
        ramp.color_ramp.elements[1].position = .22
        ramp.color_ramp.elements[1].color = tuple(v * .82 for v in colour[:3]) + (1,)
        top = ramp.color_ramp.elements.new(.65)
        top.color = colour
        emission = nodes.new('ShaderNodeEmission')
        links = mat.node_tree.links
        links.new(normal.outputs['Normal'], dot.inputs[0])
        links.new(dot.outputs['Value'], ramp.inputs[0])
        links.new(ramp.outputs['Color'], emission.inputs['Color'])
        links.new(emission.outputs[0], out.inputs['Surface'])


def outline(objects, size):
    mat = bpy.data.materials.new('icon-outline')
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    geometry = nodes.new('ShaderNodeNewGeometry')
    emission = nodes.new('ShaderNodeEmission')
    emission.inputs[0].default_value = (.018, .030, .025, 1)
    clear = nodes.new('ShaderNodeBsdfTransparent')
    mix = nodes.new('ShaderNodeMixShader')
    out = nodes.new('ShaderNodeOutputMaterial')
    links.new(geometry.outputs['Backfacing'], mix.inputs[0])
    links.new(emission.outputs[0], mix.inputs[1])
    links.new(clear.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], out.inputs[0])
    for obj in objects:
        hull = obj.copy()
        hull.data = obj.data.copy()
        bpy.context.collection.objects.link(hull)
        hull.data.materials.clear()
        hull.data.materials.append(mat)
        transform = obj.matrix_world.to_3x3()
        inverse = transform.inverted()
        normals = inverse.transposed()
        for vertex in hull.data.vertices:
            normal = (normals @ vertex.normal).normalized()
            vertex.co += inverse @ (normal * size * .0015)
        for face in hull.data.polygons:
            face.material_index = 0
            face.flip()
        hull.data.update()


def build(path, category):
    kit.reset()
    bpy.ops.import_scene.gltf(filepath=str(path))
    objects = [obj for obj in bpy.context.scene.objects if obj.type == 'MESH']
    bpy.context.view_layer.update()
    points = [obj.matrix_world @ Vector(corner) for obj in objects for corner in obj.bound_box]
    center = Vector([(min(p[i] for p in points) + max(p[i] for p in points)) / 2 for i in range(3)])
    az, el = math.radians(55), math.radians(30)
    direction = Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el)))
    right = (-direction).cross(Vector((0, 0, 1))).normalized()
    up = right.cross(-direction)
    width = max(p.dot(right) for p in points) - min(p.dot(right) for p in points)
    height = max(p.dot(up) for p in points) - min(p.dot(up) for p in points)
    size = max(width, height) * 1.22
    center += right * ((max(p.dot(right) for p in points) + min(p.dot(right) for p in points)) / 2 - center.dot(right))
    center += up * ((max(p.dot(up) for p in points) + min(p.dot(up) for p in points)) / 2 - center.dot(up))
    toonMaterials(objects, (-right * .55 + up * .7 + direction * .45).normalized())
    outline(objects, size)
    camera = bpy.data.objects.new('icon-view', bpy.data.cameras.new('icon-view'))
    bpy.context.collection.objects.link(camera)
    camera.location = center + direction * size * 3
    camera.rotation_euler = (-direction).to_track_quat('-Z', 'Y').to_euler()
    camera.data.type, camera.data.ortho_scale = 'ORTHO', size
    camera.data.clip_end = size * 10
    scene = bpy.context.scene
    scene.camera = camera
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 32
    scene.render.resolution_x = scene.render.resolution_y = 512
    scene.render.resolution_percentage = 100
    scene.render.film_transparent = True
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.view_settings.view_transform = 'Standard'
    scene.view_settings.look = 'None'
    scene.view_settings.exposure = 0
    scene.view_settings.gamma = 1
    target = assets / 'icons/toy' / category
    target.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(target / (path.stem + '.png'))
    bpy.ops.render.render(write_still=True)
    print('wiki icon: ' + path.stem)


ships = sorted(source.glob('ship-*.glb'))
assert len(ships) == 20, len(ships)
stations = [source / ('station-' + name + '.glb') for name in (
    'market', 'mine', 'lab', 'relay', 'ship-yard', 'gas-skimmer', 'dry-dock', 'gas-station', 'icarus')]
weapons = [source / 'modules' / (name + '.glb') for name in ('cannon', 'missile-pod', 'beam-emitter')]
for path in ships + stations + weapons:
    assert path.is_file(), path
for category, paths in (('ships', ships), ('stations', stations), ('modules', weapons)):
    for path in paths:
        build(path, category)
