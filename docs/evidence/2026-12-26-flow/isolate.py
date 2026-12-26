"""Localise actual changes and check fixed supports after visibility."""
from pathlib import Path
import sys
from PIL import Image,ImageChops
from xml.etree import ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union

roots=list(map(Path,sys.argv[1:]))
assert len(roots)==3
images=[Image.open(p/'check1/draft-fullres.png').convert('RGB') for p in roots]
for i in (0,1):
    delta=ImageChops.difference(images[i],images[i+1])
    print(i,delta.getbbox())
    assert not delta.crop((770,838,900,925)).getbbox()
    if i==0:
        assert not delta.crop((500,80,790,395)).getbbox()

def coverage(paths,keys,box):
    left,top,right,bottom=box
    rows={}
    for node in paths:
        if node.get('data-part','').startswith(keys):
            for y,spans in sections(node.get('d')).items():
                if top<=y<bottom:
                    rows.setdefault(y,[]).extend(spans)
    return round(sum(max(0,min(right,b)-max(left,a)) for spans in rows.values()
                     for a,b in union(spans)))

for root in roots:
    svg=next(root.glob('.scratch/*/evidence/A-full-figure-v2/artwork.svg'))
    paths=list(ET.parse(svg).iter())
    for box in [(672,160,800,288),(864,480,992,608),(896,608,1024,736)]:
        print(root.name,box,[coverage(paths,keys,box) for keys in
              ('A-hair-','A-face','A-lash-','A-right-sleeve','A-right-cuff','A-arm')])
