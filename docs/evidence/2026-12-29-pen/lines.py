"""Profile local ink troughs, not an image score. Excludes broad flat dark fills."""
from PIL import Image
import numpy as np
import sys
windows=dict(hat=(430,10,930,160),hair=(785,260,949,477),eyes=(612,236,784,303),
             chin=(624,306,757,379),bow=(423,451,780,606),chest=(600,604,770,728),
             lap=(144,740,765,965),arm=(792,609,938,929))
for path in sys.argv[1:]:
    a=np.asarray(Image.open(path).convert('L'),int)
    print(path)
    for key,(x,y,u,v) in windows.items():
        ink=a[y:v,x:u]
        stats=[]
        for radius in (1,2,4):
            def side(i,j):
                return a[y+j:v+j,x+i:u+i]-ink
            depth=np.maximum.reduce([np.minimum(side(i,j),side(-i,-j))
                                  for i,j in ((0,radius),(radius,0),(radius,radius),(radius,-radius))])
            stats.append(tuple(int((depth>cut).sum()) for cut in (30,70)))
        print(key,stats)
