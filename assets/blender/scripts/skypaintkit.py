"""project approved sky frames onto smooth spheres."""
import json
import math
from pathlib import Path

import bpy
from mathutils import Vector
import paintkit as kit

assets = Path(__file__).resolve().parents[2]
folder = assets / 'blender/toy/sky-paint'


def frameMaterial(name):
    image = bpy.data.images.load(str(folder / 'textures' / (name + '.png')), check_existing=False)
    image.pack()
    mat = bpy.data.materials.new('toy-frame')
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    nodes.clear()
    tex = nodes.new('ShaderNodeTexImage')
    tex.image, tex.interpolation, tex.extension = image, 'Linear', 'CLIP'
    clear = nodes.new('ShaderNodeBsdfTransparent')
    mix = nodes.new('ShaderNodeMixShader')
    output = nodes.new('ShaderNodeOutputMaterial')
    links = mat.node_tree.links
    links.new(tex.outputs['Alpha'], mix.inputs[0])
    links.new(clear.outputs[0], mix.inputs[1])
    links.new(tex.outputs['Color'], mix.inputs[2])
    links.new(mix.outputs[0], output.inputs['Surface'])
    if hasattr(mat, 'surface_render_method'):
        mat.surface_render_method = 'DITHERED'
    elif hasattr(mat, 'blend_method'):
        mat.blend_method = 'BLEND'
    mat.use_backface_culling = False
    return mat


def projectedMesh(name, vertices, faces, root, mat, disc):
    data = bpy.data.meshes.new(name)
    data.from_pydata(vertices, [], faces)
    data.update()
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.parent = root
    data.materials.append(mat)
    uv = data.uv_layers.new(name='frame-projection')
    cx, cy, radius = disc
    for poly in data.polygons:
        poly.use_smooth = name == 'body'
        for index in poly.loop_indices:
            point = data.vertices[data.loops[index].vertex_index].co
            uv.data[index].uv = ((cx + point.x * 2 * radius) / 1024,
                1 - (cy - point.z * 2 * radius) / 1024)
    return obj


def sphere(root, mat, disc):
    segments, rows = 64, 16
    vertices = [(0, 0, .5)]
    for row in range(1, rows):
        angle = math.pi * row / rows
        for i in range(segments):
            az = math.tau * i / segments
            vertices.append((.5 * math.sin(angle) * math.cos(az),
                .5 * math.sin(angle) * math.sin(az), .5 * math.cos(angle)))
    bottom = len(vertices)
    vertices.append((0, 0, -.5))
    faces = [(0, 1 + i, 1 + (i + 1) % segments) for i in range(segments)]
    for row in range(rows - 2):
        for i in range(segments):
            a, b = 1 + row * segments + i, 1 + row * segments + (i + 1) % segments
            faces.append((a, a + segments, b + segments, b))
    for i in range(segments):
        a, b = 1 + (rows - 2) * segments + i, 1 + (rows - 2) * segments + (i + 1) % segments
        faces.append((a, bottom, b))
    return projectedMesh('body', vertices, faces, root, mat, disc)


def outerCard(root, mat, disc):
    # the card follows the sphere outline and extends to the image edge.
    cx, cy, radius = disc
    vertices, faces = [], []
    for i in range(32):
        angle = math.tau * i / 32
        x, z = math.cos(angle), math.sin(angle)
        bounds = [(1024 - cx if x > 0 else cx) / (2 * radius * abs(x))] if abs(x) > 1e-8 else []
        if abs(z) > 1e-8:
            bounds.append((cy if z > 0 else 1024 - cy) / (2 * radius * abs(z)))
        outer = min(bounds)
        vertices.extend([(x * .49, .51, z * .49), (x * outer, .51, z * outer)])
    for i in range(32):
        a, b = i * 2, (i + 1) % 32 * 2
        faces.append((a, b, b + 1, a + 1))
    return projectedMesh('frame-outside-disc', vertices, faces, root, mat, disc)


def preview(name, disc):
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 16
    scene.render.resolution_x = scene.render.resolution_y = 512
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.render.film_transparent = True
    scene.view_settings.view_transform = 'Standard'
    scene.view_settings.look = 'None'
    scene.view_settings.exposure = 0
    scene.view_settings.gamma = 1
    camera = bpy.data.objects.new('frame-view', bpy.data.cameras.new('frame-view'))
    bpy.context.collection.objects.link(camera)
    cx, cy, radius = disc
    camera.location = ((512 - cx) / (2 * radius), -4, (cy - 512) / (2 * radius))
    camera.rotation_euler = (math.pi / 2, 0, 0)
    camera.data.type, camera.data.ortho_scale = 'ORTHO', 1024 / (2 * radius)
    scene.camera = camera
    target = assets / 'blender/renders/toy/sky-paint'
    target.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(target / (name + '.png'))
    bpy.ops.render.render(write_still=True)
    bpy.data.images['Render Result'].save_render(str(assets / 'concepts/toy/sprites' / ('sky-' + name + '.png')), scene=scene)


def build(name):
    kit.reset()
    disc = json.loads((folder / 'projection.json').read_text())[name]
    root = kit.empty(name)
    root['source_frame'] = 'assets/concepts/toy/sky-reset/' + name + '.webp'
    root['body_diameter'], root['units'], root['frame_camera'] = 1.0, 'metres', [0, 0, 4]
    mat = frameMaterial(name)
    sphere(root, mat, disc)
    outerCard(root, mat, disc)
    count = kit.stats(root)
    # the sphere has 1920 triangles; the alpha card has 64 triangles.
    assert count == 1984
    root['triangle_count'], root['sphere_triangle_count'] = count, 1920
    preview(name, disc)
    bpy.ops.wm.save_as_mainfile(filepath=str(folder / (name + '.blend')))
    kit.export(root, assets / 'exports/toy/sky' / (name + '.glb'))
    print(f'sky-paint {name}: {count} triangles, packed unlit frame')
