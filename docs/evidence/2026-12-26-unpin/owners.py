"""Attribute missing spans to the foremost material station of the bow."""
from sections import sections, union, ET, sys
from source.full import figure, ribbon, assemble_full
from scripts.vector_visibility import visible_regions

chain = {}
for node in ET.parse(sys.argv[1]).iter():
    if node.get('data-part') in ('A-left-sleeve','A-left-cuff','A-far-arm'):
        for y,runs in sections(node.attrib['d']).items():
            chain.setdefault(y,[]).extend(runs)
bow = figure.build()['parts']['A-bow-ribbon']
stride = ribbon.STEPS*2*(len(bow.grid[0])-1)
names = [name for name,_ in ribbon.sections()]
faces = [(tri,dye,names[i//stride]) for i,(tri,dye,_) in enumerate(bow.faces())]
total = 0
for path,dye,name in visible_regions(faces):
    hit = {}
    for y,spans in sections(assemble_full._flip(path)).items():
        amount = sum(max(0,min(b,d)-max(a,c)) for a,b in union(spans)
                     for c,d in union(chain.get(y,[])))
        if amount:
            hit[y] = amount
    if hit:
        print(name,dye,min(hit),max(hit),round(sum(hit.values()),1))
        total += sum(hit.values())
print("overlap",total)
