"""Verify the paired crops and separate changes to the eye assemblies."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from PIL import Image

def paths(file):
    folder=file.parents[4]
    pair=Image.open(folder/"eyes.png").convert("RGB")
    assert pair.size==(1444,688)
    for left,source in ((0,"image.jpg"),(724,folder/"check1/draft-fullres.png")):
        crop=Image.open(source).convert("RGB").crop((520,130,880,460))
        assert pair.crop((left,28,left+720,688)).tobytes()==crop.resize(
            (720,660),Image.Resampling.NEAREST).tobytes()
    return {n.get("id"):n.attrib for n in ET.parse(file).iter("{http://www.w3.org/2000/svg}path")}

versions=list(map(paths,map(Path,sys.argv[1:])))
for i,(old,new) in enumerate(zip(versions,versions[1:])):
    changed={k for k in old.keys()|new.keys() if old.get(k)!=new.get(k)}
    print(i,len(changed),sorted(changed))
    # The meridian control subdivides the rear hair boundary.
    if i in (2,3):
        assert "fill-A-hair-back" in changed
        changed.remove("fill-A-hair-back")
    assert changed and all(k.startswith(("fill-A-eye-","fill-A-iris-","fill-A-pupil-",
        "fill-A-glint-","fill-A-lash-","fill-A-upper-lid-","fill-A-brow-",
        "A-lid-","A-lash-root-","fill-A-face")) for k in changed)
    if i==1:
        assert not any(k.startswith(("fill-A-glint-","fill-A-pupil-")) for k in changed)
assert len(versions)==5
assert versions[2]["fill-A-hair-back"]==versions[4]["fill-A-hair-back"]
for side in ("left","right"):
    key="fill-A-brow-"+side
    assert versions[2][key]==versions[4][key]

# Test for subdivision at the precision of the four-decimal SVG output.
from difflib import SequenceMatcher
from math import dist
def points(version):
    return [tuple(map(float,p.split(","))) for p in
            version["fill-A-hair-back"]["d"].split() if "," in p]
before,after=map(points,versions[2:4])
extra=[]
for tag,i,j,a,b in SequenceMatcher(None,before,after,autojunk=False).get_opcodes():
    if tag=="equal":
        continue
    assert tag=="insert"
    p,q=before[i-1],before[i]
    for v in after[a:b]:
        t=sum((s-u)*(w-u) for s,u,w in zip(v,p,q))/dist(p,q)**2
        assert 0<t<1
        extra.append(dist(v,[u+t*(w-u) for u,w in zip(p,q)]))
assert len(extra)==3 and max(extra)<.0002
print("additional vertices, distances to segment",extra)
