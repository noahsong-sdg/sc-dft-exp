# End-to-end superconducting stability inquiry

Decision and execution mandate: 6 December 2026. This is the canonical plan, superseding the checkpoint-by-checkpoint route. The user requested a plan and execution through the end of the inquiry. Scientific acceptance is not relaxed to meet a calendar or budget. A paper submission/acceptance is not promised.

## 1. What this inquiry must answer

For Nb-like intrinsic clean kappa0=.73109236, **how do temperature and uniform nonmagnetic scattering change the first loss of Meissner stability, its field and its spatial mechanism? Where do near-Tc GL or large-kappa approximations give a consequentially wrong answer?** The candidate mechanism question is whether cooling changes finite-wavelength surface failure into uniform collapse. It is a hypothesis to test, not a promised discovery. A resolved absence of that transition plus a consequential, previously unavailable quantitative disorder response can also be a substantive result. A tiny unresolved mode splitting cannot.

The broader original question remains: **does a dirty/scattering Nb3Sn coating on nonlocal clean Nb have a resolved ideal stability advantage over both matched bulk materials, and which coupled mode limits it?** The bulk mechanism study is a scientific deliverable and a prerequisite, not completion of that coating question. Do not restart the old ideal thickness map automatically.

Scientific completion means a validated, externally assessable answer in the stated model. Project closure without scientific completion is allowed only as an explicit stop decision: identify the unmet original goal, numerical/novelty/resource blocker and preserved evidence. A test, speedup, sampled sign or provisional plot does not complete either scientific question. No endless pivot to a new question merely to avoid a stop.

## 2. Raw material and current evidence

Start from the stationary gap/momentum profiles, full conserving Born tangent, current/phase rows, field-branch tangents, signed eigenmodes, quadrature rules and actual resource receipts. Interpolated folds and narrative summaries are guides, not the primary data. Saved profiles are only guesses when temperature, field, scattering or mesh changes; independently reconverge.

Verified starting point: [matched 64-cell controls](srf/MATCHED_WIDTH_CONTROLS.md). At T/Tc=.2 the clean/ell1 uniform-fold estimates are275.092752/242.129145mT; their 32.963607mT difference changes by +.223621 mT from32cells. Both lower states are positive at kxi0=.125. Global first-loss fields and a temperature-driven mechanism change are unestablished. The [near-Tc GL control](srf/SPATIAL_GL_PILOT.md) recovers the qualitative sign pattern at 256 cells but quantitative mode convergence remains open. Reuse these states and limits rather than repeat them gratuitously.

Production path: born_cell frequency/evaluate -> self-consistent Born background and exact impurity vertex -> cell_stack.Background -> fixed-field zero_wave/finite_wave_matrix -> work-weighted spectrum. Root costs measured on this Mac: about 13 min per64-cell scattered zero-wave evaluation,39 min for a three-evaluation background,16 min per scattered finite wave; about 3.4 min per clean evaluation and6.75 min per clean finite wave. Peak measured memory in the last batch118 MiB. These are particular measured configurations, not a full-study forecast.

## 3. Novelty and value gate

Primary sources rechecked 6 December:

- [Kubo2026, including supplement and Table I](https://arxiv.org/html/2606.10420v3): clean low-kappa nonlocal stability and the still-missing low-kappa intermediate-mean-free-path regime. Its clean states do not exhibit finite-wave preemption in the reported parameter range. Match its field and kappa conventions; the rounded290mT abstract is not an exact numerical benchmark.
- [Lin–Gurevich2012](https://arxiv.org/html/1202.5513): arbitrary temperature/scattering at large kappa; generic impurity effects are established. This does not establish the finite-kappa answer.
- [Pathirana–Gurevich2023](https://www.frontiersin.org/journals/electronic-materials/articles/10.3389/femat.2023.1246016/full): finite-kappa GL impurity layers and multilayers near Tc. Generic coating optimization or a finite-wave coating mode is not novelty.
- Existing [criterion audit](srf/CRITERION_PRIOR_ART.md) and [nonlinear screening decision](srf/NONLINEAR_SCREENING.md): do not resurrect the rejected quadratic coating shortcut or confuse a local homogeneous constitutive model with a spatial Usadel comparator.

This supports a bounded regime gap, not proof of absence or guaranteed impact. Refresh forward citations and current preprints before locking manuscript claims and before reopening coatings. Prefer full primary papers/equations, not old issue threads or abstracts alone. Maintain one comparison table of parameter regime, operator, observable and claimed contribution.

Value test: a robust mechanism boundary; a substantial wrong field trend/limiting sector from an approximation; or a quantitatively resolved missing regime that changes how impurity effects must be assessed. The existing12% uniform-fold contrast is a lead, not that final result. If the answer merely reproduces known limits or only an unresolvable/negligible distinction remains, close that path. Do not call every negative result publishable.

## 3a. Decisive approximation comparison, 10 December

The [completed comparison](srf/APPROXIMATION_COMPARISON.md) revises the value thesis: local large-kappa predicts only0.916mT scattering suppression, but impurity-adjusted GL extrapolation predicts33.407mT against the existing nonlocal32.964mT. The0.443mT discrepancy is not well separated from observed nonlocal spatial sensitivity and is not a new mechanism. Absolute GL deficits9.3–9.8mT remain provisional because global/continuum and clean-reference qualification are open. Do not market the suppression curve alone as the substantive discovery. Qualify the decisive anchors, then use one matched intermediate-temperature clean/ell1 comparison to decide whether a consequential deviation remains. Local references at other temperatures do not constitute microscopic nonlocal temperature results. No map or manuscript expansion until this stronger comparator/value gate passes.

## 4. Deliverable A — remove repeated exact work and price the campaign

Trace two demonstrated costs before editing: frequency() recomputes the full accepted-trial characteristic/tangent at the next Born iteration; independent wave calls repeat the same wave-independent Born equilibrium. Reuse accepted trial values and stream multiple waves through each already-converged frequency background. Keep the implicit impurity vertex at each requested wave; never freeze its variational feedback. Retain angular streaming, single-threaded operation and existing public defaults. Prefer this direct reuse over a persistent cache framework with stale-profile risks.

Verify clean/scattered and nonuniform cases, zero/finite/negative waves where applicable, backtracking/failure handling, all response/current/phase arrays, Ward closure and cross-mesh inputs. No persisted scientific cache is needed for this implementation. If later persistence is introduced, stale/wrong-profile rejection becomes mandatory. Benchmark original and optimized code on the same saved profile/rule and record sources, actual time and memory. A representative frequency pilot is not an end-to-end speed claim: require a full rule/background or multiwave replay before pricing the large search.

Exit: unchanged observables within stated roundoff/solver tolerances, independent controls still pass, and measured total cost makes the next decisive science affordable. Aim for useful savings rather than a promised speedup. Stop optimization after the measured critical bottleneck is removed; no general solver rewrite. If the pilot fails, diagnose once; reprice or stop rather than keep building infrastructure.

## 5. Deliverable B — answer the mechanism question

### Search design

Use fixed intrinsic kappa and clean-xi0 units. Gamma=pi/(2 ell/xi0). Begin with clean and ell/xi0=1 at T/Tc=.2,.6,.9,.98, reusing existing endpoints as evidence only at their original inputs. These are anchors, not a mandatory dense rectangle. Prioritize the scattered low/high-temperature endpoints; add the middle temperatures to distinguish a transition, continuous evolution or no reversal. Add ell/xi0=3 or10 only where it resolves rate dependence or connects the observed field trend; approach ell/xi0=.3 only if a dirty-limit connection carries a conclusion. No broad T-by-rate-by-thickness map.

Use the existing experiment driver/components; extend temperature and joint-wave configuration coherently if required. There must be one stable scientific path, not a new script per point or continuation/admission/branch-classification machinery. Mesh/domain must resolve transport and screening scales at the requested T; do not carry a10xi0 low-temperature box into near-Tc work without checking tails. GL/homogeneous profiles may seed solves, never replace microscopic equilibrium.

### First loss, not a fold proxy

For each conclusion-bearing parameter point, obtain a positive/negative **first-loss** bracket on the branch connected to the low-field Meissner state. Check uniform and finite-wave competitors. Search wave number in clean-xi0 units, using the existing sampled band as a starting guide; bracket interior minima, investigate both ends and expand the window if the best point lies at an edge. Refine a detected minimum and verify competing branches/modes; do not assume a smooth single minimum or infer crossing count from determinant parity. A post-fold negative state's lower field does not bound Bsh.

The immediate highest-information calculation is finite-wave preemption near the refined low-T uniform-fold candidates (Qs about1.5181 clean and1.7837 scattered), with newly converged backgrounds. Then compare its limiting mode with the impurity-dependent near-Tc prediction. Simultaneous wave processing amortizes Born equilibrium; warm starts amortize neighboring fields but never exempt reconvergence.

Record Bsh/Bc(T), the tested field interval, critical kxi0 or a resolved k=0 sector, mode localization/shape, and the distinction between a searched-window minimum and global physical qualification. Use appropriate generalized/mass normalization for comparing eigenmode magnitudes across meshes; signs and critical fields are not raw-eigenvalue error bars.

### Adaptive decision

If low/high-temperature mechanisms differ, bracket the temperature boundary and add rates only around that boundary. Initially locate a boundary to Delta(T/Tc)~.05; tighten only for a physical comparison that needs it. If mechanisms do not differ, quantify the actual first-loss disorder trend and compare with approximations. If the only difference is below demonstrated numerical resolution or material-model significance, do not burn the budget resolving a vanishing split. Close the hypothesis honestly and assess the missing-regime result on its own merit.

Exit: a defensible mechanism/field answer with a small set of conclusion-bearing points and a written value decision. No title or manuscript may claim a transition until this gate supports it.

## 6. Deliverable C — qualify the conclusion and finish the paper/replay

Spend accuracy work on the points that change the answer: clean anchor, strongest disorder contrast, either side of a mechanism boundary, and the case where the approximation fails most. Do not certify every screening point equally. Vary spatial widths, angular rule, frequency rule and domain separately where confounded; check the critical field/wavelength, not only closure residuals. Reuse existing controls only within their actual regime. Add a third spatial resolution if needed to assess the remaining field trend; do not invent a rigorous error bound from two grids or force a continuum extrapolation with an untested order.

Planning targets: sub-percent field sensitivity at conclusion-bearing points, and sensitivity small compared with the claimed physical difference; stable limiting sector and approximately10–20% critical-wave resolution where a finite wave is claimed. These are target adequacy criteria, not pre-existing accuracy claims or universal guarantees. If the near-Tc splitting is much smaller than attainable discretization changes, label it unresolved and narrow the claim; do not redefine the scientific goal as a passed GL sign test.

External checks: clean finite-kappa published reference in matched Bc(T)/kappa conventions; matched near-Tc GL with independently derived impurity coefficients; existing independent clean/Fourier/RK4, normal/zero-gap, Anderson and applicable Nam/dirty limits; energy/tangent and current conservation for a conclusion-bearing finite-current mode. Each reference has a stated transfer limit. No homogeneous high-kappa or zero-current test may stand in for a finite-current finite-kappa film benchmark. Reconcile renormalization/current and field normalization early; do not apply a GL dirty-kappa correction a second time inside Born transport.

Physical interpretation must explain what changes screening and mode localization, identify the relevant length-scale competition, and show what approximate treatment would predict instead. Do not fit a free coefficient merely to match our own result. Isotropic weak-coupling spherical-Fermi-surface, uniform nonmagnetic Born scattering, specular planar surfaces and static field remain explicit model limitations. No RF quench, material-treatment or real Nb3Sn accuracy claim follows automatically.

Publication package: one Bsh(T,scattering) figure with supported uncertainty/sensitivity markings; one mechanism/critical-wave diagram with representative normalized profiles; one GL/other-applicable-comparator error figure/table; a convergence/assumptions table; pinned raw states, code, environment and exact replay commands; actual Mac time/memory/storage and failures. Draft a complete manuscript with methods, prior-art distinction and falsifiable conclusions. Re-run targeted checks during changes and required full CI/native/moment gate once on the final commit. Verify public artifacts at that commit. Publication-ready means assessable by an independent reader, not journal acceptance or an outreach/submission action, which requires separate authorization.

## 7. Deliverable D — close the original coating inquiry

After the bulk result, refresh prior art and state one coating question that needs the nonlocal coupled model. Use the existing full scattering-coating/clean-substrate path, including interface phase/current consistency and both matched bulk controls. Neither a London profile comparison nor two independent bulk thresholds answers the coupled problem. Milestone 2 remains frozen; no pre-SRF archival is authorized.

If the question is still novel, consequential and costed to fit the remaining allocation, test at most three informative thicknesses spanning the existing150–300nm region and two justified scattering regimes, reusing qualified earlier states as guesses. Identify first loss over coupled wave sectors and which layer/localization limits it. First screen for a resolvable advantage or a useful mechanism/model-transfer failure; validate only the decisive candidates and both controls. An apparent advantage must exceed numerical sensitivity and be assessed against plausible weak-coupling/material assumptions. Include the clean limit and a correctly matched dirty/reference benchmark where claimed; the rejected quadratic/local shortcut is not a substitute.

Coating completion: a coupled, wavelength-resolved answer against both bulk materials with justified numerical sensitivity and explicit material limitations, public replay and cost. If no informative gap remains, if a matched comparator is unavailable at reasonable cost, or if the required resolution is laptop-infeasible, write an explicit stop/remaining-blocker result. Do not label the bulk paper as completion of the original stack calculation. No automatic excursion into defects, anisotropic ab-initio inputs, strong coupling, RF heating or a replacement scientific topic.

## 8. Resource envelope and gates

The 6 December plan-and-execute instruction supports this announced prospective campaign ceiling: **24 hours (86,400s) of new numerical runtime**, recorded separately. It is a spending cap, not a runtime forecast or a reset of old allowances. Phase envelopes: A<=1 h performance/price gate; B<=8 h adaptive mechanism search; C<=10 h conclusion qualification; D<=5 h conditional coating inquiry. Unused portions stay visible; any reallocation requires a published cost/value reason without increasing the total. If a scientifically complete result cannot fit, stop with an unmet-goal statement and a concrete cost estimate rather than silently extend. Writing/review is not fictitiously counted as scientific CPU work.

Initial historical balances, preserved unchanged: original 38.01026082597673s; near-Tc 455.673311249353s; near-Tc 256-cell 1071.564477625303s; low-T pilot 726.7784798331559s; matched-width 1087.3571506235749s. Keep their ledgers intact. Charge new commands by actual continuous guard time including sleep/timeout overshoot; record terminal outcomes. No 100-second micro-allocation splits or sleep diaries.

One heavy worker, one BLAS thread, target<1GiB group RSS, existing3GiB hard cap,120s normal-pressure admission,>1.5GiB disk reserve,256MiB/file and16MiB console cap; every command<55min with existing owned-group cleanup. Do not touch Brave or unrelated work. No new dependencies, paid compute, external outreach or hidden background execution. Require an awake laptop for measured work; optional command-scoped idle-sleep prevention changes no permanent power settings and does not override lid closure. Do not keep launching into repeated sleep interruptions.

Stage-level cost forecasts must be replaced with measured cost after A and representative B points, including setup/storage. Calendar planning: ideally performance/first-loss feasibility in 1–2 working days, mechanism answer during the following few days, conclusion qualification and writing in the remainder of an approximately two-week window if budget and Mac availability permit. This is a sequence and availability-dependent planning window, not a guaranteed completion date. Do not automate a recurring watcher or claim unattended progress beyond actual active execution.

## 9. Management and terminal deliverables

Use this plan plus one current state/allocation record. Publish coherent PRs for A, the scientific B result, C's qualified paper/replay, and D only if opened. Keep each code change single-purpose and under 700 non-test code lines; split larger architecture work reviewably. Report after substantive scientific/cost changes, not each root iteration, file edit or grid point. Preserve raw failures and previous results. Do not add another stack of banner checkpoints to every document.

At closure provide: the answer to each original question; what is independently checked versus inferred; the strongest alternative explanation/limitation; what could overturn the conclusion; all public artifacts; full measured resource use; a finished manuscript or a clear reason publication is not justified; and explicit achieved/unachieved acceptance gates. Rejected routes stay closed. Remaining uncertainty must have a concrete relevance, not become an excuse for endless certification.
