"""Verify only the outer fold changed and the two exposures share their spectrum."""
from pathlib import Path
from hashlib import sha256
from xml.etree import ElementTree as ET
from PIL import Image, ImageChops
import sys

p = Path(".scratch/35-r1-articulated-study/evidence/A-full-figure-v2")
def audit(folder):
    raw = (folder/p/"artwork.svg").read_bytes()
    root = ET.fromstring(raw)
    rose, = [a for a in root if a.get("id")=="A-rose-stream"]
    path = rose.get("d")
    assert raw.count(path.encode()) == 1
    points = [tuple(map(float,t.split(","))) for t in path.split() if "," in t]
    assert len(points)==132
    def side(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
    edges = list(zip(points,points[1:]+points[:1]))
    assert not any(side(a,b,c)*side(a,b,d)<0 and side(c,d,a)*side(c,d,b)<0
                   for i,(a,b) in enumerate(edges) for c,d in edges[:i])
    png = folder/"check1/draft-fullres.png"
    print(folder.name, min(points), sha256(png.read_bytes()).hexdigest())
    return raw.replace(path.encode(),b""), points, Image.open(png).convert("RGB")

a,b = map(Path,sys.argv[1:])
base, old, before = audit(a)
trial, new, after = audit(b)
assert base==trial
changed = [i for i,(u,v) in enumerate(zip(old,new)) if u!=v]
assert changed and min(changed)>=66 and all(old[i][1]==new[i][1] and old[i][0]>new[i][0] for i in changed)
print("changed samples",changed)
box = ImageChops.difference(before,after).getbbox()
print("changed frame bounds",box)
# Include the adjoining segments. Outside them measure raster residuals
# separately from the byte-for-byte isolation of the SVG above.
from math import floor,ceil
section = slice(min(changed)-1,max(changed)+2)
xs,ys = zip(*(old[section]+new[section]))
bounds = floor(min(xs)),floor(min(ys)),ceil(max(xs)),ceil(max(ys))
delta = ImageChops.difference(before,after)
assert box and delta.crop(bounds).getbbox()
delta.paste((0,0,0),bounds)
peak = max(high for low,high in delta.getextrema())
print("facet bounds",bounds,"outside peak",peak)
assert peak<=2

target = Image.open("image.jpg").convert("RGB")
for folder,frame in ((a,before),(b,after)):
    plate = Image.open(folder/"03.png").convert("RGB")
    assert plate.size==(2052,668)
    for start,src in ((0,target),(1028,frame)):
        crop = src.crop((0,704,512,1024)).resize((1024,640),Image.Resampling.NEAREST)
        assert crop.tobytes()==plate.crop((start,28,start+1024,668)).tobytes()

# Check whether the ink is visible under the rose, even over the dark train.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-25-screens"))
from spans import slices
root = ET.parse(b/p/"artwork.svg").getroot()
rose = slices(next(n for n in root if n.get("id")=="A-rose-stream"),1)
line = next(n for n in root if n.get("id")=="A-skirt-valley-knee-1")
points = [tuple(map(float,t.split(','))) for t in line.get('d').split() if ',' in t]
for u,v in points[::10]:
    x,y = int(u),int(v)
    if y+4>=after.height:
        continue
    if all(any(lo<=x+.5<hi for lo,hi in rose[j]) for j in range(y-4,y+5)):
        print("under rose",x,y,*(after.getpixel((x,y+d)) for d in (-4,0,4)))
