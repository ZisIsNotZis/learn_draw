"""Full native windows for post-check reading. Never fed into rendering."""
from pathlib import Path
from PIL import Image
import sys
edge,out=map(Path,sys.argv[1:])
for key,src in (('38',edge/'check/draft-fullres.png'),('71','image.jpg'),
                ('56',out/'check/draft-fullres.png')):
    im=Image.open(src).convert('RGB')
    im.save(out/(key+'.png'))
    for y in (860,900,930):
        pale=[x for x in range(500,800) if min(im.getpixel((x,y)))>170]
        print(key,y,len(pale),max(pale,default=None))
