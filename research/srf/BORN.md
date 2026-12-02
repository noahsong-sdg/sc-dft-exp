> **Update:** the [cell-integrated replacement](CELLS.md) now passes all-cell coating closure controls. The old candidate remains withdrawn; coupled/substrate qualification is still open. The replay and rejected methods below remain historical evidence.

# Milestone 3 — full-response qualification

**Decision: revise the response formulation. Withdraw the previous 186.711 nm / 0.547677 T near-null as a qualified physical instability.** The goal remains a defensible low-temperature Nb3Sn–insulator–clean-Nb stability advantage over both bulk controls on this Mac. It is unfinished. Milestone 2 stays frozen at `78d90bd`, acceptance open; no archival.

**Decisive replay.** Original 64-cell native source, three-point Maxwell derivatives, saved background, materials and quadratures; coating `k xi0=.5192312513`, outer `V=1`. No interpolation or background rerun:

|Constraint or diagnostic|Measured value|
|---|---:|
|Omitted outer magnetic row h|−4.7117964641e−8|
|Retained rows, maximum residual|1.1369e−13|
|**Omitted interior phase equation, maximum residual**|**0.02779245**|
|Native Ward defect, interior maximum|3.9398e−6|
|Smallest singular value, old three-block operator|5.2619e−9|
|Smallest singular value with all native phase rows appended|0.01170254|

Singular values use existing dimensionless row conventions: consistency diagnostics, not energies or accuracy bounds. The phase maximum is at depth `5.4562 xi0`, away from the surface. The measured mode fails full self-consistency. The external field remains a background calculation, **not an accepted Bsh**; prior reduced-operator bulk/coating crossings do not establish enhancement.

**Root cause.** `Film.stability` keeps real-gap and both Maxwell blocks but uses the imaginary-gap/phase equation only at the surfaces, relying on current conservation inside. Magnetic field uses D; tangential Maxwell uses a separately constructed D2. Since `D2 != D D`, discrete divergence of the magnetic curl is nonzero. Native Ward error is small relative to the original mode's divergence. In plain terms, the old solve passed its selected equations while leaving a physical equation unsatisfied. Thickness retuning cannot qualify that result. This establishes an incomplete criterion, not a uniquely proven replacement algorithm.

**Independent control.** The new [Fourier Born reference](fourier_born_reference.py) derives all amplitude/phase/current channels from normalized Nambu transport and a conserving 3×3 impurity vertex per frequency, without Riccati or spatial differentiation. At actual Gamma=3.0953213, q=1.23 and wave `(pi/8,.5)`, all twelve channels refine toward it: 16/32-cell errors `4.82696e−4 / 1.22573e−4`. Depth-constant channels agree within `3.68e−10`. Tests independently check clean BCS, angular refinement, Ward identity and reciprocity.

**Rejected shortcuts.** Five-point differentiation reduces the homogeneous 32-cell error to `2.01105e−7` at similar cost, but fails actual-film convergence: matched h is `6.98e−6 / 7.62e−6 / 1.97e−5` at 24/32/48 cells. Settled background fields are insufficient. Curl substitution, phase-row substitution and a mapped spectral prototype do not establish a replacement. The spectral run stopped after both 32-cell responses: modes>1200 and normalization condition>`1e12`. **No prototype is adopted into production.**

**Critical path, replacing further local retunes:**

1. Qualify a coherent formulation of real gap, phase, both currents and magnetic boundaries on the actual nonuniform background. A mixed magnetic-field formulation is a candidate; direct D2→D D alone failed. Require independent Fourier agreement and convergence of every physical residual.
2. Recover first loss over current/wave for both bulk controls and one stack, including zero/long waves; measure uncertainty and laptop cost.
3. Produce controlled `Bsh(d,ell)` versus both bulk envelopes. No credible completion date or full-sweep estimate exists before step 1 passes.

[Receipts, inactive prototypes, reproduction, hashes and verification](born_response_qualification.json); [cached original response blocks](born_original_response_kernel.npz). Timed science: **1464.60 s**, peak reported RSS **243.91 MiB**, zero swaps, one worker/single-thread BLAS; prior costs remain charged separately. Unrelated workloads were untouched.

Three focused checks pass. Required discovery: 1251 tests/324.505 s, one unchanged SCDFT native fixture killed with exit −9 during setup; isolated retry passes in 3.929 s. Cause unestablished: **not an all-green local suite**. Strict native Born checks and required moment replay pass. Final environment: isolated Python 3.13/NumPy 2.2.6; incompatible initial Python 3.9 suite stopped. No separate typecheck target. CI reported separately in the PR; no production behavior changed.
