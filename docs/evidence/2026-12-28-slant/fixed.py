"""Ensure the field experiment holds every non-field path fixed."""
import sys
from xml.etree import ElementTree as et
def content(path):
    return [(x.tag, x.attrib) for x in et.parse(path).iter()
            if not x.get('id','').startswith('A-field-')]
a,b=map(content,sys.argv[1:])
assert a==b and len(a)>250
print('Unchanged non-field elements',len(a))
