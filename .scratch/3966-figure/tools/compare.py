"""Verify the shipped side-by-side plate against the two shipped PNGs.

Usage: python tools/compare.py [--out NEW_PATH]

Nothing shipped is written. The plate is composed in memory from the two frozen PNGs and
compared pixel for pixel with study-comparison.png; the delta the README quotes is recomputed
from those same pixels. `--out` writes the composed plate to a path that must not exist, for
inspection only.

Exit 0 = kept SVG/PNG, trial PNG and the shipped plate all match their recorded hashes, and
the composed plate matches the shipped one pixel for pixel.
"""
import hashlib
import io
import sys
from pathlib import Path

import numpy as np
from PIL import Image

slice_dir = Path(__file__).resolve().parents[1]

# What was frozen. The plate is only meaningful if it is the artwork it names, and the delta
# below is only meaningful if it is measured between these two images.
FROZEN = {
    'kept/artwork.svg': 'c10f69d4c0c54e265d9e5a02a4c9aade4770b61ddf7db30917b6d58f4ed7efb2',
    'kept/artwork.png': '5ecff2cb6f394974d0f7cdce02d2c83e7a5c17ade41930e8dec7c08c76597127',
    'trial/artwork.png': '4f23d63521d797ab9284f3b9c68afeb7f491dc35e8ac2e780ebd49f5d21d6e52',
    'study-comparison.png': '5d47dbc6980fe4c32af180ebd9b0437bcbead0a20c07a78df96c6e256adc3561',
}
PLATE = 'study-comparison.png'


def require_frozen(path, label):
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    expected = FROZEN[label]
    if actual != expected:
        sys.exit(f'{label}: sha256 {actual} != frozen {expected} ({path})')


def compose(kept, trial):
    plate = Image.new('RGB', (1304, 640), '#f2f0ec')
    for x, img in [(0, kept), (664, trial)]:
        plate.paste(img.resize((640, 640), Image.Resampling.LANCZOS), (x, 0))
    return plate


def main(argv):
    out_path = None
    if '--out' in argv:
        i = argv.index('--out')
        if i + 1 >= len(argv):
            sys.exit('--out needs a path')
        out_path = Path(argv[i + 1])
        del argv[i:i + 2]
        if out_path.exists():
            sys.exit(f'--out must not exist: {out_path}')
    if argv:
        sys.exit(f'unexpected argument(s): {" ".join(argv)} (usage: tools/compare.py [--out NEW_PATH])')

    for label in ('kept/artwork.svg', 'kept/artwork.png', 'trial/artwork.png', PLATE):
        require_frozen(slice_dir / label, label)

    kept = Image.open(slice_dir / 'kept/artwork.png').convert('RGB')
    trial = Image.open(slice_dir / 'trial/artwork.png').convert('RGB')
    if kept.size != (1024, 1024) or trial.size != (1024, 1024):
        sys.exit(f'unexpected sizes: kept {kept.size}, trial {trial.size}')

    composed = compose(kept, trial)
    shipped = Image.open(slice_dir / PLATE).convert('RGB')
    if out_path is not None:
        composed.save(out_path)
        print(f'wrote {out_path} (inspection copy; the shipped plate is untouched)')

    if composed.size != shipped.size:
        sys.exit(f'composed plate is {composed.size}, shipped {shipped.size}; '
                 f'the shipped plate was left untouched')
    a = np.frombuffer(composed.tobytes(), dtype=np.uint8)
    b = np.frombuffer(shipped.tobytes(), dtype=np.uint8)
    differing = int(np.count_nonzero(a != b))
    if differing:
        sys.exit(f'composed plate differs from the shipped {PLATE} in {differing} bytes; '
                 f'the shipped plate was left untouched')

    fresh = io.BytesIO()
    composed.save(fresh, format='PNG')
    fresh_hash = hashlib.sha256(fresh.getvalue()).hexdigest()
    if fresh_hash == FROZEN[PLATE]:
        print(f'{PLATE} matches the shipped {fresh_hash[:8]}… byte for byte')
    else:
        print(f'{PLATE} pixels match the shipped file, but this Pillow writes them as '
              f'{fresh_hash[:8]}… (frozen {FROZEN[PLATE][:8]}…). The shipped file still holds '
              f'the frozen bytes and was not touched; PNG byte identity is toolchain-bound.')

    delta = np.abs(np.asarray(kept, dtype=np.int16) - np.asarray(trial, dtype=np.int16)).max(axis=2)
    y, x = np.where(delta > 8)
    bbox = (int(x.min()), int(y.min()), int(x.max()) + 1, int(y.max()) + 1)
    print(f'channel delta > 8/255: {len(x)} pixels, bbox={bbox}')
    print(f'no change below y=806: {not np.any(delta[806:, :])}')


if __name__ == '__main__':
    main(sys.argv[1:])
