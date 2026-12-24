"""Locate foreground light on the two persistent skirt windows, outside the build."""
from itertools import groupby
from pathlib import Path
import xml.etree.ElementTree as ET
import sys
from PIL import Image

teacher=Image.open("image.jpg").convert("RGB")
scene=ET.parse(Path(sys.argv[1]))
for label in ("rose","mint"):
    path=scene.find(f".//*[@id='A-{label}-stream']")
    assert path.attrib["style"]=="mix-blend-mode:screen"
    poly=[tuple(map(float,p.split(","))) for p in path.attrib["d"].split() if "," in p]
    for y in (961,975,990,1005,1020):
        hits=sorted(round(a+(y-b)*(c-a)/(d-b),1)
                    for (a,b),(c,d) in zip(poly,poly[1:]+poly[:1]) if min(b,d)<=y<max(b,d))
        def signal(x):
            r,g,b=teacher.getpixel((x,y))
            return r>185 and r>b+34 if label=="rose" else g>165 and g>r+35 and g>b+20
        spans=[(xs[0],xs[-1]) for match,run in groupby(range(200,850),signal)
               if match and len(xs:=list(run))>=5]
        print(label,y,"teacher",spans,"light edges",hits)
