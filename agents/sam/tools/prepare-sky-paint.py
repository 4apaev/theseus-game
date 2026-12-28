"""extract the approved frames for projection onto spheres."""
from pathlib import Path
import json
from PIL import Image, ImageChops

root = Path(__file__).resolve().parents[3]
source = root / 'assets/concepts/toy/sky-reset'
target = root / 'assets/blender/toy/sky-paint/textures'
target.mkdir(parents=True, exist_ok=True)
# the disc bounds use pixels in the 1024 px source frame.
discs = {
    'moon-cratered': [512, 501, 357],
    'moon-lumpy': [512, 502, 369],
    'planet-desert': [512, 506, 355],
    'planet-gas-giant': [511, 498, 369],
    'planet-ice': [511, 503, 362],
    'planet-lava': [512, 504, 386],
    'planet-ocean': [512, 505, 369],
    'planet-ringed-giant': [513, 498, 320],
    'planet-rocky': [514, 511, 365],
    'star-blue': [509, 493, 266],
    'star-orange': [502, 497, 293],
    'star-red': [511, 510, 293],
    'star-yellow': [512, 500, 277]
}
for name, disc in discs.items():
    image = Image.open(source / (name + '.webp')).convert('RGB')
    assert image.size == (1024, 1024)
    r, g, b = image.split()
    value = ImageChops.lighter(ImageChops.lighter(r, g), b)
    alpha = value.point(lambda v: max(0, min(255, (v - 55) * 255 / 25)))
    image.putalpha(alpha)
    image.save(target / (name + '.png'))
(target.parent / 'projection.json').write_text(json.dumps(discs, indent=4) + '\n')
print(f'prepared {len(discs)} frame textures')
