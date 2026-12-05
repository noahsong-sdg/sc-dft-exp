> **5 December follow-up:** the authorized finer-grid pilot and isolated mesh/polar controls are complete. Field/profile agreement improves substantially, but depth-sensitive mode signs leave GL stability acceptance open. [Results, costs and next test](SPATIAL_GL_PILOT.md).

# Resolved transport on the Mac: exact resolution predictor and angular streaming

## Result and scope

The normal-gradient error is now predictable from the existing piecewise-constant cell approximation. An independently derived Bloch transfer formula reproduces the four retained uniform-grid results within1e-13 relative, and a previously uncomputed64-cell/h=.125 control within1.1e-14. This is a numerical qualification result, not the superconducting stability goal. The matched spatial GL benchmark remains failed/open.

For E=sqrt(omega²+Delta²), s=E+Gamma, and theta=kh, solve the single-cell characteristic with a Bloch boundary factor exp(i theta), average inside the cell and over both velocity signs, then eliminate the common conserving Born vertex. `cell_bloch_reference.py` implements that scalar response without constructing a cell transport matrix. It predicts the discretization rather than fitting a coefficient to GL. Tests compare it with the full clean/scattered specular characteristic and with the independent continuum Fourier kernel as h approaches zero.

At T/Tc=.999, Gamma=pi/2 and kxi0=pi/16:

| h/xi0 | Excess over independent continuum gradient |
|---|---:|
|.25|9.945%|
|.125|2.875%|
|.0625|.808%|
|.03125|.223%|
|.015625|.0608%|

These homogeneous operator errors are not field-error bounds and do not qualify an inhomogeneous mesh. Angular quadrature and the uniform-grid cosine basis are explicit. The new direct64-cell check uses depth8 and its own wave pi/8; predicted/measured coefficients are .297168236757887/.297168236757890. Its full run took40.98seconds with242.1MiB sampled group RSS. Retained raw results/source hashes are in `cell_resolution.json`.

## Memory fix and why it is needed

The failed near-Tc domain has depth177.19xi0. Merely making its *first* cell no wider thanxi0/16 on the same exponential mesh requires889cells; that condition alone does not qualify the rest of the domain. `_tangent` previously retained four complex arrays with shape(2,N,V,5N−1). At889cells and64 velocity representatives, those arrays alone require30.14GiB. Brute-force refinement of that configuration cannot keep this Mac usable.

`born_cell._bare` now streams independent angular groups, accumulating their weighted responses before the common Born self-consistency and implicit tangent solve. The small-problem angular rule is unchanged. Automatic batching targets about64MiB for characteristic arrays, with a minimum of one velocity; this is not a guarantee about total process memory. An optional positive `angular_batch` controls grouping without changing the quadrature. Signed interface flux jumps are accumulated before taking their norm, preserving the original diagnostic.

In plain terms, the code processes fewer directions at once instead of retaining every direction's large scratch arrays. It still adds every direction with its original weight. This is the smallest exact memory reduction on the traced path; a change to material coefficients or a gradient correction would alter the model without repairing its representation. Streaming does **not** remove coarse-cell bias or the dense Born solve's scaling.

The Mac single-frequency resource pilot measured:

| Cells / grouping | Wall time | Peak RSS |
|---|---:|---:|
|64 / full64 velocities|1.164s|226.3MiB|
|64 / automatic batches|1.425s|106.9MiB|
|128 / automatic batches|6.936s|127.2MiB|

The64-cell response changes by at most8.33e-17. The tradeoff is about23% longer time in that case for53% lower peak memory. These are representative kernel measurements at zero background current and one frequency, not an end-to-end cost estimate. Nonuniform finite-current clean/scattered regressions also compare one-velocity/eight-velocity/full-angle batches, including phase/current/flux and empty single-cell interface handling.

## Concrete next spatial pilot

The prepared CLI preserves the historical defaults while exposing temperature, cell count, angular rule, grouping and output explicitly:

```sh
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  .venv/bin/python research/srf/nb_near_tc.py \
  --ratio .98 --cells 192 --polar 4 --azimuths 8 --angular-batch 2 \
  --output research/srf/nb_near_tc_resolved.json
```

This gives depth39.62xi0 and first-cell width.06494xi0, a substantially more practical starting point. It is a **pilot**, not an already-qualified mesh or a critical-wave certificate. Compare field/profile and mode signs with the same independent GL reference; quantify finite-temperature and mesh/angular sensitivity before an accuracy claim. At T/Tc=.98 genuine finite-temperature departures from leading GL are possible. The tiny near-Tc finite-wave/uniform field separation remains an unsuitable accuracy target for this first rerun.

Use one worker, single BLAS threads, the existing120s normal-pressure admission/owned-process guard, modest memory and a single55-minute command cap. Full runtime cannot yet be reliably estimated from one frequency, especially with an inhomogeneous Born iteration. Stop and preserve evidence if the guard or deadline triggers. No broad sweep, changed intrinsic kappa, or presumed physical wavelength contrast is authorized by a passing pilot.

`cell_bloch_resolution_receipt.json` preserves source checks, costs and the inherited allocation. The original four-hour allocation has about38seconds left after conservatively charging preliminary algebra exploration. The complete spatial pilot has **not run**. It needs a separately approved additional one-hour allocation; earlier charges must remain intact. `PROJECT_SPEC.md` requires that historical budgets not be reset. The code, exact command and stop conditions are prepared so approval can concern a concrete computation.
