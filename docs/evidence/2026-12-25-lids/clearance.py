"""Lower bound on the fold's clearance from brow and lash before hair occlusion."""
from math import ceil,dist
from itertools import product
from unittest.mock import patch
import cv2
import numpy as np
from source.full import figure as f

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        scene=f.build()
        parts=scene['parts']
        def ring(key):
            return np.array([(p.u,p.v) for p in parts[key].outline],np.float32)
        face=ring('A-face')
        for name,_,kind,points,_ in scene['sheet_marks']:
            if not name.startswith('A-lid-'): continue
            side=name.split('-')[-1]
            brow,lash=ring('A-brow-'+side),ring('A-lash-'+side)
            radius=f.LINE_POLICY[kind][1]/2
            gap=[float('inf')]*3
            for a,b in zip(points,points[1:]):
                count=max(1,ceil(dist(a,b)/.1))
                for j in range(count):
                    pt=tuple(x+(y-x)*(j+.5)/count for x,y in zip(a[:2],b[:2]))
                    for i,poly in enumerate((brow,lash,face)):
                        signed=cv2.pointPolygonTest(poly,pt,True)
                        # Every point of this segment piece is at most half
                        # a sample spacing from its midpoint, including caps.
                        gap[i]=min(gap[i],(signed if i==2 else -signed)-radius-dist(a,b)/(2*count))
            assert gap[2]>0
            print(yaw,roll,side,*[round(v,3) for v in gap])
