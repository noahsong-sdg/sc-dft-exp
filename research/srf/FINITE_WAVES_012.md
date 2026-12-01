# Bare-Nb finite-wave control 012

## Decision: continue targeted qualification

All six sampled finite waves at the retained lower zero-wave endpoint have positive determinant signs, matching their own zero-field baselines. No sampled finite-wave counterexample was found. This removes the specific unfinished control from checkpoint011; it does not qualify a global superheating threshold or the stack enhancement. The original validated scientific goal remains unfinished.

## What ran

The runner reads the exact hashed checkpoint011 profile at Qs=1.5125 and calls HalfSpace.stability → Transport.evaluate → native response, followed by Transport.signature (LAPACK). The existing nonlinear state is reused without interpolation or re-solving. Zero-field profiles use the same equilibrium bulk gap, mesh, temperature and cutoff. The settings are64 cells, length8 xi0, grading2,16×16 angles,64 Matsubara terms, T/Tc=.2, kappa0=.7310923628. The retained field is1.37591176165 Bc(0)=1.43803470628 Bc(T).

| k xi0 | Loaded determinant sign | Zero-field sign | Relative sign |
|---|---:|---:|---:|
| .0625 | +1 | +1 | +1 |
| .125 | +1 | +1 | +1 |
| .25 | +1 | +1 | +1 |
| .5 | +1 | +1 | +1 |
| 1 | +1 | +1 | +1 |
| 2 | +1 | +1 | +1 |

The inherited k=0 crossing lies between Qs1.5125 and1.51875. Its endpoint fields are not bounds on the maximum field. Determinant parity at isolated waves/endpoints does not prove positive definiteness, exclude even/missed crossings along the field branch, cover every wave, or establish arbitrary polarization sectors. The reference figure's approximate field-scale agreement remains qualitative. No new physical discovery or1% accuracy claim follows.

## Why this was the shortest useful computation

Checkpoint011 spent most of its budget re-solving nonlinear states, then timed out before finite-wave controls. The retained profile already provides every input the stability path consumes. Reusing it avoids repeating the expensive nonlinear solve; a new solver or kernel modification is unnecessary. This is a new focused runner, not a change in physical behavior. It rejects existing receipts before seed/native work, validates retained discretization and profile shape, records source/seed hashes, and saves each completed signature so a timeout preserves useful evidence. The stale-output regression now includes this runner.

## Cost, reproduction and verification

Command: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python research/srf/nb_modes_012.py` from the repository root. Requires the existing Python/NumPy and gfortran/BLAS setup; no installation. Compilation in a temporary directory is included. Input rights are unchanged: all inputs are project-generated profiles; no external dataset is redistributed. A fresh checkout can replay the runner after deliberately relocating its tracked output receipt; the default refuses overwrite.

Measured science99.521532875s, external wall99.67s, peak RSS198,148,096bytes (~188.97MiB), zero swaps. Each native mode evaluation took7.12–8.61s. JSON output is only a few KiB. A separately announced120s pilot is fully charged after a20s development/check allowance, rounded upward. Historical7s and5s remainders remain separate. Cumulative native charge45792.9638246228s. One scientific job at a time; no scientific process remains running. Brave, Docker and unrelated workloads were untouched.

Source/seed hashes were checked against current bytes; byte compilation and diff checks passed. The focused stale-receipt test result is retained in checks_012.txt. Full required source verification is recorded below after public CI.

## Next decisive work and limits

Before optimizing thickness, test whether bare-Nb mode ordering and its zero-wave crossing survive isolated spatial and angular refinement. Reuse the saved profiles as seeds and concentrate the wave search where sensitivity is largest. A single signature now has a measured ~8s cost on this discretization; a matched loaded/baseline pair is ~16s. Larger-grid and nonlinear refinement costs are not tightly bounded by this pilot, so no full-goal compute estimate is justified yet. A sign reversal under refinement would require revising the interpretation before further stack claims. The earlier ~11.60% selected-point stack/coating separation is unchanged and remains provisional; no stack calculation was rerun here.

Final source gate: [CI46543872242](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46543872242) passed at68fb1b8: 1194 tests in 306.938s. Required native compiler checks and committed moment replay passed. Local focused receipt regression1test passed in2.038s (18 runner subcases), source/seed hash checks, Python byte compilation and git diff --check passed. No separate typecheck target. Code checks do not establish physical accuracy.
