"""Where do tested variables change the native plate? No rendering or fitting."""
from pathlib import Path
from PIL import Image
import numpy as np,sys
fan,out=map(Path,sys.argv[1:])
def read(directory):
    assert 'draft-fullres.png' in (directory/'report.txt').read_text()
    return np.asarray(Image.open(directory/'draft-fullres.png').convert('RGB'),dtype=int)
control=read(fan/'23')
geometry=read(out/'39')
tone=read(out/'84')
def extent(a,b):
    diff=np.max(abs(a-b),axis=2)
    for limit in (0,24):
        y,x=np.where(diff>limit)
        print(limit,len(x),x.min(),x.max(),y.min(),y.max())
    for y in range(680,921,40):
        print(y,int((diff[y:y+40]>24).sum()))
extent(control,geometry)
extent(geometry,tone)
