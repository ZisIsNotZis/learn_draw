"""Audit the projected limits of opaque depth winners, before ink and light."""
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict


def bounds(file):
    owners = defaultdict(list)
    for path in ET.parse(file).iter():
        name = path.get('data-part')
        if name:
            for pair in path.attrib['d'].split():
                if pair not in ('M', 'L', 'Z'):
                    x, y = map(float, pair.split(','))
                    owners[name].append((x, y))
    for name, points in owners.items():
        x, y = zip(*points)
        yield name, min(x), max(x), min(y), max(y)


if __name__ == '__main__':
    for row in sorted(bounds(sys.argv[1])):
        if re.match(r'A-(face|eye|iris|lash|pupil|arm|hand|finger|thumb|neck|far-arm|skirt|blouse|belt)', row[0]):
            print(row[0], *[round(x, 1) for x in row[1:]])
