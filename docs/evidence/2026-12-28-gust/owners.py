"""Verify the panes, arm and fingers in the compiled depth winners."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union

for file in sys.argv[1:]:
    print(file)
    rows={y:{} for y in (230,256,280,310,330,480,540,600,630,640,675,890,960)}
    for node in ET.parse(file).iter():
        key=node.get('data-part')
        if not key or not node.get('id','').startswith('fill-'): continue
        spans=sections(node.get('d'))
        for y,owners in rows.items():
            owners.setdefault(key,[]).extend(spans.get(y,[]))
    for y,owners in rows.items():
        print(y,sorted((round(a),round(b),key[2:]) for key,runs in owners.items()
                       for a,b in union(runs) if a<260 or b>570))

    # Test the reported detached colour by joining overlapping spans on successive rows.
    colours = {}
    for node in ET.parse(file).iter():
        if node.get('data-part')!='A-bow-ribbon' or not node.get('id','').startswith('fill-'):
            continue
        for y,runs in sections(node.get('d')).items():
            for key in (node.get('fill'),'combined'):
                colours.setdefault(key,{}).setdefault(y,[]).extend(runs)
    for key,rows in colours.items():
        groups = {}
        prior = []
        for y in range(min(rows),max(rows)+1):
            current = []
            for a,b in union(rows.get(y,[])):
                hits = {i for l,h,i in prior if l<b and h>a}
                root = min(hits,default=(y,a))
                groups.setdefault(root,[]).append((a,b,y))
                for other in hits-{root}:
                    groups[root].extend(groups.pop(other))
                    for run in prior+current:
                        if run[2]==other: run[2]=root
                current.append([a,b,root])
            prior = current
        print(key,'area and bounds',sorted([(round(sum(b-a for a,b,y in spans),1),
            round(min(a for a,b,y in spans)),round(max(b for a,b,y in spans)),
            min(y for a,b,y in spans),max(y for a,b,y in spans)) for spans in groups.values()],
            reverse=True)[:6])
