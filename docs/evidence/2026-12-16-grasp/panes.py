"""Check both enlarged panes against their unscaled sources."""
import cv2
import numpy as np
import sys

draft,pair = sys.argv[1:]
comparison = cv2.imread(pair)[28:]
assert comparison.shape==(672,1348,3)
for image,pane in (("image.jpg",comparison[:,:672]),(draft,comparison[:,-672:])):
    original=cv2.imread(image)
    assert original.shape==(1024,1024,3)
    crop=original[740:964,720:944]
    assert np.array_equal(crop.repeat(3,0).repeat(3,1),pane)
print(pair,"both sources verified")
