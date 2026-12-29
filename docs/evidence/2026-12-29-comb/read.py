"""Unlabelled native copies and footprint of the change."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image
parent,out=map(Path,sys.argv[1:])
first,second=[Image.open(root/'draft-fullres.png').convert('RGB')
              for root in (parent/'clear',out/'check')]
first.save(out/'43.png')
second.save(out/'71.png')
Image.open('image.jpg').convert('RGB').save(out/'52.png')
y,x=np.where(abs(np.asarray(first,dtype=int)-np.asarray(second)).max(axis=2)>3)
print(len(x),x.min(),x.max(),y.min(),y.max())
