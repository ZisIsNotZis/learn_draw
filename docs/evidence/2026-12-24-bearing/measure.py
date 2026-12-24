"""Measure projected support and compare the complete sheet grids across runs."""
import hashlib,json,sys
from pathlib import Path

if len(sys.argv)>1:
    a,b,c,d=[json.loads(Path(s).read_text()) for s in sys.argv[1:]]
    def changed(x,y):
        assert x.keys()==y.keys()
        return {k for k in x if x[k]!=y[k]}
    torso,cloth=changed(a,b),changed(a,c)
    assert torso==changed(c,d) and cloth==changed(b,d)
    assert torso.isdisjoint(cloth)
    assert torso=={"A-blouse-fall-far","A-blouse-fall-near"}
    assert cloth=={"A-skirt-front","A-underskirt"}
    print(sorted(torso),sorted(cloth))
else:
    from source.full import figure as f
    parts=f.build()['parts']
    def screen(pt):
        return (round(pt[0],2),round(f.HEIGHT-pt[1],2))
    def mid(row):
        return screen([(a+b)/2 for a,b in zip(row[0],row[-1])])
    top=parts['A-bodice-upper'].grid
    edge=parts['A-skirt-front'].grid[-1]
    knee=f.spread_over_knees(f.apron_point(1,f.APRON_KNEE))
    print("crest",screen(max(edge[:len(edge)//2],key=lambda p:p[1])),file=sys.stderr)
    print(mid(top[0]),mid(top[-1]),screen(knee),screen(min(edge,key=lambda p:p[1])),file=sys.stderr)
    print(json.dumps({k:hashlib.sha256(repr(v.grid).encode()).hexdigest()
                      for k,v in parts.items() if hasattr(v,'grid')}))
