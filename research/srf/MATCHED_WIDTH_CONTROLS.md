# Matched low-temperature spatial controls

## Scientific decision

The exploratory clean-versus-ell/xi0=1 **uniform field-fold suppression survives halving cell widths**:32.740mT at32cells and32.964mT at64cells. The change is+.224mT (about.68% of the contrast), an observed sensitivity rather than an error bound. Continue toward a qualified scattering curve; do not call this global Bsh, a wavelength transition or a publication-ready material prediction.

| Cells | Clean fold (mT) | ell/xi0=1 fold (mT) | Suppression (mT) |
|---|---:|---:|---:|
|32|275.42976|242.68977|32.73999|
|64|275.09275|242.12915|32.96361|

## Matched method and evidence

Retain T/Tc=.2, intrinsic clean kappa=.73109236,10xi0 domain,24x48 angles,68 Matsubara nodes (prefix8/cutoff8192), specular boundaries and material units. Change only32->64 cells within each scattering case. Gamma is0 or pi/2; no manual impurity rescaling of kappa or current. Reuse the completed64-cell scattered upper endpoint. Reconverge the other backgrounds; saved profiles are guesses only. Both meshes use the same cubic-Hermite field-fold estimator with actual fields and exact branch slopes, not endpoint field ordering.

The64-cell clean Qs pair1.51/1.54 has uniform eigenvalues+.000447222/-.001142867. The scattered pair1.76/1.82 has+.000987072/-.001404946. All backgrounds close below6.3e-11, spectra are real, and work-weighted eigenpair residuals are below9e-15. Clean/scattered fold shifts are-.3370/-.5606mT. Different mode normalization on different meshes precludes reading those eigenvalue differences as field errors.

A fresh kxi0=.125 control of the saved clean positive-side state is positive (+.000711406), Ward defect1.15e-14. The matched scattered control is also positive (+.001004947), Ward defect5.65e-13. Fresh responses took6.75min (clean) and15.93min (scattered). No wave sweep or new angular/frequency scan was run. Earlier32-cell checks cover more waves; that coverage is not silently transferred to64cells. Positive sampled states do not exclude an earlier instability at another wave, another branch or between samples.

The conserving Born transport, exact impurity tangent, cell/link Maxwell equations and full finite-wave operator are unchanged. The new driver option changes scheduling only. Original output files, including incomplete last saves, remain intact with terminal receipts and SHA256 provenance. A partial file's last status 'running' is not evidence of a still-running process or of experiment completion.

## Focused workflow change

The driver previously coupled every positive equilibrium to a finite-wave probe before proceeding. At64cells, a scattered background alone costs about39min, so coupling it to the response risks the sub-hour command cap. In simple terms, a saved equilibrium and a more expensive stability check need separate bounded jobs. The opt-in `--uniform-only` mode uses the existing solve/eigenvalue path and explicitly labels positive states unprobed. The default still performs the requested finite-wave checks. This is smaller than a new continuation framework, preserves public defaults and avoids recomputing qualified backgrounds. A regression exercises both default and opt-in paths; existing seed-admission tests cover stale/unqualified data.

## Resource decision and remaining goal

Two interrupted clean commands are resource failures, not scientific negative results. Direct lid-state observations and macOS maintenance-sleep/dark-wake records explain the loss of availability. The awake clean upper retry took13.68min; the scattered lower state took38.75min. Scoped `caffeinate -i` assertions prevent idle sleep only while a job runs; no permanent power settings changed and lid closure remains respected. Resource receipts charge continuous elapsed time including sleep and timeout overshoot. Earlier allocations remain untouched.

The batch charged161.88min including both interrupted attempts, peaked at118.27MiB process-group RSS, and leaves18.12min of its new three-hour allocation. All owned workers finished. Five targeted regressions passed. The final gate is the repository full regression suite, native fixtures and moment replay on the exact public commit; its result is attached to the PR. Exact costs and provenance are recorded with `nb_matched_width_allocation.json`, `nb_matched_width_waves.json` and the comparison record. No full-map or publication-delivery estimate follows from this batch. Next test finite-wave preemption near the refined uniform-fold candidates (Qs approximately1.5181 clean and1.7837 scattered), with newly solved backgrounds and a bracketed wave minimum. Existing far-side positive anchors alone cannot answer that question. The measured64-cell costs are about13min per scattered zero-wave evaluation and16min per full scattered wave, so price that focused batch before launch; do not start another map. A further independent spatial/reference control is still required before continuum/global-Bsh acceptance. The near-Tc GL control's quantitative mode convergence remains open. The broader coating-on-nonlocal-Nb goal is unfinished.
