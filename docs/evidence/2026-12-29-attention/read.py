"""Bind neutral native windows to checked full frames and verify isolation."""
from PIL import Image
from pathlib import Path
import numpy as np,sys,hashlib
from xml.etree import ElementTree as ET
old,out=map(Path,sys.argv[1:])
blind=out/'views'
blind.mkdir()
def read(folder):
    assert 'draft-fullres.png' in (folder/'report.txt').read_text()
    return Image.open(folder/'draft-fullres.png').convert('RGB')
def compare(a,b):
    y,x=np.where(abs(np.asarray(a,int)-np.asarray(b,int)).max(axis=2)>3)
    if len(x):
        print(len(x),x.min(),x.max(),y.min(),y.max())
        assert x.min()>580 and x.max()<795 and y.min()>205 and y.max()<320
    else:print('unchanged')
def shapes(label):
    return {e.get('id'):e.get('d') for e in ET.parse(out/(label+'.svg')).iter() if e.get('id','').startswith(('fill-A-lash-','fill-A-pupil-','fill-A-glint-'))}
ids=('82','31','67','45')
frames={i:read(out/i) for i in ids}
compare(read(old/'check'),frames['82'])
for i,k,kind in [('82','31','lash'),('67','45','lash'),('82','67','pupil'),('31','45','pupil')]:
    a,b=shapes(i),shapes(k)
    keys=[key for key in a if kind in key]
    assert len(keys)==2 and all(a[key]==b[key] for key in keys)
    print(i,k,kind)
    compare(frames[i],frames[k])
frames['59']=Image.open('image.jpg').convert('RGB')
for key,frame in frames.items():
    frame.crop((405,0,1024,505)).save(blind/(key+'.png'))
    print(key,hashlib.sha256(frame.tobytes()).hexdigest())
