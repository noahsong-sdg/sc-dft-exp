# Prospective saved-real-tile combined projection benchmark

This owner measures the actual H/G/square workload needed by the proposed
one-pass norm bound. It does not evaluate SCTK kernels, construct complete H/G,
adopt an inverse or certify a norm/physical response. Source is new and
historical benchmark/control/runtime files stay frozen.

## Matched execution path

`temperature_cross_projection_combined.parents` requires the accepted blocked
projection benchmark and persisted independent terminal recheck, replays its
rank-major benchmark and original matched resolvent context, and follows that
pinned parent chain to the ORIGINAL n-by-r compact-u.bin. U must share the
matched compact-state directory and exact shape. No U=AQ assertion is added.
C uses rank-by-n storage; U uses n-by-r storage; the loader explicitly transposes
U once into the rank-major factor. Treating their raw files alike would change G.

The NEW saved-cross-projection-combined-v1 control lists C, state, U, then the
two accepted raw kernel tiles. Dimensions/rank/stop/repeats and beta are strict.
The real context remains66867/67940 states, rank58,2K,first64 LEFT rows,
eight ordered repeats. Each variant resets H/G/squares/coverage; within-variant
repeats must be bitwise identical. Reference-first ordering is fixed, so do not
claim randomized timing, a confidence interval or precise cross-run comparison.

The separate variant runs the accepted blocked core twice (C*D and U^T), plus
an explicit square-sum pass with the same A normalization. The combined variant
runs the paired core once per tile with shared normalization. The two independent
kernel planes retain their input w/output1+Z normalization. Both variants include
positive input-D-weighted square accumulation in the timed work. Loading,
transposition, compilation, saving and independent readback are outside the
reported contraction timers but INSIDE the whole native terminal guard.

No factor compression, extra threads, changed precision, library substitution,
new kernels or adjusted physics/tolerance is introduced. Static reference
libraries/compiler remain pinned even though the paired loops do not call BLAS.

## Readback and nonvacuous acceptance

`cross_projection_combined_readback.check` compares ALL7,818,806 H coefficients
and ALL7,818,806 G coefficients, including unvisited zeros. It independently
reconstructs18 oriented coefficients per projection from original factors and
kernel planes with fsum. H applies output test-side D; G does not. Both use input
w/output Z exactly once. Four scalar checks independently recompute EVERY
weighted kernel square for two orientations and two variants using fsum.
Ordinary binary64 allowances match the historical1e-28+1e-10*absolute-scale
control policy; these are NOT outward enclosures of the physical operator.

The readback validates output sizes/finiteness/timing protocol and returns no
full H/G/norm/physical acceptance. A raw report has terminal_guard_pass=False.
Separate post-guard acceptance must check terminalPASS/receipt/manifest/source/
control/output identities and replay parent and persisted readback closure.
Do not accept solely from agreement between the two variants.

Tests compile and run the ACTUAL new benchmark on signed unequal dyadic
fixtures33/37,34/38,35/39 and a partially visited67/39 case. Every coefficient
and scalar is compared with Fraction. All remainder lengths and unvisited zero
columns are covered. Matching corruption in BOTH projection outputs must fail
original-factor controls; one-variant and scalar corruption, stale timing,
control/coverage, changed pinned U, fresh-root and owner/cwd boundaries are tested.

Initial fixture rejected a driver wiring error: C/state/U/kernel paths were
shifted, causing U to be read as a kernel and leaving U unloaded. Exact-size
boundary stopped before results. Explicitly loading U as n-by-r and both kernel
paths in their correct slots fixes the cause; all-G exact tests then passed.
No production material run encountered this source-development failure.

## Resource and prospective value decision

No run is admitted here. After full local checks and exact-source public CI,
a distinct manifest and public admission may allow ONE90s compile/run/readback
at a fresh root, quiet120continuous normal-pressure seconds,3GiB RSS/workspace,
single-thread environment, scoped caffeinate and existing disk/file/log stops.
Entire terminal guard (including failure) is charged; no automatic retry,
resume, cap increase or full-pass implication. Brave and unrelated jobs untouched.

U transposition, extra factors, H/G/baselines, kernel tiles and Python factor
readback all count toward peak RSS. Reporting only the core scratch would hide
real storage cost. Measure process and group peaks without adding overlapping
figures. No memory decrease or combined real-workload speedup is established.
Read-only parent preflight:3471pins,19.104279125109315s/36421632B additional.

Native35827.97162920688s/cap36500,672.02837079312s headroom unchanged. A90s
worst case would leave582.02837079312s. The preceding illustrative667.7s
combined CPU estimate is not a qualified forecast; it cannot admit a full pass.
The proposed saved test can reject a fusion advantage or show enough benefit to
motivate a SEPARATE whole-path forecast decision. A slow/unchanged result ends
this specific fusion premise; no open-ended block-size tuning campaign.

Even a faster saved test leaves rounding/formation/old C/nonlinear transport,
combined streamed fingerprint/checkpoint/owner/restart and material timing
qualification open. Full kernel construction is still an independent cost.
4K, physical current/normalization, reference,1% grids and public cold start
remain separate scientific gates. Goal incomplete.

Source verification: focused benchmark2 tests PASS2.536s; owner2 tests PASS0.012s.
`python3.13 research/macos_research_checks_v2.py` PASS860 tests256.983s.
All623 top-level research Python files compiled with py_compile(doraise=True);
moment_refinement.py and git diff --check PASS. Actual Fortran benchmark/core
compilation and execution are covered by the fixtures; no separate typecheck
configured. Preceding core source CI46295098897 PASS; new benchmark source
requires distinct exact-source CI before a real saved-tile run.
