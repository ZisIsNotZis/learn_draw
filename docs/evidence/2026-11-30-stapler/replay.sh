#!/usr/bin/env bash
# Restore and verify the frozen studies without changing the evidence directory.
# Set CHROME_HEADLESS_SHELL as documented in README if Chrome is not auto-detected.
# Usage: bash replay.sh [EVIDENCE_DIRECTORY]
set -euo pipefail

if [[ $# -gt 1 ]]; then echo 'Usage: bash replay.sh [EVIDENCE_DIRECTORY]' >&2; exit 2; fi
here=$(cd -- "${1:-$(dirname -- "${BASH_SOURCE[0]}")}" && pwd -P)
repo=$here
while [[ ! -f "$repo/scripts/draw" ]]; do
  if [[ "$repo" == / ]]; then
    echo 'Cannot find scripts/draw above this evidence directory.' >&2
    exit 1
  fi
  repo=$(dirname -- "$repo")
done
cd "$repo"
evidence=${here#"$repo/"}
scratch=${REPLAY_TMP_ROOT:-.tmp}
mkdir -p -- "$scratch"
out=$(mktemp -d "$scratch/stapler-replay.XXXXXXXX")
trap 'rm -rf -- "$out"' EXIT
out_abs=$(cd -- "$out" && pwd -P)
export XDG_CONFIG_HOME="$out_abs/config" XDG_CACHE_HOME="$out_abs/cache" TMPDIR="$out_abs/tmp"
mkdir -p "$XDG_CONFIG_HOME" "$XDG_CACHE_HOME" "$TMPDIR"

python=python3
if [[ -x .venv/bin/python ]]; then python=.venv/bin/python; fi
printf 'Tool checkout: '; git rev-parse HEAD
if [[ -n $(git status --porcelain -- scripts/draw scripts/draw.py scripts/assemble.py scripts/vector_visibility.py) ]]; then
  echo 'Note: assembly tooling has local changes.'
fi
bundle="$evidence/study.bundle"
expected_refs=$(printf 'refs/tags/after\nrefs/tags/before\n')
refs=$(git bundle list-heads "$bundle" | cut -d' ' -f2- | LC_ALL=C sort)
if [[ "$refs" != "$expected_refs" ]]; then
  echo 'Expected the bundle to advertise only refs/tags/before and refs/tags/after.' >&2
  exit 1
fi

# A new repository makes verification independent of any objects or refs in this checkout.
git init --quiet "$out/versions"
git -C "$out/versions" bundle verify "$here/study.bundle" >/dev/null 2>&1 || {
  echo 'Bundle verification failed in an empty repository.' >&2; exit 1;
}
GIT_ALLOW_PROTOCOL=file git -C "$out/versions" fetch --quiet --no-tags "$here/study.bundle" \
  refs/tags/before:refs/tags/before refs/tags/after:refs/tags/after

for version in before after; do
  ref="refs/tags/$version"
  printf '%s: ' "$version"; git -C "$out/versions" rev-parse --verify "$ref^{commit}"
  git -C "$out/versions" show "$ref:$version.yaml" > "$out/$version.yaml"
  cmp "$out/$version.yaml" "$evidence/$version.yaml"
  printf '+ scripts/draw assemble %s.yaml -o %s.svg (in isolated scratch)\n' "$version" "$version"
  scripts/draw assemble "$out/$version.yaml" -o "$out/$version.svg"
  cmp "$out/$version.svg" "$evidence/$version.svg"
  printf '+ scripts/draw check %s.svg --outdir %s-check (in isolated scratch; no --ref)\n' "$version" "$version"
  scripts/draw check "$out/$version.svg" --outdir "$out/$version-check"
  cmp "$out/$version-check/draft-fullres.png" "$evidence/$version.png"
  printf 'Byte-identical YAML / SVG / full-resolution PNG: %s\n' "$version"
done

"$python" - "$out" "$evidence" <<'PY'
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET

import yaml

out, evidence = map(Path, sys.argv[1:3])
angles = ('2', '5', '8', '12', '19')


def require(condition, message):
    if not condition:
        sys.exit(message)


def tip_span(source):
    node = yaml.compose(source, Loader=yaml.SafeLoader)
    for key in ('parts', 'upper_arm', 'tip'):
        require(isinstance(node, yaml.MappingNode), f'Expected mapping containing {key}')
        matches = [value for name, value in node.value
                   if isinstance(name, yaml.ScalarNode) and name.value == key]
        require(len(matches) == 1, f'Expected exactly one {key} key')
        node = matches[0]
    require(isinstance(node, yaml.ScalarNode) and node.style is None
            and node.tag in ('tag:yaml.org,2002:int', 'tag:yaml.org,2002:float'),
            'Expected a plain numeric upper_arm.tip scalar')
    return node.start_mark.index, node.end_mark.index


before, after = [(out / f'{version}.yaml').read_bytes().decode('utf-8')
                 for version in ('before', 'after')]
i, j = tip_span(before)
a, b = tip_span(after)
old, new = before[i:j], after[a:b]
require(before[:i] == after[:a] and before[j:] == after[b:],
        'The YAML bytes outside parts.upper_arm.tip differ')
require((yaml.safe_load(old), yaml.safe_load(new)) == (19, 5),
        f'Expected the tip edit 19° -> 5°, got {old}° -> {new}°')
print(f'Only parts.upper_arm.tip changed: {old}° -> {new}°', flush=True)


def draw(*args):
    print('+ scripts/draw', ' '.join(str(a) for a in args), flush=True)
    subprocess.run(['scripts/draw', *args], check=True)


sheet = out / 'poses.svg'
draw('assemble', out / 'before.yaml', '--compare-tip', 'upper_arm', *angles, '-o', sheet)
subprocess.run(['cmp', sheet, evidence / 'poses.svg'], check=True)
print('Byte-identical comparison sheet SVG.', flush=True)

ns = '{http://www.w3.org/2000/svg}'


def read_svg(path):
    parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
    return ET.parse(path, parser=parser).getroot()


def canonical(element):
    return ET.canonicalize(ET.tostring(element, encoding='unicode'),
                           with_comments=True, strip_text=True)


root = read_svg(sheet)
require(root.tag == ns + 'svg' and len(root) == 1 + 2 * len(angles)
        and root[0].tag == ns + 'rect', 'Unexpected comparison sheet structure')
for index, angle in enumerate(angles):
    label, tile = root[2 * index + 1:2 * index + 3]
    require(label.tag == ns + 'text' and label.text == f'{angle}°',
            f'Comparison label {index + 1} does not match {angle}°')
    require(tile.tag == ns + 'svg' and tile.attrib.pop('overflow', None) == 'hidden',
            f'Expected a clipped nested SVG for {angle}°')
    # Only ignore the sheet's outer placement and namespacing of element IDs.
    for attribute in ('x', 'y'):
        require(attribute in tile.attrib, f'Missing panel {attribute} for {angle}°')
        del tile.attrib[attribute]
    prefix = f'pose-{index}-'
    ids = set()
    for node in tile.iter():
        if 'id' in node.attrib:
            identity = node.attrib['id']
            require(identity.startswith(prefix) and identity not in ids,
                    f'Bad panel ID for {angle}°: {identity}')
            ids.add(identity)
            node.set('id', identity[len(prefix):])

    # Author the control by replacing only the literal, without importing the compiler.
    control = out / f'pose-{index}.yaml'
    control.write_bytes((before[:i] + angle + before[j:]).encode('utf-8'))
    ordinary = control.with_suffix('.svg')
    draw('assemble', control, '-o', ordinary)
    require(canonical(tile) == canonical(read_svg(ordinary)),
            f'Comparison tile differs from an ordinary {angle}° assembly')
    print(f'Tile {index + 1} ({angle}°) matches its ordinary assembly.', flush=True)
PY
