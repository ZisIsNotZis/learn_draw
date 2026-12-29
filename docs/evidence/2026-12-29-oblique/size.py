"""Factorial diagnostic: eye width and height about each pupil on the rolled head."""
import sys,math,dataclasses
from pathlib import Path
from source.full import figure as f,assemble_full
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-globe'))
import exposure

def project(scene,wide,tall):
    parts=scene['parts']
    angle=math.radians(f.LAYOUT['eye_roll'])
    c,s=math.cos(angle),math.sin(angle)
    for side in ('left','right'):
        points=parts['A-pupil-'+side].outline
        x=sum(p.u for p in points)/len(points)
        y=sum(p.v for p in points)/len(points)
        def seat(p):
            u=wide*((p.u-x)*c-(p.v-y)*s)
            v=tall*((p.u-x)*s+(p.v-y)*c)
            return f.Point(x+u*c+v*s,y-u*s+v*c)
        keys={'A-'+k+'-'+side for k in ('eye','lower-lid','upper-lid','socket','lash','iris','iris-deep','pupil','glint')}
        for name in keys:
            part=parts[name]
            parts[name]=dataclasses.replace(part,outline=tuple(map(seat,part.outline)))
        def line(mark):
            key,owner,weight,path,ink=mark
            if owner not in keys:return mark
            assert key not in scene['pressure']
            return key,owner,weight,tuple((q.u,q.v,z) for x,y,z in path
                                          for q in (seat(f.Point(x,y)),)),ink
        scene['sheet_marks']=tuple(map(line,scene['sheet_marks']))

if __name__=='__main__':
    code=sys.argv[1]
    scene=f.build()
    project(scene,*{'37':(.81,1.),'85':(1.,.81),'46':(.81,.81)}[code])
    assert set(scene['parts'])==f.declared_parts()
    faces=assemble_full.scene_faces(scene)
    exposure.yaw,exposure.roll=f.LAYOUT['head_turn'],f.LAYOUT['eye_roll']
    for side in ('left','right'):
        exposure.inspect(side,scene['parts'],faces)
    svg,info=assemble_full.render_svg(scene)
    (Path(sys.argv[2])/(code+'.svg')).write_text(svg)
    print(len(f.OBJECTS),info['marks'])
