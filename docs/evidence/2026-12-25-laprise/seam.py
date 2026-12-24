"""Check that the woven stripe stays joined by full edges as the fold moves."""
from collections import defaultdict
from itertools import product
from pathlib import Path
from unittest.mock import patch
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-border'))
from motion import sample,garment
from source.full import figure as f

base=garment()
anchors=sample(base)
far,knee,hip=f.LAYOUT['lap_supports']
for joint,moves in [('knee',product((-12,-6,0,6,12),(-8,0,8))),('hip',product((-8,0,8),repeat=2))]:
    for dx,dy in moves:
        k=joint=='knee'
        x,y=knee if k else hip
        at=(x+dx,y+dy)
        with patch.dict(f.LAYOUT,lap_supports=(far,at,hip) if k else (far,knee,at),
                        seat_depth=f.LAYOUT['seat_depth']-(0 if k else dx)):
            moved=garment()
            result=sample(moved,anchors)
            assert len(moved)==len(base)
            assert all(hit for _,_,hit,_ in result)
            assert [c for _,_,_,c in result]==[f.BORDER_BLUE,f.PALE_BLUE,f.BORDER_BLUE]
            assert result[0][1]<result[1][1]<result[2][1]
            edges=defaultdict(set)
            triangles={}
            for i,(tri,colour,name) in enumerate(moved):
                if name!='A-underskirt' or colour!=f.BORDER_BLUE: continue
                triangles[i]=[frozenset(e) for e in zip(tri,tri[1:]+tri[:1])]
                for edge in triangles[i]: edges[edge].add(i)
            todo={next(iter(triangles))}
            visited=set()
            while todo:
                i=todo.pop()
                visited.add(i)
                for edge in triangles[i]: todo.update(edges[edge]-visited)
            print(joint,dx,dy,len(visited),len(triangles))
            assert len(visited)==len(triangles)
