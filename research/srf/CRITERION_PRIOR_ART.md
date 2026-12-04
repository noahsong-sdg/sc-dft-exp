> **Executed follow-up:** the conditional quadratic-wave shortcut fails the independent material-curvature sign screen under refinement. See [result and scope](GRADIENT_SCREEN.md). The broader lead remains open; no new film solver endorsed.

# Can good screening profiles hide a wrong film-failure prediction?

**Decision, 4 December 2026:** the generic question is already substantially answered in prior art. Do not promote it to a new campaign or build a new spatial solver merely to reproduce that fact. A low-temperature finite-scattering coating/clean-Nb model-transfer study remains a conditional lead, not an established novel or consequential contribution.

## What the primary literature already covers

|Source checked|Scope and consequence for our proposal|
|---|---|
|[Catelani–Sethna 2008](https://sethna.lassp.cornell.edu/pubPDF/EilenbergerSuperheating.pdf), Secs.III–IV, Eq.21|Arbitrary-temperature high-kappa clean-limit functional with gradient corrections. A reduced nonlinear/gradient treatment is not itself new.|
|[Pathirana–Gurevich 2023](https://www.frontiersin.org/journals/electronic-materials/articles/10.3389/femat.2023.1246016/full), Secs.4.1–4.3 and discussion following Eqs.15–17|Near-Tc finite-kappa multilayers: finite-wave instability, thickness-dependent failure, changes of limiting layer and explicit comparison with bulk-calibrated London predictions. This directly precedes the broad question we proposed.|
|[Kubo 2021](https://arxiv.org/html/2006.12003v1), Secs.II and IV|Low-temperature diffusive multilayer screening/optimization with slowly varying currents. Provides a useful asymptotic reference, not a finite-Gamma finite-kappa film stability comparator.|
|[Kubo July 2026 v2](https://arxiv.org/html/2607.11518v2), Sec.II|Dirty uniform strip without magnetic self-field: nonuniform perturbations do not preempt depairing. Its equivalence result cannot be transferred to our nonuniform magnetic-screening stack.|
|[Kubo November 2026](https://journals.aps.org/prab/abstract/10.1103/2hv4-v8wf)|Clean low-kappa Nb bulk nonlocal stability; explicitly leaves coupling to coatings for future calculations. Supports a narrower regime gap, not proof that our entire proposed comparison is absent.|
|[Paudel–Gurevich August 2026 preprint](https://arxiv.org/html/2608.29842v1), Secs.II–III|Strong-coupling large-kappa Nb/Nb3Sn using tunneling-derived spectra. Material corrections to the weak-coupling model already have current microscopic prior art. Their bulk correction cannot simply be applied as a stack threshold multiplier.|

Searches combined superheating/multilayer/Usadel with finite-kappa, finite-wave stability, local criterion, nonlocal substrate, reduced model and gradient expansion, including 2025–2026 results. This is a targeted audit, not an exhaustive citation search or a proof of absence.

## What is actually missing in our code

`nonlinear_screening.local_coating` supplies independent homogeneous Born cells and their exact gap/current tangents to `FieldBackground.solve`. It is a zero-order constitutive approximation, **not** a spatial Usadel solver. It intentionally rejects finite-wave requests. Our existing `usadel_reference.uniform` covers finite wave only at zero current; `usadel_threshold_reference.threshold` is homogeneous/high-kappa. Neither computes the proposed finite-current film eigenproblem.

A physical dirty-limit Usadel benchmark would need spectral-angle/phase gradients, electromagnetic perturbations, the same insulating-boundary conditions, a fresh stationary background and a consistent variational second derivative. Applying the full-film Hessian to our approximate background is not that benchmark. Replacing finite scattering by the dirty limit also changes constitutive physics; the replay below measures this confound before investing in a new operator.

The saved 300 nm positive state and bulk-flow rejection are comparisons to our selected bulk candidates, on different angular/depth grids. They are not a verified failure of an independently implemented published finite-wave approximation. A close field profile is not an error bound on the eigenvalue.

## Executed prerequisite: are the constitutive references matched?

Reused the existing independent analytic Born and Usadel threshold functions at Gamma=6.190642638333088, T/Tc=0.10277777777777779, the same positive-frequency nodes/weights and B/Bc(0) normalization. Both problems are homogeneous kappa-to-infinity controls, not our finite-kappa film.

|Shared frequency rule|Finite-Gamma Born B/Bc0|Dirty-limit Usadel B/Bc0|Born/Usadel minus one|
|---|---|---|---|
|8192 cutoff|0.813933974|0.793801989|2.536147%|
|16384 cutoff|0.813935154|0.793795249|2.537166%|

On the refined rule, depairing momenta in the same clean-xi0 units are 1.573437141 versus 1.332736480. At the model Bc0=0.54 T, the field difference would be 10.8755 mT. This is a model-limit difference, **not** a stack correction, error bound or new physical discovery. Stability under this rule change is observed sensitivity, not certification. The actual scattering rate cannot be silently replaced by its asymptotic limit and labelled matched.

The saved film at539.596211 mT has coating surface momentum1.808081589; our local background gives1.810257789. Selected bulk caps1.737334326–1.761691983 reject it, while the sampled film band is positive. Bulk polar order20 differs from film16 and the bulk caps are selected crossings, so this remains a heuristic disagreement rather than a qualified published-model counterexample.

No new spatial finite-wave operator was implemented: the broad novelty claim fails the prior-art gate, and the simple proposed replacement fails the constitutive-match gate. The narrower lead below remains open. The replay took 1.610s guarded, peak individual RSS 24.64MiB, zero swaps. It reproduced both saved Born references within2e-10. [Raw protocol/data](criterion_reference_audit.json) and [resource/provenance receipt](criterion_reference_receipt.json) preserve exact replay details. No production equation or test code changed, and no scientific job remains running.

## Narrow lead and a falsifiable gate

The strongest reusable lead is: **at SRF temperatures, can a controlled finite-Gamma reduced coating model preserve the limiting layer and design ordering when attached to clean low-kappa Nb?** We did not locate an exact answer in the checked sources. Practical value would be a demonstrated decision change or a reliable, substantially cheaper model with a stated validity region. Another example of London error would not meet that bar.

Before any new map, require a conserving finite-Gamma spatial-gradient comparator, or explicitly extrapolate a dirty benchmark from increasing Gamma while recalibrating both bulk controls and material scales. It must independently match homogeneous finite-current response, near-Tc gradient physics and boundary/current conventions. Then test the already saved 250/300 nm cases and their competing coating/Nb sectors. If both approaches make the same useful decision, stop this as a scientific novelty thesis. A changed eigenvalue sign alone needs numerical and physical qualification before publication.

Existing solvers, exact Born tangents, independent Fourier response, bulk controls, profiles and resource guard are reusable. The missing variational comparator has not been built or timed, so a supported total implementation/publication estimate is unavailable. Measured representative full spatial calculations cost minutes and below 1GiB here; this establishes pilot feasibility, not completion cost. The Mac is not the demonstrated bottleneck in this gate; comparability and scientific value are.
