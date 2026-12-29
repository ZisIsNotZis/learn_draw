"""Native pigment lean, in pixels per ten rows. Not a pupil direction measurement."""
import numpy as np,sys
from PIL import Image
for path in sys.argv[1:]:
    rgb=np.asarray(Image.open(path).convert('RGB'),int)
    print(path)
    for x0,x1 in [(618,655),(700,771)]:
        r,g,b=rgb[254:301,x0:x1].transpose(2,0,1)
        for name,mask in [('rose',(b>g+12)&(g<175)&(r>160)&(r>b+28)),
                          ('blue',(b>r+40)&(b>g+28)&(g<160)&(b>125))]:
            y,x=np.where(mask)
            if len(x)<10:continue
            print(x0,name,len(x),round(float(x.mean()+x0),1),round(float(y.mean()+254),1),
                  round(float(np.polyfit(y,x,1)[0]*10),1))
