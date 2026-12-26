"""Identify the near upper lash and available support before proposing a change."""
import sys
from itertools import product
from unittest.mock import patch
from pathlib import Path
import cv2
from source.full import figure as f

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import inside

for path in ('image.jpg',sys.argv[1]):
    roi=cv2.imread(path)[230:310,690:800]
    for limit in (45,65,100):
        _,labels,stats,_=cv2.connectedComponentsWithStats((roi.max(axis=2)<limit).astype('uint8'))
        if len(stats)==1:
            print(path,limit,"no dark component")
            continue
        idx=1+stats[1:,4].argmax()
        x,y,w,h,n=stats[idx].tolist()
        ys=(labels[:,x+w-1]==idx).nonzero()[0]
        print(path,limit,x+w-1+690,int(min(ys))+230,int(max(ys))+230,n)

def right(part,y):
    pts=[(p.u,f.HEIGHT-p.v) for p in part.outline]
    return max((x+(u-x)*(y-v)/(w-v) for (x,v),(u,w) in zip(pts,pts[1:]+pts[:1])
                if min(v,w)<=y<max(v,w)),default=None)
def show(x):
    return round(x,1) if x else '-'
for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        parts=f.build()['parts']
        face=parts['A-face']
        if (yaw,roll)==(32,-2):
            for y in (264,268,275,285,295):
                print(y,*(show(right(parts['A-'+k],y)) for k in
                          ('lash-right','eye-right','lower-lid-right','face')))
        print(yaw,roll,'outside face',*(sum(not inside(face.outline,p)
               for p in parts['A-'+k+'-right'].outline) for k in ('lash','eye','lower-lid')))
