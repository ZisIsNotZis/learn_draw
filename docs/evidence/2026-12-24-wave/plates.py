"""Verify what changed, the exact 1:1 plates and the teacher's left margin."""
from PIL import Image
from pathlib import Path
from itertools import groupby
import sys
import xml.etree.ElementTree as ET

root = Path(sys.argv[1])
ref = Image.open("image.jpg").convert("RGB")
for y in (215,245,275,350,410,440,470,490,505,535):
    def dyed(x):
        r,g,b = ref.getpixel((x,y))
        return g+10<min(r,b) or (g<170 and b>g+15)
    print(y,[(xs[0],xs[-1]) for hair,run in groupby(range(175),dyed)
             if hair and (xs:=list(run))])

keys = {f"{prefix}A-hair-{part}{suffix}" for part in ("wisp","loop")
        for prefix,suffix in (("fill-",""),("","-outer-0"),("","-inner-0"))}
study = ".scratch/35-r1-articulated-study/evidence/A-full-figure-v2"
for v in ("windeye","wavearc","wavebody","waveboth","quillarc"):
    folder = root/(v+"24")
    pair = Image.open(folder/"wave.png").convert("RGB")
    for x,im in [(0,ref),(554,Image.open(folder/"check1/draft-fullres.png").convert("RGB"))]:
        crop = im.crop((0,110,550,590))
        assert pair.crop((x,28,x+550,508)).tobytes()==crop.tobytes()
    svg = ET.parse(folder/study/"artwork.svg")
    paths = {e.attrib["id"]:e.attrib for e in svg.iter("{http://www.w3.org/2000/svg}path")}
    for group in svg.iter():
        for child in list(group):
            if child.get("id") in keys:
                group.remove(child)
    rest = ET.canonicalize(ET.tostring(svg.getroot()),strip_text=True)
    if v=="windeye":
        base,control = paths,rest
    else:
        delta = {k for k in paths.keys()|base.keys() if paths.get(k)!=base.get(k)}
        print(v,sorted(delta))
        assert delta==keys and rest==control
    if v=="wavearc":
        lower = {k:paths[k] for k in keys if "loop" in k}
    if v=="quillarc":
        assert all(paths[k]==value for k,value in lower.items())
        old = Image.open(root/"windeye24/check1/draft-fullres.png")
        current = Image.open(folder/"check1/draft-fullres.png")
        assert old.crop((0,260,550,300)).tobytes()==current.crop((0,260,550,300)).tobytes()
