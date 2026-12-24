"""Check image pairing, and which vector elements the two hypotheses alter."""
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image
import sys

def inspect(file):
    folder=file.parents[4]
    pair=Image.open(folder/"waist.png").convert("RGB")
    assert pair.size==(1844,748)
    for x,source in ((0,"image.jpg"),(924,folder/"check1/draft-fullres.png")):
        region=Image.open(source).convert("RGB").crop((500,540,960,900))
        assert pair.crop((x,28,x+920,748)).tobytes()==region.resize(
            (920,720),Image.Resampling.NEAREST).tobytes()
    return {p.get("id"):p.attrib for p in ET.parse(file).iter("{http://www.w3.org/2000/svg}path")}

old,plain,folded=map(inspect,map(Path,sys.argv[1:]))
assert all(plain[k]==folded[k]==v for k,v in old.items())
assert all(folded[k]==v for k,v in plain.items() if k!="fill-A-sash")
assert all(k.startswith(("fill-A-sash","A-sash-")) for k in folded.keys()-old.keys())
print(len(old),len(plain),len(folded))
