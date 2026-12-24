"""Check both panes and isolate projected changes from the finger tone."""
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image,ImageChops
import sys

def read(root):
    image=Image.open(root/"check1/draft-fullres.png").convert("RGB")
    for name,x,y,w,h,z in (("arm",660,268,364,710,1),("palm",700,565,285,390,2)):
        pair=Image.open(root/(name+".png")).convert("RGB")
        assert pair.size==(2*w*z+4,h*z+28)
        for offset,src in ((0,Image.open("image.jpg").convert("RGB")),(w*z+4,image)):
            crop=src.crop((x,y,x+w,y+h)).resize((w*z,h*z),Image.Resampling.NEAREST)
            assert pair.crop((offset,28,offset+w*z,28+h*z)).tobytes()==crop.tobytes()
    file,=root.glob(".scratch/*/evidence/*/artwork.svg")
    paths={e.get("id"):e.attrib for e in ET.parse(file).iter() if e.get("d")}
    return image,paths

base,slip,drape,shade,lip=map(read,map(Path,sys.argv[1:]))
for (a,old),(b,new) in ((base,slip),(slip,drape),(drape,shade)):
    diff={k for k in old.keys()|new.keys() if old.get(k)!=new.get(k)}
    print(ImageChops.difference(a,b).getbbox(),sorted(diff))
assert diff and all(k.startswith("fill-A-finger-") for k in diff)
assert all(old[k]["d"]==new[k]["d"] for k in diff)
edits={k for k in shade[1].keys()|lip[1].keys() if shade[1].get(k)!=lip[1].get(k)}
print("lining",ImageChops.difference(shade[0],lip[0]).getbbox(),sorted(edits))
assert edits=={"A-cuff-far-rim-0","A-cuff-far-rim-1","fill-A-cuff-lining"}
