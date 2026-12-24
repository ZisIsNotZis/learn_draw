"""Two native windows for the turn, with the same cloth landmarks."""
from pathlib import Path
from PIL import Image
import sys
root,out=map(Path,sys.argv[1:])
out.mkdir(parents=True,exist_ok=True)
for i,v in [(1,None),(2,'hipgrain'),(3,'roundpad')]:
    im=Image.open('image.jpg' if v is None else root/v/'check1/draft-fullres.png').convert('RGB')
    for k,box in [('a',(610,685,912,970)),('b',(200,540,970,1024))]:
        file=out/f'{k}{i}.png'
        im.crop(box).save(file)
        assert Image.open(file).tobytes()==im.crop(box).tobytes()
