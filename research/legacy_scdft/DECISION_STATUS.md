> **Checkpoint 002 — 30 November:** nonlinear bare-Nb screening profiles converge; refined fixed-Qs field 1.37934 Bc(0) = 1.44161 Bc(T), consistent with the reference's plotted scale. No independently qualified instability threshold yet. Reuse audit found no ready-to-run Mac clean-substrate stability solver. Twelve solves: 124.454 s; conservatively charged 132 s; retained allowance now 91.0361753772 s. Details: srf/MEISSNER_002.md.

> **Executed 30 November:** [transport qualification 001](srf/TRANSPORT_QUALIFICATION_001.md) passes the tested independent controls. Five-run pilot: 64.512 s, 1.734 MiB maximum numerical-process RSS, zero swaps. Continue to nonlinear bare-Nb reproduction; no stability or coating result yet. Conservatively charged 70 s; retained allowance now 223.0361753772 s.

> **Direction updated 30 November 2026.** The active project is the low-temperature Nb3Sn–insulator–clean-Nb coupled magnetic-stability calculation. See [the canonical plan](SRF_RESEARCH_PLAN.md) and current campaign state. The earlier material below is historical evidence, not an instruction to resume the parked SCDFT campaign.

# Final decision — NARROW, 27 November 2026

The bounded native campaign and requirements audit are complete. Final public
synchronization is verified after the documentation/data commit.
Read [CAMPAIGN_REPORT.md](CAMPAIGN_REPORT.md) for the scientific answer and
[REQUIREMENTS_AUDIT.md](REQUIREMENTS_AUDIT.md) for all ten deliverables.

The useful contribution is a reproducible numerical-validity study plus a
qualified exact downstream optimization. The held-out 64³ response reverses the
two-grid trend; same-band stencil differences persist. Regenerating 32³ bands
changes the response by only ~2.2e-10 relative, excluding that tested provenance
confound. Rank 38 passes both stationary-residual targets on retained inputs.

Reliable material response, fresh full-gap portability, total physical error,
novelty and unmet demand remain unproved. Stop broad screening. Continue only
through explicit portable-build/input and independent physical-validation gates.
All native owners are terminal; guarded cost 189.29 min stays below 240 min.
The two-week prompt is saved, not scheduled or automatically started.

Historical checkpoints below preserve their then-current evidence.

---

# Latest checkpoint — 2026-11-27 14:24 UTC

The held-out64response reverses the32→48trend at all temperatures. Absolute
steps contract, but no monotone convergence estimate or continuum error bound
is established. Native173.621s/881MB, all strict readback checks PASS.
A prospectively registered identical-band second-order64control will separate
velocity-stencil sensitivity; the alreadyregistered automatic32control will
separate input regeneration. Both fit the original4native-hour ceiling.
Rank38stationarity remains PASS; reliable material prediction remains unproved.
Current process state belongs to ../CAMPAIGN_STATE.md, not old checkpoints below.

---

# Latest checkpoint — 2026-11-27 13:48 UTC

Rank38 now meets both unchanged full stationary-residual targets: maximum
3.172e-11Ry≤1e-10 and RMSratio7.546e-7≤1e-5. Full check680.802s/938MB;
seed, prospective input hashes and native controls pass. This is a retained-input
stationarity result, not conditioned gap or physical-response accuracy.
No further enrichment is justified merely to exceed this registered target.

The next scientific control remains the third electronic grid. Sole native
owner87838/session2963 waits for120normal seconds to build explicit indexed+
fourth-order composition. It must then match all eight qualified fourth48exports
before64response. No64band watcher is queued. All130offline tests and public
CI441eeed pass. Saved-curve point removal/cubic/peak controls are public; local
peak interpolation does not resolve the177vs136nm discrepancy. Final verdict
remains pending the bounded grid experiment and requirement audit.

Earlier checkpoints below preserve their then-current evidence and launch state.

---

# Latest checkpoint — 2026-11-27 13:38 UTC

The strongest supported contribution is a reproducible numerical-validity and
cost study for a saved-input Nb response calculation. Reliable material prediction
is still unproved. The next two decisive controls are the full rank38 stationary
residual and a third electronic grid for the fourth-order velocity diagnostic.

Verified evidence:

- Public source/input response reproduction passes; original32-grid exports
  match bitwise. Source-built libraries and retained-input costs are recorded
  separately from unavailable microscopic cold-start costs.
- Fourth-order velocity reduces observed32-to48grid spread from~5.52% to~0.68%
  across2/4/8K. This supports the prospective stencil hypothesis, but two grids
  cannot establish a continuum error bound. The64-grid protocol is staged with
  unchanged shared-energy acceptance, explicit serialization and no launch watcher.
- Exact indexed mesh mapping preserves all eight32and48second-order exports
  bitwise. Single unprofiled native pairs show1.31x and2.73x response timing
  ratios, respectively. No statistical or end-to-end speedup follows. Current QE
  source still contains the traced lookup at the checked2026-11-27revision.
- Rank37 fails the unchanged maximum residual narrowly:1.09991e-10Ry against
  1e-10Ry; its RMSratio2.02506e-6 passes1e-5. Rank38 reduced solve takes1.115s,
  reaches coefficient residual5.725e-17 and retains positive Fermi gaps. Its
  separate full-operator check is live under a1200s/3GiBguard. No result yet.
- All125 local offline tests pass; maintained-source compilation and diff checks
  pass. Public CI52da06a passes; later composition/manifests CI remains pending.

The scientific opportunity is to make error diagnosis and convergence studies
practical with reusable microscopic inputs. This is narrower than a validated
no-cluster prediction service. Demand, physical normalization, conditioning,
production directional small-Q behavior and total cold-start feasibility remain
open. No outreach was sent. One heavy native owner at a time;64bands and the
combined indexed/fourth-order build must wait for the current owner to terminate.

The following text is historical checkpoint evidence, not current launch state.

---

# Latest checkpoint — 2026-11-27 11:35 UTC

No self-consistent physical response is accepted. Rank36's independent full
native evaluation takes580.35s/938MB. RMS residual/gap6.302e-6 passes1e-5;
maximum residual4.055e-10Ry fails1e-10. Its mean gap changes0.047% and response
changes0.093–0.094% relative to rank35. These sensitivities are not conditioned
error bounds. Rank37's measured occupation enrichment is prepared and its cheap
reduced pilot staged, not launched while the fresh build is active.

[Anisotropic moment error](ANISOTROPIC_MOMENT_GATE.md) is measured without
silently symmetrizing the gap. One37.28s cache supports five candidate analyses
in5.11s. At rank35, the computed averaging bound is~20ppm; observed changes
are-0.169/+0.900ppm. Native orbit replay, constant-gap controls, exact state
mapping and the separate single-state branch are checked. This bound concerns
one numerical operation, not self-consistent gap or physical response error.
The two grid estimates differ2.738%; rank34→35 changes response~1.01%.
Those larger effects and the prior derivative/functional gates remain unresolved.

The [public-input reproduction path](PUBLIC_RESPONSE_REPRODUCTION.md) now
retrieves31exact-hash files/12.86MB from the author's public release. Native
source tracing explains why Coulomb files are unnecessary for this response-only
entry point and why matdyn0 is generated. Isolation has not yet been demonstrated
by running it. Fresh-build attempt001 failed at nested CMake configuration;
the process-local policy propagation fix passes a real regression. Attempt002
built reference BLAS/LAPACK and QE, then failed on six private tetrahedron-helper
imports used by SCTK. An export-only interface patch passes a Fortran regression;
attempt003 is staged in a new root and waits for normal pressure.
No retained objects enter that build. All94 offline research tests pass locally;
public CI for1647d4a also passes (run45991207491).

This supports a narrow methods thesis: reusable response moments may make
otherwise hidden quadrature and averaging errors practical to diagnose on a
laptop. It does not establish decision-grade material prediction, end-to-end
laptop feasibility, validated public demand or an unsaturated platform opportunity.
The relative selector passes separate material geometry tests, not full production
qualification. Final recommendation remains pending.

The checkpoint text below records earlier milestones and their then-open gates.

---

New measured feasibility evidence: a complete retained-input Q0 nonlinear
residual and Jacobian action now pass in908.65s at882MB peak RSS, without the
67.7GiB dense allocation. See [full nonlinear gate](FULL_NONLINEAR_MAP_GATE.md).
The tested seed is unconverged; no new gap or response prediction follows.
The subsequent amplitude pass independently reproduced the stored conventional
mode action and located a projected sign change between 0.10 and 0.15 meV.
A retained-basis nonlinear candidate then converged in 1.07 s / 113 MB peak RSS,
with mean Fermi gaps 0.1663/0.1653 meV at 8.05 K. Its full native validation
completed in 785.63 s / 904 MB but failed both stationary-residual targets:
8.96e-8 Ry infinity norm and 0.00236 RMS residual/gap. Exact input preservation
and native controls pass. A tiny coefficient residual did not certify a
full-space gap. See REDUCED_NONLINEAR_GATE.md and GAP_SEED_VERIFY_GATE.md.

# Scientific decision checkpoint

[Documented converged Nb replay](ARCHIVED_NB_FINITE_Q_GATE.md) now reproduces
both released currents with reconstructed curvature. The correction changes
this real frozen state by only 2.5–2.8 ppm; large imposed-gap errors must not be
presented as demonstrated material impact. Reuse is cheap after compatible inputs
exist, but no corrected nonlinear solve or qualified Q=0 material prediction
has been established.

New method evidence: [velocity-moment study](VELOCITY_MOMENT_METHOD.md) reproduces
native geometry arrays exactly and preserves direct same-energy quadrature using
second moments. [Response-cell refinement](MOMENT_REFINEMENT_RESULT.md) changes
the first-moment result substantially; signed-support selection is a separate
source of bias. The pinned current-geometry compatibility runtime also passes.
Both [unshifted-band directions](DIRECTION_AND_ZERO_Q_GATE.md) now pass native
controls and moment conservation, but retain a ~0.906% direction discrepancy.
Their accepted runtimes are 63.9 and 60.9 s, below 182 MB peak RSS. This excludes
the tested finite-Q band shift as its main cause; it does not identify the cause.
The paired fourth-order control increases the direct result by about9% and
does not reduce the direction discrepancy (~1.04% versus~0.91%). Derivative,
energy-grid, tensor/gap mapping and physical normalization gates remain open.
A [separate exact-source symmetry regression](SYMMETRY_SCALE_FINDING.md) also
shows why arbitrarily reducing momentum can change the selected symmetry group;
its relative-tolerance candidate is not yet a material-qualified production fix. No full current-version SCTK build is implied.
[Physical interpretation](PHYSICAL_INTERPRETATION_GATE.md) is separately gated:
numerical improvement cannot alone establish experimental accuracy.

Latest material gate: [Nb geometry diagnostic](NB_MATERIAL_DIAGNOSTIC.md).
Preparation succeeded in 49.8 s / 200 MB peak RSS. Complete current on imposed
1.5-meV-gap material geometry shows roughly 5–11% released error at 2 K versus
direct occupations, but no self-consistent physical prediction. Both native
variants initially failed exactly zero-gap controls through xi/E at E=0.
The [combined correction](ZERO_ENERGY_FINDING.md) now passes those controls,
with nonzero-gap currents unchanged. The paragraph below
describes the earlier fixture milestone; the stronger geometry evidence remains
limited by the explicitly imposed gap and unconverged integration estimates.

## What is established

The strongest currently supported contribution is a reproducible numerical
correctness study of the finite-Q response workflow. Two normal-reference
expressions in the current routine disagree with direct occupation identities.
A separate finite-temperature saturation shortcut affects both current and the
upstream gap RHS. Complete-routine synthetic fixtures show that the discrepancies
survive integration or residual assembly. Narrow candidates pass the tested
references, including optimized OpenMP builds. These are numerical findings;
no corrected self-consistent material response has been established. The
[reviewable patch](patches/README.md) also includes tested exact finite-T
zero-energy product limits in current and RHS; zero-T RHS behavior is unchanged.

The public released V3Si slope extraction is reproduced near 97.6 nm after
correcting our own conversion error. The peak extraction remains inconsistent
with its published table value under the inspected archive/script combination.
That unresolved discrepancy is not attributed to the numerical bugs. Theory,
sampling, and provenance remain separate possibilities.

## What this could enable

If material-level tests show a consequential effect, a qualified correction would
let users compute finite-temperature finite-Q gaps and currents without the
demonstrated thermal-boundary error. That is a scientific reliability benefit,
distinct from faster reproduction. Its importance depends on how much real
quadrature weight lies in the affected region and how the gap solution responds.
Synthetic error magnitudes cannot answer those questions.

An accessible response workflow has a narrower possible advantage: repeated,
validated finite-temperature or anisotropic decisions from compatible reusable
microscopic inputs. Efficient stiffness and reduced-model methods already
compete with generic penetration-depth screening. No evidence currently supports
a broad unsaturated-platform or validated-user-demand claim.

## What prevents a positive feasibility verdict

New evidence: [the older saved Nb gap](NB_LEGACY_ALIGNMENT.md) aligns in all
134,807 band/k indices with retained Q=0 native geometry. Its temperature and
convergence are still unknown. [Dense interaction allocation](MEMORY_FLOOR.md)
would require 67.7 GiB even at these smaller counts, so a new unmodified dense
solve cannot fit 32 GiB RAM. Reuse or qualified memory reduction is necessary.

Legacy released state files omit curvature. The existing native inputs support
a preparation route now measured at 49.8 s and 200 MB peak RSS. Its first launched
attempt exposed a wrapper argument-contract bug, now corrected and regression-tested.
Two later runs were interrupted by host pressure before attempt 005 succeeded.
The finite-Q preparation counts differed from archived gap counts. A later Q=0
preparation matches the smaller legacy gap geometry, but [gap provenance and
scalar consistency](NB_GAP_CONSISTENCY.md) still reject assigning it to the
inspected temperature series. Matching indices alone do not qualify transfer.

Even after preparation succeeds, its imposed initial gap is not a self-consistent
material state. A predictive demonstration needs matching gap provenance,
convergence, thermal-factor consistency upstream and downstream, and validated
units/extraction. Reuse also cannot blindly preserve final state weights across
momentum: the source shifts energies before DOS interpolation. No cold-start
Mac runtime forecast is justified by the cluster logs alone.

## Next decisive evidence, in order

1. Finish the isolated public-source build and run its response probe from only
   the31 downloaded inputs. Compare the native cache and geometry to the retained
   result, check input immutability, and account for failures/build/download time.
2. Run staged rank37 reduced pilot only after the heavy build terminates. If it
   remains positive and numerically stable, consider one independent full check
   against unchanged targets. A successful residual still requires conditioning
   and refinement before a solution-error claim.
3. Resolve directional mapping without invoking the tiny-Q48-symmetry diagnostic
   as a physical limit. The separate relative-selector control establishes the
   cause, not a fully qualified response method.
4. Quantify derivative/integration and functional/normalization limitations before
   any material decision. Prefer the bounded, reproducible numerical-methods
   result if these gates cannot be closed within the campaign.

Further synthetic examples are lower priority now that the complete RHS effect
is demonstrated. Do not expand the platform or launch a material screen before
these gates. The full goal remains incomplete; this checkpoint does not replace
it with the work already finished.

Evidence entry points: [RHS finding](RHS_THERMAL_FINDING.md),
[current finding](CURRENT_IDENTITY_FINDING.md),
[preparation pilot](PREPARATION_PILOT.md), [reuse boundary](REUSE_BOUNDARIES.md),
[workflow costs](WORKFLOW_COSTS.md), and [current alternatives](CURRENT_LANDSCAPE.md).
