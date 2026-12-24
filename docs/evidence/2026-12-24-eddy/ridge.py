"""Follow the free edge from belt to far knee, before and after each drape."""
from source.full import figure as f

far,knee,hip=f.LAYOUT["lap_supports"]
grid=f.build()["parts"]["A-fold-cream"].grid
for i in range(f.TRAIN_BEND+1):
    raw=f.far_facing(i/f.TRAIN_BEND,0)
    actual=grid[i][0]
    assert f.settle(raw)==actual
    print(i,round(raw[0],1),*[round(f.HEIGHT-p[1],1) for p in (raw,f.compress(raw),actual)])
