# Actual-parameter bulk critical wave: joint-control sign reversal

**Revise the numerical crossing; continue the scientific direction.** The 480 mT baseline is positive in its tested critical band, but the same-wave eigenvalue becomes negative when depth and angular resolution increase together. The joint-grid kxi0=.8 crossing is observed between 475 and 480 mT. This is not a converged/global Bsh or an enhancement bound.

## Wave refinement

Same coating parameters as the stack: T=1.85K, Gamma=6.190642638333088, clean lambda=89nm, Bc0=.54T and the existing 68-node Matsubara rule. The path remains experiment → existing `FieldBackground` → `born_cell.evaluate` → `finite_wave_matrix` and work-conjugate eigenvalues. Production physics is unchanged.

At 480 mT, probe kxi0=.65,.8,.95, fit one local quadratic, then actually evaluate its vertex. On 32 cells/16x32 angles all four values are positive. The best tested candidate is k=.84953138. This is a local optimization step, not a continuous/global minimum certificate; the fitted vertex is never accepted without a response calculation.

## Joint control

On 40 cells/20x40 angles, the 480 mT neighboring values are +.000371694 at .65, −.0000378146 at .8, and +.000291892 at .95. The interpolated .80809665 candidate is also negative but does not improve on the measured .8 point. Use that actually lowest tested wave for the 475 mT endpoint:

|Case|Cells/angles|kxi0|Lowest eigenvalue|
|---|---|---:|---:|
|Baseline480|32 /16x32|0.80000000|+0.00101016703|
|Baseline480|32 /16x32|0.84953138|+0.000986794206|
|Joint480|40 /20x40|0.80000000|-3.78146359e-05|
|Joint480|40 /20x40|0.80809665|-3.42284744e-05|
|Joint475|40 /20x40|0.80000000|+0.00186353482|

Both endpoint fields are imposed and freshly equilibrated. Only k=.8 is checked at 475 mT: its positive sign cannot lower-bound global stability. The coarse 480 mT positive classification does **not** survive joint control. Since depth and angles change together, this experiment does not allocate their separate errors. Cross-grid eigenvalue magnitudes depend on coordinates; compare signs and relocalized fields. Independent same-q current-integral discrepancies improve from 0.18% to 0.10%, an observed change, not an error bound.

## Why the workflow changed

Holding surface momentum fixed can change the applied field as resolution changes: field is reconstructed from the surface gradient. In plain terms, the same solver coordinate need not mean the same experiment. The added fixed-field option reuses the established `FieldBackground` equations and field units, preserving the old momentum option. This avoids introducing another Maxwell/Newton solver. A field-invariant check and focused test cover the conversion. Quadratic interpolation uses a measured convex bracket; its analytic test also rejects an unbracketed search. No new continuation/admission/classification script was added.

## Cost, verification and next gate

Guarded science: **3313.22/3600s (55.22min)**; peak group **666.42MiB**; zero timed-child swaps. One worker/BLAS thread, 120 s normal-pressure admission, no paid compute or new dependency; Brave/unrelated workloads untouched. Earlier phase ledgers remain unchanged. Four focused tests, compilation and provenance checks pass; final-commit full/native regressions and moment replay are tracked in the public PR.

Raw outputs embed exact protocols, profiles, eigenvectors and source/input hashes. The [receipt](critical_wave_receipt.json) retains commands, costs and diagnostics. Replay the recorded commands into fresh output paths with single BLAS threads.

**Next:** test finer depth at the 480 mT critical wave, then jointly control a conservative stack comparison point. Reuse the existing [cell-based clean-Nb controls](REFERENCE_CONTROLS.md); their quantitative reference/wave-coverage limitations remain. The scientific advantage is still unvalidated, and map expansion is premature. The present sign reversal is numerical sensitivity, not new material physics.
