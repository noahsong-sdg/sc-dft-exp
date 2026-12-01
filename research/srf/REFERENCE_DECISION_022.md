# Joint second-wave control and reference acceptance022

## Decision: continue the project; do not accept the bare-Nb reference yet

At the retained joint96-cell/32×32positive state Qs1.5125, the kxi0=.5loaded and zero-field determinant signs are both positive. Together with checkpoint021's.125pair and sampled k=0bracket1.5125–1.51875, this completes the two representative joint-wave controls. No sampled sign counterexample has appeared at the common positive state. However, the acceptance requirement is a threshold minimized over in-plane wave number with resolved numerical uncertainty, not selected positive endpoint parities. That gate remains open, and the original validated scientific goal remains unfinished.

## New verified result

Same96cells, grading2, length8xi0,32×32angles,64Matsubara terms, T/Tc=.2, kappa0=.7310923628 as the saved checkpoint020profile. Field1.375114218427Bc(0)=1.437201153674Bc(T). No nonlinear solve or interpolation runs.

|kxi0|Loaded sign|Zero-field sign|Relative sign|
|---|---:|---:|---:|
|.5|+1|+1|+1|

Loaded signature55.82s; matched baseline44.67s. The baseline uses the same discretization, equilibrium bulk gap, zero current, cutoff and boundary conditions. The.125pair is retained in checkpoint021, not repeated. Determinant parity does not prove positive definiteness, exclude even/missed crossings in field/wave, or cover untested polarization sectors. No broader wave search, new threshold root, frequency refinement or stack calculation ran.

## Acceptance assessment against research/TWO_WEEK_ACCEPTANCE.md

|Gate|Evidence checked|Current disposition|
|---|---|---|
|Bare-Nb nonlinear background|Retained profiles/history at16/24/32angles, spatial and joint controls; joint residuals~1e-10or smaller|Converged discrete states available; not a continuum error bound|
|Reference field conventions|Checkpoint011's inspected primary Figure2axis and independent equilibrium Bc(T)/Bc(0)=.956800107564|Approximate~1.44Bc(T)scale agreement; no precise published numeric acceptance tolerance|
|Angular convergence|At Qs1.51875the16/24/32sign sequence is−,+,−; sampled16/32brackets agree while24shifts|Unresolved, not monotonic convergence|
|Spatial/angular interaction|Joint lower+upper k=0signs and.125/.5matched pairs agree with the tested coarser controls; fixed-Qfield shift~.038%|Favorable sampled sensitivity, not a threshold error bound|
|Wave minimization|Two joint finite waves at one positive state; broader coarse-wave evidence in checkpoint012|Insufficient for a minimized threshold or exclusion of missed/even crossings|
|Cutoff/domain interaction|Earlier selected-state frequency/domain controls exist, especially for stack/coating|Not transferred into a complete joint bare-Nb threshold uncertainty estimate|
|Interface/coating and final comparison|Earlier clean ideal-model candidate and~11.60%selected-point separation, relevant near-Tc/component controls|Not qualified by bare-Nb checks; original stack/both-bulk comparison incomplete|
|Laptop reproduction/cost|Pinned public project-generated inputs, raw states/costs/failures, native compilation/replay and regressions|Representative work fits low memory; full validated-goal cost not yet bounded|

The response native path uses midpoint mu and azimuthal phi quadrature with uniform weights (response.f90 lines89–91). Prior16/24/32changes changed both angular directions together, so these runs do not identify which direction causes the nonmonotonic sign shift. Near-root conditioning, angular sensitivity and discretization remain possible explanations; no kernel bug or physical discovery has been demonstrated. The favorable field-scale agreement is not independent validation of every current/boundary/mode convention. No new literature novelty claim or engineering recommendation follows.

## Revised critical path

Stop adding isolated favorable points as a substitute for the acceptance gate. Next, use the retained profiles and existing stability assembly for a bounded threshold-and-wave search on a fixed stated discretization, recording the searched wave interval, resolution, first observed crossing and residuals. Adapt around any emerging finite-wave crossing; compare its field with the k=0candidate. The current two-wave check is a starting point, not a global exclusion. Then compare the candidate threshold under isolated quadrature/cutoff controls, including a way to distinguish polar from azimuthal sensitivity if the nonmonotonic behavior persists. Do not invent a numerical error bound from small fixed-Qfield shifts.

Reuse checkpoint012's existing six-wave coarse scan rather than repeating it. The cheapest new tranche targets unsampled wave intervals or a different near-crossing field state, chosen from that retained evidence, before paying for new joint nonlinear states. Coarse reconnaissance remains provisional and cannot qualify the joint threshold. Current measured signature costs are~8s(64cells/16angles),~27s(64/32),~45–56s(96/32); two new matched coarse-wave pairs would be roughly35s plus setup under comparable load. This is a planning estimate; a complete threshold search also requires nonlinear continuation and cannot be priced from those pairs alone. Full validated-goal time/compute remains unsupported. Reference acceptance must be an explicit scientific decision before further coating optimization.


## Execution, reproduction and costs

nb_mode_022.py validates/hash-pins the exact checkpoint020profile, checks its retained positive k=0sign, and calls HalfSpace.stability → native response → LAPACK signature at.5on loaded/zero-field profiles. Kernels and public physical behavior are unchanged. Existing output is rejected before input/native work; each completed signature is saved. The stale-output regression includes this runner. No demonstrated bug fix, unrelated refactor or proof layer was added.

From repo root: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python research/srf/nb_mode_022.py`. Existing Python/NumPy, gfortran/BLAS; temporary compilation included. Deliberately relocate tracked output before replay; default refuses overwrite. Project-generated profiles only, unchanged privacy/input-rights scope. No installation or large download.

Science102.949790500s(external103.08s), peak RSS193,560,576bytes(~184.59MiB), zero swaps. Including20s development/check allowance and rounding, charge123/160s, **37s remain**. Older61s/112s/30s/30s/53s/33s/4s/5s/7s/5s remain separate. Cumulative native charge47747.9638246228s. No scientific job remains running; Brave, Docker and unrelated workloads untouched. Full timer/receipt hash retained in costs_022.json.

Local focused stale-receipt regression results retained in checks_022.txt. Python byte compilation, source/seed hashes and git diff --check passed. Required full public source gate is recorded below after completion; no separate typecheck target.

Final source gate: [CI46574592687](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46574592687) passed atc55f8ad: 1194 tests in 273.232s. Required native compiler checks and committed moment replay passed. Local focused stale-receipt regression1test/30runner subcases passed in1.685s. Current source/seed hashes, Python byte compilation and git diff --check passed. No separate typecheck target. Scientific reference acceptance remains withheld.
