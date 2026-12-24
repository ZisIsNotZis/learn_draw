"""Check the factorial SVG controls and measure clipped cloth under each current."""
from collections import defaultdict
from spans import slices
from hashlib import sha256
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops

root = Path(sys.argv[1])
def svg(v):
    return (root/v/"artwork.svg").read_bytes()

# Each change must be exactly the renderer's named light blocks.
end = b"</svg>\n"
base = svg("bare").removesuffix(end)
assert svg("bare")==base+end and b"mix-blend-mode:screen" not in base
assert svg("both")==base+b"".join(svg(v)[len(base):-len(end)] for v in ("knee","hand"))+end
assert sha256(svg("both")).hexdigest()=="1ec08b4ce31ea6b0b926e20fe982085436bbd8be40ca25197ebe275655f49fa7"
groups = {"knee":{"A-rose-stream","A-ice-crest"},
          "hand":{"A-mint-stream","A-lime-rise","A-rose-return"}}
for v,keys in groups.items():
    assert svg(v).startswith(base)
    assert {e.get("id") for e in ET.fromstring(svg(v)) if e.get("style")=="mix-blend-mode:screen"}==keys

def frame(v):
    return Image.open(root/v/"check1/draft-fullres.png").convert("RGB")
for a,b in (("both","knee"),("both","hand"),("both","bare")):
    box = ImageChops.difference(frame(a),frame(b)).getbbox()
    assert box and box[1]>600,box
    print("changed bounds",a,b,box)

def measure(step):
    paths=list(ET.fromstring(svg("both")))
    totals=defaultdict(float)
    for group,names in groups.items():
        banks=[slices(node,step) for node in paths if node.get("id") in names]
        for node in paths:
            owner=node.get("data-part","")
            if not owner.startswith(("A-skirt","A-fold","A-far-reverse","A-underskirt","A-waist","A-arm","A-hand","A-finger","A-thumb")):
                continue
            for j,row in slices(node,step).items():
                union=[]
                for a,b in sorted(span for bank in banks for span in bank.get(j,())):
                    if union and a<=union[-1][1]:
                        union[-1]=(union[-1][0],max(b,union[-1][1]))
                    else:
                        union.append((a,b))
                for a,b in row:
                    if group=="knee":
                        totals[owner,"area"]+=step*(b-a)
                    totals[owner,group]+=step*sum(max(0,min(b,d)-max(a,c)) for c,d in union)
    return totals

if __name__=="__main__":
    rough=measure(1)
    fine=measure(.5)
    for owner in sorted({key for key,_ in fine}):
        print(owner,*(round(fine[owner,k],1) for k in ("area","knee","hand")))
    print("max area change",max(abs(fine[k]-rough[k]) for k in fine))
