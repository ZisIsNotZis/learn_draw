"""Compare dark-value distribution across the lower frame, regardless of material."""
import sys
from PIL import Image

for file in sys.argv[1:]:
    gray = Image.open(file).convert("L")
    assert gray.size == (1024, 1024)
    print(file)
    for top in range(624,1024,80):
        for cutoff in (100,130):
            print(top, cutoff, [round(sum(gray.crop((left,top,left+256,top+80))
                  .histogram()[:cutoff])*100/(256*80)) for left in range(0,1024,256)])
