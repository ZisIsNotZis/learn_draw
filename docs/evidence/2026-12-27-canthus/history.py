"""One comparison per primary reader against exactly the same control."""
from pathlib import Path
from collections import Counter
import sys
from hashlib import sha256

root=Path(__file__).resolve().parents[1]
summary=Counter()
for name,base,trial in [('orbit','57','24'),('seat','38','71'),('palm','86','42'),
                       ('direction','25','73'),('reed','81','46'),('ruff','35','92'),
                       ('tide','64','27'),('coil','36','75'),('saddle','48','92'),
                       ('canthus','86','31')]:
    records={}
    for line in (root/('2026-12-27-'+name)/'checklists.txt').read_text().splitlines():
        plate,reader,*bits=line.split()
        if '-' not in bits:
            assert (plate,reader) not in records
            records[plate,reader]=bits
    readers=sorted(r for p,r in records if p==base)
    assert len(readers)==2
    for reader in readers:
        a,b=records[base,reader],records[trial,reader]
        if len(sys.argv)>1:
            control=Path(sys.argv[1])/('read'+reader[4:-1])/base/'draft-fullres.png'
            assert sha256(control.read_bytes()).hexdigest()=='f940d89faaf1c75c1e4b5902a8184549326cfd8f8c17f232006c26d6f101d8e4'
        delta=[key+str(j+1)+('+' if v=='1' else '-') for key,x,y in zip('ABCDEFm',a,b,strict=True)
               for j,(u,v) in enumerate(zip(x,y,strict=True)) if u!=v]
        print(name,reader,delta)
        summary['same' if not delta else 'changed']+=1
        for label,row in (('base',a),('trial',b)):
            summary[label+' E6']+=int(row[4][-1])
            summary[label+' affect']+=int(row[-1][-1])
print(summary)
