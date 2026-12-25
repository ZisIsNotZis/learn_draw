"""Compare isolated lower-face marks at native scale in the same window."""
import sys
import cv2

for path in ("image.jpg", sys.argv[1]):
    green = cv2.imread(path)[310:375, 620:735, 1]
    for limit in (190, 215):
        _, _, stats, _ = cv2.connectedComponentsWithStats((green < limit).astype("uint8"))
        print(path, limit)
        for x, y, w, h, area in stats[1:].tolist():
            if x and y and x+w < green.shape[1] and y+h < green.shape[0] and area >= 3:
                print(x+620, y+310, w, h, area, "minimum G", green[y:y+h,x:x+w].min())
