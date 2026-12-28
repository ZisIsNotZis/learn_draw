"""Dark mass alarm in both eye neighbourhoods, including hair and face."""
from PIL import Image
from pathlib import Path
import numpy as np
import sys
for key in ('71','04'):
    im=np.array(Image.open(Path(sys.argv[1])/(key+'.png')).convert('RGB'))
    for x,r in ((610,662),(698,785)):
        for y,t in ((208,244),(244,267),(267,304)):
            maximum=im[y:t,x:r].max(2)
            print(key,x,y,*[int((maximum<v).sum()) for v in (75,110)])
