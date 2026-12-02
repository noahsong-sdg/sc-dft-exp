# Energy controls and multilayer first loss

**Decision: continue this candidate, without a thickness/disorder sweep.** The positive multilayer state survives selected joint depth/angular controls. Its limiting tested sector is a long-wave Nb perturbation, rather than the coating or coupled zero wave. Global first loss and numerical convergence remain open; no validated material enhancement. Milestone2 stays frozen; no archival.

**Model and observed results.** Same1.85 K,186.710991 nm ideal coating, conserving Born Gamma=3.095321319 and ell/xi=.5075. This is finite scattering, not a strict dirty-limit Nb3Sn prediction.

|Calculation|B, mT|Observed mode|
|---|---:|---|
|Bulk coating,24 cells/8x16 angles|499.467453|kxi_coat=.648813143, positive|
|Same bulk wave|499.590581|negative|
|Multilayer,20/40 cells/12x24 angles|548.409085|kxi_Nb=.00390625, +7.87904e-5|
|Same multilayer wave|548.484268|−2.03446e-5|
|Multilayer,24/48 cells/16x32 angles|547.692401|selected substrate/coating modes positive|
|Same refined substrate wave|548.272736|−.000388302|

The lower20/40-cell state at547.600246 mT has positive coupled zero wave, seven coating waves kxi_coat=.03125–2, and now seven substrate waves kxi_Nb=.00390625–2. At549.117791 mT the four long substrate waves through.25 are negative; .5,1,2 are positive. Per-wave secants, never eigenvalue ranking across waves, propose Qs=10.622177098. Actual reconvergence gives the548.409085 mT positive state above; an actual Qs=10.625 point supplies the negative endpoint. The0.075183 mT interval is a fixed-grid local observation, not physical accuracy or a global minimum. An optimum at k→0+ rather than the smallest sampled wave remains possible.

At fixed Qs=10.593065873, joint refinement changes the field by+0.092154 mT. The nonlinear residual is8.64e-12. Nb waves.00390625/.125 have eigenvalues+.000296370/+.000531707; coating waves1/2 have+.020365050/+.017843270. Coupled zero wave stays positive. Raw eigenvalue magnitudes depend on grid coordinates: their differences are not physical margin percentages. A selected-mode joint control does not replace the complete refined wave search. At Qs=10.615 the refined long-wave mode is negative at548.272736 mT, while coupled zero wave is positive. The observed refined crossing interval547.692401–548.272736 mT does not overlap the old interval: further convergence is necessary. Previous negative bulk-coating controls below505 mT retain their scope; tested-state separation is not a global enhancement bound.

**Independent physical controls.** Reciprocity alone could hide wrong energy sign, Born double counting or field ensemble. An independent reflected-Andreev-transfer action supplies the nonuniform Gibbs energy. Its small two-material zero-wave Hessian matches the conserving response within1.91e-8/4.14e-8; deliberately freezing the Born self-energy fails by.124698. Homogeneous Richardson-extrapolated differences at Gamma=0,3.0953,30 are1.15e-9,3.25e-9,2.57e-8. Finite-wave homogeneous electronic curvature approaches an independent Fourier reference approximately quadratically with8/16/32 cells. Magnetic energy is checked separately.

In F/(2N(0)Delta0²), the homogeneous action is `sum_w w*[Delta²/(2 hypot(omega,bulk)) - Re<E> + omega + Gamma/2 + (Sigma0²+Sigma1²)/(2Gamma)]`, with clean Born terms omitted, E=sqrt((omega+Sigma0+i*pi*q*vy/2)²+(Delta+Sigma1)²). Its derivatives are R_gap and−pi*j/(2sqrt(6)). This follows [Lin–Gurevich Eq.30](https://arxiv.org/html/1202.5513) and the conserving [Born functional Eq.22](https://arxiv.org/html/1909.00992). Normal, Anderson, current-reversal and auxiliary-stationarity controls pass. Fixed-field work is linear in the surface potential, without an outer Dirichlet penalty. The calibrated work-density ratio equals(Bc_coat/Bc_Nb)²=7.29: unit consistency, not experimental validation. Current-free insulator Ampere requires ik*delta Bz=0 in this static2D finite-k sector; background/zero-wave matching remains coupled.

**Limits and next decisive test.** Direct nonuniform action verification is zero wave on a small system; finite-wave action controls are homogeneous. The actual nonlinear2D candidate energy, unsampled wave/spatial sectors and joint frequency/domain convergence remain open. Strong coupling, anisotropy, realistic interfaces, defects and RF dynamics are outside the model. Next isolate angular versus depth sensitivity near the limiting substrate mode, complete matched-grid first-loss searches and both bulk controls, then decide whether a d/ell map is justified. Current evidence does not bound publication time.

**Reproduction.** Source-pinned raw energy, coating-minimum, substrate-band/search/root and joint-candidate JSON files retain full modes, diagnostics and settings. Python3.13/NumPy2.2.6; one worker and both BLAS thread limits1. Energy/coating controls use the existing `cell_stack_pilot.py --energy-reference` / `--coating-minimum`. Search, root and joint batches embed their exact `protocol_python`, avoiding another continuation subsystem. In a copied checkout extract that field to `/tmp/srf-replay.py`; run search with `--replay-lower`, root with `--coarse-upper`, joint candidate without arguments, and joint upper with `--joint-upper`. This overwrites generated outputs, not inputs. The public PR records the final code gate; receipts record actual costs and limitations. Brave and unrelated workloads were untouched.

```sh
python - <<'PY'
import json
from pathlib import Path
data = json.loads(Path('research/srf/cell_substrate_search.json').read_text())
Path('/tmp/srf-replay.py').write_text(data['protocol_python'])
PY
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python /tmp/srf-replay.py --replay-lower
```

**Cost and checks.** Five timed batches total2356.22 s (39.27 minutes), peak693.84 MiB, zero recorded process swaps; no numerical failures. All input hashes, six equilibria and24 finite-wave spectra pass their diagnostic checks; embedded protocols parse. No production code changed. The public PR records the full Linux gate. Prior energy-study costs remain separately recorded in `cell_energy_receipt.json`; no historical budget is reset.
