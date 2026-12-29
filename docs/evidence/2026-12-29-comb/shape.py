from source.full import figure as f
p=f.build()['parts']
for key in ('temple','bangs'):
    ring=p['A-hair-'+key].outline
    print(key,len(ring),[(i,round(q.u),round(f.HEIGHT-q.v)) for i,q in enumerate(ring) if q.u>790 and i%3==0][:26])
for key in ('fall-right','underlock'):
    print(key,[(i,int(row[0][0]),int(f.HEIGHT-row[0][1]),round(row[0][2],3)) for i,row in enumerate(p['A-hair-'+key].grid[:13])])
