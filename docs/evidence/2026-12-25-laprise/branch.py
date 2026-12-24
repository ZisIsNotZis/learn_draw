"""Follow the outer and inner banks of the rising return in material order."""
from source.full import figure as f

band=f.turned_band()
last=len(band.grid[0])-1
low=round(last*f.APRON_LOOP)
for i in (0,8,11,14):
    row=band.grid[i]
    print('row',i)
    for x in (710,730,750,770):
        hits=[]
        for j in range(low,last):
            a,b=row[j:j+2]
            if min(a[0],b[0])<=x<max(a[0],b[0]):
                t=(x-a[0])/(b[0]-a[0])
                hits.append((round(j+t,2),round(f.HEIGHT-a[1]-t*(b[1]-a[1]),1)))
        print(x,hits)
