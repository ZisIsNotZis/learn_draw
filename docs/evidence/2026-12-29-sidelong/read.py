"""Keep the same checked reference and baseline, randomise labels for the new panel."""
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image
import numpy as np
import sys
base,out=map(Path,sys.argv[1:])
views=out/'views'
views.mkdir()
frames={}
shapes={}
for key in ('82','36','91','54'):
    root=base if key=='82' else out
    folder=root/key
    assert 'draft-fullres.png' in (folder/'report.txt').read_text()
    frames[key]=Image.open(folder/'draft-fullres.png').convert('RGB')
    shapes[key]={e.get('id'):e.get('d') for e in ET.parse(root/(key+'.svg')).iter()
                 if e.get('id','').startswith('fill-A-')}
for a,b,kind in [('82','91','lash'),('36','54','lash'),('82','36','pupil'),('91','54','pupil')]:
    ks=[k for k in shapes[a] if k.startswith('fill-A-'+kind+'-')]
    assert len(ks)==2 and all(shapes[a][k]==shapes[b][k] for k in ks)
    y,x=np.where(abs(np.asarray(frames[a],int)-np.asarray(frames[b],int)).max(2)>3)
    print(a,b,len(x),x.min(),x.max(),y.min(),y.max())
    assert x.min()>570 and x.max()<825 and y.min()>160 and y.max()<410
frames['27']=Image.open('image.jpg').convert('RGB')
for label,im in frames.items():
    im.crop((405,0,1024,505)).save(views/(label+'.png'))
