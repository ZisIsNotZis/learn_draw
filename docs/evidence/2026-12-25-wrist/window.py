"""Same hand, with and without the elbow and cuff, at native resolution."""
from PIL import Image
from pathlib import Path
import sys
out=Path(sys.argv[2])
out.mkdir(parents=True,exist_ok=True)
for file,ids in [('image.jpg',(1186,1189)),(sys.argv[1],(1187,1188))]:
    im=Image.open(file).convert('RGB')
    for num,box in zip(ids,[(740,780,940,950),(685,555,1024,965)]):
        path=out/f'p{num}.png'
        im.crop(box).save(path)
        assert Image.open(path).tobytes()==im.crop(box).tobytes()
