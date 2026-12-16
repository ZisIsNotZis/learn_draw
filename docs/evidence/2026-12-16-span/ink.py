"""Only the three intended marks may differ after the shared rim is built."""
import sys
from xml.etree import ElementTree as ET


def paths(filename):
    result = {}
    for p in ET.parse(filename).iter('{http://www.w3.org/2000/svg}path'):
        key = p.attrib['id']
        assert key not in result
        result[key] = p.attrib
    return result


base,ink = map(paths,sys.argv[1:])
assert all(ink[name]==attrs for name,attrs in base.items())
assert ink.keys()-base.keys()=={'A-skirt-knee-rim-0','A-skirt-knee-rim-1',
                                'A-skirt-knee-tension-0','A-skirt-rolled-rim-0'}
print(len(base),'paths identical, four new runs')
