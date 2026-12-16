"""Verify that both enlarged views come from the same crop in the original pair."""
from pathlib import Path
import sys
import cv2
import numpy as np

ref = cv2.imread('image.jpg')
for path in map(Path,sys.argv[1:]):
    draft = cv2.imread(str(path.parent/'check1/draft-fullres.png'))
    pair = cv2.imread(str(path))[28:]
    assert pair.shape==(560,2164,3)
    for image,pane in ((ref,pair[:,:1080]),(draft,pair[:,-1080:])):
        crop = image[680:960,60:600]
        assert np.array_equal(crop.repeat(2,0).repeat(2,1),pane)
    print(path,'both panes verified')
