"""Report the projected side rail of the shirt before occlusion."""
from source.full import figure as f
for v in f.build()['parts']['A-bodice-upper'].grid:
    x,y,z=v[-1]
    print(round(x,1),round(f.HEIGHT-y,1),round(z,3))
