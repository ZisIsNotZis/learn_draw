#!/usr/bin/env bash
# The narrow secondary opening at the level of the sleeve binding.
set -eu
for i in 1281 1301 1302 1303; do
    y=$1/p$i
    scripts/draw compare image.jpg "$y/draft-fullres.png" --region 884,555,140,165 --zoom 4 -o "$y/07.png"
    .venv/bin/python - "$y" <<'PY'
from pathlib import Path
from PIL import Image
import sys
p = Path(sys.argv[1])
pair = Image.open(p/'07.png').convert('RGB')
assert pair.size==(1124,688)
for x,src in ((0,'image.jpg'),(564,p/'draft-fullres.png')):
    crop = Image.open(src).convert('RGB').crop((884,555,1024,720))
    assert crop.resize((560,660),Image.Resampling.NEAREST).tobytes()==pair.crop((x,28,x+560,688)).tobytes()
PY
done
