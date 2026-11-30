# Temperature-bound compact-state response reader001

## Problem and traced path

The accepted2K rank58 residual point has a compact active state, while the old
response reader requires an8.05K-era reduced-candidate file. Renaming or padding
that file would lose its temperature/operator provenance. It is unnecessary to
interpolate: historical-reader preflight finds all134807active xi and dk values
EXACTLY equal to the native assignment geometry (66867LEFT/67940RIGHT).
compact_response_layout_preflight001.json records the counts and input hashes;
it is a layout preflight, not full parent recertification or a response result.

In plain terms, the cached band moments can describe the same states, but the
new gap must bring its own temperature and identity. The cache's constant-gap
controls remain cache controls; their temperatures do not set the candidate's
thermal coefficients.

## Small coherent change

compact_response_inputs.load reads the compact state's six-line metadata, beta,
counts/rank and lineage identifiers. It requires the named compact-state.bin,
exact payload shape, finite fields and valid positive beta. It compares every
active energy and quadrature weight against native_arrays(prepare), exactly.
Only then does it pad the gap into the existing two-side layout, with zeroes
solely in unused padding. No interpolation, new gap, Z reuse or operator solve.
It records that accepted provenance still MUST be established by the caller.
Metadata/contents alone do not establish equilibrium or an accepted ancestry.

anisotropic_moment_analysis_v3.py mechanically versions v2's unchanged
assignment/geometry/energy/support/orbit/cache replay, constant-gap controls,
thermal contraction, separate native single-state branch and reported averaging
bounds. It replaces only the reduced-candidate input read with the compact
adapter and records compact-state identities. Source is versioned because old
accepted runs pin earlier readers. Editing them would invalidate historical
closures; manufacturing a reduced-candidate result would falsely imply its
solver checks. Neither alternative is needed.

Before material use a prospective owner MUST recertify accepted2K candidate/
full residual/state ancestry and cache/receipt/input identities; merge without
conflicts; pin compact metadata/payload, native initialization, cache, new
reader/helper/dependencies/interpreter; require exact-source green CI; register
fresh root,60s/3GiB cap,120continuous-normal launch and scoped caffeinate. Capture
stdout in that root. Inspect actual terminal output, controls, all hashes and
receipt before adopting any diagnostic. This source admits no launch by itself.
No cap increase, kernel sweep or physical-result claim follows from the preflight.

Prospective question: fixed-support2K raw-second response, averaging change/bound,
mean-velocity closure and two-grid spread using the unchanged anisotropic gap.
A matched isotropic comparison requires a declared scientifically justified gap
choice; do not choose one to reproduce an experimental number. Such a diagnostic
still lacks conditioned solution error, current-functional/mass/vertex/geometry
qualification, continuum/grid bounds and4K. Its normalizing length must remain
unreported as an accepted physical penetration depth.

## Verification

Focused compact-input4tests PASS0.006s: active/padded mapping and own beta,
changed energy/weight (one ULP), truncated/nonfinite persisted state, stale
metadata/temperature/lineage. Full file/cache fixture1test PASS0.004s preserves
resolved support plus single-state branch and verifies stale receipt/changed
prospective input rejection. Existing earlier reader tests remain unchanged.
All667research Python files compile; moment_refinement and git diff --check PASS.
Full-suite outcome and source CI are recorded after terminal verification.
No configured separate typecheck. No material response or native study launched.
Native total35965.964857998624s/cap36500/headroom534.0351420013758s unchanged;
source/tests/read-only preparation/publication are additional costs. No memory
savings comparison or whole-response cost claim. Goal remains incomplete.

Final local gate: macos_research_checks_v2.py945tests PASS169.567s, including
compiled native fixtures. Source CI must be verified on the published commit
before a separately admitted material replay. No material launcher active.
