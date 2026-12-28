"""Compare visible cool dark mass and pale cloth, including reflected light."""
import sys
from PIL import Image
import numpy as np
for file in sys.argv[1:]:
    im=np.asarray(Image.open(file).convert('RGB'),dtype=int)
    for y in range(768,1024,64):
        r,g,b=im[y:y+64,40:850].transpose(2,0,1)
        print(y, *[(int(((b-r>30)&(b>g)&(g<v)).sum()),int((np.minimum(np.minimum(r,g),b)>255-v).sum())) for v in (100,115,130)])
