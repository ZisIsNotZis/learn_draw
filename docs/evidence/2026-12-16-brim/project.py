"""Paper construction from three observed features of a circular brim."""
from math import atan2,acos,degrees,sqrt
from pathlib import Path
import numpy as np
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-current"))
from profile import nodes,spans


def recover(left,top,ends):
    x,y=left
    across=1024-x
    slope=(sum(ends)/2-y)/across
    lift=y-top
    chord=(ends[1]-ends[0])/2
    # (x,y) = centre + (w cos t, slope*w cos t + b sin t).
    # The highest point fixes (slope*w)^2+b^2 = (lift+slope*w)^2.
    def square(w):
        return lift**2+2*lift*slope*w
    lo,hi=across/2,across
    for _ in range(50):
        w=(lo+hi)/2
        if square(w)*(1-(across/w-1)**2)<chord**2:
            lo=w
        else:
            hi=w
    basis,radii,_=np.linalg.svd(((w,0),(slope*w,sqrt(square(w)))))
    return (x+w,y+slope*w,radii[0],degrees(atan2(*basis[::-1,0]))%180,
            degrees(acos(radii[1]/radii[0])))


for ends in ((385,462),(380,462),(389,462)):
    print(ends,tuple(round(q,2) for q in recover((429,70),32,ends)))
for file in sys.argv[1:]:
    paths=nodes(file)
    for x in (800,896,960,1023.99):
        print(x,[(round(a,1),round(b,1),name[7:]) for a,b,name in spans(paths,x)
                 if name.startswith(("fill-A-hair","fill-A-hat")) and b-a>1 and a<390])
