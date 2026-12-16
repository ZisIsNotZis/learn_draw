"""Measure clear sky immediately below the lock, with an in-memory control."""
from PIL import Image
import numpy as np
import sys
from profile import nodes,spans

sky="A-local-composition-field"
lock="fill-A-hair-streamer"


def gap(paths,x):
    spans_at_x=list(spans(paths,x))
    edge=max(b for a,b,name in spans_at_x if name==lock)
    return sum(b-a for a,b,name in spans_at_x if name==sky and abs(a-edge)<1e-6)


def clear(paths):
    return np.array([gap(paths,x+.5) for x in range(125,456)])


old,new=map(nodes,sys.argv[1:3])
for paths,png in zip((old,new),sys.argv[3:5],strict=True):
    img=np.array(Image.open(png).convert("RGB"))
    widths=clear(paths)
    print("geometry",widths.min(),widths.max(),widths[-1])
    # The old sky is a single flat colour. Count that exact colour below
    # the drawn boundary at the trough; exclude the intentional hair ink.
    x=455
    bottom=max(b for a,b,name in spans(paths,x+.5) if name==lock)
    strip=img[round(bottom)+2:round(bottom)+62,x]
    print("sky in 60 rows",int(np.all(strip==[198,216,220],axis=1).sum()))

# Move only the crest down in a copy. A detected contact should reopen.
before=gap(new,455.5)
swell=next(e for e in new if e.get("id")=="A-field-swell")
swell.set("d"," ".join(f"{a},{float(b)+40}" if "," in token else token
                       for token in swell.get("d").split()
                       for a,b in [token.split(",") if "," in token else ("","")]))
after=gap(new,455.5)
print("lower swell",before,after)
assert before==0 and 35<after<37
