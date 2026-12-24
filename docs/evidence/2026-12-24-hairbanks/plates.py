"""Check pair identity and locate the neutral field between blue locks."""
from PIL import Image
from pathlib import Path
from itertools import groupby
import sys
root = Path(sys.argv[1])
ref = Image.open("image.jpg").convert("RGB")
for v in ("tailwind","windeye","leeveil","leeeye"):
    folder = root/(v+"24")
    pair = Image.open(folder/"banks.png").convert("RGB")
    for x,im in [(0,ref),(512,Image.open(folder/"check1/draft-fullres.png").convert("RGB"))]:
        crop = im.crop((770,270,1024,760))
        assert pair.crop((x,28,x+508,1008)).tobytes()==crop.resize((508,980),0).tobytes()

# Use only the teacher for this test. Count light, nearly neutral runs
# bounded within the crop. A run can also be the white puff sleeve.
for y in (465,505,525,535,545,555,565,575,585):
    for tolerance in (16,26):
        def neutral(x):
            p = ref.getpixel((x,y))
            return min(p)>190 and max(p)-min(p)<tolerance
        spans = []
        for light,group in groupby(range(840,1024),neutral):
            xs = list(group)
            if light and len(xs)>3 and xs[0]>840 and xs[-1]<1023:
                spans.append((xs[0],xs[-1]))
        print(y,tolerance,spans)
