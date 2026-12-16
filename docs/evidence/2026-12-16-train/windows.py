"""Distinguish the rendered valley strokes from accidental triangle edges."""
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-long-skirt"))
from areas import clip
root=ET.parse(sys.argv[1])
im=Image.open(sys.argv[2]).convert("RGB")
for x,y in ((416,896),(288,864)):
    fills=Counter()
    ink={}
    for el in root.iter():
        if not el.get("d"): continue
        for ring in el.get("d").split("Z"):
            pts=[tuple(map(float,t.split(","))) for t in ring.split() if "," in t]
            if not pts: continue
            if el.get("stroke"):
                inside=[(a,b) for a,b in pts if x<=a<x+128 and y<=b<y+128]
                if inside: ink[el.get("id")]=(inside[0],inside[-1])
            if el.get("data-part")=="A-skirt-teal":
                for dim,start in enumerate((x,y)):
                    pts=clip(clip(pts,dim,start,1),dim,start+128,-1)
                fills[el.get("fill")]+=abs(sum(a*d-b*c for (a,b),(c,d) in zip(pts,pts[1:]+pts[:1])))/2
    print((x,y),dict(fills),ink)
    colors=Counter(im.crop((x,y,x+128,y+128)).get_flattened_data())
    print(colors.most_common(3),sum(colors.values())-colors[(41,84,106)]-colors[(25,62,86)])
