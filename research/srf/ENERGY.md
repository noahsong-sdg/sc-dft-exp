> **Latest evidence:** [first-loss searches and depth/frequency controls](FIRST_LOSS.md) supersede this note’s next-step/status statement; results below remain historical evidence.

> **Update, 3 December:** the 250 nm doubled-rate stack survives its sampled controls at 539.596 mT; a matching bulk negative witness survives separate domain/angular controls near 527.60 mT. This approximately 12 mT separation is not a Bsh enhancement. [Latest evidence and next step](DOUBLED_BULK.md).

# Response controls and the next scientific comparison

**Decision: continue, with a conservative full-wave comparison before precision root tuning or a thickness/disorder map.** Angular and depth changes independently reverse a near-crossing mode. A surface-resolved bulk coating remains unstable below the previously positive selected-mode multilayer state. Global stability and a validated enhancement remain open. Milestone 2 stays frozen; no archival.

**Controlled result.** At identical Qs=10.622177098 and substrate wave kxi_Nb=.00390625:

|Coating/Nb cells|Angles|Field, mT|Lowest eigenvalue|
|---|---|---:|---:|
|20/40|12x24|548.409085|+7.87904e-5|
|20/40|16x32|548.455379|−.000545167|
|24/48|12x24|548.413711|−8.75108e-5|
|20/40|24x48|548.522457|−.000697026|

Both changes alone reverse the old sign. The higher angular rule confirms the negative mode, with 16/24-rule mode overlap .999999014 on identical depth coordinates. The field increments .0463/.0671 mT and eigenvalue difference .000151859 do not establish remaining angular error. Across different depth grids, raw eigenvalue sizes also change with coordinates; their signs, rather than margin percentages, support the comparison.

**Bulk comparison.** A fresh 48-cell, 16x32-angle bulk coating at q=1.45 gives 504.802847 mT and eigenvalue −.020925539 at kxi_coat=.648813143. Its surface cell is .388707 xi, versus .129057 xi in the refined coating: the longer bulk domain made equal cell counts misleading.

The targeted control retains the 239.735424-xi bulk domain and 16x32 angles, grades 32 cells to the same .129057-xi surface width, and gives **504.017687 mT, eigenvalue −.012610789**. The −.785160 mT field change preserves the negative mode. The remote mesh is coarser, so this is surface matching, not a full mesh-error bound. The previously positive 24/48-cell, 16x32-angle multilayer at 547.692401 mT remains 43.674713 mT higher in tested-state field; it retains selected-mode scope and has not been requalified at 24x48 angles.

**Cheaper long-wave endpoint.** The finite-wave matrix has a k→0+ limit available from the response already assembled during the equilibrium solve:

`finite_wave_matrix(profile['responses'][1], nb_widths, 0., C_Nb)`

This preserves the nonzero-wave interface sector. It differs from the physical coupled uniform zero-wave matrix: current-free insulator Ampere requires ik*delta Bz=0 for k≠0, while the uniform interface field can vary. At the new negative profile, the endpoint eigenvalue is −.000697386 versus −.000697026 at kxi=.00390625. A qualified prior positive profile gives +.001022343 versus +.001022467. Differences are at most 3.60e-7 and mode overlaps exceed .99999997. The negative endpoint needs no extra transport evaluation; the positive fixed-profile check costs 17.96 s and is not a new equilibrium or high-angle positive-state calculation. This supports reuse of the endpoint for this branch; larger-wave competitors still require checking. It is a continuity check, not an independent physical benchmark or global-minimum proof.

**Physical qualification and limits.** Same 1.85 K, 186.710991 nm ideal coating, conserving Born Gamma=3.095321319, ell/xi=.5075: finite scattering, not a strict dirty-limit material prediction. Previous independent Gibbs-action controls match the small nonuniform zero-wave Hessian within 4.14e-8; freezing Born feedback fails by .124698. Homogeneous energy/normal/Anderson/current-reversal controls and finite-wave Fourier/RK4 controls retain their scope. Energy/current conventions follow [Lin–Gurevich](https://arxiv.org/html/1202.5513) and the conserving [Born functional](https://arxiv.org/html/1909.00992); the calibrated work-density ratio is (Bc_coat/Bc_Nb)^2=7.29. These controls do not validate the actual nonlinear 2D candidate action, other spatial sectors, strong coupling, anisotropy, defects, realistic interfaces or RF performance.

**Next decisive step (updated).** The conservative sampled envelope and both bulk witnesses are now checked; finish the unresolved stronger-scattering contrast before a map, as recorded in CONSERVATIVE.md. Use the inexpensive long-wave endpoint alongside finite-wave competitors. The original goal remains validated Bsh(d,ell) with numerical sensitivity and public reproduction; these controls do not achieve it or bound publication time.

**Replay and cost.** Python 3.13.12/NumPy 2.2.6, one worker, both BLAS thread limits 1; no setup changes. The three new JSON files (`cell_resolution_split`, `cell_bulk_surface_control`, `cell_angles24`) embed exact `protocol_python`. In a copied checkout:

```sh
python - <<'PY'
import json
from pathlib import Path
data = json.loads(Path('research/srf/cell_resolution_split.json').read_text())
Path('/tmp/srf-replay.py').write_text(data['protocol_python'])
PY
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python /tmp/srf-replay.py
```

Repeat with each other JSON filename in that order. Replay replaces generated outputs. Three timed batches total 2046.57 s (34.11 minutes), peak 968.38 MiB, zero process swaps, no numerical failures. Five new equilibria/modes, source pins, geometry and endpoint checks pass; the public PR records the Linux gate. The receipt distinguishes the historical seed-driver/pretty-JSON pin mismatch from current verified kernel pins and fresh solves. Earlier costs remain separately recorded. Production physics, Brave and unrelated workloads were unchanged.
