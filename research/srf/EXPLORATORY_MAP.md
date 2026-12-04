> **Latest evidence:** [first-loss searches and depth/frequency controls](FIRST_LOSS.md) supersede this note’s next-step/status statement; results below remain historical evidence.

# Three thicknesses, two scattering rates: selected controls survive

**Continue at 250 nm/2Gamma: the matching bulk negative witness now survives separate domain and angular controls.** See [matched-rate evidence](DOUBLED_BULK.md). At **539.596211mT and1.85K**, this candidate now has positive uniform mode, both k→0+ layer sectors and **all16 sampled finite waves** on24/48cells with16x32angles. Fresh24x48-angle equilibrium and controls of the weakest sampled wave in each layer also remain positive. This is fixed-field survival, not Bsh(d,ell), a continuous-wave minimum or real RF performance.

|Thickness, nm|Gamma; ell/xi=.5075|2Gamma; ell/xi=.2537|
|---|---|---|
|150|Unresolved: point budget|Unresolved: point budget|
|186.711|Qualified baseline reused; full sampled band positive|Unresolved: Newton line search|
|250|Coarse probes positive|Refined band positive; selected angular controls positive|

Gamma=3.095321319. Both150nm failures and the186.711nm/2Gamma failure are **nonconvergence, not physical instability**. The250nm/Gamma state has not received finer controls. Baseline responses were reused without recalculation.

## What survived

The remaining ten finite-wave checks reused the exact source-pinned equilibrium from `exploratory_fine.json`; no background shooting or completed waves were repeated. Seven newly computed modes survived before a warning-pressure stop; the final three coating waves then completed after fresh normal-pressure admission. The combined band contains seven Nb waves(.00390625–4) and nine coating waves(.03125–4). Maximum eigen residual3.03e-12 and Ward defect1.55e-13; all diagnostics and modes are finite.

For the angular control, only angular resolution changes. The qualified profile is a starting guess, not a frozen equilibrium: the initial residual4.70e-4 reconverges to1.37e-8, below the unchanged2e-8 tolerance. Uniform and endpoint checks are fresh; the selected finite waves are the smallest sampled eigenvalue in each layer on the completed finer band.

|Sector|16x32 angles|24x48 angles|Observed change|
|---|---:|---:|---:|
|Coupled uniform|+.003869139|+.003970603|+2.622%|
|Coating endpoint|+.125139192|+.125139537|+.000276%|
|Nb endpoint|+.005719492|+.006059366|+5.942%|
|Nb kxi=4|+.003839789|+.003839590|−.005198%|
|Coating kxi=4|+.009069516|+.009069548|+.000349%|

These are work-weighted eigenvalues on the same depth grid, not fields or physical error bars. Angular-control eigen residual is below8.91e-12 and finite-wave Ward defects below1.43e-13. Surface field matches within1e-10T; interface field changes273.444122→273.444992mT. **No angular sign reversal was observed.** The full16-wave band was not repeated at24x48angles, so a different angularly shifted minimum is not excluded.

![Exploratory fixed-field map](exploratory_map.png)

## Meaning and next decisive test

Thicker coating is a promising way to retain this field at stronger scattering. Three map cells remain unresolved, so neither a robust disorder trend nor an optimum thickness is established. The matching 2Gamma bulk control is now negative near 527.60 mT, with separate domain/angular controls preserving its sign: approximately 12 mT tested-state separation. See [complete evidence and updated phase costs](DOUBLED_BULK.md). Next locate first loss over field and wave number, with matched bulk controls and separate depth/domain/frequency sensitivity. A missed earlier mode, model correction or adverse bulk comparison could overturn the apparent advantage. The original validated goal remains open; numerical tests do not establish material accuracy.

## Execution, costs and replay

One worker and one BLAS thread; unchanged physics, boundary equations, Born tangents and tolerances. The direct fixed-field boundary and its physical stability Jacobian retain the prior regression qualification. Mac scientific memory peaked at **1.26GiB RSS** (1.30GiB footprint); Brave and unrelated workloads were untouched. Added charged time **35.54min**, including the pressure-interrupted attempt and a2.03s preflight failure; total map phase **79.11/120min**, leaving40.89min. The last three waves took223.14s and angular control1023.45s. Interrupted CPU/swap totals are unknown. No study remains running.

A resume path typo failed before computation; its input path was corrected and13 reused modes verified before retry. A header check initially used system Python without NumPy, then passed under the project venv. Neither changed scientific values.

`exploratory_wave_tail.json`, `exploratory_wave_completion.json` and `exploratory_angular.json` preserve raw modes, embedded exact protocols, source/parent hashes and failures. The angular artifact explicitly records the fine-profile seed and selected-wave overrides. `exploratory_followup_receipt.json` records monitors, costs and figure source; prior artifacts remain immutable. Extract the protocols to temporary files and run with the project venv from a pinned checkout, one BLAS thread and the repository resource guard; outputs refuse overwrite. Verify source/parent hashes,16 distinct expected waves, finite diagnostics and unchanged field. The final-commit full regression/native-build/moment-replay gate is linked on PR#11; passing software checks is separate from scientific validation.
