"""Locate the largest sustained skin interval below the eyes, allowing ink."""
from PIL import Image
import numpy as np
import sys
for path in sys.argv[1:]:
    print(path)
    a=np.asarray(Image.open(path).convert('RGB'),dtype=int)
    for y in (305,318,330,343,354,364,371):
        r,g,b=a[y,600:785].T
        x=np.where((r>211)&(g>201)&(r>b+10)&(g>b+5))[0]+600
        row=max(np.split(x,np.where(np.diff(x)>6)[0]+1),key=len)
        print(y,row[0],row[-1],round(row.mean(),1))
