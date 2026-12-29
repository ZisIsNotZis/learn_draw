"""Measure broad colour populations in the two orbital windows, not outlines."""
from PIL import Image
import numpy as np,sys
for path in sys.argv[1:]:
    print(path)
    a=np.asarray(Image.open(path).convert('RGB'),dtype=int)
    for x0,x1 in ((618,657),(700,775)):
        r,g,b=a[252:302,x0:x1].transpose(2,0,1)
        for name,m in [('white',(r>210)&(g>195)&(b>r-11)&(b>g)),('rose',(r>160)&(g<174)&(b>g+12)&(r>b+28)),('green',(g>r+13)&(g>b+6)&(g<195)),('glint',(r>246)&(g>246)&(b>246))]:
            y,x=np.where(m)
            if len(x):print(x0,name,len(x),round(x.mean()+x0,1),round(y.mean()+252,1))
    for y0,y1 in ((306,333),(339,365)):
        r,g,b=a[y0:y1,651:699].transpose(2,0,1)
        y,x=np.where((g<175)&(b<175))
        if len(x): print('mark',len(x),x.min()+651,x.max()+651,y.min()+y0,y.max()+y0)
