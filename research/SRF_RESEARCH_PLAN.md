> **Current dependency:** the matched near-Tc Born/GL benchmark failed; normal-gradient cell-width controls expose a continuum-qualification problem. Resolve transport-scale spatial accuracy before claiming a physical wavelength crossover or extending the sweep. [Evidence and shortest next step](srf/NB_WAVELENGTH.md).

> **Active first scientific deliverable, 4 December:** resolve the low-temperature, low-intrinsic-kappa Nb uniform-scattering field/wave crossover using the existing full Born solver. The first four-rate curve is computed; selected spatial/angular/domain and frequency controls are complete; the suppression survives. Test whether impurity-dependent near-Tc GL extrapolation captures the field and first unstable wavelength. [Critical path](../NEXT_RESULT_PLAN.md) and [methods/evidence](srf/NB_SCATTERING.md) supersede the older ideal-map route below. The broader validated multilayer goal remains open; Milestone2 stays frozen.

> **4 December: quadratic finite-scattering shortcut rejected.** At qxi0=1.65,kxi0=1 the independent gap-relaxed homogeneous material curvature is−0.00086004, while the quadratic approximation gives+0.00250132; finer angular/frequency controls retain the mismatch. No film threshold or physical discovery inferred. Do not build this quadratic film solver or resume map tuning. The general finite-scattering reduced-model question and original validated goal remain open. [Evidence and next decision](srf/GRADIENT_SCREEN.md).

> **Current: stop ideal-map tuning as the novelty thesis.** A fresh nonlinear-local coating coupled to unchanged nonlocal Nb reproduces interface fields within0.13–0.47mT, replacing London errors of12–24mT. At544.8mT the300nm film has a negative coating kxi=1 mode (-0.001136); the250nm candidate retains positive checked sectors with different wave coverage. No demonstrated peak-field advantage, global Bsh or novel mechanism. Stop precision/map expansion; require a prior-art-checked design question and matched nonlinear finite-wave benchmark before reopening. No scientific study running. [Decision and reproducible evidence](srf/NONLINEAR_SCREENING.md). Follow-up: the generic failure-criterion question overlaps existing finite-kappa multilayer work. Paired homogeneous controls expose a2.537% finite-scattering/dirty-limit confound; no matched film benchmark or new campaign endorsed. [Prior-art audit and conditional lead](srf/CRITERION_PRIOR_ART.md).

> **Current result: independent Gibbs-energy controls pass; the bulk critical-wave candidate is refined.** The nonuniform coupled energy Hessian agrees with the response within4.2e-8; freezing the Born self-energy fails by0.125. An interior kxi=0.648813 coating-bulk probe is positive at499.467 mT and negative at499.591 mT. The earlier42.797 mT separation survives its separate resolution controls. No global Bsh or validated material enhancement. Next: global first-loss minimization across both layers/bulk controls and joint convergence. Milestone2 stays frozen; no archival. [Evidence and critical path](srf/ENERGY.md).

> **Cell-integrated Born response now passes the coating full-phase control.** Exact characteristics, shared Born/gap/current cell averages and cell/link Maxwell closure pass independent kernel/RK4/quadrature controls. At the withdrawn candidate, 12/20-cell pilots close every unforced phase row to ~1e−13 in 103.35 s / 95.3 MiB. The forced response remains nonzero and depth-sensitive: no accepted Bsh or enhancement. Next couple/requalify the clean-Nb substrate and both bulk thresholds; Milestone 2 stays frozen. [Implementation, evidence and next step](srf/CELLS.md).

> **Milestone 3: prior coating candidate withdrawn as a qualified instability.** Replaying the original 64-cell near-null reproduces h=−4.71e−8 and retained rows<1.14e−13, but its omitted interior phase equation reaches 0.02779. The reduced discrete response is not a sufficient physical criterion. An independent finite-current Fourier Born benchmark now covers all response channels; faster local and mapped-spectral prototypes failed actual-film qualification and are not adopted. Replace the incomplete response formulation before any further thickness/mean-free-path optimization. The validated scientific goal remains open; Milestone 2 stays frozen and no archival is authorized. [Evidence and critical path](srf/BORN.md).

> **Milestone 2 turning-point control:** μ=16/24 local k=0 field maxima are1.375024885/1.375588023 Bc(0),an observed0.04095%spread. At each maximum the generalized zero mode aligns with the nonlinear branch tangent; independently reconverged field differences verify dB/dQs. [Evidence and reproduction](srf/SPECTRUM.md). Finite-k continuation/minimization and physical energy interpretation remain open; no dirty-coating result or archival.

> **Milestone 2 in progress:** [constrained-spectrum note](srf/SPECTRUM.md) and [draft PR #3](https://github.com/noahsong-sdg/sc-dft-exp/pull/3). Gauss–Legendre μ=12/16/24 still gives +,+,− for the selected k=0 pencil mode at Qs=1.51875. Sampled near-Tc zero-mode changes agree with independent GL controls at .98/.99 Tc, but the collocation spectrum is not a qualified energy Hessian. Branch continuation, angular convergence and wave minimization remain open; no dirty-coating result or archival.

> **Active milestones (supersede the checkpoint loop):** (1) Gauss–Legendre μ quadrature with unchanged periodic φ rule, RK4/GL controls and μ-only bare-Nb study; (2) physically normalized eigenvalue continuation and wave minimization; (3) dirty/scattering coating on nonlocal clean Nb, with both bulk controls. No further midpoint/parity acceptance runs. Existing clean-film enhancements are exploratory and not publishable material predictions. Archive parked pre-SRF files only after milestones 1–2 pass. See [milestone-one note](srf/QUADRATURE.md).

> **Checkpoint026:** isolated128-frequency substrate kxi_Nb=.25returned no signature before the95sparent deadline; owned worker stopped with status124. No new physical sign inferred; prior coupled result retained. [Failure, costs and next decision](srf/SUBSTRATE_026.md). Science95.05s/~185MiB,zero swaps;phase116/120s,4s remain;prior31soverrun remains charged;no scientific job running.

> **Checkpoint025:** bare-Nb endpoint field spread0.000109%is an observation,not a bound;coating comparator lies~84%above Nb sample scale. Prioritize consequential stack controls over more coarse Nb bisection.128-frequency **coupled k=0sign positive**;substrate mode timed out. [Assessment,deadline fix and full costs](srf/FIELD_PRIORITY_025.md). Science210.15s/~185MiB;charge231sagainst200s,**31soverrun** fully recorded. Parent worker deadline added/regression tested;no scientific job running.

> **Checkpoint024:** at retained coarseQs1.5171875,k=0andkxi0=.0625signatures both negative. Their sampled intervals narrow to**1.515625–1.5171875**, but ordering remains unresolved. [Evidence and next decision](srf/ORDER_024.md). Science29.27s/~185MiB,zero swaps;phase50/60s,10s remain;older remainders separate;no scientific job running.

> **Checkpoint023:** coarse3-state/8-wave search finds first observed negative signs for kxi0=0,.015625,.03125,.0625in Qs**1.515625–1.51875**; larger sampled waves stay positive. Crossing order unresolved. AdaptiveQs1.5171875profile converged; signatures timed out. [Evidence, fix, costs and next two-signature test](srf/WAVE_SEARCH_023.md). Total science269.83s;phase290/300s,10s remain; older remainders separate; no scientific job running.

> **Checkpoint022 acceptance decision:** joint kxi0=.5loaded/zero-field pair positive; two representative joint-wave controls complete. **Bare-Nb reference not accepted yet:** angular uncertainty and threshold minimization over wave remain open. Continue with a bounded threshold/wave search, not more isolated favorable signs. [Evidence, gate assessment and revised critical path](srf/REFERENCE_DECISION_022.md). Science102.95s/~185MiB, zero swaps; phase123/160s,37s remain; older remainders separate; no scientific job running.

> **Checkpoint021:** joint96-cell/32×32sampled k=0bracket **1.5125–1.51875** retained; positive lower kxi0=.125loaded/zero-field pair complete. Reference convergence/global wave search and stack validation remain open. [Evidence and next gate](srf/JOINT_BRACKET_021.md). Science338.45s/~182MiB, zero swaps; phase359/420s,61s remain; older remainders separate; no scientific job running.

> **Checkpoint020:** joint96-cell/32×32state at Qs1.5125 retains positive k=0sign; field1.43720115Bc(T),-0.03757% vs64cells/32×32. No joint upper endpoint or finite-wave pair yet; no certified threshold/stack enhancement. [Evidence and next gate](srf/JOINT_020.md). Science227.65s/~187MiB, zero swaps; phase248/360s,112s remain; older remainders separate; no scientific job running.

> **Checkpoint019:** common positive32×32state Qs1.5125 retains positive matched loaded/zero-field signs at kxi0=.125/.5, consistent with lower-angular loaded checks. Next gate is joint spatial/angular refinement; no certified threshold or stack enhancement. [Evidence and cost/value decision](srf/COMMON_MODES_019.md). Science109.57s/~187MiB, zero swaps; phase130/160s,30s remain; older30s/53s/33s/4s/5s/7s/5s separate; no scientific job running.

> **Checkpoint018:**32×32k=0sign is positive at Qs1.5125, restoring sampled bracket **1.5125–1.51875**. Angular16/24/32brackets remain nonmonotonic; field scale~1.438Bc(T), not certified convergence. [Evidence and common-state next test](srf/LOWER_018.md). Science109.04s/~186MiB, zero swaps; phase130/160s,30s remain; older53s/33s/4s/5s/7s/5s separate; no scientific job running.

> **Checkpoint017:**32×32-angle signs are negative at both Qs1.51875/1.525; the24×24bracket fails further angular refinement. Field shift at lower point~−0.0214%, so small field changes do not establish threshold convergence. [Evidence and revised route](srf/ANGLES_017.md). Science226.60s/~184MiB, zero swaps; phase247/300s,53s remain; older33s/4s/5s/7s/5s separate; no scientific job running.

> **Checkpoint016:** at shifted angular positive endpoint Qs1.51875, kxi0=.0625 and.125 both retain positive loaded/zero-field relative signs. The missing.125 baseline is complete; global wave search and angular convergence remain open. [Evidence and next gate](srf/SMALL_WAVES_016.md). Science46.89s; phase67/100s,33s remain; older4s/5s/7s/5s separate; no scientific job running.

> **Checkpoint015:**24×24-angle k=0 sign is negative at Qs1.525, restoring a shifted sampled bracket **1.51875–1.525** (~1.4381Bc(T)). Angular convergence and finite waves near that shifted crossing remain open. [Evidence and next test](srf/ANGULAR_BRACKET_015.md). Total science115.58s/~185MiB; loaded kxi0=.125 positive but matched baseline timed out, zero swaps; phase136/140s,4s remain, older5s/7s/5s separate; no scientific job running.

> **Checkpoint014:** spatial refinement retains the inherited zero-wave sign bracket;24×24angular refinement has positive signs at both endpoints, so the old bracket is not angularly converged. [Evidence and revised next test](srf/UPPER_ENDPOINTS_014.md). Science200.40s total/~185MiB, zero swaps; charge215s across180s+40s allocations,5s extension remainder, older7s/5s separate; no scientific job running.

> **Checkpoint013:** isolated96-cell spatial and24×24-angle bare-Nb controls preserve positive sampled signs at kxi0=0,.125,.5 below the old crossing. Fixed-Q fields shift−0.03763%/−0.000345%; refined upper solve timed out, so crossing convergence remains open. [Evidence and next test](srf/REFINEMENT_013.md). Science283.44s/~184MiB, zero swaps; new300s pilot charged fully, older7s/5s separate; no scientific job running.

> **Checkpoint012:** all six saved-state bare-Nb finite waves (.0625,.125,.25,.5,1,2)/xi0 retain positive signs against matched zero-field baselines. No sampled earlier instability found; reference convergence and stack enhancement remain unqualified. [Result and next gate](srf/FINITE_WAVES_012.md). Science99.52s/~189MiB, zero swaps; new120s pilot fully charged, older7s/5s separate. No scientific job running.

> **Checkpoint011:** bare-Nb zero-wave sign change narrowed to Qs1.5125–1.51875, fields ~1.4380 Bc(T), consistent with the primary figure’s approximate scale. The finite-wave control timed out: reference gate remains open; no certified enhancement. [Results and costs](srf/REFERENCE_NB_011.md). Phase **1193/1200s**, **7s remain**, older5s separate; no scientific job running.

# Scientific direction — 30 November 2026

## Question and intended contribution

At approximately 2 K, can an ideal Nb3Sn–insulator–clean-Nb stack sustain a higher quasistatic superheating field than either bulk material alone when the substrate's nonlocal response and coupled finite-wave-number instabilities are included? Which coating thickness, if any, has a defensible advantage?

The goal is a publicly reproducible, resource-measured microscopic stability calculation that resolves this question. A negative result is useful if it rules out a proposed ideal-field advantage with quantified numerical and model uncertainty. This is not a prediction of actual RF cavity gradient, heating, losses, defects, or manufacturability. The original commodity-hardware reproducibility goal remains; the scientific observable changes from zero-field stiffness to finite-field Meissner stability.

## Why this question, and the novelty boundary

Kubo's November 2026 clean low-kappa niobium calculation explicitly identifies the low-temperature multilayer problem with nonlocal clean substrate as undeveloped. Generic coating optimization is already established: dirty-limit microscopic calculations (Kubo 2021) and finite-k coupled GL stability near Tc (Gurevich et al. 2023) are prior art. The proposed contribution is their low-temperature, clean-substrate microscopic intersection. This is a bounded literature finding, not proof that no unpublished competitor exists.

Primary sources checked:

- Kubo 2026, clean low-kappa nonlocal Eilenberger stability, including supplementary equations: https://arxiv.org/html/2606.10420v3 and https://journals.aps.org/prab/abstract/10.1103/2hv4-v8wf . Bare Nb benchmark: kappa_GL=0.7, T/Tc=0.2, Figure 2(a) plots Bsh/Bc(T), with low-temperature field scale approximately 1.44; its text estimates approximately 290 mT by treating Bc(T) as approximately Bc(0)=200 mT. Checkpoint 002 independently finds Bc(T)/Bc(0)=0.9568001 at T/Tc=0.2: do not use the approximate headline as a precise 1.44–1.45 Bc(0) reproduction target.
- Kubo 2021, dirty-limit microscopic layered optimization: https://arxiv.org/abs/2006.12003 . This already covers the fully diffusive version.
- Gurevich et al. 2023, coupled multilayer GL stability: https://www.frontiersin.org/journals/electronic-materials/articles/10.3389/femat.2023.1246016/full . This already covers finite-k layer coupling near Tc.
- Nonhomogeneous impurities 2026: https://arxiv.org/html/2609.06236v1 . Its extreme-type-II local treatment omits the transport gradient central to the proposed clean substrate.
- Paudel and Gurevich 2026, strong-coupling superheating field: https://arxiv.org/abs/2608.29842 . Material corrections may be comparable to a small stack advantage.

## Shortest defensible route

1. **Qualify the nonlocal transport path.** Implement streaming Matsubara/trajectory averages, reproduce an independent clean weak-field kernel and its local and zero-temperature limits, then nonlinear bare-Nb gap and Maxwell profiles. Measure wall time, peak memory and discretization sensitivity. This gate is necessary but is not the scientific result.
2. **Reproduce a published stability threshold.** Implement the linearized coupled perturbation problem, minimize the instability field over in-plane wave number, and reproduce Kubo's clean-Nb reference. A maximum screening current or a turning point alone does not qualify a finite-k stability threshold.
3. **Add one ideal insulating interface and coating.** Match magnetic field and electromagnetic boundary conditions; forbid pair transport across the insulator. Choose and document the coating's clean/dirty regime. First reproduce the relevant known dirty and near-Tc limits. Do not infer multilayer stability from two independent bulk thresholds.
4. **Answer the question with a bounded thickness search.** Compare stack and both semi-infinite bulk controls at the same temperature and consistent material conventions. Refine only thicknesses close to the optimum. Report the advantage against each control, instability wave number and mode localization, and separate discretization error from material uncertainty.
5. **Decide whether to expand.** Continue only if an advantage is resolved or a useful exclusion can be established at reasonable laptop cost. Otherwise revise the model, pivot, or stop. Strong-coupling, scattering, realistic interfaces and defects are subsequent sensitivity work, not silently assumed solved.

## Model and acceptance boundaries

Start with isotropic weak-coupling quasiclassics, planar specular surfaces and an ideal insulating barrier. Resolve depth, Fermi-surface angle, Matsubara frequency, domain extent and perturbation wave number independently. Document energy, length, field and current units and the mapping from kappa_GL to the transport convention. Check normal/zero-gap and zero-field limits where applicable, gauge/current consistency and bulk asymptotics. Weak-coupling spherical-Fermi-surface agreement does not establish material-level accuracy for Nb3Sn. An advantage smaller than plausible strong-coupling or scattering corrections remains model-dependent.

Completion requires a coupled finite-k instability result, independently matched reference limits, quantified numerical sensitivity, explicit model limitations, public reproducible inputs/code/results and measured representative Mac cost. A kernel test, nonlinear profile, provisional plot, or passing suite is not completion.

## Resources and execution

Preserve Brave and unrelated workloads. Use single-threaded jobs and streaming arrays; admit at most one heavy job after 120 seconds of normal memory pressure. Keep the inherited 3 GiB process-group cap, 1.5 GiB disk reserve, 256 MiB file cap and 16 MiB console cap. At the direction pivot, before its measured pilots, inherited native-study accounting was: 41,706.9638246228 / 42,000 seconds, leaving 293.0361753772 seconds; historical 11,357.646588292 seconds remain separately recorded. This pivot does not reset that ledger or authorize expensive full-scale work. Initial lightweight pilots must record actual costs and count runtime conservatively against the remaining allowance. Publish a new cost/value decision before any proposed expansion; obtain authorization if that expansion exceeds existing limits. No paid compute, outreach, browser disruption or unobserved background execution.

## Previous work

The SCDFT/SCTK benchmarks and niobium anisotropic-versus-isotropic stiffness study are parked, unfinished. Their evidence remains valid within its stated limits. The near-Tc exploratory anisotropy contrast survived the tested response-grid/interpolation controls, but shift dependence and upstream uncertainties prevented a material-accuracy claim. Those artifacts are historical evidence, not prerequisites or instructions to resume the former campaign. Pre-pivot active documents are preserved in research/archive/20261130_PRE_SRF_*.

## Checkpoint 002 shortcut assessment (historical)

[Solver audit](srf/SOLVER_REUSE_AUDIT_002.md): direct Mac reuse was not found; SuperConga requires CUDA/HIP and dirty-limit solvers omit the clean substrate physics. [Nonlinear pilot 002](srf/MEISSNER_002.md) establishes second-to-tens-of-seconds screening solves with MiB memory and resolves the thermodynamic normalization distinction. Next implement linearized transport once for both k=0 and finite-k stability, then a single coupled stack. At checkpoint 002 the retained allowance was 91.0361753772 s and stability/stack cost remained unmeasured. Checkpoints 003–004 below supersede that execution status.

## Current bounded execution extension

The user requested all five remaining steps on 30 November after disclosure of the retained 91.0361753772-second allowance. The announced interpretation caps this phase at 1,200 seconds additional numerical runtime, one scientific job at a time. Preserve the historical ledger and all other resource restrictions; record this extension separately. Checkpoint 003 below records that bounded phase; none of its provisional results supersedes validation requirements.

## Executed coupled stability checkpoint 003

[Checkpoint 003](srf/STABILITY_003.md) now supersedes the earlier implementation status: both k=0 and finite-k transport/operators, a coupled nonlinear stack and a three-thickness comparison have run. A provisional 13–14% candidate advantage survives joint depth/angular refinement, but the near-Tc independent reference exhibits unresolved depth sensitivity. The critical path is now reference convergence, then isolated controls of the one candidate and matched coating bulk, not a larger thickness sweep. Seventeen focused tests passed. No validated enhancement, 1% accuracy or physical Nb3Sn prediction is claimed.

Final checkpoint 003 charge: 1,112 s of the announced 1,200 s phase; 88 s remain. The original legacy remainder is consumed, not available again. Cumulative native charge 43,020.9638246228 s, including 1,020.9638246228 s above the original cap under this bounded extension. See costs_003.json and the final decision in STABILITY_003.md; no scientific job remains running.

## Reference checkpoint 004

[Surface-grid controls](srf/REFERENCE_004.md) greatly reduce the near-Tc discrepancy: microscopic 0.8521–0.8549 Bc(T) overlaps independent finite-kappa GL 0.8515–0.8535. This is a tested consistency check, not a convergence bound or validated low-temperature enhancement. The next decisive test is the prepared surface-focused d=3 stack and matched bulk coating control. Current phase charge1196/1200s,4s remain; cumulative native43104.9638246228s. Further numerical expansion requires authorization under the resource policy above.

## Matched low-temperature checkpoint 005

> **Checkpoint 005:** matched surface-grid and 1.5× depth controls retain an apparent **11.7–12.8%** stack advantage over bulk coating in the ideal clean model. Finer sampled brackets: stack 2.8224–2.8315 versus coating 2.5103–2.5274 Bc,Nb(0). Not a certified error bound or material prediction. [Results, limitations and next test](srf/MATCHED_GRID_005.md). New authorized phase charged **441/600 s**, **159 s remain**; no scientific job running.

The next decisive control is angular order plus local wave-number minimization at retained bracket states, followed by isolated Matsubara and domain controls. No wider thickness sweep yet. Earlier pending-authorization statements above are historical; the current bounded authorization and accounting are in costs_005.json.

## Angular/local-wave checkpoint006

> **Checkpoint006:** angular16×16→24×24 and local-wave controls retain an apparent approximately11% separation, but reveal a missed coarse-grid k=2.5 coating mode. Small field shifts do not establish threshold convergence. [Corrected interpretation and next test](srf/ANGULAR_006.md). Phase **585/600s**, **15s remain**; no scientific job running.

Next prioritize the finer stack mesh at24×24 with matched local-wave samples before more thickness optimization. The old coarse bracket omitted an intervening mode; see the report rather than treating small field shifts as stability convergence.

## Finer angular/local-wave checkpoint007

> **Checkpoint007:** finer36/72-cell,24×24 angular control retains positive sampled signs at Qs7.5 (five waves) and7.5375 (four waves); final upper k=3 check timed out. The lower point remains11.26%above the selected crossed bulk-coating point. No new instability bracket or certified enhancement. [Results and failure](srf/FINE_ANGULAR_007.md). New180s phase fully charged; old15s remainder remains separate. No scientific job running.

Next finish the one interrupted upper-state mode, then bracket the first local crossing on the finer grid. Do not interpret coarse-depth thresholds as converged. No authorization for a new multi-minute phase is implied by the old15s remainder.

## Local crossing / frequency checkpoint 008

> **Checkpoint 008:** finer-grid 32-frequency local crossing: **2.82638–2.82753**. Doubling frequency cutoff changes a mode sign; a single coating-mode 64-frequency bracket is **2.82426–2.82890**, not a full threshold. Higher-cutoff bulk comparison remains incomplete. [Evidence, timeouts and next decision](srf/LOCAL_FREQUENCY_008.md). New phase **595/600 s**, **5 s remain**; prior 15-second remainder consumed separately. No scientific job running.

The next matched controls must use the higher cutoff, saved profiles and only the needed mode blocks. Frequency sensitivity invalidates the earlier narrow root as an accuracy estimate. The material-level goal remains unfinished.

## Matched-cutoff modes checkpoint 009

> **Checkpoint 009:** matched 64-frequency comparison and neighboring modes retain an **11.61–11.79% apparent separation**: sampled stack bracket 2.82426–2.82890 versus crossed bulk point 2.53048. Lower stack state retains positive signs at all tested layer waves and coupled k=0. Not a certified enhancement. [Results and limits](srf/MATCHED_MODES_009.md). New phase **402/1,200 s**, **798 s remain**; no scientific job running.

The previously missing higher-cutoff bulk and lower substrate checks now complete. Focus next on identical-state domain/depth/cutoff controls and independent low-temperature references, not a wider thickness sweep. The validated scientific goal remains open.

## Higher-cutoff and boundary controls checkpoint010

> **Checkpoint 010:** matched128-frequency selected-point separation remains **11.60%**; coating signs stay positive and bulk sign negative. A separate 50% domain extension preserves those tested signs and changes fields by less than0.00002%. Observed controls, not a certified enhancement. [Evidence and next reference gate](srf/CUTOFF_DOMAIN_010.md). Phase **965/1,200s**, **235s remain**; no scientific job running.

Next prioritize independent low-temperature single-material/reference conventions over tighter root brackets or broader thickness optimization. The full validated scientific comparison remains open.
