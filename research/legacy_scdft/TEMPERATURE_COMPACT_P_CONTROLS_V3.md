# Saved controls for the matched 2 K P qualification

The v2 qualification checks continuous versus split/restarted P bitwise, but
persists neither kernel tiles nor a partial-P control payload. A replay can
repeat the same contraction error. In simple terms, reproducing an answer
alone does not independently check its arithmetic.

Versioned compact_p_native_pass_v3.f90 saves the two already-computed 32-row
kernel tiles during the initial 64-row qualification and an identical copy of
final P as compact-partial-p.bin. Replay cannot overwrite those tiles; ordinary
segments save neither control tiles nor duplicate P. There is no extra kernel
sweep or change to accumulation, derivative tolerance, restart format or
coverage. Frozen v2 and its accepted build remain intact.

The existing frozen compact_tile_readback.controls can now check 21 selected
P coefficients independently using persisted kernel/state/Q data and Python
fsum, under its unchanged absolute-plus-sum-of-absolute-terms bound. This
checks contraction arithmetic, not independent kernel evaluation, every
coefficient, or a full operator norm. Future material acceptance must bind the
controls and verify duplicate P equals the actual checkpoint bitwise.

This is the smallest coherent fix: persist existing qualification intermediates
rather than recompute a kernel sweep or weaken independent checks. Extra disk
at the registered material size is about132 MB (two kernel tiles plus one P
copy); it adds no whole-matrix allocation. Actual material RSS remains unmeasured.
Existing qualification baseline/replay allocations remain. The separate controls
makefile/build owner changes only source selection to v3 and preserves the
20-source/reference-library/cache checks. The old accepted executable cannot
be relabeled as this source; a fresh qualified build is still required.

Native ordinary and 2 K thermal-tail fixtures preserve v2 P bitwise, pass all21
coefficient controls, preserve short-final-segment resume, and reject a corrupted
saved coefficient. Build-owner tests reject stale outputs, changed limits,
legacy/duplicate sources, missing reference libraries and wrong object sets;
actual make plans verify both pass selections and resist a source override.
Focused8 tests passed6.821 s. Required macOS suite:808 tests passed118.082 s.
All580 Python sources compiled; committed moment replay and diff whitespace
checks passed. No separate typecheck is configured. These include native
fixture builds, not a real-material v3 build or pilot.

Native ledger unchanged34970.24797341632 s/cap35300;329.75202658367925 s remain.
Source/fixture/preparation costs are additional. No job or watcher launched.
Full-space conditioning and physical response remain unqualified. Next require
exact public source CI, prospective fresh-build admission, and an independently
checked material pilot owner with complete matched 2 K provenance.
