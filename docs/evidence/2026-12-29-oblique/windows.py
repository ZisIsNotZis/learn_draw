"""Compare only native RGB windows of checked frames, without the teacher label."""
from pathlib import Path
from PIL import Image
import sys,numpy as np,hashlib
out=Path(sys.argv[1])
views=out/'views'
views.mkdir()
for code,folder in [('62','check'),('37','37'),('46','46'),('85','85'),('91',None)]:
    if folder:
        assert 'draft-fullres.png' in (out/folder/'report.txt').read_text()
    path=out/folder/'draft-fullres.png' if folder else Path('image.jpg')
    im=Image.open(path).convert('RGB')
    if code=='62':base=np.asarray(im,int)
    elif folder:
        y,x=np.where(abs(base-np.asarray(im,int)).max(2)>3)
        print(code,len(x),x.min(),x.max(),y.min(),y.max())
        assert x.min()>590 and x.max()<810 and y.min()>200 and y.max()<330
    view=views/(code+'.png')
    im.crop((405,0,1024,505)).save(view)
    print(code,hashlib.sha256(path.read_bytes()).hexdigest(),hashlib.sha256(view.read_bytes()).hexdigest())
