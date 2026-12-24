"""Verify review panes, support invariants and independent boundary samples."""
from pathlib import Path
import sys
from PIL import Image

root=Path(sys.argv[1])
teacher=Image.open("image.jpg").convert("RGB")
for x in (430,460,475,480,500,520,540):
    ys=[y for y in range(750,790) if max(teacher.getpixel((x,y)))<190]
    print(x,ys)
baseline=None
for v in "tideline kneerise apronreach thighturn spreadseat fanseat".split():
    folder=root/(v+"24")
    pair=Image.open(folder/"drape.png").convert("RGB")
    picture=Image.open(folder/"check1/draft-fullres.png").convert("RGB")
    for x,im in ((0,teacher),(634,picture)):
        assert im.crop((145,625,775,985)).tobytes()==pair.crop((x,28,x+630,388)).tobytes()
    def report(key):
        return (root/(v+"."+key)).read_text().splitlines()
    rows=[line.split() for line in report("support")]
    assert len(rows)==33 and all(row[4:6]==["1","1"] for row in rows)
    assert sum(int(row[3])>0 for row in rows)=={"kneerise":3,"spreadseat":6}.get(v,0)
    tilt=report("tilt")
    assert len(tilt)==15
    assert sum(not row.endswith("{}") for row in tilt)==(2 if v in ("kneerise","spreadseat") else 0)
    assert report("overlap")==["{}"]
    fixed=([row[-1] for row in rows],report("contact"))
    assert len(fixed[1])==9
    if baseline is None:
        baseline=fixed
    assert fixed==baseline
