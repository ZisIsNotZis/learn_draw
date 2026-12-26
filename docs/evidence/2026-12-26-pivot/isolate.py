"""Bound native changes. Test whether readers could have seen a change at a reported site."""
from itertools import combinations
from pathlib import Path
from sys import argv
from PIL import Image, ImageChops

images = [Image.open(Path(k)/'check1/draft-fullres.png').convert('RGB') for k in argv[1:]]
assert len(images)==3 and all(im.size==(1024,1024) for im in images)
for a,b in combinations(range(3),2):
    delta=ImageChops.difference(images[a],images[b])
    box=delta.getbbox()
    assert box
    print(a,b,box)
    if (a,b)==(1,2):
        assert box[1]>400 and box[3]<720
    assert not delta.crop((780,820,880,920)).getbbox()
