# Milestone 3 — self-consistent Born coating

Milestone 2 is frozen at78d90bd, not scientifically accepted. No parked files are archived. This milestone adds scattering to the coating while retaining the clean nonlocal substrate.

## Equations and root-cause implementation

A frequency shift alone omits the anomalous self-energy and its current vertex. In Delta(0) units, Gamma=hbar/(2 tau_imp Delta0)=pi xi0/(2 ell). For each positive Matsubara frequency the spatial kernel solves Sigma_omega=Gamma〈g〉 and Sigma_D=Gamma〈f〉. The equilibrium scalar real fields renormalize the local frequency and gap, using the same spherical hemisphere quadrature and specular boundaries. No Dynes pair-breaking parameter is added.

The variational calculation retains normal, anomalous and conjugate-anomalous self-energy channels in both Fourier harmonics. Exact cell-integrated Riccati source maps give the fixed-self-energy derivatives K and P; the implicit response solves (I−Gamma K) deltaSigma=Gamma P. Observable derivatives include this response. A converged background with a frozen self-energy tangent would be incorrect.

`response_born` is a separate native entry point; rate zero dispatches directly to the unchanged clean kernel. Python `Transport(...,gamma=...)` validates the rate; `Stack(...,film_transport=...)` applies it only to the film. Bare band/London parameters remain fixed as scattering changes, so this is a specified ideal model, not an empirical fit of measured dirty penetration depths.

## Verification

The original implementation passed25 focused tests in9.211s. After the initialization fix below,26 focused tests pass in26.268s and two retry/threshold checks pass in3.277s with strict native warnings and bounds checks. Direct zero-rate native dispatch is bitwise identical. All six outputs approach clean values proportionally at rates1e-6/1e-8, including finite wave number. Reconverged profile differences agree with the implicit gap/current tangent at approximately1e-11 on tested half-space and film profiles. The dirty-film/clean-substrate coupled Jacobian also agrees with finite differences.

Independent scalar Usadel equations use alpha=pi²q²/(12 Gamma), (omega+alpha cos(theta))sin(theta)=Delta cos(theta). At fixed alpha=.1, rates20/80/320 give current/Usadel ratios.91576/.97554/.99358; gap-current tangent ratios.86004/.95862/.98908. A separate finite-wave, zero-current gap tangent approaches Usadel with relative errors1.31%/.393%/.104%. Static dirty-limit stiffness agrees with the infinite Matsubara/Nam-limit expression to the tested cutoff tolerance. This is not a full AC Nam conductivity benchmark.

Source references: [Kubo 2022, Eq.(2), scattering and mean-free-path conventions](https://doi.org/10.1103/PhysRevApplied.17.014018); [Kubo 2021, dirty multilayer/Usadel theory](https://doi.org/10.1088/1361-6668/abdedd). `usadel_reference.py` implements the independent scalar reference rather than calling the Born solver.

## Cost and scientific scope

A small spatial dirty-stack pilot (8/16 cells,6×12 angles,16 frequencies, Gamma=pi/.2, thickness10 xi_Nb) solves Qs=1.5 in.928s and evaluates one finite-wave film spectrum in.285s. Field=.18063866 Bc,Nb(0); this weak-field pilot is not a superheating result. The 13-case coarse sweep finished with eight candidates and five unresolved cases. Original-source public CI passed1,228 tests in227.437s (10 skipped), GNU Fortran13.3, and the committed moment-refinement replay: [run46694841367](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46694841367). Nonlinear or self-energy failures terminate honestly; no clean/dirty fallback substitutes for a failed Born solve.

Clean/dirty component checks do not resolve the frozen finite-k stability/model gates. The coarse sweep reports sampled zero-mode candidates and numerical limitations explicitly. A finite grid is not global wave minimization, and an ideal weak-coupling result is not a real-cavity prediction.

## Completed coarse sweep

Reproduce with `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/born_sweep.py` in a checkout without an existing receipt. [Raw receipt](born_sweep.json) pins all four producing sources. Settings:6×12 angles,16 frequencies,8 film/16 substrate cells, T/Tc,Nb=.2 (1.85K for Tc,Nb=9.25K), ideal zero-thickness insulator. Wall1760.79s, peak RSS306,937,856bytes (~293MiB, includes compilation), zero swaps. The run ended naturally; all13 cases were attempted.

All fields below use Bc,Nb(0); bulk-film outputs are multiplied by2.7. Thickness is in clean xi0,Nb; ell is in clean xi0,film. Values are rounded sampled candidates, not converged Bsh or error bounds.

| ell/xi0,film | Bulk film | d=3 | d=10 | d=20 |
|---|---:|---:|---:|---:|
| 1 | unresolved | 2.0350 | unresolved | 3.0608 |
| 0.1 | 2.6278 | 1.5063 | 2.3120 | 3.2092 |
| 0.03 | 2.8847 | unresolved | unresolved | unresolved |

Bare-Nb coarse candidate:1.3943 Bc,Nb(0), k=0. Stack candidates at ell=1,d=3 and ell=.1,d=3/10 are substrate modes at kxi0,Nb=.0625; ell=1,d=20 is a film mode at kxi0,film=.4; ell=.1,d=20 is at the largest sampled film wave .8, so its k minimum is not bracketed. Bulk dirty candidates both select sampled kxi0,film=.4. The two Born failures (ell=1 bulk and d=10) are inner self-energy line-search status4. At ell=.03,d=3 a sign change fails the near-zero check; d=10/20 fail the outer nonlinear line search. None is interpreted as a physical threshold.

Milestone3 is **not scientifically accepted**: component clean/Usadel/static-Nam checks pass, but the map is incomplete and coarse. Larger sampled fields for thick coatings do not establish an enhancement over both bulk materials. Depth/domain, Matsubara/angular, wave-search, physical energy/current conventions and the frozen finite-k qualification remain unresolved. The immediate numerical work is reproducing the Born failure and validating the difficult nonlinear states, not another Milestone2 continuation campaign or a larger material sweep.

## Saved-profile convergence repair

The ell=1 failure reproduces during the initial transport evaluation of a bisection state, with positive gap~.83–1.00. Instrumenting the self-energy solve finds low-frequency Newton stagnation; a direct finite-difference background Jacobian agrees to1.65e-7. The cold zero-current guess allowed the iterate into a poor basin. Frequencies now run from high to low, seeding from the adjacent converged self-energy with analytic BCS frequency scaling. This keeps the same Born residual, tolerance and exact implicit tangent; the saved profile and reconverged tangent now pass. A positivity-only guard did not repair the failure. Unscaled neighboring guesses failed strong-scattering controls; scaling restores them. This focused initialization fix is preferable to relaxing residual tolerances or substituting another transport model.

The original receipt remains immutable. `born_sweep.py --retry-failed` retries only its five failed cases into `born_sweep_retry.json`, links the prior receipt by SHA256, and rejects mismatched saved settings (regression tested). Successful original cases are reused with their original source pins, not relabeled as new-source calculations. Retry results and current-source full CI are pending.
