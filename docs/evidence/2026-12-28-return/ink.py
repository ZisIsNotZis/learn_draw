"""Measure dark valleys that recover on both banks. No renderer imports."""
from PIL import Image
import numpy as np
import sys

windows = dict(eyes=(610,235,778,311),lower_face=(640,311,738,367),
               shoulder=(570,412,956,620),waist=(566,620,816,738),
               lap=(390,745,820,950),wrist=(775,785,895,914),
               wind=(0,140,535,531),train=(30,790,390,1010))
for path in sys.argv[1:]:
    rgb=np.asarray(Image.open(path).convert('RGB')).astype(float)
    gray=rgb @ [.299,.587,.114]
    print(path)
    for name,(x,y,r,b) in windows.items():
        def count(radius,contrast):
            area=np.s_[y:b,x:r]
            votes=[]
            for axis in (1,0):
                a=gray
                def bank(step):
                    return np.roll(a,step,axis=axis)[area]
                m=a[area]
                # One seed per local minimum, allowing flat-bottomed runs.
                yes=(bank(1)>m)&(bank(-1)>=m)&(np.minimum(bank(radius),bank(-radius))-m>contrast)
                if x<radius: yes[:,:radius-x]=False
                votes.append(yes)
            return round(1000*np.mean(votes[0]|votes[1]),1)
        print(name,*[count(k,c) for k in (2,5) for c in (30,60)])
