"""Verify that depth-clipped colour fields survive the change of nib."""
import sys
from xml.etree import ElementTree as ET

def fields(path):
    return [node.attrib for node in ET.parse(path).iter() if node.get('data-part')]

old,new=map(fields,sys.argv[1:])
assert old and old==new
print(len(old),'identical colour fields')
