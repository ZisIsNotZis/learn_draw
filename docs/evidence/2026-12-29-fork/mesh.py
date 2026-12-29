from source.full import figure as f
parts=f.build()['parts']
for key in ('fall-right','underlock'):
    g=parts['A-hair-'+key].grid
    print(key,len(g))
    for i,row in enumerate(g):
        if 560<=f.HEIGHT-row[0][1]<=820:
            print(i,*[(round(x),round(f.HEIGHT-y)) for x,y,z in row])
