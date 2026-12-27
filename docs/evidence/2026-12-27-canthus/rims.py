"""Dark runs across the upper eye band. Hair and pigment can also enter."""
import sys,cv2,numpy as np
from itertools import groupby
for path in sys.argv[1:]:
    rgb=cv2.imread(path).astype(int)[:,:,::-1]
    print(path)
    for x in (*range(618,657,5),*range(703,784,5)):
        mask=rgb[:,x].sum(1)<245
        print(x,[(v[0],v[-1]) for dark,g in groupby(range(238,277),lambda y:mask[y])
                 if dark for v in [list(g)] if len(v)>1])
