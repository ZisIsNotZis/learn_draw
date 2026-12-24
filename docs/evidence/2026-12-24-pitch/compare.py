"""Check eye plates, moving face and invariant support geometry independently."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from PIL import Image

def paths(file):
    folder=file.parents[4]
    pair=Image.open(folder/"eyes.png").convert("RGB")
    assert pair.size==(1444,688)
    for x,src in ((0,"image.jpg"),(724,folder/"check1/draft-fullres.png")):
        crop=Image.open(src).convert("RGB").crop((520,130,880,460))
        assert pair.crop((x,28,x+720,688)).tobytes()==crop.resize(
            (720,660),Image.Resampling.NEAREST).tobytes()
    return {el.attrib["id"]:el.attrib for el in ET.parse(file).iter()
            if el.tag.endswith(("path","rect"))}

base,nod,cleft=map(paths,map(Path,sys.argv[1:]))
for old,new in ((base,nod),(nod,cleft)):
    changed={k for k in old.keys()|new.keys() if old.get(k)!=new.get(k)}
    print(len(changed),sorted(changed))
    for key in old:
        if key.startswith(("fill-A-hand","fill-A-skirt","A-arm-side","A-waist-band")):
            assert key not in changed,key
assert nod["fill-A-eye-left"]!=cleft["fill-A-eye-left"]
for key in nod:
    if key.startswith(("fill-A-eye-right","fill-A-iris-","fill-A-pupil-","fill-A-glint-")):
        assert nod[key]==cleft[key],key
