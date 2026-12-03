> **Subsequent thermodynamic and local-wave controls:** [energy and refined-wave study](ENERGY.md). Prior observations below retain their original scope.

# Coating wave competition — 2 December 2026

**Decision: continue this candidate, before any thickness/ell sweep.** The tested multilayer/bulk separation survives separate bulk depth and angle refinement. This is not a global Bsh enhancement. Same model:1.85 K,186.710991 nm coating, Gamma=3.095321319, ell/xi=.5075 (finite scattering, not a strict dirty-limit material prediction). Milestone2 remains frozen; no archival.

**Actual response.** At Qs=10.593065873, B=547.600246 mT,20 coating/40 Nb cells and12x24 nominal angles, all seven sampled coating modes are positive:

|kxi_coat|.03125|.0625|.125|.25|.5|1|2|
|---|---:|---:|---:|---:|---:|---:|---:|
|Lowest weighted eigenvalue|.130606|.130477|.129961|.100646|.044574|.026689|.021990|

In bulk coating, kxi=.707107 is positive at499.730857 mT (q=1.431153702, eigenvalue8.86e-5) and negative at504.289383 mT (q=1.45, eigenvalue−.0144679). At the upper state kxi=.5 is also negative, while.353553 is positive. The next interpolated q=1.431268475 is a proposal, not a computed threshold.

|Bulk control, fixed q=1.45|Field, mT|Lowest eigenvalue at kxi=.707107|
|---|---:|---:|
|24 cells,8x16 angles|504.289383|−.01446791|
|48 cells,8x16 angles|504.802847|−.01943560|
|24 cells,12x24 angles|504.289383|−.01446791|

Thus the tested separation remains42.797 mT. Separate refinements do not locate a joint fine-grid minimum. Narrow modes between/outside samples remain possible. The previously negative Nb mode at549.117791 mT is separate evidence; coating positivity at that upper endpoint is not asserted.

**Search correction.** Positive eigenvalue magnitudes at different waves have coordinate-dependent scales: the smallest number need not cross zero first. The driver now separates broad scanning from sign-change brackets at each fixed wave, interpolating only within a matched discretization. Positive rescaling of one wave leaves its proposed q unchanged. Fresh equilibria and input/profile checks precede saved-mode reuse; regressions reject failed fresh solves, stale backgrounds and mismatched input pins. Complete spectra are evaluated; negative counts, imaginary parts, asymmetry, Ward defects, lowest modes and eigen residuals are saved. No determinant parity or symmetrization is used.

**Exact performance fix.** The planar kernel depends on phi only through vy=sin(theta)cos(phi), so phi and2pi−phi were duplicate rays in every Born/background/tangent channel. In plain terms, each ray was computed twice. Folding representatives with combined weights preserves the periodic rule exactly, including an odd rule's unpaired pi point. This is preferable to lowering angular resolution: no quadrature information or physics is discarded. Odd/even, zero-vy, clean/dirty and all-channel controls pass alongside independent RK4/Fourier/Ward/normal/Anderson tests. A matched20-cell lowest-frequency benchmark takes3.15–4.03 s unfolded versus1.83–1.85 s folded, maximum difference7.11e-15. Rays288→144; campaign worker peaks565.9→284.5 MiB. These are observations, not universal bounds. Brave and unrelated workloads were untouched.

**Physical checks and limits.** The background is the flux-free Meissner sector: common tangential potential, vanishing insulator thickness, no imposed independent transport or trapped winding. This matches the setup of [Posen et al., Secs.II–III](https://sethna.lassp.cornell.edu/pubPDF/ShieldingSuperconductors.pdf); their London/GL results at different parameters are not a numerical benchmark here. An independent uniform Born angular-integral/current-maximum reference gives.8289185/.8289214 Bc0 for1024/2048 frequencies (approximately447.6 mT). It uses q=0,.04,...,1.4, with sampled maximum1.24 and (B/Bc0)^2=−(2pi/sqrt(6))∫j dq. This is a local high-kappa reference, not finite-kappa/nonlocal Bsh or an error bound. Continuum-energy/interface validation remains open; symmetry and Ward agreement alone do not establish physical stability. Strong coupling, gap anisotropy, realistic interfaces and defects remain outside this model.

**Replay and cost.** In a copied checkout, Python3.13/NumPy2.2.6, both BLAS thread limits1: run `python research/srf/cell_stack_pilot.py --coating-search`, preserve output as `cell_coating_band.json`, then `--coating-bulk` and `--coating-controls`. Actual interrupted/resumed evidence, the extra positive q=1.2 band, source hashes and lossless compaction provenance are retained. Intermediate driver revisions evolved; final replay reproduces the scientific protocol, not interrupted scheduling. See `cell_coating_receipt.json`.

Main-worker cost148.8 elapsed minutes,42.0 CPU minutes, including interruption. Controls alone recorded114.1 elapsed versus9.3 CPU minutes; the non-CPU delay's cause was not established. Selected-wave kernel calls took1–3 minutes. Focused27 tests, compilation and required moment replay pass; the public PR records the full Linux gate. Next: independently justify continuum energy/interface conventions, minimize wave/field continuously, then joint refinement. Several further equilibria/responses are needed; current evidence does not bound publication time. A sweep becomes worthwhile only after these gates pass.
