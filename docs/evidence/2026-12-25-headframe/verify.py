"""Track changes across four variants and ensure the paired native crops are exact."""
from pathlib import Path
import json
import os
import sys
import xml.etree.ElementTree as ET
from PIL import Image,ImageChops

root,plates = map(Path,sys.argv[1:3])
left,top,width,height = map(int,os.environ.get("DRAW_REGION","550,130,310,300").split(","))
box = (left,top,left+width,top+height)
w,h = 2*width,2*height
teacher = Image.open('image.jpg').convert('RGB')
frames,paths = {},{}
pairs = sys.argv[3:] or ['winglap:1159','azimuth:1174','incline:1175','oblique:1176']
for pair_id in pairs:
    v,i = pair_id.split(':')
    d = root/v/'.scratch/35-r1-articulated-study/evidence/A-full-figure-v2'
    report = json.loads((d/'build-report.json').read_text())
    assert not report['undeclared_parts'] and not report['missing_objects']
    paths[v] = {n.get('id'):n.attrib for n in ET.parse(d/'artwork.svg').iter() if n.get('id')}
    frames[v] = Image.open(root/v/'check1/draft-fullres.png').convert('RGB')
    pair = Image.open(plates/f'p{i}/06.png').convert('RGB')
    assert pair.size == (2*w+4,h+28)
    for x,src in [(0,teacher),(w+4,frames[v])]:
        crop = src.crop(box).resize((w,h),Image.Resampling.NEAREST)
        assert crop.tobytes()==pair.crop((x,28,x+w,h+28)).tobytes()
base,first,second,both = frames
for a,b in [(base,first),(second,both),(base,second),(first,both)]:
    changed = sorted(k for k in paths[a].keys()|paths[b].keys() if paths[a].get(k)!=paths[b].get(k))
    print(a,b,ImageChops.difference(frames[a],frames[b]).getbbox(),changed)
