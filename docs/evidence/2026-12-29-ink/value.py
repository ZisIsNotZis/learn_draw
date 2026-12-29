"""Compare fixed value windows, including mixed colours, hair and glints."""
from PIL import Image
import numpy as np
import sys
for path in sys.argv[1:]:
    print(path)
    a=np.array(Image.open(path).convert('L'))
    for x,X,y,Y in [(620,657,247,302),(700,764,247,302),(651,699,305,333),(667,699,334,364)]:
        for cut in (75,125,180):
            j,i=np.where(a[y:Y,x:X]<cut)
            print(x,y,cut,len(i), (round(i.mean()+x,1),round(j.mean()+y,1)) if len(i) else '-')
    # Separate warm specular highlights from pale iris and sclera.
    rgb=np.array(Image.open(path).convert('RGB'),dtype=int)
    for x,X in [(620,657),(700,764)]:
        r,g,b=rgb[252:302,x:X].transpose(2,0,1)
        for label,mask in [('green',(g>r+13)&(g>b+6)&(g<195)),
                           ('light',(r>246)&(g>246)&(b>239))]:
            j,i=np.where(mask)
            if len(i):
                print(x,label,len(i),round(float(i.mean()+x),1),round(float(j.mean()+252),1))
