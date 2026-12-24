"""Native, unannotated crops. Identical windows and pixel density throughout."""
from PIL import Image
from pathlib import Path
import sys
out=Path(sys.argv[1])
for pair in sys.argv[2:]:
    label,path=pair.split('=',1)
    im=Image.open(path).convert('RGB')
    assert im.size==(1024,1024)
    for i,box in enumerate(((595,226,795,323),(485,24,963,467))):
        file=out/f'{label}-{i}.png'
        im.crop(box).save(file)
        assert Image.open(file).tobytes()==im.crop(box).tobytes()
