"""Audit support, contact, and native comparison panes for both factors."""
from pathlib import Path
import sys
from PIL import Image

root=Path(sys.argv[1])
teacher=Image.open("image.jpg").convert("RGB")
base=None
pairs={}
for v in "fanseat lapdip kneeroll saddleroll lipweave deepweave".split():
    folder=root/(v+"24")
    pair=Image.open(folder/"saddle.png").convert("RGB")
    picture=Image.open(folder/"check1/draft-fullres.png").convert("RGB")
    for x,im in ((0,teacher),(634,picture)):
        assert im.crop((145,625,775,985)).tobytes()==pair.crop((x,28,x+630,388)).tobytes()
    def report(key):
        return (root/(v+"."+key)).read_text().splitlines()
    rows=[line.split() for line in report("support")]
    assert len(rows)==33 and all(row[3:6]==["0","1","1"] for row in rows)
    tilt=report("tilt")
    assert len(tilt)==15 and all(row.endswith("{}") for row in tilt)
    assert report("overlap")==report("cross")==report("selfcheck")==["{}"]
    assert len(report("contact"))==9
    if base is None:
        base=report("contact")
    assert report("contact")==base
    roll=[line.split() for line in report("roll")]
    assert len(roll)==15 and all(row[3:5]==["1","0"] for row in roll)
    pairs[v]=report("support")
assert pairs["fanseat"]==pairs["kneeroll"]
assert pairs["lapdip"]==pairs["saddleroll"]
for v in ("lipweave","deepweave"):
    assert pairs[v]==pairs["saddleroll"]
    assert (root/(v+".geometry")).read_bytes()==(root/"saddleroll.geometry").read_bytes()
for v in ("saddleroll","lipweave","deepweave"):
    folder=root/(v+"24")
    pair=Image.open(folder/"detail.png").convert("RGB")
    picture=Image.open(folder/"check1/draft-fullres.png").convert("RGB")
    for x,im in ((0,teacher),(514,picture)):
        enlarged=im.crop((355,712,610,889)).resize((510,354),Image.Resampling.NEAREST)
        assert enlarged.tobytes()==pair.crop((x,28,x+510,382)).tobytes()
