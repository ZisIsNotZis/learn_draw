"""Report projected and depth landmarks from the assembled geometry."""
from source.full import figure
s = figure.build()["parts"]
for k in ("A-bodice-upper","A-far-arm","A-arm","A-skirt-teal"):
    g=s[k].grid
    for i in (0,len(g)//2,-1):
        print(k,i,[(round(x,1),round(1024-y,1),round(z,4))
                   for x,y,z in (g[i][0],g[i][-1])])
