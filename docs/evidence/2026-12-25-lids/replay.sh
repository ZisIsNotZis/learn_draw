#!/usr/bin/env bash
# Rebuild each portrait without the reference. Open it for comparisons only.
set -eu
mkdir -p .tmp
out=$(mktemp -d "$PWD/.tmp/lids.XXXXXX")
echo "$out"
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-25-lids
c=docs/evidence/2026-12-25-canthus
b=docs/evidence/2026-12-25-globe
py=$PWD/.venv/bin/python
for v in swing incline settle bothsoft arch tuckline quietarch; do
  bash docs/evidence/2026-12-25-ear/render.sh "$out" "$v"
  (
    x=$out/$v
    export PYTHONPATH="$x/$p:$x"
    "$py" -B "$d/section.py"
    "$py" -B "$d/clearance.py"
    "$py" -B "$d/separation.py" "$x/$p/artwork.svg"
    "$py" -B "$b/areas.py" "$x/$p/artwork.svg"
    "$py" -B "$c/edge.py"
    # The older control has a measured lash overhang at 29/4.
    if [[ $v != swing ]]; then
      "$py" -B "$d/pose.py"
      "$py" -B "$b/exposure.py" --strict
    fi
    "$py" -B "$b/reflection.py" >"$x/spot"
    "$py" -B docs/evidence/2026-12-24-lash/contact.py >"$x/contact"
    awk '$4!=$5{exit 1} END{if(NR!=18)exit 1}' "$x/spot"
    awk '$5<=0||$8<=0{exit 1} END{if(NR!=18)exit 1}' "$x/contact"
  )
done
bash "$c/plates.sh" "$out" "$out/read" lids
"$py" -B "$d/context.py" "$out/read" 1104=image.jpg "1105=$out/swing/check1/draft-fullres.png"
