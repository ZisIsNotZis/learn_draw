"""Native windows after check, plus the extent of the change on the full plate."""
from PIL import Image,ImageChops
from pathlib import Path
from itertools import groupby
import sys
fan,out=map(Path,sys.argv[1:3])
def read(path):
    assert 'draft-fullres.png' in (path/'report.txt').read_text()
    return Image.open(path/'draft-fullres.png').convert('RGB')
old,new=read(fan/'23'),read(out/(sys.argv[3] if len(sys.argv)>3 else "67"))
print('changed bounding box', ImageChops.difference(old,new).getbbox())
for label,im in [('52',old),("74" if len(sys.argv)>3 else "36",new),('89',Image.open('image.jpg').convert('RGB'))]:
    im.crop((290,656,890,992)).save(out/(label+'.png'))
    for y in (870,880,890,900,910,920,930):
        def color(x):
            r,g,b=im.getpixel((x,y))
            return 'N' if g<125 else 'B' if b-r>33 else 'P'
        print(label,y,*[str(vals[0])+k for k,v in groupby(range(480,660),color) if len(vals:=list(v))>3])
    for x in (550,580,610,640,670,700,730):
        def vertical(y):
            r,g,b=im.getpixel((x,y))
            if g<125:return 'N' if r<83 and b-r>36 and g-r<37 else 'T'
            return 'B' if b-r>33 else 'P'
        print(label,x,'vertical',*[str(vals[0])+k for k,v in groupby(range(850,970),vertical) if len(vals:=list(v))>2])
