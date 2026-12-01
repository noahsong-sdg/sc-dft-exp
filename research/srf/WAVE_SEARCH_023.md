# Field/wave reconnaissance023 — crossing order unresolved

## Decision: continue one targeted ordering test, not a new sweep

On the existing64-cell/16×16-angle discretization, the first observed negative determinant signs at kxi0=0,.015625,.03125,.0625all fall in **Qs1.515625–1.51875**. Larger sampled waves remain positive through the upper point. Thus this search narrows a possible competing-mode region, but does not separate the zero-wave and long-wave crossing order or qualify the physical threshold. The bare-Nb acceptance gate and original validated stack goal remain open.

A newly solved adaptive state at Qs1.5171875is retained, but its stability calculation timed out. The cheapest next decisive computation is its k=0and.0625signatures, reusing existing same-discretization baselines. No new nonlinear solve is needed. This is a concrete missing dependency, rather than another request to accumulate positive endpoint samples.

## Search domain, resolution and evidence

Same T/Tc=.2,kappa0=.7310923628,64Matsubara terms, length8xi0,grading2. Momentum samples1.5125,1.515625,1.51875; midpoint freshly solved from the retained lower state. Finite waves are logarithmically spaced from.015625to2in factors of2, including all existing checkpoint012waves. Existing loaded lower-state signatures and zero-field baselines are reused only after receipt/profile/operator hash checks. Two new long-wave baselines and lower signatures were needed. Baselines are positive at all eight waves.

|kxi0|Qs1.5125|Qs1.515625|Qs1.51875|
|---|---:|---:|---:|
|0|+|+|−|
|0.015625|+|+|−|
|0.03125|+|+|−|
|0.0625|+|+|−|
|0.125|+|+|+|
|0.25|+|+|+|
|0.5|+|+|+|
|1|+|+|+|
|2|+|+|+|

Field/Bc(0)at the three momentum samples:1.375911761646,1.375925340225,1.375916813903. The field is not monotonic across these points; endpoint fields do not bound the turning-point maximum. Midpoint nonlinear residual1.52689e-11. The adaptive state has residual9.99867e-13; its field and full profiles are retained in nb_order_023.json, but no new signature is claimed from the interrupted call.

The table records raw determinant signs; all finite-wave baseline signs are positive, so relative signs coincide. It is not an eigenvalue count or positive-definiteness proof. First observed negative parity need not equal the first physical instability: missed/even crossings in field or between waves remain possible, waves below.015625/above2are unsearched, and polarization sectors are limited by the existing operator. No continuum/angular/cutoff convergence or finer-grid wave minimization follows. The nonmonotonic16/24/32angular sequence still applies. No stack calculation ran;~11.60%selected-point separation remains provisional.

## Failure, root-cause fix and regression

The first attempt spent21.267scomputing missing baselines, then failed while copying a retained zero-wave signature. It called dict(wave=0, **saved_mode, reused=True), but saved_modealready containedwave. Python rejects the duplicate keyword. In simple terms, the runner supplied the same label twice; the numerical kernel did not fail. The fix copies the saved mapping and adds onlyreused=True, preserving the existing wave/sign metadata. This is the smallest coherent fix; changing receipt formats or the numerical operator would add unnecessary scope. Exact failed source bytes are retained in nb_search_023_failed.py.txt, bound by the failed receipt hash.

The retry reused the newly completed baselines after checking their inputs/operator pins. A regression executes the actual runner orchestration with retained pre-existing receipts and lightweight mocked native work, covering both reused zero-wave endpoints, the fresh midpoint and all wave labels. It would fail on the duplicate-key path. The stale-output test covers both new runners. Adjacent invariants checked: retained source/profile pins, unchanged saved evidence, correct field/wave labels, incremental output and rejection before missing-input/native work. No kernel, physical model or public scientific behavior changed.

The adaptive ordering attempt converged its profile but the45ssoft alarm interrupted the first signature during native execution. Actual46.107sis fully charged. The receipt reports the timeout; no result is inferred from work that returned no retained signature.

## Reproduction, costs and checks

From repo root, single-thread BLAS: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python research/srf/nb_search_023.py`, followed by the same command fornb_order_023.py. The search explicitly reuses its preserved failed-baseline receipt; that receipt is part of the reproducible inputs. Deliberately relocate the corresponding tracked output before replay; default refuses overwrite. Existing Python/NumPy,gfortran/BLAS, temporary compilation included. All profiles are project-generated, unchanged rights/privacy scope; no installation/large download.

Costs: failed attempt21.266573291s; successful search202.460027708s; adaptive attempt46.106874709s; total science269.833475708s. Peak stage RSS197,312,512bytes(~188.17MiB),zero swaps. Including20sdevelopment/check allowance and rounding, charge290/300s, **10s remain**. Older37s/61s/112s/30s/30s/53s/33s/4s/5s/7s/5s remain separate. Cumulative native charge48037.9638246228s. All stage external timers and receipt hashes in costs_023.json. One scientific job at a time; no scientific process remains running. Brave,Docker and unrelated workloads untouched.

Local focused regression results retained in checks_023_final.txt (earlier check also preserved). Python byte compilation,current source/input/reused-baseline/failed-source hash verification and git diff --check passed. Required full public source gate is recorded below after completion; no separate typecheck target.

## Next test and stop condition

Evaluate k=0and.0625on the retained Qs1.5171875profile (~18–22splus setup under comparable load). If the signs differ, their discrete crossing intervals separate and one mode orders earlier; transfer that consequential test to finer quadrature/joint resolution before a physical conclusion. If both signs agree, ordering remains tied within a narrower interval; report that resolution limit and choose the next refinement by its possible effect on the field comparison. The same-mode zero-field.0625baseline already exists and must be reused with hash checks. Do not rerun the completed three-state/eight-wave table.

This coarse search is useful reconnaissance, not bare-Nb reference acceptance. Quantitative reference uncertainty and a credible wave-minimization decision remain prerequisites for claiming a validated stack advantage. Full validated-goal cost is still unsupported.

Final source gate: [CI46576326986](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46576326986) passed at4825bbe: 1195 tests in 245.473s. Required native compiler checks and committed moment replay passed. Final two-test focused run passed in3.948s (32stale-runner subcases plus retained-mode regression); after isolating mocked alarm handling, the new regression passed again in0.117s. Source/input/reused-baseline/failed-source hashes, Python byte compilation and git diff --check passed. Superseded intermediate CI46576271289 was canceled. No separate typecheck target. The scientific reference remains unaccepted.
