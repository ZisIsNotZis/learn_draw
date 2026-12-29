"""Confirm visible gap ownership and isolate changes before independent review."""
from pathlib import Path
from PIL import Image
import numpy as np
import sys
edge,out=map(Path,sys.argv[1:])
def load(root):
    assert 'draft-fullres.png' in (root/'check/report.txt').read_text()
    return Image.open(root/'check/draft-fullres.png').convert('RGB')
images={'39':load(edge),'62':Image.open('image.jpg').convert('RGB'),'84':load(out)}
old,target,new=[np.asarray(im,int) for im in images.values()]
y,x=np.where(abs(old-new).max(2)>3)
print(len(x),x.min(),x.max(),y.min(),y.max())
assert x.min()>875 and y.min()>540 and y.max()<840
for k,im in images.items():
    im.save(out/(k+'.png'))
    print(k)
    for row in (660,690,720,740,760):
        r,g,b=np.asarray(im,int)[row,920:].T
        print(row,'mint',sum((g-r>40)&(g>160)),'sky',sum((r>190)&(b>200)))
