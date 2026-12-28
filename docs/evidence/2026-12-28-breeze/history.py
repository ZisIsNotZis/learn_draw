"""Recount the unchanged Return plate and the candidate it faced each time."""
from pathlib import Path
from collections import Counter
import sys
import hashlib
root=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(root/'scripts'))
from portrait_scores import anchors
digest='723af4a255c7c59284b60772702e3a58547f94ed1077cf32852968263ee74326'
if len(sys.argv)>1:
    assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()==digest
diff=Counter()
passes=Counter()
for study,key in [('return','32'),('pen','45'),('carpus','93'),('whole','36'),('canthus','65'),('breeze','27')]:
    here=Path(__file__).resolve().parents[1]/('2026-12-28-'+study)
    assert any(digest in line and key in line.split(digest)[0] for line in (here/'README.md').read_text().splitlines())
    rows=[line.split() for line in (here/'checklists.txt').read_text().splitlines() if line.strip()]
    for reader in 'AB':
        control,= [row[2:] for row in rows if row[:2]==[key,reader]]
        other,= [row[2:] for row in rows if row[0]!=key and row[1]==reader]
        flags=[axis+str(i) for axis,old,new in zip('ABCDEF',control,other)
               for i,(a,b) in enumerate(zip(old,new),1) if a!=b]
        diff.update(flags or ['identical'])
        passes.update(axis+str(i) for axis,items in zip('ABCDEF',control)
                      for i,v in enumerate(items,1) if v=='1')
        print(study,reader,anchors(control[:-1],control[-1]),flags)
print(diff,passes)
