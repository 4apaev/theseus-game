"""check wiki icons and make a review sheet."""
from pathlib import Path
import json
from PIL import Image, ImageDraw

root = Path(__file__).resolve().parents[3]
source = root / 'frontend/public/models/toy'
output = root / 'agents/sam/scratch/wiki'
output.mkdir(parents=True, exist_ok=True)
items = [('ships', p.stem) for p in sorted(source.glob('ship-*.glb'))]
items += [('stations', 'station-' + n) for n in ('market', 'mine', 'lab', 'relay', 'ship-yard', 'gas-skimmer', 'dry-dock', 'gas-station', 'icarus')]
items += [('modules', n) for n in ('cannon', 'missile-pod', 'beam-emitter')]
assert len(items) == 32
sheet = Image.new('RGB', (1536, 6 * 288), '#142a24')
draw = ImageDraw.Draw(sheet)
for i, (category, name) in enumerate(items):
    path = root / 'assets/icons/toy' / category / (name + '.png')
    assert path.stat().st_mtime >= (root / 'assets/blender/scripts/build-wiki-icons.py').stat().st_mtime, name
    im = Image.open(path)
    assert im.size == (512, 512) and im.mode == 'RGBA', name
    assert im.getchannel('A').getextrema() == (0, 255), name
    box = im.getchannel('A').getbbox()
    assert box and min(box[:2]) > 3 and max(box[2:]) < 509, (name, box)
    x, y = i % 6 * 256, i // 6 * 288
    im = im.resize((256, 256))
    sheet.paste(im, (x, y), im)
    draw.text((x + 5, y + 260), name, fill='white')
sheet.save(output / 'icons-review.png')
(output / 'icons-validation.json').write_text(json.dumps({'count': len(items), 'size': [512, 512], 'alpha': True}, indent=4) + '\n')
print('32 icons checked; inspect the review sheet before closing the job')
