"""Audit comparison panes and the two independent fringe changes."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops
root = Path(sys.argv[1])
p = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
ref = Image.open("image.jpg").convert("RGB")
images,paths={},{}
for v in ("shortloop","highpart","litpart","bothpart"):
    x = root/(v+"24")
    frame = Image.open(x/"check1/draft-fullres.png").convert("RGB")
    images[v] = frame
    for name,scale,box in [("04",2,(520,96,904,416))]:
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
    print(name,sha256((root/(name+'24')/'check1/draft-fullres.png').read_bytes()).hexdigest())
for a,b in (("shortloop","litpart"),("highpart","bothpart"),("shortloop","highpart"),("litpart","bothpart")):
    changed={k for k in paths[a].keys()|paths[b].keys() if paths[a].get(k)!=paths[b].get(k)}
    print(a,b,sorted(changed),ImageChops.difference(images[a],images[b]).getbbox())
    key="fill-A-hair-bangs"
    if b in ("litpart","bothpart") and a!="litpart":
        assert changed=={key}
        assert dict(paths[a][key],fill="#3e73a5")==paths[b][key]
    else:
        assert key in changed

# Integrate signed loops so subpixel slivers missed by centre rays are reported.
def area(path):
    total=0.
    for ring in path['d'].split('Z'):
        pts=[tuple(map(float,q.split(','))) for q in ring.split() if ',' in q]
        total+=sum(x*v-y*u for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1]))/2
    return abs(total)
delta={k:area(paths['highpart'][k])-area(paths['shortloop'][k])
       for k in changed if k.startswith('fill-')}
print("area changes", {k:round(v,5) for k,v in delta.items()}, "total", sum(delta.values()))
assert abs(sum(delta.values()))<.01
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-25-screens"))
from spans import slices
for k in sorted(delta):
    rows=slices(ET.fromstring('<path fill-rule="evenodd" d="'+paths['highpart'][k]['d']+'"/>'),1)
    for y in (175,185,195,205,220):
        intervals=[(round(max(695,a),1),round(min(752,b),1)) for a,b in rows[y] if b>695 and a<752]
        if intervals:
            print(y,k,intervals)
