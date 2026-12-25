# What does the reader see below the eyes? · 26 December

Two readers misplaced even the [teacher's mouth](../2026-12-25-palm/README.md).
A wrong position might mean failure to localize a visible mark, a
feature inferred from context, or a mark too small to see at the
given scale. Cross presence of the nose slope with presence of the
lip seam. Include the intact teacher and repeat with a fresh pair
at twice the scale. An omission should selectively remove one
report if the reader sees the mark. A report on an empty face is
a false positive.

## Isolation

Use the hipgrain scene unchanged except for withholding the nose
mark or removing the mouth part **before** depth resolution. The
face is resolved again, including the skin previously covered by
the lip. These deliberately incomplete scenes are perception probes
and cannot enter the promotion gate.

| Code | Present | PNG SHA-256 prefix | F1 | Colour distance |
|---|---|---|---:|---:|
|29|both|807de3f23f4d|.330|35.3|
|74|mouth|52011335e26d|.330|35.3|
|03|nose|d4ae53184ee7|.329|35.3|
|51|neither|b6a4beb0bfc8|.329|35.3|

Each isolated render repeats in two external native PNG checks.
The nose changes only [658,661) × [315,322), the lip only
[673,682) × [352,354). Their disjoint changes together reproduce
the entire fourth image byte for byte in RGB. The alarms in the
table cannot establish recognition.

Three fresh unsuggested five-image reviews reported mainly stiff
clothing, head proportions, hair and missing garment overlaps.
None mentioned a missing mouth or nose, including on 51. The three
reported regions match the control exactly at (0,768), (896,512)
and (320,960). They cover skirt and cream fold, hair and sleeve,
and skirt in place of pink. No shoulder or bow edit follows.

## Recognition

Two new readers per scale. Order 74, 03, 29, 51, teacher and its
reverse. Window (560,195), 240 × 213. Same prompt asking whether
nose and mouth are visible, absent or uncertain and what expression
is conveyed. No locations or expected pattern supplied.

N = nose reported, M = mouth reported, – = neither clearly
identified. A tentative identification counts if a feature was
named. Unmentioned features do not count as explicit rejections.

|Image|Actual|Native forward|Native reverse|2× forward|2× reverse|
|---|---|---|---|---|---|
|74|M|N|M|M|M|
|03|N|–|–|N|M|
|29|NM|N|NM|M|NM|
|51|–|N|–|M|–|
|Teacher|NM|N|N|NM|NM|

Both native readers found the teacher nose and neither clearly
identified the teacher mouth. Both enlarged readers found both.
They also each reported a mouth on a different mouthless draft.
One native reader attributed a nose to the empty face. Calm and
neutral recur with and without marks, with some blank or serious
reads. This small comparison separates the visibility question
from broad expression. It cannot isolate scale from reader variation.
Keep both marks. Do not infer success from an unprompted review
or enlarge features on the strength of a single miss.

## Revisit the third report window

The repeated diagonal at (320,960) is on a teal skirt surface.
Check the light projected over it before changing the garment.
Scan rows for runs at least five samples wide, R above 155, B
above 90 and R minus G above 35, then above 45. This includes
some other warm colours. Compare the first run with the authored
left edge of the rose light, independently intersected with the row.

|y|Teacher first x at both thresholds|Hipgrain first x|Rose rim x|
|---:|---:|---:|---:|
|880|211|257|256.1|
|960|296|302|301.6|
|976|302–303|337|335.0|
|992|310|372|371.4|
|1008|317|390|389.3|

The guide comes close to the teacher bank at y960 then departs
rapidly. The widening discrepancy follows the authored boundary.
On the other bank the draft rim jumps from x426 to x510 between
y928 and y944. The main teacher run continues to x419 at both.
The [prism study](../2026-12-24-prism/README.md) established
crossing colours. Now separate the exit tangent of this one light
from the transverse spread of its last fold. Preserve the upper
crossing and compare the full arc before accepting a local change.

## Replay

From the project root use an isolated hipgrain from the
[palm replay](../2026-12-25-palm/replay.sh) or build it alone.

```bash
r=$(mktemp -d)
bash docs/evidence/2026-12-25-ear/render.sh "$r" hipgrain
bash docs/evidence/2026-12-26-read/run.sh "$r/hipgrain" "$r/read"
```
