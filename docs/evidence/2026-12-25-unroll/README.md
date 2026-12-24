# Turn the lining over the shin

[Two supports](../2026-12-25-border/README.md) made the dark arcs at
x540 but left the mint face between them. On the hanging side the extra
length of the facing displaced both leaves equally. That kept the free
edge close to the turn in projection. Does letting the free leaf climb
back expose its reverse, and can both arcs then belong to one border?

## Three interventions

1. **Rewind** takes up three eighths of that added displacement at
   the free edge, linearly from the turn. This corresponds to the
   slack at row five, the end of the sewn stripe. It does not move the
   crease. The separate train stripe remains.
2. **Fall** adds vertical length to the crease. The load is proportional
   to the knee span, the fourth power of the sine across the hanging
   branch and the distance along it. It rises from zero at row five
   to full at the turn and runs out at the free edge. This keeps the
   first stripe fixed. If the train carries the second one, the deeper
   turn may hide it.
3. **Stitch** uses the same geometry as fall. Remove the train stripe.
   Wind the second stripe around the turn, joining the first by a
   three-column bridge one third of the way from knee to low loop.
   The two changes test a different assignment of the border as a
   whole. They do not isolate deletion from addition. All ink paths
   agree between fall and stitch.

The geometry describes a projected drape. The added length is supplied
by the model, with no conservation of material area.

## What survives the turn

| draft | x540 after ink, top to bottom | x580 cool interval | edge F1 / distance |
|---|---|---|---|
| teacher | navy 870–891, blue 895–929, navy 931–951 | 923–935 | — |
| 1070 pairedge | navy 867–899, mint 901–908, navy 916–941 | none | .328 / 39.3 |
| 1076 rewind | navy 867–896, blue 900–913, navy 916–941 | 908–914 | .328 / 39.2 |
| 1077 fall | navy 867–896, blue 900–944 | 908–937 | .328 / 39.3 |
| 1078 stitch | navy 867–896, blue 900–930, navy 932–944 | 908–928 | .330 / 39.2 |

Intervals use the previous colour tests, with G up to 78 for navy and
at least five consecutive samples. At 82 the teacher's first run at
540 extends to 893. No listed blue interval changes. At x450 every
study still has blue from the start of sampling at 770 through 826.
The teacher has blue at 796–822. Preserving an opening does not prove
its extent correct. Native pixels across x440–460, y765–849 agree
with pairedge. The hip window does change when the train stripe goes.

Each construction clears the changed facing against itself and the
other lower surfaces for fifteen knee and nine hip samples, including
neutral twice. The shared seam holds. In stitch the same barycentric
points chosen at (540.5,880.5), (540.5,908.5), (540.5,936.5) stay
visible among the lower garments in that order. All three belong to
the facing. The middle triangle faces backwards at every sample. A
16-unit knee drop with x fixed carries them down 11.4, 10.6 and 10.2
units respectively. The dyed cells are connected through shared
material edges.

## A connected stripe still misses the knee

At x490 the teacher has continuous navy from 812–923 under both colour
tests. In stitch only the train occupies 822–894 before ink or lights.
The facing is absent in that interval, so a wider stripe on it cannot
close the opening. At x500 the train alone occupies 822–877. At x520
the free return is already in front of the sewn border at 819–848.
This distinguishes missing cloth from occlusion. On the plain train
at x490 the ray moves from cell (24,16) at y825 to (28,18) at y875,
beside the knee pleat root (25,16). These are material cells in the
current model, not proof that the teacher shows a train stripe.

## Independent reads

Three fresh report-only readers flagged blunt hair and simplified
clothing. The upper-right window at (896,544) does contain hair, cuff
and arm. At (0,736) the contents are cream fold and train. At (288,896)
there is train under lights. These last two cannot locate a shoulder
or bow. Opposite orders (1077/1070/1078/1076 and reverse) produced
one slight enlarged preference for stitch with rewind close and one
for pairedge with fall close. Both whole comparisons were ties.
Retain stitch as a reversible cloth study only. Keep shortloop as the
whole control. Pause border edits. Check the rear hair and guided lock
against the sleeve opening, separating projection from depth before
making any change to the arm.

## Replay

The run reused pairedge. The three new isolated builds contain 22,903,
22,903 and 22,695 faces, with no missing objects or undeclared parts.
Each new build passed 11 tests in about 181 seconds.
The two native checks on each agree byte for byte. From the worktree root:

```bash
set -e
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/unroll.XXXXXX")
o=docs/evidence/2026-12-25-unroll
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
t=docs/evidence/2026-12-25-pleat/turn.py
py=.venv/bin/python
for v in pairedge rewind fall stitch; do
  bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v"
done
bash docs/evidence/2026-12-25-azure/pair.sh "$r" "$r/read" unroll
"$py" -B docs/evidence/2026-12-25-border/turn.py "$r" pairedge rewind fall stitch
"$py" -B "$o/compare.py" "$r"
for v in rewind fall stitch; do
  export PYTHONPATH="$r/$v/$p:$r/$v"
  "$py" -B "$t"
  "$py" -B "$t" --hip
done
"$py" -B "$o/proof.py"
"$py" -B "$o/bridge.py"
"$py" -B docs/evidence/2026-12-25-azure/cross.py
```
