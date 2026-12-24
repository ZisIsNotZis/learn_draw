"""Check enlarged panes, identify exact visible supports and sample the outer light."""
from pathlib import Path
from itertools import groupby
from PIL import Image, ImageChops
from xml.etree import ElementTree as ET
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-screens'))
from spans import slices
p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
root,plates=map(Path,sys.argv[1:3])
ref=Image.open('image.jpg').convert('RGB')
heights=(505,535,545,570,595,620,645,670)
def runs(im,y,limit):
    def light(x):
        rgb=im.getpixel((x,y))
        return min(rgb)>190 and max(rgb)-min(rgb)<limit
    return [(v[0],v[-1]) for on,g in groupby(range(875,1024),light)
            if on and len(v:=list(g))>=4]
def observe(im):
    for y in heights:
        print(y,runs(im,y,16),runs(im,y,26))
print('teacher')
observe(ref)
pairs=dict(v.split(':') for v in sys.argv[3:]) or dict(stitch=1078,fine=1081,back=1082,droop=1083,sliver=1084,hidden=1085)
for v,n in pairs.items():
    folder=root/v
    report=json.loads((folder/p/'build-report.json').read_text())
    assert not report['missing_objects'] and not report['undeclared_parts']
    im=Image.open(folder/'check1/draft-fullres.png').convert('RGB')
    pair=Image.open(plates/f'p{n}/06.png').convert('RGB')
    for x,src in ((0,ref),(512,im)):
        assert pair.crop((x,28,x+508,1008)).tobytes()==src.crop((770,270,1024,760)).resize((508,980),0).tobytes()
    if v==next(iter(pairs)): control=im
    print(v,report['faces'],ImageChops.difference(control,im).getbbox())
    observe(im)
    layers={}
    for node in ET.parse(folder/p/'artwork.svg').iter():
        name=node.get('data-part','')
        if name.startswith(('A-hair-fall-right','A-hair-underlock','A-right-sleeve','A-right-cuff','A-arm','A-cuff-lining')):
            layers[node.get('id')]=slices(node,1)
    for y in (465,505,535,570,595,620,645,670):
        print('cloth',y,sorted((round(a,1),round(b,1),key[7:]) for key,rows in layers.items()
                         for a,b in rows[y] if b>875 and b-a>.1))

# Test the tradeoff above the cuff. Blue here can also include an outline.
for v in ('teacher',*pairs):
    im=ref if v=='teacher' else Image.open(root/v/'check1/draft-fullres.png').convert('RGB')
    for y in (465,505,535):
        for threshold in (25,35):
            def blue(x):
                r,g,b=im.getpixel((x,y))
                return b-r>threshold and b>g
            print('blue',v,y,threshold,[(q[0],q[-1]) for c,it in groupby(range(790,960),blue)
                  if c and len(q:=list(it))>4])
