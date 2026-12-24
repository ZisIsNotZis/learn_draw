"""Locate the dark band of the original lashes independently of the draft."""
from itertools import groupby
from PIL import Image
im=Image.open("image.jpg").convert("RGB")
for limit in (45,55,65):
    for x in (622,634,646,707,715,731,751,767,775):
        runs=[list(run) for dark,run in groupby(range(230,282),
              lambda y:max(im.getpixel((x,y)))<limit) if dark]
        print(limit,x,[(g[0],g[-1]) for g in runs if len(g)>=4])
