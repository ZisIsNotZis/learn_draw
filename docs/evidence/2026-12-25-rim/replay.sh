#!/usr/bin/env bash
# Rebuild the six counterfactuals after restoring the shared seated study.
set -eu
mkdir -p .tmp
out=$(mktemp -d "$PWD/.tmp/rim.XXXXXX")
echo "$out"
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-25-rim
w=docs/evidence/2026-12-25-lids
b=docs/evidence/2026-12-25-globe
py=$PWD/.venv/bin/python
for v in arch pointed bowed wrap limbus wrapink fore; do
  bash docs/evidence/2026-12-25-ear/render.sh "$out" "$v"
  (
    x=$out/$v
    export PYTHONPATH="$x/$p:$x"
    joined=()
    case $v in pointed|wrap|wrapink|fore) joined=(--joined) ;; esac
    "$py" -B "$d/sections.py" "${joined[@]}"
    "$py" -B "$w/section.py"
    "$py" -B "$b/areas.py" "$x/$p/artwork.svg"
    case $v in
      pointed|bowed|wrap|fore)
        "$py" -B "$w/pose.py"
        "$py" -B "$b/exposure.py" --strict ;;
    esac
    case $v in
      arch|wrap) "$py" -B "$d/temple.py" ;;
      fore) "$py" -B "$d/temple.py" --front ;;
    esac
    case $v in wrapink|fore) "$py" -B docs/evidence/2026-12-24-wave/arc.py ;; esac
  )
done
bash docs/evidence/2026-12-25-canthus/plates.sh "$out" "$out/read" rim
"$py" -B "$d/field.py" image.jpg "$out"/{arch,pointed,bowed,wrap}/check1/draft-fullres.png
"$py" -B docs/evidence/2026-12-24-regard/colour.py image.jpg "$out"/*/check1/draft-fullres.png
"$py" -B "$d/swell.py" image.jpg "$out/fore/check1/draft-fullres.png"
