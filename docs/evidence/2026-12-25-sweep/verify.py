"""Audit comparison panes and the overlapping locks."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops
root = Path(sys.argv[1])
p = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
ref = Image.open("image.jpg").convert("RGB")
images,paths={},{}
for v in ("shortloop","highpart","vaultsweep","streamed","orbitsweep","browstack"):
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
def area(path):
    total=0.
    for ring in path['d'].split('Z'):
        pts=[tuple(map(float,q.split(','))) for q in ring.split() if ',' in q]
        total+=sum(x*v-y*u for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1]))/2
    return abs(total)
for trial in ("vaultsweep","streamed","orbitsweep","browstack"):
    a,b=paths["shortloop"],paths[trial]
    diff={k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)}
    print(trial,sorted(diff),ImageChops.difference(images["shortloop"],images[trial]).getbbox())
    for key in ("fill-A-hair-back","fill-A-hat-brim-under"):
        assert abs(area(a[key])-area(b[key]))<.001
    for k in sorted(diff):
        if k.startswith('fill-'):
            print(k,round(area(b[k])-(area(a[k]) if k in a else 0),4))
    assert area(b['fill-A-hair-brow-sweep'])>0
delta=ImageChops.difference(images["streamed"],images["orbitsweep"])
print("endpoint change bounds",delta.getbbox())
for channel in delta.split():
    print("above one channel level",channel.point(lambda v:255 if v>1 else 0).getbbox())
for trial in ("vaultsweep","streamed","orbitsweep","browstack"):
    for suffix in ("inner","outer"):
        key="A-hair-brow-sweep-"+suffix
        for name,node in paths[trial].items():
            if name.startswith(key):
                points=[tuple(map(float,q.split(","))) for q in node["d"].split() if "," in q]
                print(trial,name,points[0],points[-1])
a,b=paths["streamed"],paths["browstack"]
diff={k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)}
print("depth only",sorted(diff))
print("bounds",ImageChops.difference(images["streamed"],images["browstack"]).getbbox())
assert diff=={'A-hair-brow-fine-outer-0','A-hair-brow-sweep-inner-0','A-hair-brow-sweep-outer-0'}
