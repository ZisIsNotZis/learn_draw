# Vendored baseline modules — provenance

Two files in this directory are copies of published baseline code, taken unmodified so that a copy of
this slice can be rebuilt and audited outside the repository (the supervisor's check ran from
`/var/tmp`, and the first version of `verify.py` could not start there because it imported `limb` by
a path that only exists inside the checkout).

| file | copied from (baseline `origin/master` = `45e55c6`) | sha256 |
|---|---|---|
| `limb.py` | `.scratch/3279-original/limb.py` | `6cc0aebe0675dca1be6eab73af2a8345562076114cb5d6f891473ef994fc58d6` |
| `vector_visibility.py` | `scripts/vector_visibility.py` | `fa4c31acf8ffc622352d1feb192e4adddc7931be9cdfc046fda70b1f4d23d3fa` |

Both are **read-only here**: this slice does not patch them. What it adds is its own directory —
`seated/` — which imports them.

Verify against a checkout:

```sh
sha256sum .scratch/3283-seated/vendor/limb.py .scratch/3279-original/limb.py
sha256sum .scratch/3283-seated/vendor/vector_visibility.py scripts/vector_visibility.py
```

Both pairs must match. `verify.py` prefers the repository copies when a checkout is present and falls
back to these otherwise; either way the picture is the same, and the gate's reproducibility check
would fail if the two disagreed.
