"""Compare horizontal colour groups in the two native images, including interruptions."""
import cv2
import numpy as np
import sys

def runs(row,y):
    r,g,b=row.astype(int).T
    if y<400:
        labels={'hair':(b-r>56)&(b-g>26)&(b>110),'skin':(r>219)&(g>209)&(b<221)&(r>b+12)}
    else:
        labels={'pale':(r>174)&(g>177)&(b>154)&(abs(r-g)<28)&(abs(b-g)<33),
                'pink':(r>140)&(r-g>65),'dark':(r<82)&(g<108)&(b<135),
                'mint':(r<154)&(g>174)&(g-r>48)&(b<202)}
    for name,mask in labels.items():
        edges=np.flatnonzero(np.diff(np.r_[False,mask,False])).reshape(-1,2)
        for a,z in edges:
            if z-a>=6 and z> (500 if y<720 else 0) and a<965:
                yield int(a),int(z),name

if __name__=='__main__':
    images=[cv2.imread(file)[:,:,::-1] for file in sys.argv[1:]]
    assert all(im.shape==(1024,1024,3) for im in images)
    for y in (160,220,280,305,325,345,370,410,450,480,510,540,570,590,610,630,650,680,710,740,780,820,870,940):
        for im in images:
            print(y,*(f'{k}{a}-{b}' for a,b,k in sorted(runs(im[y],y))))
