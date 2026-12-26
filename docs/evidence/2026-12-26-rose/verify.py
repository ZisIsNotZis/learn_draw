"""Compare the complete SVG and the two light banks against actual warm intervals."""
from pathlib import Path
from itertools import groupby
from xml.etree import ElementTree as ET
from hashlib import sha256
import sys
import numpy as np
from PIL import Image

root = Path(sys.argv[1])
art = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2/artwork.svg')

def warm(image, y, red):
    row = image[y]
    return [(a[0],a[-1]) for k,g in groupby(range(220,610),
            lambda x: row[x,0]>red and row[x,2]>100) if k and len(a:=list(g))>=4]

def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

def cuts(edges,y):
    return sorted(x+(u-x)*(y-v)/(w-v) for (x,v),(u,w) in edges if min(v,w)<=y<max(v,w))

for name in ['teacher','hipgrain','plunge','pinch','cascade','forklight']:
    file = Path('image.jpg') if name=='teacher' else root/name/'check1/draft-fullres.png'
    image = np.asarray(Image.open(file).convert('RGB'),dtype=int)
    print(name, sha256(file.read_bytes()).hexdigest()[:12])
    for y in (944,960,976,992,1008,1016):
        print(y,warm(image,y,170),warm(image,y,190))
    if name=='teacher':
        continue
    tree = ET.parse(root/name/art)
    path, = tree.findall(".//*[@id='A-rose-stream']")
    points = [tuple(map(float,t.split(','))) for t in path.attrib.pop('d').split() if ',' in t]
    edges = list(zip(points,points[1:]+points[:1]))
    for i,(a,b) in enumerate(edges):
        for c,d in edges[:i]:
            assert not (cross(a,b,c)*cross(a,b,d)<0 and cross(c,d,a)*cross(c,d,b)<0)
    other = ET.tostring(tree.getroot())
    if name=='hipgrain':
        control, fixed, baseline = image, other, edges
    else:
        assert fixed==other
        upper = 900 if name=='forklight' else 942
        for i in range(upper*4):
            assert np.allclose(cuts(edges,i/4),cuts(baseline,i/4),atol=.001,rtol=0)
        delta = np.abs(image-control).max(axis=2)
        print('upper changed samples / max channel',np.count_nonzero(delta[:upper]),delta[:upper].max())
    for y in (960,976,992,1008):
        row=cuts(edges,y)
        print(y,'rim',*[round(x,1) for x in row])
        assert len(row)==(4 if name=='forklight' and y in (960,992,1008) else 2)
