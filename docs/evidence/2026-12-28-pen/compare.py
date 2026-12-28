"""Hold all visible colour regions, lights and field fixed between checks."""
import sys
from xml.etree import ElementTree as ET
def read(path):
    marks={}
    others=[]
    for el in ET.parse(path).iter():
        if el.get('data-class'):
            marks[el.get('id')]=el.attrib
        else:
            others.append((el.tag,el.attrib,el.text))
    return others,marks

old,a=read(sys.argv[1])
new,b=read(sys.argv[2])
assert old==new
print('non-mark elements',len(old),'marks',len(a),len(b))
print('lost',sorted(a.keys()-b.keys()))
print('added',sorted(b.keys()-a.keys()))
print('changed',sum(a[k]!=b[k] for k in a.keys()&b.keys()))
