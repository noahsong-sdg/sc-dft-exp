# Retained-profile crossing-order signatures024

## Decision: ordering remains unresolved at the narrower sampled interval

At the saved coarse adaptive state Qs1.5171875, both k=0and kxi0=.0625determinants are negative. At the preceding freshly solved sample Qs1.515625both were positive. Their sampled sign-change intervals therefore narrow to **1.515625–1.5171875**, width.0015625inQs, but do not separate. Do not claim either a finite-wave precursor or proof that k=0is the first instability. This is a completed diagnostic of the previously missing signatures; it does not complete the physical reference or original validated stack goal.

## Verified evidence

Same64cells,16×16angles,64Matsubara terms, length8xi0,grading2,T/Tc=.2,kappa0=.7310923628 as checkpoint023. Exact saved converged adaptive profile, no interpolation or nonlinear solve.

|Qs|k=0sign|kxi0=.0625loaded sign|.0625relative sign|Field/Bc(0)|Field/Bc(T)|
|---|---:|---:|---:|---:|---:|
|1.515625(checkpoint023)|+1|+1|+1|1.375925340225|1.438048897933|
|1.5171875(new signatures)|−1|−1|−1|1.375923843256|1.438047333375|

The same-discretization.0625zero-field baseline is reused from the exact hashed checkpoint023search receipt and is positive. Signature times12.40s/12.35s, slower than some earlier~8ssamples under different laptop load; actual wall cost is reported. Profile convergence was established in the retained prior solve, not rerun here.

The field values are sampled branch values near a turning point, not bounds on the maximum or on the two instability fields. Raw determinant parities are not eigenvalue counts or positive-definiteness tests; missed/even crossings, unsampled waves and restricted polarization sectors remain open. Coarse resolution cannot establish joint-grid wave ordering. The16/24/32angular behavior remains nonmonotonic. No new stack, material-physics, cutoff/domain or independent-reference calculation ran; the~11.60%selected-point stack/coating separation stays provisional.

## Execution and root-cause scope

nb_order_024.py validates the converged65-node adaptive profile and source pins, validates the baseline receipt/operator identity, then calls HalfSpace.stability → native response → LAPACK signature for the two missing waves. Existing kernels and public scientific behavior are unchanged. The prior failure was a timeout after converging the nonlinear profile; splitting off just the missing signatures avoids repeating that expensive solve. No new numerical bug fix, speculative abstraction or proof machinery was needed. Existing output is rejected before input/native work and each signature is saved. The stale-output regression includes this runner.

## Reproduction, costs and checks

From repo root: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python research/srf/nb_order_024.py`. Existing Python/NumPy,gfortran/BLAS setup; temporary compilation included. Deliberately relocate tracked output before replay; default refuses overwrite. Inputs are project-generated profiles/signatures, unchanged privacy/input-rights scope. No installation or large download.

Science29.273614375s(external29.60s), peak RSS193,560,576bytes(~184.59MiB),zero swaps. Including20sdevelopment/check allowance and rounding, charge50/60s, **10s remain**. Older10s/37s/61s/112s/30s/30s/53s/33s/4s/5s/7s/5s remain separate. Cumulative native charge48087.9638246228s. Full external timer/receipt hash retained in costs_024.json. No scientific job remains running; Brave,Docker and unrelated workloads untouched.

Local focused stale-receipt and prior assembly-regression results retained in checks_024.txt. Current source/seed/baseline hashes, Python byte compilation and git diff --check passed. Full required public source gate recorded below after completion; no separate typecheck target.

## Next decisive step and stopping rule

The one cheap retained-state completion is now done. A further midpoint Qs1.51640625would require another nonlinear solve plus the two signatures, roughly50–70sunder the observed coarse-grid costs; it does not fit the current remainder. If pursued, use it to separate crossing intervals and then transfer a consequential sign-order difference to finer angular/joint resolution. If both signs continue to track together, report the unresolved ordering instead of treating repeated bisections as a discovery. Before committing a long cascade of coarse root refinement, decide how much this ambiguity could affect the reported field comparison; the present sampled field differences cannot serve as justified bounds. Independent reference acceptance, angular/cutoff sensitivity and wave minimization remain open. Full validated-goal compute cost is still unsupported.

Final source gate: [CI46577239661](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46577239661) passed at5c38f32: 1195 tests in 303.388s. Required native compiler checks and committed moment replay passed. Local focused2-test regression set passed in3.668s (33stale-runner subcases and retained-mode assembly test). Current source/seed/baseline hashes, Python byte compilation and git diff --check passed. No separate typecheck target. The scientific reference remains unaccepted.
