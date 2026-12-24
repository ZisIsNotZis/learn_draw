"""Verify the two independent changes on the rendered vector paths."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image

root = Path(sys.argv[1])
study = ".scratch/35-r1-articulated-study/evidence/A-full-figure-v2"
folds = {f"A-bow-gather-{side}-{edge}-0" for side in ("left","right")
         for edge in ("high","low")}
cuts = {"A-bow-tip-cut-0","A-bow-end-cut-0"}

def paths(v):
    svg = ET.parse(root/(v+"24")/study/"artwork.svg")
    items = list(svg.iter("{http://www.w3.org/2000/svg}path"))
    result = {e.attrib["id"]:e.attrib for e in items}
    assert len(result)==len(items)
    for group in svg.iter():
        for child in list(group):
            if child.get("id") in folds|cuts:
                group.remove(child)
    return result, ET.canonicalize(ET.tostring(svg.getroot()), strip_text=True)

def changes(a,b):
    return {k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)}

base, base_rest = paths("tailwind")
ends, ends_rest = paths("forkink")
pull, pull_rest = paths("pleatpull")
both, both_rest = paths("pleatink")
assert base_rest == ends_rest == pull_rest == both_rest
assert changes(base,ends)==changes(pull,both)==cuts
assert changes(base,pull)==changes(ends,both)==folds
assert not cuts.intersection(base) and cuts <= both.keys()
print(len(base), "control paths, four gathers changed and two cuts added")
for v in ("tailwind","forkink","pleatpull","pleatink"):
    folder = root/(v+"24")
    pair = Image.open(folder/"bow.png").convert("RGB")
    for x,path in [(0,"image.jpg"),(824,folder/"check1/draft-fullres.png")]:
        crop = Image.open(path).convert("RGB").crop((400,400,810,700))
        assert pair.crop((x,28,x+820,628)).tobytes()==crop.resize((820,600),0).tobytes()

# Compare at native size, including a margin around the two free ends.
def patch(v,box):
    return Image.open(root/(v+"24")/"check1/draft-fullres.png").crop(box).tobytes()

for box in [(415,590,465,645),(530,635,585,690),(625,455,790,550)]:
    a,b,c,d = [patch(v,box) for v in ("tailwind","forkink","pleatpull","pleatink")]
    if box[0]<600:
        assert a==c and b==d and a!=b
    else:
        assert a==b and c==d and a!=c
