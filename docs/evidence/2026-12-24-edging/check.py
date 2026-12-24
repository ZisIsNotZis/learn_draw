"""Compare four exported SVGs, the body panes, and illumination of the actual creases."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from PIL import Image
from coverage import points,events

files = list(map(Path,sys.argv[1:]))
assert len(files)==4
reference = Image.open('image.jpg').convert('RGB')
trim = 'A-skirt-hem-trim-0'
valleys = ['A-skirt-valley-'+side+'-0' for side in ('knee','hip')]
base = list(ET.parse(files[0]).iter())
for i,file in enumerate(files):
    root = file.parents[4]
    nodes = list(ET.parse(file).iter())
    changed = set()
    for a,b in zip(base,nodes,strict=True):
        assert a.tag==b.tag and a.text==b.text
        if a.attrib==b.attrib:
            continue
        name = a.get('id')
        changed.add(name)
        kind,width = ('trim','3.50') if name==trim else ('contact','1.35')
        assert b.attrib=={**a.attrib,'data-class':kind,'stroke-width':width},name
    assert changed==({trim} if i&1 else set()) | (set(valleys) if i&2 else set())
    image = Image.open(root/'check1/draft-fullres.png').convert('RGB')
    pair = Image.open(root/'body.png').convert('RGB')
    assert pair.size==(2052,692)
    for source,left in ((reference,0),(image,1028)):
        assert pair.crop((left,28,left+1024,692)).tobytes()==source.crop((0,360,1024,1024)).tobytes()
    print(root,'changed',sorted(changed))
    shapes = {e.get('id'):e for e in nodes}
    rose = points(shapes['A-rose-stream'].get('d'))
    mint = points(shapes['A-mint-stream'].get('d'))
    for key in valleys:
        line = points(shapes[key].get('d'))
        # Interior stations with the same light on both sides of the crease.
        groups = {}
        for x,y in line[1:-1]:
            x,y = int(x),int(y)
            lamps = [tuple(sum(s for t,s in events(ring,u+.5) if t<=y+.5)
                           for ring in (rose,mint)) for u in range(x-3,x+4)]
            if len(set(lamps))==1:
                groups.setdefault(lamps[0],[]).append((x,y))
        for light,stations in groups.items():
            x,y = stations[len(stations)//2]
            print(key,light,x,y,[image.getpixel((x+k,y)) for k in (-3,0,3)])
