"""Cross two compiled cloth treatments with the two complete light groups."""
from pathlib import Path
import sys
plate,out=map(Path,sys.argv[1:])
def split(path):
    text=path.read_text()
    start=text.index('<!-- A-rose-stream:')
    marker='style="mix-blend-mode:screen"/>'
    assert text.count(marker)==5
    end=text.rindex(marker)+len(marker)
    group=text[start:end]
    assert group.count('<path ')==group.count('<linearGradient ')==5
    return text[:start],group,text[end:]
before,old,after=split(plate/'repeat.svg')
top,new,bottom=split(out/'91.svg')
assert old!=new
(out/'64.svg').write_text(before+new+after)
(out/'27.svg').write_text(top+old+bottom)
