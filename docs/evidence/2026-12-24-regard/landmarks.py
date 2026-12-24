"""Read the lower face and coloured eye landmarks from the native plates."""
from PIL import Image
from itertools import groupby
import sys
im = Image.open(sys.argv[1]).convert("RGB")
for y in (330,345,360,370,374,376,377,378,379,380):
    def skin(x):
        r,g,b = im.getpixel((x,y))
        return r>215 and g>200 and b>183 and r>b+6
    runs = [list(xs) for yes,xs in groupby(range(615,770),skin) if yes]
    print(y,[(xs[0],xs[-1]) for xs in runs if len(xs)>1])
for start,end in ((610,664),(697,785)):
    for name,predicate in [
        ("rose",lambda r,g,b:r>g+35 and b>g+10 and r>b),
        ("white",lambda r,g,b:min(r,g,b)>240),
        ("dark",lambda r,g,b:max(r,g,b)<65)]:
        pts=[(x,y) for x in range(start,end) for y in range(244,310)
             if predicate(*im.getpixel((x,y)))]
        print(start,name,len(pts),[(min(q),max(q)) for q in zip(*pts)])
for x in (622,634,646,707,715,731,751,767,775):
    runs = [list(g) for dark,g in groupby(range(230,282),
            lambda y:max(im.getpixel((x,y)))<65) if dark]
    print(x,[(g[0],g[-1]) for g in runs if len(g)>=4])
