"""Check which side of the far knee carries the visible dark wedge."""
from pathlib import Path
from PIL import Image
import sys

def dark(sample):
    r,g,b=sample
    return 25<=r<=58 and 67<=g<104 and 90<=b<=130

for path in map(Path,sys.argv[1:]):
    image=Image.open(path).convert('RGB')
    bank=[]
    for y in range(821,953):
        x=next((x for x in range(181) if all(dark(image.getpixel((x+j,y))) for j in range(6))),None)
        if x is not None:
            bank.append((x,y))
    print(path,min(bank),[v for v in bank if v[1] in (842,860,875,895,910,930)])
