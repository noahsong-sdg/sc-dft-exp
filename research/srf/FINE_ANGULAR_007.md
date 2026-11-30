# Fine-depth angular and local-wave control — checkpoint 007

**Decision: continue only with a focused numerical qualification step; no new instability threshold is established.** The apparent separation from bulk coating survives the completed checks. The control timed out during the final requested mode and is incomplete.

## Question and execution

Does the missed coarse-depth k xi_Nb=2.5 coating mode remain negative at the same state after increasing depth to36/72 film/substrate cells and angular order to24×24? Use the retained finer16×16 self-consistent profile, keep32 Matsubara terms, film/substrate grading3, physical temperature and all material/boundary conventions fixed, and sample k=2,2.25,2.5,2.75,3 at Qs7.5 and7.5375. Interpolation and a full branch/root sweep are unnecessary: the retained216-entry finer-grid state seeds each self-consistent solve, with only its momentum entries scaled for the changed surface value. Existing solver and operator paths are reused; no kernel fix or public-default change.

Cheaper alternatives considered: rechecking the coarse grid would not separate the observed depth ambiguity; a field-only comparison would miss the instability sensitivity already demonstrated; a single-wave check would be cheaper but would leave neighboring modes unsampled. The prepared two-state local scan was explicitly approved within180 additional seconds, with a170-second stage timeout and the rest for setup/check overhead. Numerical acceptance: residual below1e-8 and completed mode signs at the requested nodes, with incomplete data retained on timeout. Positive sampled signs alone do not certify stability.

## Actual results

Fields in Bc,Nb(0); finite-k signs are coating/substrate.

| Qs | Converged field | Final nonlinear residual | Completed local k checks | Result |
|---|---:|---:|---|---|
|7.5|2.812277385|2.44e-12|2,2.25,2.5,2.75,3|all signs [+,+]|
|7.5375|2.821755209|5.78e-12|2,2.25,2.5,2.75|all signs [+,+]|

The upper-point k=3 check **did not complete** before timeout; no sign is assigned to it. The raw mode list is a completed prefix of the requested waves, not a full list. No new zero-field baseline, coupled k=0 check, broad k scan or eigenvalue inertia count was run.

At the finer grid, increasing angular order16×16→24×24 changes the upper-point field2.822367332→2.821755209 (−0.0217%) and retains a positive sign at k=2.5. At the coarse24/48 grid the same state and angular order had a negative coating sign at2.5. Thus depth changes that mode sign even though the coarse→fine field shift is only−0.0474%. The coarse-grid threshold should not be used as a converged result. The present test agrees with the previous finer-grid16×16 positive sign at2.5; it does not establish the entire threshold's angular convergence.

The lower point's2.812277385 is **11.26% above** the previous24×24 bulk-coating crossed point2.527644412. This compares selected computed states, **not certified critical fields or an enhancement lower bound**. The bulk control still has64 depth cells and a finite k list, and the finer stack still lacks global mode qualification. A missed wave, even-number sign crossing or another perturbation sector could invalidate the apparent separation. No physical Nb3Sn enhancement, RF prediction, numerical confidence interval or1%accuracy is claimed.

## What this changes and cheapest next decision

The immediate priority is a local critical-mode calculation on the finer stack, rather than further coarse-grid threshold refinement. Finish the missing upper k=3 check, then bracket the first local mode crossing aboveQs7.5375 only if the completed mode set remains positive. Reuse both retained states. A single warm mode check is plausibly10–25seconds from this run, but the exact interrupted-call cost is not logged. A defensible new bracket may take2–4minutes depending on how far continuation must go. These are planning estimates, not measured completion costs.

After locating that crossing, isolate depth/angular changes at identical states and modes and then Matsubara/domain sensitivity; compare both bulk controls. Independent low-T/bare-Nb reference and physical-model qualification remain open. A full validated-goal cost estimate is still unsupported. No wider thickness optimization is justified yet.

## Cost, failure and reproduction

One scientific job, single-threaded BLAS settings. The170-second Python alarm surfaced after171.447seconds because a native call was in progress; process real time171.54seconds. This soft-deadline overrun is counted, not hidden. Both profiles and nine complete mode pairs were saved; the tenth was interrupted. Maximum RSS194576384bytes (185.56MiB), zero swaps. New180-second phase is conservatively charged in full, including8.553seconds setup/development/check allowance. Cumulative native charge43869.9638246228seconds. The preceding phase's15-second remainder is preserved separately and was not added to this cap. No scientific job remains running; Brave, Docker and unrelated workloads were untouched. Existing setup only: gfortran, NumPy and Mac Accelerate; no install or input download.

From the repository root in a disposable checkout, move aside the existing output receipt and run:

```sh
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/fine_angular_007.py
```

Requires the committed depth_control_005.json; hashes, solved profiles, histories, mode prefixes, elapsed time and timeout are in fine_angular_007.json. Output overwrite is refused. A replay may reach a different partial prefix depending on laptop load; the persisted receipt is the evidence of this run. SHA-256 source and input identities match the published files. Exact cost and failure record: costs_007.json.

Focused checks: `python -m unittest research.test_srf_matched_grid -v` passed (six stale-receipt subcases including this runner); `python -m py_compile research/srf/fine_angular_007.py` and `git diff --check` passed. Native production compilation used-O3,-Wall,-Wextra,-Werror; existing kernel code is unchanged. Full required repository regression/compiler/replay gate [passed in CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46527456902) at `e75b30a`: 1,194 tests in303.108s, required compiler checks and moment replay; no separate typecheck target is configured.
