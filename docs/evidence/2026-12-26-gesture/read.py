"""Read sustained dark lash and coloured iris runs through each globe."""
from itertools import groupby
from PIL import Image
import sys


def runs(span, test):
    for flag, group in groupby(span, test):
        if flag and len(row := list(group)) >= 3:
            yield row[0], row[-1]


for filename in sys.argv[1:]:
    print(filename)
    image = Image.open(filename).convert("RGB")
    for limit in (60, 85):
        for x in (625, 633, 640, 715, 724, 735, 745, 753, 764):
            def dark(y):
                r, g, b = image.getpixel((x, y))
                return max(r, g, b) < limit

            def pigment(y):
                r, g, b = image.getpixel((x, y))
                return b-g > 20 and b > 110 and g < 184

            print(limit, x, list(runs(range(235, 276), dark)),
                  list(runs(range(252, 307), pigment)))
