"""Does the blue facing exist beneath the upper apron or start lower down?"""
from source.full import figure as f
from PIL import Image
import sys
import numpy as np

scene=f.build()['parts']
ref=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int)
for x in (765,775,785,795):
    r,g,b=ref[730:830,x].T
    print('teacher',x, end=' ')
    for gap in (30,40):
        ys=np.flatnonzero((g>165)&(b>185)&(g>r+gap)&(b>g+8))+730
        print([(int(q[0]),int(q[-1])) for q in np.split(ys,np.where(np.diff(ys)>1)[0]+1) if len(q)>2],end=' ')
    print()
    for key in ('A-skirt-front','A-underskirt','A-skirt-teal','A-arm'):
        hits=[]
        for t,_,_ in scene[key].faces():
            for (u,v,_),(a,b,_) in zip(t,t[1:]+t[:1]):
                if min(u,a)<=x+.5<max(u,a):
                    hits.append(f.HEIGHT-v-(b-v)*(x+.5-u)/(a-u))
        if hits: print(key,round(min(hits),2),round(max(hits),2))
