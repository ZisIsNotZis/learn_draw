"""Audit final image differences and each cheek before blinded reading."""
from pathlib import Path
from PIL import Image
import numpy as np
import sys
def read(root):
    root=Path(root)/'check'
    assert 'draft-fullres.png' in (root/'report.txt').read_text()
    return np.asarray(Image.open(root/'draft-fullres.png').convert('RGB'),int)
before,after=map(read,sys.argv[1:])
y,x=np.where(abs(before-after).max(2)>3)
print(len(x),x.min(),x.max(),y.min(),y.max())
assert x.min()>580 and x.max()<825 and y.min()>175 and y.max()<410
for im in (before,after):
    for a,b in ((615,660),(700,780)):
        r,g,blue=im[245:305,a:b].transpose(2,0,1)
        print(a,'pale',np.sum((r>209)&(g>214)&(blue>210)&(r-blue<10)))
