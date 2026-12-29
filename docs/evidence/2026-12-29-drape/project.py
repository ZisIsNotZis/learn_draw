"""Check the new light against the unchanged extremities before rendering."""
from measure import read,overlap,sections,sys
from source.full import figure as f
mint=next(l for l in f.stream_lights() if l['name']=='A-mint-stream')
overlap(read(sys.argv[1]),sections(' '.join(f'{x},{y}' for x,y in mint['rim'])+' Z'))
