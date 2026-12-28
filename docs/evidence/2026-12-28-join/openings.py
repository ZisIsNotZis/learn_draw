"""Read-only native sections. Coordinates in teacher space. Never imported by drawing code."""
import sys
import cv2
import numpy as np

# Seeds within the pale return above and below the curl, two sky slots
# beside the shoulder, belly, belt, skirt, exposed forearm and cuff.
seeds = dict(upper=(87,542),lower=(50,575),inner=(920,472),outer=(985,502),
             shirt=(730,632),belt=(700,704),lap=(649,854),
             arm=(869,719),sleeve=(828,525))

for path in sys.argv[1:]:
    a = cv2.imread(path).astype(int)
    assert a.shape == (1024,1024,3)
    print(path)
    for spread in (24,36,48):
        pale = ((a.min(2)>170)&(np.ptp(a,axis=2)<spread)).astype('uint8')
        for radius in (0,2):
            mask = cv2.erode(pale,np.ones((2*radius+1,)*2,np.uint8))
            _,labels,stats,_ = cv2.connectedComponentsWithStats(mask,connectivity=4)
            groups = {}
            for key,(x,y) in seeds.items():
                groups.setdefault(labels[y,x],[]).append(key)
            print(spread,radius,' '.join('+'.join(names)+('?' if not k else
                    '@'+','.join(map(str,stats[k,:4])) if 'lower' in names else '')
                    for k,names in groups.items()))
