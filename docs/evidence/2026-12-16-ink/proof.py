"""Compare visible paths with their sources and check ink against local cloth."""
from collections import Counter
from xml.etree import ElementTree as ET
from source.full import figure as f, assemble_full as a
from PIL import Image, ImageColor
from dataclasses import replace
import sys


def records(scene):
    marks = a.mark_geometry(scene)
    assert len({name for name,*_ in marks})==len(marks)
    sheet = {name:ink for name,_,_,_,ink in scene["sheet_marks"]}
    return {name:(sheet.get(name,f.LINE_POLICY[cl][0]),cl,owner)
            for name,owner,cl,_,_ in marks}


def assert_export(tree,expected):
    for e in tree.iter():
        if not e.get("stroke"):
            continue
        name=e.get("id").rsplit("-",1)[0]
        color,cl,owner=expected[name]
        assert e.get("stroke")==color, name
        assert e.get("data-class")==cl and float(e.get("stroke-width"))==f.LINE_POLICY[cl][1]


def compare(old,new):
    changes=Counter()
    for p,q in zip(old.iter(),new.iter(),strict=True):
        assert p.tag==q.tag
        left,right=p.attrib.copy(),q.attrib.copy()
        if left.get("stroke")!=right.get("stroke"):
            name=p.get("id").rsplit("-",1)[0]
            changes[name]+=1
            del left["stroke"],right["stroke"]
        assert left==right
    return changes


scene=f.build()
expected=records(scene)
old,new=map(ET.parse,sys.argv[1:3])
assert_export(new,expected)
changes=compare(old,new)
print(len(changes),sum(changes.values()),dict(changes))
assert changes
try:
    assert_export(old,expected)
except AssertionError as err:
    print("stale ink detected",err)
else:
    raise AssertionError("old palette accepted")
if not any(name.startswith("A-skirt-") for name in changes):
    assert all(name.startswith(("A-bow-","A-nose","A-finger-","A-thumb-","A-lid-")) for name in changes)
    raise SystemExit

assert set(changes)=={"A-skirt-ridge"}|{"A-skirt-"+role+"-"+site
    for role in ("valley","lip") for site in ("knee","hip")}
# Change the material, holding marks and illumination roles constant.
parts=f.lower_parts()
key="A-skirt-teal"
for dye in (parts[key].front_fill,"#304060","#263945"):
    parts[key]=replace(parts[key],front_fill=dye,back_fill=dye)
    for name,owner,_,_,ink in f.lap_marks(parts):
        if owner!=key:
            continue
        sign=1 if "lip" in name else -1
        assert all(sign*(a-b)>0 for a,b in zip(ImageColor.getrgb(ink),ImageColor.getrgb(dye)))

# At the midpoint of each visible run, compare the browser's antialiased
# stroke to the base dye. Use only samples flanked by that same flat dye.
image=Image.open(sys.argv[3]).convert("RGB")
seen=set()
for e in new.iter():
    if not e.get("stroke"):
        continue
    name=e.get("id").rsplit("-",1)[0]
    if name not in changes and not name.startswith("A-skirt-pull-"):
        continue
    _,_,owner=expected[name]
    dye=ImageColor.getrgb(scene["parts"][owner].front_fill)
    pts=[tuple(map(float,t.split(","))) for t in e.get("d").split() if "," in t]
    eligible=[]
    for i,(x,y) in enumerate(pts[1:-1],1):
        a,b=pts[i-1]
        u,v=pts[i+1]
        dx,dy=(0,3) if abs(u-a)>abs(v-b) else (3,0)
        x,y=int(x),int(y)
        if 3<=x<1021 and 3<=y<1021 and all(image.getpixel((x+k*dx,y+k*dy))==dye for k in (-1,1)):
            eligible.append((x,y))
    if not eligible:
        continue
    xy=eligible[len(eligible)//2]
    ink=image.getpixel(xy)
    sign=1 if "lip" in name else -1
    print(name,xy,dye,ink)
    assert all(sign*(a-b)>0 for a,b in zip(ink,dye))
    seen.add(name)
assert seen==set(changes)|{"A-skirt-pull-10","A-skirt-pull-24"}
