"""Inspect exported flat-fill interiors for unintended mesh ink, without rendering."""
import sys,math
import numpy as np
import cv2
from xml.etree import ElementTree as ET
from PIL import Image,ImageColor
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-long-skirt"))
from areas import clip
polys={}
pixels=np.asarray(Image.open(sys.argv[2]).convert("RGB"))
owners=np.zeros(pixels.shape[:2],dtype=np.int32)
labels=[None]
for e in ET.parse(sys.argv[1]).iter():
    name=e.get("data-part","")
    if name.startswith(("A-hat-","A-skirt-","A-fold-","A-underskirt","A-bodice-")):
        labels.append((name,e.get("fill")))
        for ring in e.get("d").split("Z"):
            pts=[tuple(map(float,q.split(","))) for q in ring.split() if "," in q]
            if not pts: continue
            polys.setdefault(len(labels)-1,[]).append(pts)
            for y in range(max(0,math.ceil(min(v for u,v in pts)-.5)),min(len(owners),math.ceil(max(v for u,v in pts)-.5))):
                xs=[a+(c-a)*(y+.5-b)/(d-b) for (a,b),(c,d) in zip(pts,pts[1:]+pts[:1]) if min(b,d)<=y+.5<max(b,d)]
                if xs:
                    owners[y,max(0,math.ceil(min(xs)-.5)):max(0,math.ceil(max(xs)-.5))]=len(labels)-1
    if e.get("stroke"):
        # Discard the footprint of the complete intentional mark and its antialias fringe.
        radius=float(e.get("stroke-width"))/2+2
        for q in e.get("d").split():
            if "," not in q: continue
            x,y=map(float,q.split(","))
            owners[max(0,int(y-radius)):max(0,math.ceil(y+radius)),max(0,int(x-radius)):max(0,math.ceil(x+radius))]=-1
for i,(name,color) in enumerate(labels[1:],1):
    inside=cv2.erode((owners==i).astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool)
    errors=inside & np.any(pixels!=ImageColor.getrgb(color),axis=2)
    print(name,int(inside.sum()),int(errors.sum()))
    if errors.any():
        # Integrate vector coverage in each suspect unit square. Small
        # clipping roundoff can coexist with much larger browser colour shifts.
        ys,xs=np.where(errors)
        coverage=np.zeros(len(xs))
        for pts in polys[i]:
            u,v=zip(*pts)
            ix=np.flatnonzero((xs+1>min(u))&(xs<max(u))&(ys+1>min(v))&(ys<max(v)))
            for k in ix:
                ring=pts
                for dim,start in enumerate((int(xs[k]),int(ys[k]))):
                    ring=clip(clip(ring,dim,start,1),dim,start+1,-1)
                coverage[k]+=abs(sum(a*d-b*c for (a,b),(c,d) in zip(ring,ring[1:]+ring[:1])))/2
        delta=np.max(abs(pixels[errors].astype(int)-ImageColor.getrgb(color)),axis=1)
        print("max channel change",int(delta.max()),"summed coverage",float(coverage.min()),float(coverage.max()))
