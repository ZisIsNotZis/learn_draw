"""Put a paper strip over the eyes of both panes for a separate pose read."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from PIL import Image

pair, out = (Path(s).resolve() for s in sys.argv[1:])
# Native comparison of (460,0)–(960,510), with the standard caption.
original = Image.open(pair).convert("RGB")
assert original.size == (1004,538)
with tempfile.TemporaryDirectory() as root:
    html = Path(root)/"index.html"
    html.write_text(f"""<!doctype html><style>
    body{{margin:0;overflow:hidden}}
    /* Identical cards hide both eyes but leave the nose and jaw available. */
    .card{{position:absolute;top:270px;left:142px;width:186px;height:70px;background:#888}}
    .second{{transform:translateX(504px)}}
    </style><img src="{pair.as_uri()}"><div class="card"></div><div class="card second"></div>""")
    subprocess.run(["node",str(Path(__file__).with_name("plate.mjs")),
                    os.environ["CHROME_HEADLESS_SHELL"],str(html),str(out),root],
                   check=True,timeout=40)
result = Image.open(out).convert("RGB")
assert result.size == original.size
for x in (142,646):
    assert result.crop((x,270,x+186,340)).getextrema()==((136,136),)*3
    for a,b in ((0,270),(340,538)):
        assert result.crop((x,a,x+186,b)) == original.crop((x,a,x+186,b))
for a,b in ((0,142),(328,646),(832,1004)):
    assert result.crop((a,0,b,538))==original.crop((a,0,b,538))
