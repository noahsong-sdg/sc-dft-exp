# Field priority and highest-cutoff coupled check025

## Decision: revise priorities, continue targeted stack validation

Further coarse bare-Nb mode-order bisection has low immediate value for the headline field comparison. The controlling selected bulk comparator is the coating, not bare Nb. This does not waive the bare-Nb reference acceptance requirement or exclude a shared physical-model error. It changes which missing numerical test is most consequential.

The saved128-frequency stack state now has a **positive coupled k=0determinant sign**, closing a previously missing highest-cutoff coupled check. The substrate kxi_Nb=.25attempt timed out without a retained signature, so that dependency remains open. The~11.60%selected stack/coating separation is unchanged and provisional; no full critical-field or physical enhancement claim follows. The original validated scientific goal remains unfinished.

## Read-only field assessment

All comparison fields are in Bc,Nb(0), with the bulk-coating native value multiplied by2.7. Inputs and exact arithmetic metrics are hash-pinned in field_priority_025.json.

|Observed quantity|Value|
|---|---:|
|Maximum sampled coarse bare-Nb field scale|1.375925340225|
|Bulk-coating selected crossed-point field|2.531194427470|
|Stack selected lower-point field|2.824920723575|
|Stack/coating selected separation|11.604256588%|
|Unresolved bare-Nb endpoint field spread|0.000108797297%|
|Coating above sampled Nb scale|83.963065%|
|Stack above sampled Nb scale|105.310611%|

Formulas: endpoint spread=100*abs(Bmid−Badaptive)/Nb_sample_scale; separations=100*(numerator/denominator−1). No interpolation, polynomial fit, curvature estimate or smooth-branch extrapolation was used. The tiny endpoint spread is an observed value, **not** an instability-field error bound. The~84%gap indicates that a tiny refinement of these Nb branch points is unlikely to change the selected controlling comparator. An unrecognized shared normalization/current/boundary error could still invalidate the calculations altogether; root bisection does not test that possibility.

## New highest-cutoff result and execution path

The retained checkpoint010stack is36film/72substrate cells,24×24angles,128Matsubara terms,d=3xi_Nb,Qs7.5375,film/substrate grading3. Its converged field is2.824920723575Bc,Nb(0). The exact saved state is reused without re-solving. Source/operator/profile hashes are checked; state size is checked against the existing Stacklayout.

Stack.matrices(profile,0) inserts the surface momentum into the full fixed-field state and calls Stack.assemble withfixed_field=True. Its Jacobian contains the coupled gap/Maxwell/interface equations; it is not a sum of independent bulk thresholds. LAPACK returns sign+1,logabs696.5659356755843. The coupled matrix evaluation/signature costs133.024s. At64frequencies the corresponding lower state's coupled sign was already positive; at128only coating modes had previously been tested. Thus this run observes preservation of the coupled sign under the cutoff increase; it is not an eigenvalue-count or positive-definiteness proof.

The next call was the existing substrate.stability on the same saved background at kxi_Nb=.25. It returned no retained signature because the alarm fired while native code ran. Do not infer its sign from the64-frequency result. No new zero-field baseline, wider128wave search,128upper endpoint or higher spatial/angular refinement ran. Determinant parity can miss even crossings; the documented2Dsector does not cover arbitrary polarizations. Clean weak coupling/ideal interfaces still omit material/RF effects.

## Deadline bug: cause, fix and verification

The150sPython alarm could not interrupt the active native call promptly. It was delivered after210.152sof measured science, so wall time exceeded the announced200spilot by10.152s. In simple terms, the timer rang while Python was waiting for native code and the worker did not stop until control returned. A longer alarm or another estimate would not enforce the resource boundary.

The smallest reliable fix adds an owning parent process around this runner. It starts its worker in a separate process group, waits at most175s, then kills **only that owned group** and waits for termination. The timeout is outside the native call. Completed receipt writes are now atomic temporary-file replacements, so stopping a worker does not truncate the last completed result. A parent timeout marks the preserved receipt with ProcessDeadlineExceeded and full elapsed cost. Existing receipts are rejected before worker launch. The worker-exits-during-kill race is handled without affecting other processes. No scientific kernel or model changed.

A real short regression launches an overlong owned Python worker and verifies the deadline terminates it with status124; it does not mock away termination. Existing stale-output tests verify retained pre-existing data survives, including missing seeds. The full3-test focused set passed in6.838s; the deadline test passed again in0.183safter the exit-race handling change. Exact executed pre-fix source is retained in stack_modes_025_executed.py.txt and matches the scientific receipt hash; current executable source contains the parent guard. No new scientific study ran after the guard fix.

## Costs, reproduction and remaining work

Science210.152421708s,external210.32s,peakRSS193,691,648bytes(~184.72MiB),zero swaps. Including20sdevelopment/check allowance and rounding, full charge231sagainst the announced200sallocation: **31s charged overrun**, no remainder. The cap is not reset and older remainders are not pooled to hide this excess. Cumulative native charge48318.9638246228s. All timer/receipt evidence is retained in costs_025.json. No scientific job remains running; Brave,Docker and unrelated workloads untouched.

Reproduction uses the current guarded command from repo root: `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python research/srf/stack_modes_025.py`. Deliberately relocate tracked output before replay; default refuses overwrite. This command may stop at the parent deadline rather than reproduce the old overrun. Existing Python/NumPy,gfortran/BLAS,temporary compilation included. Inputs are project-generated profiles; unchanged rights/privacy scope, no installation/large download. Direct--workeris an internal entry, not the recommended launch path.

Source/seed/executed-source hashes, Python byte compilation and git diff --check passed. Full required public source gate is recorded below after completion. No separate typecheck target.

Cheapest next scientific test: compute **only the missing128-frequency substrate mode** on the saved lower stack profile, under a parent-enforced deadline. Do not repeat the133scoupled evaluation or the nonlinear solve. If its sign fails, revise the candidate before further threshold precision. If it survives, prioritize the128upper/crossing and relevant mode coverage that determine the stack/coating comparison. Bare-Nb reference acceptance remains an explicit outstanding requirement, but further coarse bisection should not displace those potentially comparison-invalidating tests. Full validated-goal compute remains unbounded by current evidence.

Final source gate: [CI46578971246](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46578971246) passed at6606a3a: 1196 tests in 239.184s. Required native compiler checks and committed moment replay passed. Local3-test focused set passed in6.838s (34stale-runner subcases, retained-mode assembly test, real worker-deadline test); final deadline retry passed in0.183s. Source/seed/executed-source hashes, Python byte compilation and git diff --check passed. No separate typecheck target. Scientific reference and stack validation remain incomplete.
