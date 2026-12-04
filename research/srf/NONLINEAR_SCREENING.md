# Nonlinear screening and the design-value decision

## Decision: stop this tuning branch as the novelty thesis

At 544.8 mT the freshly equilibrated 300 nm stack has a negative coating kxi0=1 eigenvalue, **-0.001135958665**, while its uniform/endpoints remain positive. The Ward defect is 1.38e-13 and eigen residual 1.02e-12. The reused 250 nm candidate has positive checked sectors at this field (weakest checked Nb mode +0.0003221560); its coating check was kxi0=0.648813, not the identical wave. This is evidence against a demonstrated thicker-film advantage, not a certified ordering of global thresholds. No further bisection or map was run.

The screening agreement weakens a novel-design interpretation of the London mismatch. Known nonlinear screening is a plausible explanation, but this comparator retains nonlocal Nb and does not separate its contribution. The bulk-flow cap still misses sampled film survival; no consequential peak-field gain or new mechanism is established. **Stop spending on thickness precision/map expansion.** Preserve the solver and reopen only around a prior-art-checked, falsifiable design question that a matched nonlinear finite-k film benchmark cannot already answer. Such a benchmark, not another decimal in Bsh, is the missing causal comparator. Joint resolution could change the weak negative mode, and physical Nb3Sn inputs could change the optimum; neither would by itself establish novelty. There is no evidence-backed schedule to a substantial publishable result. The original validated goal remains open.

## Question and matched approximation

Does a self-consistent nonlinear coating law explain the London screening discrepancy, and does the thicker candidate actually improve the tested field performance?

The earlier comparison had a specific limitation: London uses zero-flow stiffness while the coating surface is strongly pair-broken. Evaluating a homogeneous current on an already solved spatial profile was descriptive, not a freshly solved alternative. In simple terms, the old baseline held the screening strength fixed even as the current weakened superconductivity.

The new comparator replaces only coating spatial transport with isolated homogeneous Born cells. Their exact impurity/gap/current derivatives enter the existing coupled gap/Maxwell Newton solve. The clean nonlocal Nb substrate, material coefficients, temperature, barrier, frequency/angular rules and mesh remain unchanged. This is the smallest matched equilibrium comparison: it reuses the qualified finite-scattering kernel instead of adding a dirty-limit surrogate or replacing clean Nb with a depairing law that already loses its known low-kappa bulk reference.

This approximation supplies no finite-wave coating stability operator. Equilibrium agreement is not stability agreement; a bulk surface-flow cap remains a heuristic. Neither a Hessian evaluated on a nonstationary approximate background nor a homogeneous depairing condition would supply the missing criterion.

## Executed screening result

|Coating nm|Applied mT|Full interface mT|Nonlinear-local interface mT|London error mT|Nonlinear-local error mT|
|---|---|---|---|---|---|
|250|539.596211|273.444122|273.575217|-12.045935|+0.131095|
|300|539.596211|230.044040|230.322306|-20.136058|+0.278267|
|300|560.000000|241.863682|242.330300|-24.018435|+0.466618|

All three fresh equilibria meet the unchanged 2e-8 outer tolerance. Final residuals are 1.73e-8, 3.44e-12 and 1.62e-11 respectively. Compared with London, the nonlinear law removes 98.1-98.9% of the *absolute interface-field discrepancy* on these states; this is an observed comparison, not a numerical error bound. Relative surface-momentum changes are +0.0863%, +0.1204% and +0.1957%. Maximum normalized coating-gap changes reach 0.0113, 0.0167 and 0.0276, so good field agreement does not certify identical stability.

A separately labelled bulk-surface-flow heuristic remains imperfect. The existing selected bulk candidates have surface momenta 1.7373343 (475 mT) and 1.7616920 (480 mT); the nonlinear-local 300 nm state at 539.596 mT has coating-unit surface momentum 1.8102578 and therefore exceeds both caps, although the full film's sampled modes are positive. Those caps are not rigorous bounds and do not implement film finite-wave stability. This suggests missing geometry-dependent stability in the heuristic; it does not prove a substrate nonlocal mechanism or a performance gain.

## Interpretation boundaries

The coating and substrate use 1.85/18 and 0.2 reduced temperatures respectively (the existing approximately 1.85 K model convention). All applied/interface fields are tesla converted to mT, and momentum is converted from common Nb units with xi_coat/xi_Nb. The response is the static weak-coupling ideal-barrier magnetic stability problem, not RF quench performance. Finite scattering is Gamma=6.190642638333088, ell/xi0=0.2537372; no measured strong-coupling Nb3Sn input was introduced.

Generic changes of screening and optimum thickness from the nonlinear Meissner effect are already prior art: Kubo 2021, discussion following Eqs.21-23 (https://arxiv.org/html/2006.12003v1). Agreement here cannot establish a new nonlocal mechanism because the substrate is unchanged. A sampled negative mode rejects that discrete state; positive selected modes cannot certify global stability or a continuum maximum.

## Verification and reproduction

Three focused tests check the independent homogeneous Born formula, exact directional current/gap derivatives and absence of intercell transport, and the constant-profile limit against the spatial kernel. Finite-wave requests and mismatched input shapes are rejected. Exact source/input hashes, executed protocols, profiles, solver histories and timed resource receipts accompany the data. Full native/offline regression and moment replay are required on the final public commit.

One worker and one BLAS thread run under the existing normal-pressure/3GiB guard. Unrelated workloads are preserved. One launch resolved the virtual-environment Python symlink to system Python and failed before NumPy import; the retry uses the virtual-environment entry point. Both costs are charged. This is a launch failure, not scientific nonconvergence.

New guarded computation: **1014.27 s (16.90 min)**, peak **626.09 MiB**. Including the prior phase, 3352.68 s is charged against the unchanged 14,400 s comparative allocation. All completed timed children report zero swaps. Setup reused the existing environment; added data/code/note are small local artifacts, not new dependencies. Exact commands, costs and failure are in [the receipt](nonlinear_screening_receipt.json). No scientific study remains running.
