"""Study the broad cool wedge separately from the ink and the outer navy trim."""
from pathlib import Path
from itertools import groupby
import sys
from xml.etree import ElementTree as ET
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-screens'))
from spans import slices

# Inspect both ends of a red-channel tolerance. Keep distinct small strokes separate.
def runs(y,red):
    def cool(x):
        r,g,b=teacher.getpixel((x,y))
        return r<red and g>165 and b>185 and g-r>25 and b-g>6
    return [(q[0],q[-1]) for match,g in groupby(range(590,705),cool)
            if match and len(q:=list(g))>=4]

teacher=Image.open('image.jpg').convert('RGB')
p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
for y in range(740,811,10):
    print('teacher',y,runs(y,165),runs(y,180))
for v in ('crest','bias','wedge'):
    nodes={n.get('id'):n for n in ET.parse(Path(sys.argv[1])/v/p/'artwork.svg').iter()}
    spans=slices(nodes['fill-A-fold-mint'],1)
    points=[tuple(map(float,q.split(','))) for q in nodes['A-fold-mint-bank-0'].get('d').split() if ',' in q]
    print(v,'first, leftmost, last',points[0],min(points),points[-1])
    for y in range(740,811,10):
        print(v,y,[(round(a,1),round(b,1),round(b-a,1)) for a,b in spans[y]])

# Distinguish the dark blue strip from the greener train. Report all substantial
# vertical crossings, which can be much longer than a normal fabric width.
def navy(x,green):
    def inside(y):
        r,g,b=teacher.getpixel((x,y))
        return 35<=r<=70 and 55<=g<=green and 85<=b<=125 and b-g>=24
    return [(q[0],q[-1]) for match,g in groupby(range(730,975),inside)
            if match and len(q:=list(g))>=6]

for x in (420,460,500,540,580,620,660,700,740,780):
    print('navy',x,navy(x,78),navy(x,82))

# At each dark run ask which visible cloth could carry the pigment. Transpose
# the compiled rings to reuse the same half-pixel winding rule vertically.
elements=list(ET.parse(Path(sys.argv[1])/'crest'/p/'artwork.svg').iter())
for name in ('A-skirt-front','A-underskirt','A-skirt-teal'):
    stacks=[]
    for n in elements:
        if n.get('data-part')!=name:
            continue
        d=n.get('d')
        n.set('d',' '.join(','.join(t.split(',')[::-1]) if ',' in t else t for t in d.split()))
        stacks.append(slices(n,1))
        n.set('d',d)
    for x in (500,540,580,620,660,700,740):
        print(name,x,[(round(a,1),round(b,1)) for stack in stacks for a,b in stack[x] if b>750])
