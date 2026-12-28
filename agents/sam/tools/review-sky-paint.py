"""check sky exports and place each preview beside its approved frame."""
import json
import struct
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops, ImageStat

root = Path(__file__).resolve().parents[3]
assets = root / 'assets'
output = root / 'agents/sam/scratch/sky-paint'
output.mkdir(parents=True, exist_ok=True)
files = sorted((assets / 'concepts/toy/sky-reset').glob('*.webp'))
sheet = Image.new('RGB', (2048, 540 * 7), '#101b2e')
draw = ImageDraw.Draw(sheet)
checks = []
for i, frame in enumerate(files):
    name = frame.stem
    path = assets / 'exports/toy/sky' / (name + '.glb')
    data = path.read_bytes()
    assert data[:4] == b'glTF', path
    length = struct.unpack_from('<I', data, 12)[0]
    doc = json.loads(data[20:20 + length])
    triangles = sum(doc['accessors'][p['indices']]['count'] // 3
        for mesh in doc['meshes'] for p in mesh['primitives'])
    assert triangles <= 2000, (name, triangles)
    assert len(doc['materials']) == 1, name
    material = doc['materials'][0]
    assert material['name'] == 'toy-frame', name
    assert 'KHR_materials_unlit' in material.get('extensions', {}), name
    assert doc['images'] and all(im.get('mimeType') == 'image/png' and 'bufferView' in im for im in doc['images']), name
    assert any(n.get('extras', {}).get('sphere_triangle_count') == 1920 for n in doc['nodes']), name
    sprite = assets / 'concepts/toy/sprites' / ('sky-' + name + '.png')
    assert sprite.stat().st_mtime >= (assets / 'blender/scripts/skypaintkit.py').stat().st_mtime, name
    model = Image.open(sprite).convert('RGBA')
    assert model.size == (512, 512) and model.getchannel('A').getextrema() == (0, 255), name
    reference = Image.open(frame).convert('RGB').resize((512, 512))
    composite = Image.new('RGB', (512, 512), reference.getpixel((0, 0)))
    composite.paste(model, (0, 0), model)
    error = ImageStat.Stat(ImageChops.difference(reference, composite)).mean
    x, y = i % 2 * 1024, i // 2 * 540
    sheet.paste(reference, (x, y))
    sheet.paste(composite, (x + 512, y))
    draw.text((x + 8, y + 516), name + ' / frame | model', fill='white')
    checks.append({'name': name, 'triangles': triangles, 'mean_rgb_error': error})
sheet.save(output / 'frame-model-pairs.png')
(output / 'validation.json').write_text(json.dumps(checks, indent=4) + '\n')
print('13 pairs saved; inspect the sheet before closing the job')
