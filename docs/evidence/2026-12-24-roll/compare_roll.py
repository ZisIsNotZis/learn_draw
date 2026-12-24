"""Compare blinded crops and separate changed cloth from changed dye."""
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-24-nape"))
from compare import inspect

files=list(map(Path,sys.argv[1:]))
old,high,low,twist,blue=map(inspect,files)
assert old[2]==high[2]!=low[2]
assert high[:2]==twist[:2]==blue[:2]
for file in (files[1],files[3],files[4]):
    wide=file.parents[4]
    panel=Image.open(wide/"bow.png").convert("RGB")
    assert panel.size==(1084,408)
    for offset,source in ((0,"image.jpg"),(544,wide/"check1/draft-fullres.png")):
        crop=Image.open(source).convert("RGB").crop((350,355,890,735))
        assert panel.crop((offset,28,offset+540,408)).tobytes()==crop.tobytes()
    root=file.parents[4]
    pair=Image.open(root/"tails.png").convert("RGB")
    assert pair.size==(2084,668)
    for x,src in ((0,"image.jpg"),(1044,root/"check1/draft-fullres.png")):
        crop=Image.open(src).convert("RGB").crop((360,360,880,680))
        assert pair.crop((x,28,x+1040,668)).tobytes()==crop.resize(
            (1040,640),Image.Resampling.NEAREST).tobytes()


def paths(file):
    return {e.get("id"):e.attrib for e in ET.parse(file).iter() if e.get("d")}


a,b=map(paths,files[-2:])
edits={k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)}
print("dye",sorted(edits))
assert edits and all(k.startswith("fill-A-bow-ribbon-tone-") for k in edits)
