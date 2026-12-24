"""Native right-side study crops only. Keep the head and lap in the same frame."""
from pathlib import Path
from PIL import Image
import sys
root,folder=map(Path,sys.argv[1:])
folder.mkdir(parents=True,exist_ok=True)
for key,i in [('winglap',1163),('teacher',1164),('seaglass',1165)]:
    src=Path('image.jpg') if key=='teacher' else root/key/'check1/draft-fullres.png'
    crop=Image.open(src).convert('RGB').crop((435,0,1024,1024))
    dst=folder/f'p{i}.png'
    crop.save(dst)
    assert Image.open(dst).tobytes()==crop.tobytes()
