# Weighted angular slice001 — accepted sensitivity result

The alternative gap-first reconstruction did not reduce the paired-grid
spread at the registered band7 energy. Both methods retain the same signed
fine weights, frozen rank51 nodal gaps and full angular support.

| Reconstruction | Left thermal slice | Right thermal slice | Paired spread |
|---|---:|---:|---:|
| Interpolate coefficients (original) |9.685954449237623e-6|9.380123212989695e-6|3.20811906534739%|
| Interpolate gaps then coefficients |9.659670008270563e-6|9.349121129076768e-6|3.2674237614578994%|

The left/right contributions decrease0.27137%/0.33051%; their signed difference
increases1.54256%. This single-slice observation argues against interpolation
order alone explaining its discrepancy. It establishes neither the correct
reconstruction nor the cause of the whole-response discrepancy. No offgrid
native field was evaluated here and no gap was solved.

All32768 fine nodes are included,26692 carry nonzero weight;512 supported
nodal gaps per grid,14430 negative fine weights retained. Coefficient-first
reproduction errors are1.6940658945086007e-21 on each grid, below fixed
3.0409073820791284e-19/2.9541647184412416e-19 bounds. Independent native coarse
projection contraction matches the saved reference exactly on both grids.

Guard PASS2.564460708759725s; maximum individual47972352B (45.75MiB), sampled
group47808512B. Forecast<10s/256MiB met. No matched full-workflow memory or speed
claim. All1160 accepted closure identities/receipt/output/source checks pass.
438tests79.965sPASS,419PythoncompilePASS, moment_refinement/diffcheck/native
fixturesPASS. Source d5cb0d2 CI46212569732PASS; protocol9c117f9
CI46212600057PASS. Tests/staging/model work excluded from guarded wall.

Guarded campaign total25313.189581293464s of26100s;786.810418706536s remain.
Historical11357.646588s separate. No new admission or budget extension here.
The original whole-response paired spread2.8415% and all scientific gates stay
open. In particular, physical functional/normalization, full-space conditioning,
other temperatures, <=1% numerical uncertainty and public cold start are not
qualified. The campaign goal is not achieved.

Next: determine an affordable whole-response test of angular gap representation,
including the energy/band support and native field evaluation costs, before
admitting further computation. Do not infer a global correction from this slice
or repeat local edge probes as substitutes for the full uncertainty gate.

[Preregistered method](WEIGHTED_GAP_SLICE.md),
[manifest](weighted_gap_slice001_manifest.json),
[accepted result](weighted_gap_slice001_result.json).
