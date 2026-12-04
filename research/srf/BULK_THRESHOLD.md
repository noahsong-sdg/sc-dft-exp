# Independent bulk-threshold qualification

**Decision: continue with finite-kappa physical validation before expanding the map.** The production Born current, exact gap-relaxed tangent and Maxwell field integral reproduce an independent homogeneous bulk threshold at the coating parameters. This qualifies the shared kappa→infinity limit; it does not validate the existing finite-kappa bulk crossing or the multilayer enhancement.

The subsequent [spatial selected-wave limit test](SPATIAL_BULK_LIMIT.md) now follows the expected screening trend and passes separate depth/angular controls; global/finite-kappa physical acceptance remains open.

## What was compared

At T/Tc=1.85/18 and Gamma=6.190642638333088, production reconverges the gap at each momentum, locates the current maximum using its conserving tangent, then integrates current through Maxwell's first integral. The independent route uses analytic angular Born self-energies, scalar current maximization and [Lin–Gurevich Eqs.34–35](https://arxiv.org/html/1202.5513). It does not use cell transport or the production tangent. Both share the BCS zero-flow calibration and Matsubara integration convention; this is not an independent test of those inputs.

Energies are Delta00, lengths clean xi0, Gamma=hbar/(2 tau Delta00), flow uv/Delta00=pi*q, and fields B/Bc0, not B/Bc(T). The paper's scattering alpha=2*Gamma. The production field obeys (B/Bc0)^2=−2*pi/sqrt(6) integral j(q)dq. This is a homogeneous, slowly varying, large-kappa depairing calculation, not a finite-wave surface stability calculation.

| Calculation | Production B/Bc0 | Independent B/Bc0 | Difference |
|---|---:|---:|---:|
| Coating rate, 68 frequency nodes, 16x32 angles | 0.813932156 | 0.813933974 | −1.82e−6 |
| Coating rate, 96 nodes, 24x48 angles, doubled field integration | 0.813934203 | 0.813935154 | −9.51e−7 |
| Gamma=40, baseline resolution | 0.798839074 | 0.798840224 | −1.15e−6 |
| Gamma=160, bounded solver retry | 0.795399611 | 0.795403711 | −4.10e−6 |

The production refinement shift is +2.05e−6. These are observed numerical differences, not rigorous uncertainty bounds or physical ppm accuracy. Several controls change together; this comparison cannot assign their separate errors. Tiny current differences near a flat maximum also limit meaningful digits of the maximizing momentum; golden-search intervals are numerical stopping intervals, not certified root bounds.

The independent coating-rate threshold corresponds to 439.52 mT for Bc0=.54 T. It cannot be compared as an identical-limit reference to the existing 475–485 mT finite-kappa crossing. That remaining discrepancy in definitions must be resolved with a matched spatial calculation, not treated as a measured finite-kappa correction.

## Independent dirty limit

`usadel_threshold_reference.py` imports neither Born nor cell transport. It solves the Usadel angle and gap equations, maximizes current, and integrates Maxwell's first integral. With u=q/sqrt(Gamma), pair breaking is pi^2*u^2/12. Its actual-temperature dirty threshold is **0.793790181 Bc0**: the actual finite-scattering result is about **2.54% higher**, so replacing that coating directly by an infinite-scattering model loses a measurable effect in this limit.

At T/Tc=.025 it gives **0.795610448**, versus **0.795610443** using all 65,536 Matsubara frequencies individually. The compressed/dense difference is 5.50e−9. The analytic zero-temperature expression in [Kubo Eqs.13–18](https://arxiv.org/html/2006.12003) evaluates to **0.795602584** (the paper quotes approximately .795). An independent analytic-current integral agrees with that expression to 13 decimal places. The remaining cold offset includes finite temperature, cutoff and shared bulk-gap calibration; it is not a proved error bound. This is a Usadel equilibrium/current benchmark, not a separate Nam RF-conductivity validation.

## Solver failure and focused fix

The first Gamma=160 attempt is preserved as unresolved. The path is benchmark → gap Newton → `born_cell.evaluate` → `frequency` → damped self-energy Newton. At the upper momentum bracket, an intermediate gap=.6714499829, q=8.2219219164, omega=.1830546652 needs **31 residual evaluations**. The old cap allowed 30: its last residual was 3.51e−8, above the unchanged 3.22e−10 tolerance; the next is 5.68e−14. Changing homogeneous cell width did not help.

In plain terms, the solver stopped one step before a rapidly converging answer. The fix increases the bounded cap from 30 to 40. Equations, tangent, tolerance, positive-energy checks and backtracking remain unchanged. This is preferable to loosening accuracy, changing the physical state or adding a new seed policy. The exact formerly failing state now passes a regression against an independent analytic angular mean. Nine representative zero/current-carrying frequency states return every output bitwise identically to the base implementation.

A disposable Gamma=640 stress probe still failed even with 100 iterations; no full threshold is claimed there and no further cap escalation was made. Solver failure is not physical instability. The original unresolved Gamma=160 output and diagnostic protocols remain public alongside the retry.

## Replay and provenance

From the repository root with Python/NumPy available:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python research/srf/bulk_threshold_benchmark.py --output /tmp/bulk-actual.json
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python research/srf/bulk_threshold_benchmark.py --first 16 --order 8 --cutoff 16384 --polar 24 --azimuths 48 --integral-order 24 --root-steps 22 --output /tmp/bulk-refined.json
```

Each raw threshold output embeds its exact protocol and source hashes. Initial outputs used `born_cell.py` from base commit `0e5c940d74fc5acb9b7f4e50bef3ffd9a42c25d7`; the Gamma=160 retry uses the 40-iteration source. The receipt records this mapping, raw output hashes, guard receipts and exact checks. The Usadel and diagnostic outputs embed their own disposable protocols. No external/private numerical inputs are required. Existing clean-limit, response and finite-wave controls are preserved; they are not newly requalified by this benchmark.

## Cost and verification

All guarded runs, diagnostics and the failed interpreter launch together cost **417.2325 seconds** against a separate 1800-second phase cap; peak sampled process-group memory was **33,701,888 bytes (32.14 MiB)**. The refined actual-rate run cost 209.90 seconds; the Gamma=160 retry cost 75.93 seconds. Inputs/results occupy under 256 KiB before the receipt; no large datasets or new dependencies were installed. Setup reused the existing Python 3.9.6 / NumPy 2.0.2 environment. No other workloads were changed. The earlier first-loss ledger remains 10410.485853415914/10800 seconds and is not reset.

The exact new regression failed before the production change and passed after it. The focused command `python -m unittest research.test_srf_born_cell research.test_srf_bulk_threshold_benchmark -q` passed all **17 tests**. Required full regression/native-fixture and moment replay results are tracked on the final public commit.

## What remains decisive

Do not run the separate candidate stack-energy calculation or enlarge the map on the strength of this local result. The next scientific gate is a spatial bulk calculation in the same physical conventions, either reproducing a published finite-kappa threshold at matching parameters or demonstrating convergence toward this local benchmark as kappa increases. That distinguishes an expected finite-kappa shift from a field/current/stability inconsistency. The global wave minimum, clean-Nb reference and multilayer boundary/mode physics still need their original acceptance gates. There is no new global Bsh or publishable material-enhancement claim.
