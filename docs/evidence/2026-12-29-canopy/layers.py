"""Which surfaces cover each ray, including surfaces behind visible locks?"""
from source.full import figure as f,assemble_full
from scripts.vector_visibility import depth_plane
faces=assemble_full.scene_faces(f.build())
for x,y in [(590,y) for y in (150,242,252,267,277,288)]+[(900,290),(900,375)]:
    u,v=x+.5,1024-y-.5
    stack={}
    for t,_,key in faces:
        signs=[(u-a[0])*(b[1]-a[1])-(v-a[1])*(b[0]-a[0]) for a,b in zip(t,t[1:]+t[:1])]
        if min(signs)<0<max(signs):continue
        a,b,c=depth_plane(t)
        stack[key]=round(a*u+b*v+c,4)
    print(x,y,sorted(stack.items(),key=lambda p:-p[1]))
