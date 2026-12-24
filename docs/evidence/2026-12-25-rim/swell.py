"""Check whether the exposed mint changes along or across the same scanline."""
from PIL import Image
from statistics import median
import sys
def sample(im,x,y):
    values=list(im.crop((x-4,y-4,x+5,y+5)).get_flattened_data())
    mid=tuple(median(v) for v in zip(*values))
    span=max(max(v)-min(v) for v in zip(*values))
    return mid,span
for path in sys.argv[1:]:
    im=Image.open(path).convert('RGB')
    print(path)
    for y in (470,510,590,630,670):
        print(y,*[sample(im,x,y) for x in (100,275,540)])
