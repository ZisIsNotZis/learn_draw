"""Track projected material boundaries and camera light over the exposed arm."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union

def read(path):
    data={}
    for e in ET.parse(path).iter():
        name=e.get('id','')
        if name.startswith('fill-') or name=='A-mint-stream':
            data[name]=sections(e.attrib['d'])
    return data

def overlap(data,light):
    for k in ('fill-A-arm-tone-d6aec2','fill-A-arm-tone-d9dfcd','fill-A-hand','fill-A-thumb',*[f'fill-A-finger-{i}' for i in range(1,5)]):
        spans=data[k]
        amount=sum(max(0,min(b,d)-max(a,c)) for y,row in spans.items() for a,b in union(row)
                   for c,d in light.get(y,[]))
        print(k,round(amount,1))
        assert amount==0, (k,amount)

if __name__=='__main__':
    for file in sys.argv[1:]:
        data=read(file)
        for y in (860,900,930,1023):
            print(y,*[(k,round(a),round(b)) for k,rows in data.items()
                      for a,b in union(rows.get(y,[])) if b>600 and
                      ('skirt' in k or k=='A-mint-stream')])
        overlap(data,data['A-mint-stream'])
