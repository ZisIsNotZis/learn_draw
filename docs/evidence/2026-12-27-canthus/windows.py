"""Measure connected background openings through the whole pose at native size."""
import cv2,numpy as np,sys
for path in sys.argv[1:]:
    rgb=cv2.imread(path)[:,:,::-1].astype(int)
    print(path)
    for name,(x,y) in [('swell',(100,420)),('under arm',(800,630)),('sky',(300,120)),('tie',(810,690))]:
        for tolerance in (20,25):
            mask=(np.max(abs(rgb-rgb[y,x]),axis=2)<=tolerance).astype('uint8')
            _,label,stats,_=cv2.connectedComponentsWithStats(mask)
            k=label[y,x]
            print(name,tolerance,*stats[k])
            if tolerance==20:
                for row in {'swell':(380,440,510,580,640),'under arm':(600,640,680,710),
                            'sky':range(170,411,20),'tie':(655,680,710,740,770,800)}[name]:
                    runs=np.flatnonzero(np.diff(np.r_[False,label[row]==k,False])).reshape(-1,2)
                    print(row,*[(int(a),int(b)) for a,b in runs if b-a>4])
