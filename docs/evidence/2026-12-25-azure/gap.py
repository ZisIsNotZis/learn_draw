"""Locate the teal field between waist and forearm. Compare both banks independently."""
import sys
import cv2
import numpy as np
from pathlib import Path
from xml.etree import ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-screens'))
from spans import slices
root=Path(sys.argv[1])
svg=root/'.scratch/35-r1-articulated-study/evidence/A-full-figure-v2/artwork.svg'
owners={node.get('data-part'):slices(node,1) for node in ET.parse(svg).iter() if node.get('data-part')}
rows=range(700,831,10)
for file in ['image.jpg',str(root/'check1/draft-fullres.png')]:
    rgb=cv2.imread(file)[:,:,::-1].astype(int)
    distance=abs(rgb-rgb[700,790]).max(axis=2)
    print(file,rgb[700,790])
    for tolerance in (8,15,25):
        _,labels=cv2.connectedComponents((distance<=tolerance).astype('uint8'),connectivity=8)
        inside=labels==labels[700,790]
        y,x=np.where(inside)
        print(tolerance,x[y.argmax()],y.max())
        if tolerance==15:
            for j in rows:
                points=np.flatnonzero(inside[j])
                if len(points): print(j,points[0],points[-1],len(points))
for j in rows:
    print(j,[(name,round(a,1),round(b,1)) for name,bank in owners.items()
             for a,b in bank[j] if b>740 and a<855])
