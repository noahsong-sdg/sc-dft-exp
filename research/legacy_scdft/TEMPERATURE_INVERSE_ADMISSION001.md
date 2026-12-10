# One matched 2 K inverse diagnostic

Source 03024404ff73b37557d40bd1b830362ad61d10a9 passed public
[CI 46266906611](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46266906611).
Exact `temperature_inverse001_manifest.json` binds 3158 input/source pins and
fresh `raw/temperature-inverse-2k-001`. The real staging preflight replayed the
accepted full residual and matched inputs in 8.8501009578 s, with process peak
RSS 78823424 bytes; this additional preparation cost is outside the guarded
attempt and is not a whole-study memory measurement.

Admit exactly one hard 180 s streamed matrix/correction/compact-state attempt,
after publishing this manifest. Existing native total 34926.579662707954 s,
cap 35300 s, remaining 373.420337292046 s; worst-case post-attempt remaining
193.420337292046 s. Conservatively charge the whole guarded duration despite
using saved native actions and no new kernel sweep. No cap extension.

Require 120 continuous normal-pressure seconds, existing 3 GiB group/workspace
limits, a sole owner or watcher, one-thread BLAS/OpenMP and scoped caffeinate.
Preserve and charge failure/timeout/pressure stops. No automatic retry, resume,
tolerance relaxation or deadline extension. This is compressed-model algebra
and preparation for a full-operator test, not a full-space conditioning proof
or physical response. Historical 8.05 K results do not qualify it.
