from pathlib import Path
import re,sys
from boundary import boundary
s=Path(sys.argv[1]).read_text()
out=re.sub(r'(<path id="fill-[^>]*? d=")([^"]*)"',lambda m:m[1]+boundary(m[2])+'"',s)
print(len(s),len(out))
Path(sys.argv[2]).write_text(out)
