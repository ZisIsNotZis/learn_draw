"""Compare native check plates and semantic components without editing pixels."""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
import numpy as np
import cv2

def read(folder):
    frame=cv2.imread(str(Path(folder)/'check1/draft-fullres.png'),-1)
    assert frame.shape[:2]==(1024,1024)
    shapes={}
    for tag in ET.parse(Path(folder)/'repeat.svg').iter():
        key=tag.get('data-part')
        if key and tag.get('id','').startswith('fill-'):
            shapes.setdefault(key,[]).append(tag.get('d'))
    assert 'A-hand' in shapes
    return frame,shapes

frame1,first=read(sys.argv[1])
frame2,last=read(sys.argv[2])
assert first.keys()==last.keys()
diff=[k for k in first if first[k]!=last[k]]
print('changed fills',diff)
# Clipping can subdivide an unchanged segment differently.
# Accept only an interior station on the same straight arm edge.
if 'A-arm' in diff:
    for u,v in zip(first['A-arm'],last['A-arm'],strict=True):
        if u==v: continue
        before,after=u.split(),v.split()
        changes=[i for i,(a,b) in enumerate(zip(before,after,strict=True)) if a!=b]
        assert len(changes)==1
        i=changes[0]
        def point(tokens,j):
            return np.array(list(map(float,tokens[j].split(','))))
        a,c=point(before,i-2),point(before,i+2)
        for tokens in (before,after):
            b=point(tokens,i)
            assert (b-a)@(b-c)<0
            # SVG output rounds each coordinate to four decimals.
            assert abs(np.linalg.det([b-a,c-a]))/np.linalg.norm(c-a)<.00015
    diff.remove('A-arm')
assert all(k.startswith(('A-hand','A-finger-')) for k in diff)
y,x=np.nonzero(np.any(frame1!=frame2,axis=-1))
if not len(x):
    print("identical native plates")
    sys.exit(0)
print('changed samples',len(x),'inclusive bounds',x.min(),y.min(),x.max(),y.max())
