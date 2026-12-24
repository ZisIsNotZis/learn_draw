"""Audit comparison panes and the shared ear seam."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops
root = Path(sys.argv[1])
p = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
ref = Image.open("image.jpg").convert("RGB")
images,paths={},{}
for v in ("softcoil","shade","rim"):
    x = root/v
    frame = Image.open(x/"check1/draft-fullres.png").convert("RGB")
    images[v] = frame
    for name,scale,box in [("05",2,(580,160,900,460))]:
        pair = Image.open(x/(name+'.png')).convert("RGB")
        w,h = ref.crop(box).size
        w,h = w*scale,h*scale
        assert pair.size==(2*w+4,h+28)
        for offset,src in ((0,ref),(w+4,frame)):
            block = src.crop(box).resize((w,h),Image.Resampling.NEAREST)
            assert block.tobytes()==pair.crop((offset,28,offset+w,28+h)).tobytes(), (v,name,offset)
    paths[v] = {node.attrib["id"]:node.attrib for node in ET.parse(x/p/'artwork.svg').iter()
                if node.tag.endswith(('path','rect'))}
from hashlib import sha256
for name in paths:
    print(name,sha256((root/name/'check1/draft-fullres.png').read_bytes()).hexdigest())
def area(path):
    total=0.
    for ring in path['d'].split('Z'):
        pts=[tuple(map(float,q.split(','))) for q in ring.split() if ',' in q]
        total+=sum(x*v-y*u for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1]))/2
    return abs(total)
for first,second in zip(paths,list(paths)[1:]):
    a,b=paths[first],paths[second]
    diff={k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)}
    print(first,second,sorted(diff),ImageChops.difference(images[first],images[second]).getbbox())
    for k in sorted(diff):
        if k.startswith('fill-'):
            print(k,round((area(b[k]) if k in b else 0)-(area(a[k]) if k in a else 0),3))
    import numpy as np
    print("changed samples",np.any(np.asarray(images[first])!=np.asarray(images[second]),axis=2).sum())
    if first=="shade":
        assert diff and all(k.startswith("A-near-ear-contact-") for k in diff)
    else:
        assert {k for k in diff if k.startswith("fill-")}=={"fill-A-near-ear","fill-A-hair-back"}
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-screens'))
from spans import slices
for name,row in paths.items():
    for node in row.values():
        if 'data-part' not in node: continue
        bank=slices(ET.Element('path',node),1)
        hits=[(x,y) for x,y in [(769,332),(768,337),(766,341),(757,315),(753,321)]
              if any(lo<=x+.5<hi for lo,hi in bank[y])]
        if hits: print(name,node['data-part'],hits)
