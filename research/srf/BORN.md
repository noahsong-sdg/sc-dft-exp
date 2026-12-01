# Milestone 3 — self-consistent Born coating

Milestone 2 is frozen at78d90bd, not scientifically accepted. No parked files are archived. This milestone adds scattering to the coating while retaining the clean nonlocal substrate.

## Equations and root-cause implementation

A frequency shift alone omits the anomalous self-energy and its current vertex. In Delta(0) units, Gamma=hbar/(2 tau_imp Delta0)=pi xi0/(2 ell). For each positive Matsubara frequency the spatial kernel solves Sigma_omega=Gamma〈g〉 and Sigma_D=Gamma〈f〉. The equilibrium scalar real fields renormalize the local frequency and gap, using the same spherical hemisphere quadrature and specular boundaries. No Dynes pair-breaking parameter is added.

The variational calculation retains normal, anomalous and conjugate-anomalous self-energy channels in both Fourier harmonics. Exact cell-integrated Riccati source maps give the fixed-self-energy derivatives K and P; the implicit response solves (I−Gamma K) deltaSigma=Gamma P. Observable derivatives include this response. A converged background with a frozen self-energy tangent would be incorrect.

`response_born` is a separate native entry point; rate zero dispatches directly to the unchanged clean kernel. Python `Transport(...,gamma=...)` validates the rate; `Stack(...,film_transport=...)` applies it only to the film. Bare band/London parameters remain fixed as scattering changes, so this is a specified ideal model, not an empirical fit of measured dirty penetration depths.

## Verification

23 focused Born/native tests pass in7.693s with strict native warnings and bounds checks. Direct zero-rate native dispatch is bitwise identical. All six outputs approach clean values proportionally at rates1e-6/1e-8, including finite wave number. Reconverged profile differences agree with the implicit gap/current tangent at approximately1e-11 on tested half-space and film profiles. The dirty-film/clean-substrate coupled Jacobian also agrees with finite differences.

Independent scalar Usadel equations use alpha=pi²q²/(12 Gamma), (omega+alpha cos(theta))sin(theta)=Delta cos(theta). At fixed alpha=.1, rates20/80/320 give current/Usadel ratios.91576/.97554/.99358; gap-current tangent ratios.86004/.95862/.98908. A separate finite-wave, zero-current gap tangent approaches Usadel with relative errors1.31%/.393%/.104%. Static dirty-limit stiffness agrees with the infinite Matsubara/Nam-limit expression to the tested cutoff tolerance. This is not a full AC Nam conductivity benchmark.

Source references: [Kubo 2022, Eq.(2), scattering and mean-free-path conventions](https://doi.org/10.1103/PhysRevApplied.17.014018); [Kubo 2021, dirty multilayer/Usadel theory](https://doi.org/10.1088/1361-6668/abdedd). `usadel_reference.py` implements the independent scalar reference rather than calling the Born solver.

## Cost and scientific scope

A small spatial dirty-stack pilot (8/16 cells,6×12 angles,16 frequencies, Gamma=pi/.2, thickness10 xi_Nb) solves Qs=1.5 in.928s and evaluates one finite-wave film spectrum in.285s. Field=.18063866 Bc,Nb(0); this weak-field pilot is not a superheating result. Full sweep and final CI are pending. Nonlinear or self-energy failures terminate honestly; no clean/dirty fallback substitutes for a failed Born solve.

Clean/dirty component checks do not resolve the frozen finite-k stability/model gates. Any forthcoming coarse sweep must report sampled zero-mode candidates and numerical limitations explicitly. A finite grid is not global wave minimization, and an ideal weak-coupling result is not a real-cavity prediction.
