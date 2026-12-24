"""Which clipped fill limits the opening, and where does skin begin?"""
import sys
import xml.etree.ElementTree as ET
from PIL import Image

def scan(path):
    shapes = []
    for item in ET.parse(path).iter():
        name = item.get("data-part", item.get("id",""))
        if name not in ("A-field-bank","A-arm","A-cuff-lining","A-right-cuff","A-bodice-upper"):
            continue
        for ring in item.get("d").split("Z"):
            points = [tuple(map(float,t.split(","))) for t in ring.split() if "," in t]
            shapes.append((name,list(zip(points,points[1:]+points[:1]))))
    print(path)
    for y in (640,650,660,670,680,690,700,710):
        hits = {}
        for name, edges in shapes:
            for (a,b),(c,d) in edges:
                if min(b,d)<=y<max(b,d):
                    x = a+(c-a)*(y-b)/(d-b)
                    if 730<x<960:
                        hits.setdefault(name,set()).add(round(x,1))
        print(y,{k:sorted(v) for k,v in hits.items()})

teacher = Image.open("image.jpg").convert("RGB")
# Track separate dark strokes from the corner of the teal shape to the crook.
for y in range(650,691,5):
    print(y,[x for x in range(770,891) if teacher.getpixel((x,y))[1]<125])
for path in sys.argv[1:]:
    scan(path)

# Measure the last visible lining, independent of the teal threshold.
for path in sys.argv[1:]:
    lining = next(item for item in ET.parse(path).iter() if item.get("id")=="fill-A-cuff-lining")
    print(path, "lining bottom", max(float(t.split(",")[1]) for t in lining.get("d").split() if "," in t))
