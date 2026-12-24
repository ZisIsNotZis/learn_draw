#!/usr/bin/env bash
set -euo pipefail
root=$(realpath "$1")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
o=docs/evidence/2026-12-25-taper
d=docs/evidence/2026-12-24
py=.venv/bin/python
logs=$(mktemp -d "$root/sections.XXXXXX")
echo "$logs"
# A fall on the old depth plane passes through the turned lining.
x=$logs/sink
mkdir -p "$x/$p"
cp -r "$root/stitch/$p/source" "$x/$p"
cp -r "$root/stitch/scripts" "$x/"
patch -p1 -d "$x" <"$o/sink.patch"
export PYTHONPATH=$x/$p:$x
if "$py" -B "$d-proportions/audit.py" --quick >"$logs/sink.log" 2>&1; then exit 1; fi
grep -F "('A-cuff-lining', 'A-hair-fall-right-shade'): 5" "$logs/sink.log"
for v in stitch fine back droop sliver hidden; do
  x=$root/$v
  export PYTHONPATH=$x/$p:$x
  "$py" -B "$o/guide.py" >"$logs/$v.guide"
  "$py" -B "$d-hairbanks/rows.py" >"$logs/$v.rows"
  "$py" -B "$d-lockdepth/route.py" >"$logs/$v.route"
  "$py" -B "$d-sleevewind/clearance.py" >"$logs/$v.areas"
  if [[ $v != stitch ]]; then
    "$py" -B "$d-proportions/audit.py" >"$logs/$v.audit"
    "$py" -B "$d-lockdepth/contact.py" >"$logs/$v.contact"
  fi
done
"$py" -B "$o/controls.py" "$logs"
