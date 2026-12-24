"""Require exactly two independent field interventions and intact native panels."""
from pathlib import Path
import json
import re
import sys
from PIL import Image, ImageChops

root, plates = map(Path,sys.argv[1:])
teacher = Image.open('image.jpg').convert('RGB')
svgs, frames = {}, {}
for name, i in [('fore',1127),('inlet',1134),('highbank',1135),('highinlet',1136)]:
    folder = root/name/'.scratch/35-r1-articulated-study/evidence/A-full-figure-v2'
    report = json.loads((folder/'build-report.json').read_text())
    assert not report['missing_objects'] and not report['undeclared_parts']
    body = svgs[name] = (folder/'artwork.svg').read_bytes()
    if 'inlet' in name:
        assert body.index(b'id="A-field-eddy"') < body.index(b'id="A-field-return"') < body.index(b'id="A-field-bank"')
    else:
        assert b'id="A-field-return"' not in body
    draft = frames[name] = Image.open(root/name/'check1/draft-fullres.png').convert('RGB')
    pair = Image.open(plates/f'p{i}/06.png').convert('RGB')
    assert pair.size == (1004,568), pair.size
    for x,src in [(0,teacher),(504,draft)]:
        panel = src.crop((720,545,970,815)).resize((500,540), Image.Resampling.NEAREST)
        assert panel.tobytes() == pair.crop((x,28,x+500,568)).tobytes()

def bank(key):
    paths = re.findall(rb'<path id="A-field-bank" [^>]+/>',svgs[key])
    assert len(paths)==1
    return paths[0]

assert bank('fore') == bank('inlet') != bank('highbank')
for key in ['fore','inlet']:
    new = 'highbank' if key=='fore' else 'highinlet'
    assert svgs[key].replace(bank(key),bank('highbank')) == svgs[new]
    print(key, ImageChops.difference(frames[key],frames[new]).getbbox())
    for name in (key,new):
        print(name, [frames[name].getpixel((x,650)) for x in (800,820,840,860,900)])
strip = rb'<linearGradient id="wash-swell".*?</linearGradient>|<!-- A-field-return: [^>]+-->\s*<path id="A-field-return" [^>]+/>\s*'
assert re.sub(strip,b'',svgs['fore'],flags=re.S)==re.sub(strip,b'',svgs['inlet'],flags=re.S)
