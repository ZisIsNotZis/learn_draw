"""Check the sewn panel as a disk and account for every 3D boundary edge."""
from collections import Counter
from itertools import product
from unittest.mock import patch
from source.full import figure as f
from source.parts.frames import face_normal_z
from scripts.articulated_construction import Point,_segments_cross

def edges(ring):
    return zip(ring,ring[1:]+ring[:1])

def boundary(grid,j):
    piece=grid[f.TUCKS[-1][3]:]
    return (tuple(row[j] for row in piece)+piece[-1][j+1:]
            +tuple(row[-1] for row in piece[-2::-1])+piece[0][-2:j:-1])

def crossings(ring):
    points=tuple(Point(x,y) for x,y,z in ring)
    return [(i,j) for i,(a,b) in enumerate(edges(points)) for j,(c,d) in enumerate(edges(points))
            if j>i+1 and (i,j)!=(0,len(points)-1) and _segments_cross(a,b,c,d)]

far,knee,hip=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(hip[0]+dx,hip[1]+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        parts=f.lower_parts()
        cloth=parts['A-skirt-front']
        grid=cloth.grid
        assert grid[-1]==parts['A-underskirt'].grid[0]
        with patch.object(f,'rising_edge',lambda *args:0.):
            plain=f.lower_parts()
        base=plain['A-skirt-front'].grid
        assert grid[:-1]==base[:-1] and grid[-1][-1]==base[-1][-1]
        assert parts['A-skirt-teal'].grid==plain['A-skirt-teal'].grid
        assert all(a[:42]==b[:42] for a,b in zip(parts['A-underskirt'].grid,plain['A-underskirt'].grid))
        left=f.TUCKS[-1][2]-2
        rim=boundary(grid,left)
        panel=cloth.faces()[-(len(rim)-2):]
        assert not crossings(rim)
        assert all(face_normal_z(*tri)>0 for tri,_,_ in panel)
        directed=Counter(e for tri,_,_ in panel for e in edges(tri))
        assert max(directed.values())==1
        free={e for e in directed if e[::-1] not in directed}
        assert free==set(edges(rim))
        print(dx,dy,len(rim),len(panel),'old cut',crossings(boundary(grid,left+3)))
