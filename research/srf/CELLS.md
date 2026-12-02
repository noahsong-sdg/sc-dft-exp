> **Current result: the coating comparison survives separate resolution checks.** The refined547.600 mT multilayer has seven positive sampled coating modes; bulk coating is unstable at 504.803 mT or below on the separately refined controls, leaving a tested 42.797 mT separation. Exact azimuthal folding roughly halves kernel cost without reducing quadrature resolution. This is not global Bsh or a validated material enhancement. Next: independent energy/interface qualification, continuous wave minimization and joint refinement before any thickness/ell sweep. Milestone2 stays frozen; no archival. [Evidence and critical path](COATING_WAVES.md).

# Cell-integrated Born response — 1 December 2026

**Decision: use the cell/link formulation for the next coupled calculation.** It removes the demonstrated omitted-phase failure in the coating pilot. It does **not** restore the withdrawn 186.711 nm candidate as a physical instability, qualify the substrate, or finish Milestone 3. Milestone 2 remains frozen at `78d90bd` with acceptance open.

**Problem and cause.** The original near-null passed three selected blocks while its omitted interior phase residual reached 0.02779. Collocated magnetic differentiation did not preserve divergence of curl; nodal Riccati differentiation also lacked the product rule needed for local conservation on nonuniform backgrounds. In simple terms, the numerical equations did not agree about where current went. Merely changing differentiation order or retuning thickness cannot repair this inconsistency.

**Fix.** [born_cell.py](born_cell.py) uses exact constant-cell Riccati characteristics, analytic reflected monodromy, exact cell-averaged Green functions, and their analytic Fourier tangent. The background Born self-energy and implicit 3N-channel vertex use those same cell averages. Gap and tangential momentum live in cells; normal momentum is an integrated phase link between cells. Specular ends carry no exterior link or artificial Qx boundary condition. [cell_film.py](cell_film.py) uses the corresponding magnetic faces and cell divergence. Its finite-k system has real-gap and both Maxwell blocks; the integrated Ward identity implies every unforced phase row. This is chosen over another stencil patch because it repairs both transport and Maxwell conservation at their shared discrete boundary.

**Independent verification.** Twelve focused regressions cover clean and dirty finite-current Fourier kernels, a separately integrated RK4 tangent, pointwise spatial quadrature of background and finite-wave tangent, reconverged nonlinear finite differences, Anderson/normal limits, convergence toward static dirty Nam stiffness, internal flux continuity, and all-cell Ward/Maxwell closure. The integrated mean uses the transport equation, so its Ward check alone would be insufficient; the independent quadrature and RK4 checks are essential. The initially unresolved clean high-current (q=1.23) control was retained: 24×32 / 48×64 / 96×128 angular errors fall from 1.886e−3 to 2.922e−6 to 9.73e−12. No finite-frequency Nam conductivity claim is made.

**Actual old-candidate pilot.** Reconverged coating background, same 1.85 K / Gamma=3.095321319 / 186.710991 nm / k xi_coat=.5192312513, 8×16 angles and the existing 68-node compressed Matsubara rule through index 8192. The saved 64-cell Nb profile supplies fixed inner q and field. The substrate is not requalified, and interface extrapolation remains second order.

|Coating cells|12|20|
|---|---:|---:|
|External background field, T|0.5478620062|0.5479142435|
|Forced outer h, V(first cell)=1|−0.0013148493|−0.0008036949|
|h / first-cell width|−0.0042528217|−0.0050092023|
|Max all-cell Ward defect|8.77e−14|1.19e−13|
|Max phase closure defect, including forced-cell source|8.69e−14|4.40e−13|
|Max retained linear residual|4.44e−16|7.11e−15|
|Max mode amplitude|1|1|

The outer phase is deliberately driven by the forced field (0.6300 / 0.7469); every other phase cell closes. At a genuine zero-field mode **all** phase cells must close. Raw h depends on the first-cell volume: its decrease is **not** evidence of an approaching instability. Even h/width changes 17.8%; neither a convergence bound nor a threshold is established. The small 0.00953% background-field spread does not qualify stability. The advantage and Bsh remain unknown.

**Cost and rejected work.** Successful pilot: 103.35 s wall, 99,926,016 bytes peak RSS (~95.3 MiB), zero swaps. The preceding inactive SBP/staggered pilot cost 377.31 s and failed all-interior phase checks (0.00818 / 0.00926 at 32/48 cells); its modes grew to 20.7 / 32.4. Its initial strict build failed a subscript warning and was corrected before that pilot. No SBP production edit survives. This phase adds at least 480.66 s of measured scientific pilot time; exploratory interactive probes and verification add overhead, so this is not a total campaign charge or a reset of historical accounting. One worker, single-thread BLAS, unrelated workloads untouched.

**Next decisive work.** Connect this same cell/link formulation to a reconverged clean-Nb substrate and electromagnetic interface; qualify zero/long-wave and finite-k first loss against both bulk controls. Then measure thickness/mean-free-path sensitivity. Do not revive raw determinant parity, optimize the old near-null, or infer a physical enhancement from this pilot. Full-sweep cost and a publishable completion date remain unestablished.

Reproduce from repository root (NumPy required):

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 -m unittest discover -s research -p test_srf_born_cell.py -v
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 research/srf/cell_film_pilot.py
```

[Raw settings, profiles, responses and executed-source hashes](cell_film_pilot.json); [cost/failure receipt](cell_film_receipt.json). The recorded pilot preceded a flux-continuity diagnostic and substitution of equivalent NumPy contractions to avoid macOS BLAS floating-status warnings; focused checks cover the final code. Required local gate passes: 1262 tests / 265.451 s including native compiler fixtures, moment replay and module compilation. The subsequently added high-current regression passes in the final 12-test focused run; CI will run the complete final set. Exact commands and limits are in the receipt and PR.
