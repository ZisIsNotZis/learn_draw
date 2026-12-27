"""Within-reader comparisons against the unchanged Fan control, no smile contrast."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import sys

root=Path(__file__).resolve().parents[1]
pairs={'orbit':('57','24'),'seat':('38','71'),'palm':('86','42'),
       'direction':('25','73'),'reed':('81','46'),'ruff':('35','92'),'tide':('64','27')}
controls=[]
changes=Counter()
for study,(base,trial) in pairs.items():
    folder=root/('2026-12-27-'+study)
    records={}
    for line in (folder/'checklists.txt').read_text().splitlines():
        plate,reader,*bits=line.split()
        if '-' not in bits:
            assert (plate,reader) not in records
            records[plate,reader]=bits
    readers={reader for plate,reader in records if plate==base}
    assert len(readers)==2
    for reader in sorted(readers):
        a,b=records[base,reader],records[trial,reader]
        controls.append(a)
        diff=[k for k,x,y in zip('ABCDEFm',a,b,strict=True) if x!=y]
        changes.update(diff or ['same'])
        print(study,reader,diff)
print('differences',changes)
print('control F raw scores',Counter(max(0,r[5].count('1')-1) for r in controls))
for name,values in [('E6',[r[4][-1] for r in controls]),('expression',[r[-1][-1] for r in controls])]:
    print(name,Counter(values))
if len(sys.argv)>1:
    local=Path(sys.argv[1])
    for i,(study,(base,_)) in enumerate(pairs.items(),105):
        number=i+int(i>=107)
        path=local/f'read{number}'/base/'draft-fullres.png'
        print(study,sha256(path.read_bytes()).hexdigest() if path.exists() else 'absent')
