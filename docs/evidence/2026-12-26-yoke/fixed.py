"""Check the cap recut does not move the skeleton, binding or hand."""
from importlib.util import module_from_spec,spec_from_file_location
from unittest.mock import patch
from source.full import figure as f
import sys

spec=spec_from_file_location('source.full.before_cap',sys.argv[1])
base=module_from_spec(spec)
sys.modules[spec.name]=base
spec.loader.exec_module(base)
for yaw in range(26,37):
    with patch.dict(base.LAYOUT, turn=yaw), patch.dict(f.LAYOUT, turn=yaw):
        assert base.arm_chain()==f.arm_chain()
        old,new=(m.build()['parts'] for m in (base,f))
        for key in ('A-right-cuff','A-left-sleeve','A-left-cuff','A-face'):
            assert old[key].frame==new[key].frame and old[key].outline==new[key].outline,key
        for key in ('A-arm','A-hand','A-thumb','A-far-arm','A-bodice-upper',
                    'A-skirt-front','A-bow-ribbon',*(f'A-finger-{i}' for i in range(1,5))):
            assert old[key].grid==new[key].grid,key
        assert old['A-right-sleeve'].outline!=new['A-right-sleeve'].outline
        print(yaw,'fixed')
