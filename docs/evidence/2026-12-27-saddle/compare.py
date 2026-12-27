"""Locate contact transitions and verify what changed above the lap."""
from pathlib import Path
import cv2
import numpy as np
import sys
from xml.etree import ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union

def read(folder):
    root=Path(folder)
    frame=cv2.imread(str(root/'check1/draft-fullres.png'),-1)
    assert frame.shape[:2]==(1024,1024)
    rows={y:{} for y in (665,768,792,820,854,888,896,920)}
    for node in ET.parse(root/'repeat.svg').iter():
        name=node.get('data-part')
        if not name or not node.get('id','').startswith('fill-'): continue
        spans=sections(node.attrib['d'])
        for y,owners in rows.items():
            owners.setdefault(name,[]).extend(spans.get(y,[]))
    for y,owners in rows.items():
        lo,hi=(600,730) if y==665 else (380,520) if y<=820 else (630,900)
        print(y,sorted((round(a),round(b),key[2:]) for key,runs in owners.items()
                       for a,b in union(runs) if b>lo and a<hi))
    return frame

a,b=map(read,sys.argv[1:])
ys,xs=np.where(np.any(a!=b,axis=2))
print('bounds',xs.min(),ys.min(),xs.max(),ys.max())
print('changed in head',np.count_nonzero(ys<390))
