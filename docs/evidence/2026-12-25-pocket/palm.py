"""Read wrist-to-finger taper. Pale runs can include reflected light."""
from itertools import groupby
from PIL import Image
import sys
for path in ['image.jpg',sys.argv[1]]:
    im=Image.open(path).convert('RGB')
    print(path)
    for y in (830,840,850,860,870,880,890,900,910):
        def pale(x):
            r,g,b=im.getpixel((x,y))
            return r>185 and g>190 and b>165 and abs(g-r)<25 and g>b
        print(y,[(a[0],a[-1]) for k,v in groupby(range(775,886),pale)
                 if k and len(a:=list(v))>=3])
