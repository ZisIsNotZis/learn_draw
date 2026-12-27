"""Read the teacher only. Print right-bank colour runs, not authoring values."""
import cv2
import numpy as np

im=cv2.imread('image.jpg')[:,:,::-1].astype(int)
for y in range(720,1021,20):
    r,g,b=im[y].T
    blue=(b>g+10)&(b>r+10)&(b<200)&(b>110)
    runs=np.flatnonzero(np.diff(np.r_[False,blue,False])).reshape(-1,2)
    print(y,[(int(a),int(z),tuple(map(int,im[y,(a+z)//2])))
             for a,z in runs if a>890 and z-a>=4])
