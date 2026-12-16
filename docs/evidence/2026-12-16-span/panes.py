"""Verify magnified pairs against the same source rectangle on each side."""
from pathlib import Path
import sys
import cv2
import numpy as np

ref = cv2.imread('image.jpg')
for path in map(Path,sys.argv[1:]):
    draft = cv2.imread(str(path.parent/'check1/draft-fullres.png'))
    pair = cv2.imread(str(path))[28:]
    x,y,w,h = {1444:(720,460,240,240),1924:(0,710,320,300)}[pair.shape[1]]
    assert pair.shape==(3*h,6*w+4,3)
    for image,pane in ((ref,pair[:,:3*w]),(draft,pair[:,-3*w:])):
        crop = image[y:y+h,x:x+w]
        assert np.array_equal(crop.repeat(3,0).repeat(3,1),pane)
    print(path,'both panes verified')
