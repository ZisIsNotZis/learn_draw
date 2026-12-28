"""Trace authored centre lines to exported depths and native luminance valleys."""
from collections import defaultdict
from xml.etree import ElementTree as ET
import sys,math
from PIL import Image
import numpy as np
from source.full import figure as f,assemble_full as a

art,raster=sys.argv[1:]
scene=f.build()
im=np.asarray(Image.open(raster).convert('RGB'))@[.299,.587,.114]
marks={n:(o,k,np.array([(x,f.HEIGHT-y) for x,y,z in p])) for n,o,k,_,p in a.mark_geometry(scene)}
live=defaultdict(list)
for node in ET.parse(art).iter():
    if not node.get('data-class'): continue
    name=node.get('id').rsplit('-',1)[0]
    assert name in marks,name
    line=np.array([tuple(map(float,p.split(','))) for p in node.get('d').split() if ',' in p])
    if node.get('stroke')=='none':
        assert len(line)%2==0
        line=((line+line[::-1])/2)[:len(line)//2]
    live[name].append(line)

def length(p):
    return np.linalg.norm(np.diff(p,axis=0),axis=1).sum()

def profile(line):
    for p,q in zip(line,line[1:]):
        x,y=(p+q)/2
        if not (6<x<1018 and 6<y<1018): continue
        u,v=q-p
        l=math.hypot(u,v)
        if l<1e-6: continue
        def value(t):
            return im[int(y+t*u/l),int(x-t*v/l)]
        trough=min(value(i) for i in (-.6,0,.6))
        left,right=[np.mean([value(i*s) for i in (3,4,5)]) for s in (-1,1)]
        yield l,min(left,right)-trough,max(left,right)-trough

print('name authored visible inside dip30 jump60')
for n,(o,k,path) in marks.items():
    samples=[s for line in live[n] for s in profile(line)]
    mass=sum(l for l,_,_ in samples)
    print(n,round(length(path)),round(sum(map(length,live[n]))),round(mass),
          *(round(100*sum(s[0] for s in samples if s[i]>t)/mass) if mass else '-'
            for i,t in ((1,30),(2,60))))
