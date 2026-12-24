"""Isolate spacing along the ray from flare across it, using the original generator."""
import inspect
from source.full import figure

source = inspect.getsource(figure.stream_lights)
original = figure.stream_lights()
for name, terms in [("late",()),('control',()),('flare',('spread',)),('drift',('drift',)),('both',('spread','drift'))]:
    lines = []
    for line in source.splitlines():
        if name=="late":
            # Hold the incoming tangent and delay the exit by carrying the
            # second handle directly below the first.
            line = line.replace("(.31,.91)", "(.17,.91)")
        if any(line.strip().startswith(term+' =') for term in terms):
            # Offset only the outer bank's interior rhythm by half a fold.
            line = line.replace('phase','(-phase if name=="A-rose-stream" and side==1 and 0<i<2*folds else phase)')
        lines.append(line)
    scope = vars(figure).copy()
    exec('\n'.join(lines),scope)
    lights = scope['stream_lights']()
    assert lights[1:] == original[1:]
    rim = lights[0]['rim']
    if name != "late":
        assert rim[:60] == original[0]['rim'][:60]
    if name == "control":
        assert lights == original
    if name != "control":
        assert rim != original[0]["rim"]
    # Inspect vertices of the rounded bank below its entry.
    print("leftmost in lower frame", min((round(x,2),round(y,2)) for x,y in rim if y>=704))
    edge = rim[69:129:6][::-1]
    print(name, [tuple(map(round,p)) for p in edge])
    def side(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
    segments = list(zip(rim,rim[1:]+rim[:1]))
    print('proper crossings',sum(side(a,b,c)*side(a,b,d)<0 and side(c,d,a)*side(c,d,b)<0
          for i,(a,b) in enumerate(segments) for c,d in segments[:i]))
