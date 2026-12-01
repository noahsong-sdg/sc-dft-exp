# Shifted-endpoint small-wave controls 016

## Decision: continue convergence work, with the missing pair now complete

At the24×24-angle positive zero-wave endpoint Qs1.51875, both sampled finite waves kxi0=.0625 and.125 have positive loaded and zero-field determinant signs. The previously incomplete.125 baseline is now completed without repeating its loaded evaluation. No sampled small-wave counterexample to the shifted zero-wave candidate was found. This is not a global stability proof, an angularly converged threshold, or a validated stack enhancement; the original goal remains unfinished.

## Verified evidence

Same64cells, length8xi0, grading2,64 Matsubara terms, T/Tc=.2 and kappa0=.7310923628 as the retained angular profile. Field1.375961573774Bc(0)=1.438086767441Bc(T). Its nonlinear profile was already converged in checkpoint014 and is reused exactly, with no interpolation or re-solving.

|kxi0|Loaded sign|Zero-field sign|Relative sign|
|---|---:|---:|---:|
|.0625|+1|+1|+1|
|.125|+1|+1|+1|

The.125 loaded signature is reused from the exact checkpoint015 receipt: input profile hash and native operator hashes are checked before reuse; that receipt itself is hashed into the new output. Only its missing zero-field signature is computed. The.0625 loaded/baseline pair is new. Both baselines use the same discretization, quadrature, equilibrium bulk gap, boundary conditions and zero current. The three native evaluations took15.08,15.22 and14.36s.

These are endpoint determinant parities, not positive-definiteness tests. They cannot exclude missed/even crossings along the field branch, waves outside or between samples, an arbitrary polarization sector, or a crossing shifted by further numerical refinement. The shifted zero-wave bracket1.51875–1.525 from checkpoint015 remains a sampled sign bracket; field endpoints do not bound the maximum field. No new root, joint spatial/angular refinement, additional angular level or stack calculation ran. The earlier~11.60% selected stack/coating separation remains provisional.

## Execution path and cost

nb_modes_016.py reads the retained profile from nb_upper_014.json, validates its settings and convergence, checks the reused signature's seed/operator pins, then calls HalfSpace.stability → native response → LAPACK signature. Existing kernels are unchanged. The runner rejects output overwrite before seed/native work and saves each completed signature. The stale-output regression covers it. This closes the actual missing calculation without repeating a nonlinear solve or the successful loaded.125 signature; no bug fix, abstraction layer or unrelated refactor was required.

Reproduction from repo root: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python research/srf/nb_modes_016.py`. Deliberately relocate its tracked output before replay; default refuses overwrite. Existing Python/NumPy, gfortran and BLAS setup, compilation included in a temporary directory; no new installation or large download. All inputs are project-generated states and signatures with unchanged privacy/redistribution scope.

Science46.888396084s, peak RSS192,036,864bytes (183.14MiB), zero swaps. Including20s development/check allowance and upward rounding, charge67/100s, **33s remain**. Older4s/5s/7s/5s remain separate. Cumulative native charge46510.9638246228s. Full external timer and receipt hash are in costs_016.json. Single scientific job; none remains running. Brave, Docker and unrelated workloads untouched.

Local focused stale-receipt regression results are retained in checks_016.txt. Python byte compilation, current source/input/reused-receipt hashes and git diff --check passed. Full required public CI is recorded after completion below. No separate typecheck target.

## Next decisive test

The biggest remaining reference uncertainty is angular threshold convergence, exposed by the checkpoint014 sign reversal. Compare one additional angular level at the two saved24×24-angle bracket endpoints, concentrating first on k=0; reuse saved states as Newton seeds and solve them again under the new quadrature. Then test finite waves on the resulting positive endpoint and perform a joint spatial/angular control if needed. Do not substitute another root digit for this sensitivity test. Current angular profiles cost roughly a minute per nonlinear solve plus15–20s per mode at24×24angles; the higher-level cost is not measured and a several-minute representative pilot is needed before a broader sweep. No full validated-goal compute estimate is yet justified.

Final source gate: [CI46551386463](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46551386463) passed at5839d13: 1194 tests in 215.845s. Required native compiler checks and committed moment replay passed. Local focused stale-receipt regression1test/24runner subcases passed in2.154s. Current source/input/reused-receipt hash verification, Python byte compilation and git diff --check passed. No separate typecheck target. Code regression results do not establish the physical threshold.
