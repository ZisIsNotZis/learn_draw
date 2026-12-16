"""Remove only named background pairs. Keep every byte of the figure and sky."""
from hashlib import sha256
from pathlib import Path
import sys
import xml.etree.ElementTree as ET


def foreground(file):
    data = Path(file).read_bytes()
    ET.fromstring(data)
    lines = iter(data.splitlines(keepends=True))
    retained = []
    count = 0
    for line in lines:
        if line.startswith(b"<!-- A-field-"):
            name = line.split(b":")[0][5:]
            path = next(lines)
            assert path.startswith(b'<path id="'+name+b'" ') and path.rstrip().endswith(b'/>')
            count += 1
        else:
            retained.append(line)
    body = b"".join(retained)
    assert count and b'A-field-' not in body and b'fill-A-face' in body
    print(file, count, "field paths removed", len(body), sha256(body).hexdigest())
    return body


if __name__ == "__main__":
    assert len(sys.argv) == 4
    control, swell, curl = map(foreground,sys.argv[1:])
    assert control == swell == curl
