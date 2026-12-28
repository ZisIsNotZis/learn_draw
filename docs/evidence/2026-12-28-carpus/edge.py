"""Horizontal pale intervals near the hanging hand, after ink and light."""
from itertools import groupby
from PIL import Image
import sys
for p in sys.argv[1:]:
    print(p)
    im=Image.open(p).convert('RGB')
    for y in (810,830,840,850,860,870,880,890,900):
        def pale(x):
            r,g,b=im.getpixel((x,y))
            return r>175 and abs(r-g)<22 and 160<b<g
        print(y,[(a[0],a[-1]) for yes,g in groupby(range(768,900),pale)
                 if yes and len(a:=list(g))>=3])
