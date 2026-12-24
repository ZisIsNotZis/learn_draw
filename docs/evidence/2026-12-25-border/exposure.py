"""Measure visible dye separately on the two supports, before ink and lights."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from itertools import groupby
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-screens'))
from spans import slices

p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
root=Path(sys.argv[1])
stations=(460,500,540,580,620,660,700,740,780)
def spans(node):
    from copy import copy
    node=copy(node)
    d=node.get('d')
    node.set('d',' '.join(','.join(t.split(',')[::-1]) if ',' in t else t for t in d.split()))
    return slices(node,1)

def runs(im,x,green):
    def blue(y):
        r,g,b=im.getpixel((x,y))
        return 35<=r<=70 and 55<=g<=green and 85<=b<=125 and b-g>=24
    return [(q[0],q[-1]) for ok,g in groupby(range(730,975),blue)
            if ok and len(q:=list(g))>=6]

teacher=Image.open('image.jpg').convert('RGB')
for x in stations:
    print('teacher',x,runs(teacher,x,78),runs(teacher,x,82))
def discrepancy(a,b):
    # Symmetric difference per station, insensitive to splitting a span.
    for x in a.keys()|b.keys():
        ends=sorted(t for table in (a,b) for pair in table.get(x,()) for t in pair)
        yield sum(v-u for u,v in zip(ends[::2],ends[1::2]))

def coverage(tree,name,step):
    combined={}
    for n in tree.iter():
        if n.get("data-part")==name:
            for y,row in slices(n,step).items():
                combined.setdefault(y,[]).extend(row)
    return combined

subjects=("A-skirt-teal","A-underskirt","A-finger-1","A-finger-3")
base={}
for v in sys.argv[2:] or ('crest','lipband','trainband','twobands'):
    tree=ET.parse(root/v/p/'artwork.svg')
    ink={n.get('id'):n.attrib for n in tree.iter() if n.get('data-class')}
    if v=='crest':
        old=ink
        control=tree
    assert old==ink
    for name in subjects:
        for step in (1,.25):
            delta=list(discrepancy(coverage(control,name,step),coverage(tree,name,step)))
            assert sum(delta)*step<.005,(v,name,step,sum(delta)*step)
            print("support",v,name,step,round(sum(delta)*step,6),round(max(delta),6))
    for n in tree.iter():
        if n.get('fill')!='#334767' or not n.get('data-part'): continue
        name=n.get('data-part')
        band=spans(n)
        print(v,name,round(sum(b-a for row in band.values() for a,b in row),1))
        if name in base:
            delta=list(discrepancy(base[name],band))
            print("difference",name,sum(delta),max(delta))
        base[name]=band
        for x in stations:
            print(x,[(round(a,1),round(b,1)) for a,b in band.get(x,()) if b-a>.1])
    im=Image.open(root/v/'check1/draft-fullres.png').convert('RGB')
    for x in stations: print(v,x,runs(im,x,78),runs(im,x,82))
