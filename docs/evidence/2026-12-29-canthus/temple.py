"""Native vertical-section endpoints of the temple lock at eye height."""
from source.full import figure as f
s=f.build()['parts']['A-hair-lock-right']
for i,row in enumerate(s.grid):
    x,y,z=row[0]
    if 235<=f.HEIGHT-y<=305:
        print(i,round(f.HEIGHT-y),*[round(q[0],1) for q in row])
