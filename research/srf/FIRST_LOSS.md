# First-loss candidates: wave extension and resolution controls

**Decision: continue to independent physical validation: the selected 59.8 mT tested-state separation survives the completed separate controls.** At 1.85 K the baseline 250 nm, doubled-scattering stack changes sign on its Nb long-wave branch between **544.8 and 545.1 mT**; the matching bulk coating changes sign in its sampled interior wave band between **475 and 485 mT**. These are finite-grid, selected-sector crossing candidates, not globally minimized or continuum-converged superheating fields.

The next independent homogeneous threshold benchmark is now complete; see [its matched-limit result and remaining spatial gate](BULK_THRESHOLD.md). It does not promote these selected crossings to accepted global thresholds.

## Evidence that changes the decision

The stack's coupled uniform mode stays positive at 545.1 mT, while its Nb k→0+ sector is negative. The explicit kξ=.00390625 mode follows that endpoint: +.000322156 at 544.8 mT and −.000100310 at 545.1 mT. At 545.1 mT, kξ=.125 is still positive. The limiting sector permits no perturbed field through the ideal current-free insulator at nonzero k; it differs from the coupled uniform sector, whose interface field may vary. The calculated interface background is approximately 275 mT near this crossing.

For bulk coating, kξ=.5–1.1 probes are positive at 475 mT. At 485 mT, .648813 and .9 are negative, while .5, 1.3, 2.6 and 5.2 are positive. This identifies an interior finite-wave competitor rather than a uniform turning point. A continuous wave minimum and ordering among unsampled waves remain unproved. Separately, both stack layers remain positive at kξ=8,16,32 at the reused 539.596 mT state; this extends the previous window beyond kξ=4 without repeating completed kernels. It neither proves positivity beyond 32 nor repeats the high-wave window at the crossing.

| System / isolated control | Field, mT | Selected wave eigenvalue |
|---|---:|---:|
| Stack baseline | 544.8 | +0.0003221560 |
| Stack, 30/60 cells | 544.8 | +0.0001441193 |
| Stack, 88 frequency nodes | 544.8 | +0.0003221560 |
| Stack, doubled cutoff | 544.8 | +0.0003225087 |
| Bulk baseline | 485.0 | -0.0014150452 |
| Bulk, 48 cells | 485.0 | -0.0019508828 |
| Bulk, 88 frequency nodes | 485.0 | -0.0014150452 |
| Bulk, doubled cutoff | 485.0 | -0.0014145110 |

Each control freshly solves at fixed field; identical reported fields are imposed, not zero field error. Across depth grids, eigenvalue sizes depend on coordinates: compare signs or relocalized crossings. Compression and cutoff are varied separately, with the bulk-gap calibration still using its shared 8192-frequency definition. Neither both-endpoint checks at every resolution nor joint convergence/error bounds are established. Earlier angular/domain witnesses retain their original scope.

## Shared model, cost and reproduction

Both coating calculations share conserving Born Gamma=6.1906426383, ell/xi=.2537372, weak-coupling material constants and clean London parameter 89 nm. Impurity renormalization is already included in the response; no second London-depth rescaling is applied. The substrate remains nonlocal clean Nb. Base resolution is 24/48 stack cells or 32 bulk cells, 16×32 angles and 68 compressed frequency nodes. No solver, tolerance, current convention or physical boundary equation changed. Bracketing profiles provide only initial guesses; each new field is independently equilibrated.

Charged numerical time is **173.51/180 minutes**, with **1.317 GiB** peak sampled study-group RSS (0.973 GiB for completed runs). Completed timed children report zero process swaps; interrupted child CPU/swap totals are unknown. One 36/72-cell stack attempt was pressure-stopped before equilibrium and supplies no sign. Its cost is charged, and fresh 120-second normal-pressure admission preceded the smaller retry. Brave and unrelated processes were untouched. Generated model outputs contain no third-party experimental inputs. `first_loss_receipt.json` includes exact embedded protocols/configurations, source and artifact hashes, geometry pin, guard receipts, diagnostic maxima, costs and replay instructions. The historical 118.22/120-minute map ledger remains separate.

## What is needed for a publishable result

Next match an independent bulk-threshold/energy reference in shared conventions, then jointly refine and minimize the critical sectors before expanding the thickness/disorder map. Measured pilots cost minutes per equilibrium/control on this Mac; the evidence does not support a reliable total cost to the original validated goal. Existing kernel, Ward, energy and static dirty-stiffness checks support components, not the full threshold. A matched finite-kappa bulk benchmark and candidate-mode energy test remain. [Lin–Gurevich](https://arxiv.org/html/1202.5513) gives an independent large-kappa reference, whose asymptotic threshold cannot simply be imposed on the present finite-kappa coating. Real Nb3Sn strong coupling, anisotropy, interface imperfections, defects and RF dynamics remain outside this ideal model. The full validated goal is open; Milestone 2 stays frozen and no pre-SRF archive is performed.
