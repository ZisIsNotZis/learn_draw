from source.full import figure as f
s=f.build()['parts']['A-hair-underlock']
for i,row in enumerate(s.grid):
    if i>=40 and i%3==0:print(i,*[(round(x),round(f.HEIGHT-y)) for x,y,z in row])
