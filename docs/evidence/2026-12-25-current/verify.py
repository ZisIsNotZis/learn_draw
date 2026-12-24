"""Separate the wash from its support and check the native comparison panels."""
from pathlib import Path
import json
import re
import sys
from PIL import Image, ImageChops

root, plates = map(Path, sys.argv[1:])
teacher = Image.open('image.jpg').convert('RGB')
for name, i in [('fore',1127), ('drift',1129), ('lagoon',1130), ('ebb',1131),
                ('underpool',1132), ('overpool',1133)]:
    folder = root/name/'.scratch/35-r1-articulated-study/evidence/A-full-figure-v2'
    report = json.loads((folder/'build-report.json').read_text())
    assert not report['missing_objects'] and not report['undeclared_parts']
    body, count = re.subn(rb'<linearGradient id="wash-swell".*?</linearGradient>',
                          b'', (folder/'artwork.svg').read_bytes(), flags=re.S)
    assert count == 1
    draft = Image.open(root/name/'check1/draft-fullres.png').convert('RGB')
    if name == 'fore':
        control, baseline = body, draft
    if name.endswith('pool'):
        layer = rb'<!-- A-field-return: [^>]+-->\s*<path id="A-field-return" [^>]+/>\s*'
        found = re.search(layer, body)
        assert found and (found.start() < body.index(b'id="A-field-eddy"')) == (name == 'underpool')
        if name == 'underpool':
            shade = found.group()
        assert found.group() == shade
        body = re.sub(layer, b'', body)
    assert body == control, name
    pair = Image.open(plates/f'p{i}/06.png').convert('RGB')
    assert pair.size == (1284,488), pair.size
    for x, src in [(0,teacher),(644,draft)]:
        assert pair.crop((x,28,x+640,488)).tobytes() == src.crop((0,300,640,760)).tobytes()
    print(name, ImageChops.difference(baseline,draft).getbbox())
    print('lower turn', [draft.getpixel((100,y)) for y in (690,710,730,750)])
