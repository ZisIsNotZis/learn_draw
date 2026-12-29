"""Separate the change in painted water from the hair geometry."""
from PIL import Image
from pathlib import Path
import numpy as np
import sys
root=Path(sys.argv[1])
assert 'draft-fullres.png' in (root/'bank/report.txt').read_text()
im=Image.open(root/'bank/draft-fullres.png').convert('RGB')
new=np.array(im,int)
old=np.array(Image.open(root/'84.png'),int)
y,x=np.where(abs(new-old).max(2)>3)
print(len(x),x.min(),x.max(),y.min(),y.max())
for row in (660,690,720,740,760):
    r,g,b=new[row,920:].T
    print(row,'mint',sum((g-r>40)&(g>160)),'sky',sum((r>190)&(b>200)))
im.save(root/'15.png')
