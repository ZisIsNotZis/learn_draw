"""Verify the crossed controls, foreground, support and paired review plates."""
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-24-edging'))
from coverage import points,cloth,union

def load(file):
    train={}
    hip={}
    fixed=[]
    for e in ET.parse(file).iter():
        if e.get('data-part')=='A-skirt-teal':
            assert e.get('fill-rule')=='nonzero'
            train[e.get('fill')]=e.get('d')
        elif e.get('id','').startswith(('A-skirt-valley-hip-','A-skirt-lip-hip-')):
            hip[e.get('id')]=e.attrib
        else:
            fixed.append((e.tag,e.attrib))
    assert len(hip)==2
    return train,hip,fixed

files=list(map(Path,sys.argv[1:]))
(a,b,c,d)=map(load,files)
assert a[2]==b[2]==c[2]==d[2]
assert a[0]==b[0]!=c[0]==d[0]
assert a[1]==c[1]!=b[1]==d[1]
for key in a[1]:
    assert a[1][key].keys()==b[1][key].keys()
    assert {k for k in a[1][key] if a[1][key][k]!=b[1][key][k]}=={'d'}
assert set(a[0])=={'#29546a'} and set(c[0])=={'#29546a','#3d667b'}
def rings(s):
    return [points(part) for part in s.split('Z') if part.strip()]
base=rings(a[0]['#29546a'])
shade=rings(c[0]['#29546a'])
lit=rings(c[0]['#3d667b'])
for samples in (1,4):
    area=light=error=0.
    for i in range(samples*1024):
        x=(i+.5)/samples
        spans=[[ (max(0,u),min(1024,v)) for u,v in cloth(r,x) if v>0 and u<1024]
               for r in (base,shade,lit)]
        old,dark,bright=map(union,spans)
        area+=old
        light+=bright
        # Symmetric difference plus overlaps of the two tones.
        error+=2*union(sum(spans,[]))-old-union(spans[1]+spans[2])
        error+=dark+bright-union(spans[1]+spans[2])
    print('spacing, visible train, lit, discrepancy',1/samples,area/samples,light/samples,error/samples)
    assert 0<light<area and error/samples<1
ref=Image.open('image.jpg').convert('RGB')
for file in files:
    root=file.parents[4]
    img=Image.open(root/'check1/draft-fullres.png').convert('RGB')
    pair=Image.open(root/'body.png').convert('RGB')
    assert pair.size==(2052,692)
    for src,x in ((ref,0),(img,1028)):
        assert pair.crop((x,28,x+1024,692)).tobytes()==src.crop((0,360,1024,1024)).tobytes()
