"""Cross the visible dark runs with emitted cloth ownership and screen light."""
from pathlib import Path
from xml.etree import ElementTree as et
import numpy as np,sys
from PIL import Image
from itertools import groupby
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union
svg,png=sys.argv[1:]
lit=np.zeros((1024,1024),bool)
owner=np.full(lit.shape,'-',dtype='U32')
for n in et.parse(svg).iter():
    light=n.get('style')=='mix-blend-mode:screen'
    if not light and not n.get('id','').startswith('fill-'):continue
    for y,row in sections(n.get('d')).items():
        if not 768<=y<1024:continue
        for a,b in union(row):
            sl=slice(max(0,round(a)),max(0,round(b)))
            if light:lit[y,sl]=True
            else:owner[y,sl]=n.get('data-part')[2:]
def mask(file):
    r,g,b=np.asarray(Image.open(file).convert('RGB'),dtype=int).transpose(2,0,1)
    return (b-r>30)&(b>g)&(g<115)
ref,study=map(mask,['image.jpg',png])
for y in range(768,1024,64):
    for x,end in ((40,320),(320,500),(500,750),(750,850)):
        box=np.s_[y:y+64,x:end]
        a,b=ref[box],study[box]
        train=owner[box]=='skirt-teal'
        print(y,x,int(b.sum())-int(a.sum()),a.sum(),b.sum(),train.sum(),(train&lit[box]).sum(),(b&~train).sum())
for y in range(788,1024,36):
    print(y,*[k+str(v[0])+'-'+str(v[-1]) for k,j in groupby(range(40,850),lambda x:owner[y,x]) if len(v:=list(j))>9])
    for z in (ref,study):
        print(*[(s[0],s[-1]) for k,j in groupby(range(40,850),lambda x:z[y,x]) if k and len(s:=list(j))>8])
