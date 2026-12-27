"""At native sample centres, what is directly behind each visible contour?
Use projected mesh triangles only. No drawing or reference input.
"""
from collections import Counter
import math
from source.full import figure as f, assemble_full
from scripts.vector_visibility import depth_plane

def audit(scene,front):
    faces=assemble_full.scene_faces(scene)
    hull=[p for tri,_,name in faces if name in front for p in tri]
    x0,y0,x1,y1=(op(q[i] for q in hull) for op in (min,max) for i in (0,1))
    layers={}
    for tri,_,name in faces:
        plane=depth_plane(tri)
        if not plane: continue
        a,b,c=plane
        start=max(y0,min(p[1] for p in tri))
        stop=min(y1,max(p[1] for p in tri))
        for j in range(math.ceil(start-.5),math.ceil(stop-.5)):
            y=j+.5
            hits=[x+(u-x)*(y-v)/(w-v) for (x,v,_),(u,w,_) in zip(tri,tri[1:]+tri[:1])
                  if min(v,w)<=y<max(v,w)]
            if not hits: continue
            assert len(hits)==2
            for i in range(math.ceil(max(x0,min(hits))-.5),math.ceil(min(x1,max(hits))-.5)):
                stack=layers.setdefault((i,f.HEIGHT-1-j),{})
                z=a*(i+.5)+b*y+c
                stack[name]=max(z,stack.get(name,-math.inf))
    hidden=Counter()
    for pos,stack in layers.items():
        winner=max(stack,key=stack.get)
        if winner not in front: continue
        below=max((n for n in stack if n not in front),key=stack.get,default='air')
        hidden[winner,below]+=1
    print(sorted(hidden.items()))
    return hidden

if __name__=="__main__":
    scene=f.build()
    panels={'A-blouse-fall-near','A-blouse-fall-far'}
    waist=audit(scene,panels)
    grip=audit(scene,{'A-hand','A-thumb',*(f'A-finger-{i}' for i in range(1,5))})
    for panel in panels:
        assert waist[panel,'A-waist-band'] and waist[panel,'A-bodice-upper']
        assert not any(key==panel and 'skirt' in below for key,below in waist)
    for part in ('A-hand','A-thumb'):
        assert grip[part,'A-skirt-teal'] and grip[part,'air']

    # Cross-check native totals against independently clipped opaque SVG fills.
    import sys
    from pathlib import Path
    from xml.etree import ElementTree as ET
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
    from sections import sections
    if len(sys.argv)>1:
        totals=Counter()
        for (key,_),n in (waist+grip).items():
            totals[key]+=n
        compiled={key:set() for key in totals}
        for node in ET.parse(sys.argv[1]).iter():
            key=node.get('data-part')
            if key not in totals or not node.get('id','').startswith('fill-'): continue
            for y,runs in sections(node.attrib['d']).items():
                for a,b in runs:
                    compiled[key].update((x,y) for x in range(math.ceil(a-.5),math.ceil(b-.5)))
        diff={k:len(compiled[k])-v for k,v in totals.items()}
        print('compiled minus mesh',diff)
        assert not any(diff.values()),diff
