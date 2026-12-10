# Candidate metadata-reader correction002

Local source gates PASS; source CI and a separate prospective fresh-root
runtime decision remain required. No material job is live. Candidate001's
8.555155666545033sFAIL remains charged; all failed files/source are preserved.

## Root cause and minimal fix

The actual initialization writer emits logical true as `' T'`. The new v1
Fortran string reader compared it directly with'T'; the hand-written small
fixture omitted the writer's whitespace. The guard stopped before old-gap
loading or Newton, so the failure did not test nonlinear convergence.

The v2 driver changes ONE line: compare trim(adjustl(line)) with'T'. This
matches the existing independent Python reader's strip operation. The true
initialization invariant and false/malformed-flag rejection remain enforced.
Removing the check would lose a real boundary; accepting additional logical
spellings is unnecessary for the canonical writer. No mathematical solver,
temperature, kernel, candidate, amplitude or tolerance is changed.

The failed source is manifest-pinned, so separate driver_v2/make/owner files
retain it unchanged. Owner changes only select the v2 source/make and exact
object closure. The readback and reduced nonlinear core are reused unchanged.
Source-built custom closure remains two objects; no historical objects used.

## Regression and adjacent path evidence

A real gfortran list-directed logical writer generates the metadata line.
The regression executes both freshly compiled readers: frozen v1 reproduces
the initialization-convention failure; v2 completes the nonlinear fixture and
independent readback. F and malformed flags still fail. The six inherited
nonsymmetric nonlinear/readback controls retain stale beta/context/trailer,
normal-root, nonfinite old gap, serialized amplitude and fabricated coefficient
checks. Five v2 owner controls retain provenance, fresh roots, build failures,
failed-linear-seed separation and terminal withholding.

Exact checks with Python3.13: research-local unittest
test_temperature_candidate_v2_driver test_temperature_candidate_v2_run:
12PASS2.257s. Repository offline discover -s research -p 'test_*.py' -v:
516PASS97.409s. Compile462maintained research/*.pyPASS; moment_refinement
exit0; fresh two-object native buildPASS0.758815416s, raw/
temperature-candidate-source-build-002/build-result.json. No separate configured
typecheck. Staged diff and public source CI must pass before runtime staging.

## Scientific/resource consequence

The original nonlinear-candidate question remains unanswered. A separately
admitted corrected-source attempt would retain exactly1/2meV starts, original
coefficient/branch/agreement controls, hard90s/3GiB/quiet120 and no automatic
retry. Current charged total28821.673175791595s/cap30000 leaves1178.326824208405s.
No cap increase, full native residual allocation,4K/enrichment/current run or
physical acceptance follows from this repair. Source gates/preparation/model/
publication are additional costs outside the guarded ledger. Full scientific
goal remains incomplete.
