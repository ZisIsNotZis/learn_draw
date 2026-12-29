"""Projected bank, before foreground cloth and light."""
from source.full import figure as f

for name, points, _ in f.field():
    if name not in ('A-field-bank','A-field-eddy-far','A-field-eddy-near'):
        continue
    ring=[(p.u,f.HEIGHT-p.v) for p in points]
    print(name)
    for x in (110,170,300,452,520,545,560,580,600,810):
        hits=sorted(round(b+(x-a)*(d-b)/(c-a),1)
                    for (a,b),(c,d) in zip(ring,ring[1:]+ring[:1])
                    if min(a,c)<=x<max(a,c))
        if hits:
            print(x,*hits)
