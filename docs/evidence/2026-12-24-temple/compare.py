"""Check 1:1 head panes, unaffected SVG paths, and the light-only control."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from PIL import Image, ImageChops

def paths(file):
    folder = file.parents[4]
    plate = Image.open(folder/'temple.png').convert('RGB')
    assert plate.size == (948,464)
    for x,src in ((0,'image.jpg'),(476,folder/'check1/draft-fullres.png')):
        crop = Image.open(src).convert('RGB').crop((480,76,952,512))
        assert plate.crop((x,28,x+472,464)).tobytes() == crop.tobytes()
    return {el.attrib['id']:el.attrib for el in ET.parse(file).iter()
            if el.tag.endswith(('path','rect'))}

files = list(map(Path,sys.argv[1:]))
base, fold, light, loop, lift = map(paths, files)
for old, new, a, b in zip((base,fold,light,loop),(fold,light,loop,lift),files,files[1:]):
    changes = {k for k in old.keys()|new.keys() if old.get(k)!=new.get(k)}
    print(len(changes),sorted(changes)[:15])
    images = [Image.open(v.parents[4]/'check1/draft-fullres.png').convert('RGB') for v in (a,b)]
    print(ImageChops.difference(*images).getbbox())
    assert all(k.startswith(('A-hair-', 'fill-A-hair-', 'fill-A-hat-', 'fill-A-collar-',
                             'A-collar-', 'fill-A-bodice-', 'A-bodice-', 'A-blouse-yoke-')) for k in changes), changes
    if old is fold:
        assert changes == {'fill-A-hair-temple'}
        key = 'fill-A-hair-temple'
        assert {**fold[key], 'fill':light[key]['fill']} == light[key]
