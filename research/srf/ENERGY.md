# Gibbs curvature and local critical-wave refinement

**Decision: continue to global first-loss minimization and joint convergence.** Independent thermodynamic controls now support the response normalization; the bulk coating has an earlier interior-wave instability. No global Bsh or material enhancement is accepted. Milestone2 remains frozen; no archival or thickness/disorder sweep.

**Scientific result.** The initial local wave fit proposes kxi=.648813143. Actual independently reconverged bulk states give:

|q_surface|B, mT|Lowest eigenvalue|
|---:|---:|---:|
|1.430083553|499.467453|+.000348674|
|1.430583553|499.590581|−.000034484|

The earlier sampled kxi=.625 remains positive at499.617100 mT; kxi=.707107 and.8 are also positive there. Per-wave crossing proposals, not eigenvalue magnitudes across waves, generate the interior fit; actual responses test it. Observed fields increase with q throughout these probes. This is a local refinement, not a global minimum or physical error interval. The547.600246 mT multilayer's seven positive sampled coating modes and the separately refined42.797 mT separation remain prior evidence; no new joint-grid enhancement is claimed.

**Problem and method.** Symmetry alone could hide a wrong energy sign, Born double-counting term or applied-field boundary ensemble. We therefore evaluate a scalar action independently of the response tangent or any integral of its residual. No physical coefficient or transport kernel is changed. This is cheaper and more diagnostic than adding a second full two-dimensional solver.

In units F/(2 N(0) Delta0^2), define beta=pi/(2 sqrt(6)), s=omega+Sigma0, d=Delta+Sigma1 and E=sqrt((s+i pi q vy/2)^2+d^2). The homogeneous stationary energy is

`sum_w w*[Delta^2/(2 hypot(omega,Delta_bulk)) - Re<E> + omega + Gamma/2 + (Sigma0^2+Sigma1^2)/(2 Gamma)]`.

The clean limit omits the Born terms. This reduces [Lin–Gurevich Eq.30](https://arxiv.org/html/1202.5513) with the conserving [Born functional, Virtanen et al. Eq.22](https://arxiv.org/html/1909.00992). Its derivatives are R_gap and −beta*j. Computing E−z=d^2/(E+z) avoids ultraviolet cancellation. Normal, current-reversal and Anderson controls pass.

For nonuniform slabs, the electronic action comes from `sum_positive_vx weight*pi*mu*log|lambda_max|` of the reflected Andreev transfer product, retaining all logarithmic rescaling factors. This uses full angular quadrature and matrix-exponential transfer, not Riccati Green averages or their tangent. Shared candidate self-energies are independently checked for action stationarity.

**Fixed-field and interface checks.** Two local actions have weights C_i/C_Nb. Magnetic energy is beta/(2 C_Nb) times integral (dQ/dx)^2, with linear outer work +beta/C_Nb*H_ext*Q_surface and the far half-cell term. There is no outer Dirichlet penalty. Common-coordinate gap-work density C_i/(C_Nb*s_i) equals7.29=(Bc0_coat/Bc0_Nb)^2 for the calibrated inputs: unit consistency, not experimental calibration. In the static two-dimensional sector delta Bz~exp(iky), current-free insulator Ampere requires ik*delta Bz=0. Nonzero-k interfacial field perturbations therefore vanish; background/zero-wave electromagnetic coupling remains. Other spatial sectors and RF dynamics are untested.

**Independent numerical evidence.** The small nonuniform two-material Gibbs Hessian matches the weighted zero-wave matrix within1.91e-8/4.14e-8 at steps5e-4/2.5e-4. Freezing the Born self-energy instead gives a0.124698 discrepancy. Homogeneous Richardson-extrapolated curvature errors at Gamma=0,3.0953,30 are1.15e-9,3.25e-9,2.57e-8. An initial overly tight test failed from central-difference truncation; observed factor-four step convergence motivated extrapolation, rather than relaxed tolerance.

Finite-wave homogeneous action controls at px=.8, ky=.5, omega=.31 approach the independent Fourier reference:

|Electronic-curvature maximum difference|8 cells|16 cells|32 cells|
|---|---:|---:|---:|
|Clean|.015933|.004030|.001012|
|Gamma=3.0953|.042314|.012034|.003198|

Magnetic curvature is checked separately, preventing it from masking electronic error. These are component convergence observations. A direct nonlinear two-dimensional action at the actual inhomogeneous candidate has not been evaluated; full first-loss and continuum convergence remain open.

**Replay and cost.** In a copied checkout run `python research/srf/cell_stack_pilot.py --energy-reference` and `--coating-minimum`, with both BLAS thread limits1, Python3.13/NumPy2.2.6. Timed study revisions total432.06 s, peak190.7 MiB, zero swaps; preliminary interactive checks/tests are excluded. Both outputs preserve source pins and all numerical values; `cell_energy_receipt.json` records failures and lossless compaction. Six energy and28 cell regressions, compilation, diff checks and required moment replay pass; the public PR records the Linux full gate. Next compute global first loss across both layers and bulk controls, then joint resolution. Neither publication time nor final physical accuracy is yet bounded.
