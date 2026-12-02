> **Current result: the coating comparison survives separate resolution checks.** The refined547.600 mT multilayer has seven positive sampled coating modes; bulk coating is unstable at 504.803 mT or below on the separately refined controls, leaving a tested 42.797 mT separation. Exact azimuthal folding roughly halves kernel cost without reducing quadrature resolution. This is not global Bsh or a validated material enhancement. Next: independent energy/interface qualification, continuous wave minimization and joint refinement before any thickness/ell sweep. Milestone2 stays frozen; no archival. [Evidence and critical path](research/srf/COATING_WAVES.md).

> **Cell-integrated Born response now passes the coating full-phase control.** Exact characteristics, shared Born/gap/current cell averages and cell/link Maxwell closure pass independent kernel/RK4/quadrature controls. At the withdrawn candidate, 12/20-cell pilots close every unforced phase row to ~1e−13 in 103.35 s / 95.3 MiB. The forced response remains nonzero and depth-sensitive: no accepted Bsh or enhancement. Next couple/requalify the clean-Nb substrate and both bulk thresholds; Milestone 2 stays frozen. [Implementation, evidence and next step](research/srf/CELLS.md).

> **Milestone 3: prior coating candidate withdrawn as a qualified instability.** Replaying the original 64-cell near-null reproduces h=−4.71e−8 and retained rows<1.14e−13, but its omitted interior phase equation reaches 0.02779. The reduced discrete response is not a sufficient physical criterion. An independent finite-current Fourier Born benchmark now covers all response channels; faster local and mapped-spectral prototypes failed actual-film qualification and are not adopted. Replace the incomplete response formulation before any further thickness/mean-free-path optimization. The validated scientific goal remains open; Milestone 2 stays frozen and no archival is authorized. [Evidence and critical path](research/srf/BORN.md).

> **Milestone 2 turning-point control:** μ=16/24 local k=0 field maxima are1.375024885/1.375588023 Bc(0),an observed0.04095%spread. At each maximum the generalized zero mode aligns with the nonlinear branch tangent; independently reconverged field differences verify dB/dQs. [Evidence and reproduction](research/srf/SPECTRUM.md). Finite-k continuation/minimization and physical energy interpretation remain open; no dirty-coating result or archival.

> **Milestone 2 in progress:** [constrained-spectrum note](research/srf/SPECTRUM.md) and [draft PR #3](https://github.com/noahsong-sdg/sc-dft-exp/pull/3). Gauss–Legendre μ=12/16/24 still gives +,+,− for the selected k=0 pencil mode at Qs=1.51875. Sampled near-Tc zero-mode changes agree with independent GL controls at .98/.99 Tc, but the collocation spectrum is not a qualified energy Hessian. Branch continuation, angular convergence and wave minimization remain open; no dirty-coating result or archival.

> **Active milestones (supersede the checkpoint loop):** (1) Gauss–Legendre μ quadrature with unchanged periodic φ rule, RK4/GL controls and μ-only bare-Nb study; (2) physically normalized eigenvalue continuation and wave minimization; (3) dirty/scattering coating on nonlocal clean Nb, with both bulk controls. No further midpoint/parity acceptance runs. Existing clean-film enhancements are exploratory and not publishable material predictions. Archive parked pre-SRF files only after milestones 1–2 pass. See [milestone-one note](research/srf/QUADRATURE.md).

> **Checkpoint026:** isolated128-frequency substrate kxi_Nb=.25returned no signature before the95sparent deadline; owned worker stopped with status124. No new physical sign inferred; prior coupled result retained. [Failure, costs and next decision](research/srf/SUBSTRATE_026.md). Science95.05s/~185MiB,zero swaps;phase116/120s,4s remain;prior31soverrun remains charged;no scientific job running.

> **Checkpoint025:** bare-Nb endpoint field spread0.000109%is an observation,not a bound;coating comparator lies~84%above Nb sample scale. Prioritize consequential stack controls over more coarse Nb bisection.128-frequency **coupled k=0sign positive**;substrate mode timed out. [Assessment,deadline fix and full costs](research/srf/FIELD_PRIORITY_025.md). Science210.15s/~185MiB;charge231sagainst200s,**31soverrun** fully recorded. Parent worker deadline added/regression tested;no scientific job running.

> **Checkpoint024:** at retained coarseQs1.5171875,k=0andkxi0=.0625signatures both negative. Their sampled intervals narrow to**1.515625–1.5171875**, but ordering remains unresolved. [Evidence and next decision](research/srf/ORDER_024.md). Science29.27s/~185MiB,zero swaps;phase50/60s,10s remain;older remainders separate;no scientific job running.

> **Checkpoint023:** coarse3-state/8-wave search finds first observed negative signs for kxi0=0,.015625,.03125,.0625in Qs**1.515625–1.51875**; larger sampled waves stay positive. Crossing order unresolved. AdaptiveQs1.5171875profile converged; signatures timed out. [Evidence, fix, costs and next two-signature test](research/srf/WAVE_SEARCH_023.md). Total science269.83s;phase290/300s,10s remain; older remainders separate; no scientific job running.

> **Checkpoint022 acceptance decision:** joint kxi0=.5loaded/zero-field pair positive; two representative joint-wave controls complete. **Bare-Nb reference not accepted yet:** angular uncertainty and threshold minimization over wave remain open. Continue with a bounded threshold/wave search, not more isolated favorable signs. [Evidence, gate assessment and revised critical path](research/srf/REFERENCE_DECISION_022.md). Science102.95s/~185MiB, zero swaps; phase123/160s,37s remain; older remainders separate; no scientific job running.

> **Checkpoint021:** joint96-cell/32×32sampled k=0bracket **1.5125–1.51875** retained; positive lower kxi0=.125loaded/zero-field pair complete. Reference convergence/global wave search and stack validation remain open. [Evidence and next gate](research/srf/JOINT_BRACKET_021.md). Science338.45s/~182MiB, zero swaps; phase359/420s,61s remain; older remainders separate; no scientific job running.

> **Checkpoint020:** joint96-cell/32×32state at Qs1.5125 retains positive k=0sign; field1.43720115Bc(T),-0.03757% vs64cells/32×32. No joint upper endpoint or finite-wave pair yet; no certified threshold/stack enhancement. [Evidence and next gate](research/srf/JOINT_020.md). Science227.65s/~187MiB, zero swaps; phase248/360s,112s remain; older remainders separate; no scientific job running.

> **Checkpoint019:** common positive32×32state Qs1.5125 retains positive matched loaded/zero-field signs at kxi0=.125/.5, consistent with lower-angular loaded checks. Next gate is joint spatial/angular refinement; no certified threshold or stack enhancement. [Evidence and cost/value decision](research/srf/COMMON_MODES_019.md). Science109.57s/~187MiB, zero swaps; phase130/160s,30s remain; older30s/53s/33s/4s/5s/7s/5s separate; no scientific job running.

> **Checkpoint018:**32×32k=0sign is positive at Qs1.5125, restoring sampled bracket **1.5125–1.51875**. Angular16/24/32brackets remain nonmonotonic; field scale~1.438Bc(T), not certified convergence. [Evidence and common-state next test](research/srf/LOWER_018.md). Science109.04s/~186MiB, zero swaps; phase130/160s,30s remain; older53s/33s/4s/5s/7s/5s separate; no scientific job running.

> **Checkpoint017:**32×32-angle signs are negative at both Qs1.51875/1.525; the24×24bracket fails further angular refinement. Field shift at lower point~−0.0214%, so small field changes do not establish threshold convergence. [Evidence and revised route](research/srf/ANGLES_017.md). Science226.60s/~184MiB, zero swaps; phase247/300s,53s remain; older33s/4s/5s/7s/5s separate; no scientific job running.

> **Checkpoint016:** at shifted angular positive endpoint Qs1.51875, kxi0=.0625 and.125 both retain positive loaded/zero-field relative signs. The missing.125 baseline is complete; global wave search and angular convergence remain open. [Evidence and next gate](research/srf/SMALL_WAVES_016.md). Science46.89s; phase67/100s,33s remain; older4s/5s/7s/5s separate; no scientific job running.

> **Checkpoint015:**24×24-angle k=0 sign is negative at Qs1.525, restoring a shifted sampled bracket **1.51875–1.525** (~1.4381Bc(T)). Angular convergence and finite waves near that shifted crossing remain open. [Evidence and next test](research/srf/ANGULAR_BRACKET_015.md). Total science115.58s/~185MiB; loaded kxi0=.125 positive but matched baseline timed out, zero swaps; phase136/140s,4s remain, older5s/7s/5s separate; no scientific job running.

> **Checkpoint014:** spatial refinement retains the inherited zero-wave sign bracket;24×24angular refinement has positive signs at both endpoints, so the old bracket is not angularly converged. [Evidence and revised next test](research/srf/UPPER_ENDPOINTS_014.md). Science200.40s total/~185MiB, zero swaps; charge215s across180s+40s allocations,5s extension remainder, older7s/5s separate; no scientific job running.

> **Checkpoint013:** isolated96-cell spatial and24×24-angle bare-Nb controls preserve positive sampled signs at kxi0=0,.125,.5 below the old crossing. Fixed-Q fields shift−0.03763%/−0.000345%; refined upper solve timed out, so crossing convergence remains open. [Evidence and next test](research/srf/REFINEMENT_013.md). Science283.44s/~184MiB, zero swaps; new300s pilot charged fully, older7s/5s separate; no scientific job running.

> **Checkpoint012:** all six saved-state bare-Nb finite waves (.0625,.125,.25,.5,1,2)/xi0 retain positive signs against matched zero-field baselines. No sampled earlier instability found; reference convergence and stack enhancement remain unqualified. [Result and next gate](research/srf/FINITE_WAVES_012.md). Science99.52s/~189MiB, zero swaps; new120s pilot fully charged, older7s/5s separate. No scientific job running.

> **Checkpoint011:** bare-Nb zero-wave sign change narrowed to Qs1.5125–1.51875, fields ~1.4380 Bc(T), consistent with the primary figure’s approximate scale. The finite-wave control timed out: reference gate remains open; no certified enhancement. [Results and costs](research/srf/REFERENCE_NB_011.md). Phase **1193/1200s**, **7s remain**, older5s separate; no scientific job running.

# Research restart ledger



## Latest — held-out indexed48 all8PASS; rank38 reduced sole owner5479

Indexed48/session37623 TERMINALPASS85.448508s/444203008B. All8prospective
original48exports bitwise equal, native/cache/component/context/input checksPASS.
public_indexed_response48_result.json owns evidence; observed unprofiled wall
ratio233.587811/85.448508=2.734x, single pair not statistical/full-workflow gain.
This qualifies only the tested32/48lookup path; no arithmetic approximation.
Original32qualification remains1.311x and bitwise8exportsPASS.

Rank38reduced008 now sole native watcher session5479, root
raw/reduced-nonlinear-008,120s/3GiB/normal120 gate. The original prospective
sixth_occupation_reduced_manifest.json was revalidated unchanged immediately
before launch. Command reduced-nonlinear-solve.x only. Poll same owner, then
reduced_nonlinear_analysis.py against the exact prepare directory in its manifest
and validate terminal/input identities. This is a reduced candidate only; if
stable, separately stage one full native residual check with unchanged targets.
No other native watcher or sampling observer. Preserve all parent/historical dirs.

Potential next scientific depth:64cubed fourth-order point to test whether the
remaining0.68% spread keeps shrinking. Not yet staged or launched. Needs explicit
64band/XML/serialization/response reader support, fresh band protocol(~850s from
48), shared reference energy target1e-6Ry unchanged, and composition of indexed
lookup with the qualified fourth geometry checked against existing48exports.
Do not relabel two-grid sensitivity as an error estimate. All physical functional,
normalization/discretization/conditioning and public full-gap gates remain open.
Final scope recommendation and requirements audit remain incomplete.

## Latest — indexed32 all8bitwisePASS; held-out48 sole owner37623

Indexed32/session95608 TERMINALPASS27.205847s/198131712B. All8exports bitwise
match the original capacity32 second-order baseline; native controls/cache,
context and consumed inputs PASS. public_indexed_response32_result.json owns
this exact-output qualification. Observed wall ratio35.671543/27.205847=1.311x;
not a repeated statistical or full-workflow speed benchmark.

Held-out indexed48 sole native owner session37623/PID40701, root
raw/public-indexed-response48-001,900s/3GiB/normal120; running at13:24:49Z,
child42942. Prospective public_indexed_response48_manifest.json freezes all8
original48output identities BEFORE this candidate. All5 previously published
component/control hashes were revalidated;3assignment/symmetry identities are
new prospective snapshots, explicitly labeled. This is second-order velocity;
do not compare to fourth-order48. After terminal use verify_refined_response.py
with this manifest and explicit --guard-seconds 900, then compare every output
to manifest baseline_exports exactly. Native/copy/context checks must also pass.
No sampling observer or other native watcher. Do not edit pinned source/verifier.

Scientific stencil result publice9a544e: fourth32→48spread0.68% vssecond5.52%,
all temperatures, pre-recorded hypothesis supported. PNG/PDF visually inspected.
Indexed code public4326110;123testsPASS10.142s plus build/native32 integrations.
Public CI46006406671 head4326110PASS. Full physical response, rank38 stationary
validation/conditioning and final requirements audit remain open. Do not claim
completion from this optimization subset. Rank38reduced008 remains staged only.

## Latest — fourth48 PASS; indexed32 exact-output sole owner95608

Fourth48/session79865 TERMINALPASS227.040529s/446545920B. All strict native,
cache/component/context/hash checks PASS. Sampling observer66419 terminal0.
The pre-recorded grid-stencil hypothesis is supported at2/4/8K: fourth-order
32→48spread0.6767/0.6777/0.6802%, versus second5.5207/5.5218/5.5244%.
grid_stencil_comparison.json owns all four values and frozen source hashes.
plot_grid_stencil.py generated standalone PNG/PDF; PNG visually inspected.
This is reduced observed two-grid sensitivity, not a continuum/physical bound.

Indexed mesh candidate implemented after source trace. mesh_equivalence.f90
scatters rotated input coordinates onto unique uniform addresses, preserves the
original periodic-distance comparison and first input index, then linearly checks
coverage. Exact source patch is SHA-bound.1920compiled cases match independent
brute force; shifted/noncubic/TR/magnetic/stride/duplicate/missing/tolerance cases
and invalid-domain checks pass. No other equations or parent artifacts change.
Official current QE develop61569eb tetra.f90 is byte-identical to the pinned
file (f2b5dde...); current_qe_tetra_source.json records current source acquisition.
This is present-code evidence, not novelty/demand proof or upstream outreach.

Indexed build/session73284 TERMINALPASS2.510227s/108249088B, all static/link
inputs unchanged, candidate source hash exactly matches prospectively declared
SHA. public_indexed_mesh_build_result.json owns this build-only checkpoint.
Indexed32 sole native watcher session95608/PID35499, root
raw/public-indexed-response32-001,120s/3GiB/normal120 gate. Prospective
public_indexed_response32_manifest.json requires all8exports bitwise equal to
public_capacity_response_result.json, plus native controls/cache/context/input
checks. Poll same owner. Do not edit pinned helper/patch/builder while active.
After PASS, register separate48exact-output protocol; no larger grid yet.
Rank38 reduced008 still staged; no other native watcher or profile observer.

Final123testsPASS10.142s, maintained compileall/diffcheckPASS. Scientific result
and candidate code await publication; last public3331ccf, f579698 CI46004860628
PASS. Physical accuracy, accepted stationary gap, conditioning and final audit open.

## Latest — fourth32 PASS; fourth48 sole owner79865

Fourth32/session91639 TERMINALPASS39.619239s/197935104B (sampled run).
Strict source/input/receipt/context/native/cache/component checks PASS; fourth
velocity raises the computed fine diagnostic8.9780% versus second order at all
three temperatures. public_fourth_response32_result.json owns evidence.
Sampling observer76469 terminal0; no monitoring process remains for32.

Fourth48 sole native watcher session79865/PID21500, root
raw/public-fourth-response48-001,900s/3GiB/normal120. Prospective manifest
public_fourth_response48_manifest.json freezes same generated48bands and fourth
probe. After terminal, run verify_refined_response.py with explicit
--guard-seconds 900 and this manifest, then compare to fourth32 and second48.
The pre-readback hypothesis is public grid_stencil_hypothesis.json/d19ee32:
if velocity error leads, the fourth-order32/48 spread should be smaller than5.52%
at each temperature. No prediction of physical accuracy or continuum bound.
Do not edit pinned verifier or public_fourth_response32_result.json while active.
A bounded read-only sampling observer session66419 watches this same48owner,
then samples at10ms until child exit or900s; it launches no computation. Poll
that handle after native terminal. Profile state/output stay under this run root.
Its timing includes uncalibrated sampling overhead; no pristine speedup claim.

Full-run sampled evidence:3278main-thread samples,2865inside read_a2fsave;
1778Fermi tetra weights,1087tetra initialization;291across bothcalc_dosk calls.
These are sample fractions, not exact phase times. DOS ratio candidate remains
deferred: even removing all9% observed DOS work gives only~1.10x in this model.
Stronger optimization lead: read_a2fsave calls generic opt_tetra_init twice;
PW/src/tetra.f90:452 onward searches full-grid points through inputpoints/symmetry.
The second call uses nsym1, noTR and an already constructed full ordered mesh,
creating a quadratic identity lookup. First-match/tolerance/shift/TR semantics
must be traced and tested before a direct mapping change. No mapper code exists.
This is a prospective optimization lead, not a qualified speedup or next launch.

Current publicd19ee32; portable fix179ad2e CI46003872378PASS;121localtestsPASS.
Rank38reduced008 remains staged; no other native queue. Full stationary gap,
conditioning, physical normalization, final scope decision and audit still open.

## Latest — fourth link PASS;32 fourth response sole owner91639

Fourth link/session80336 TERMINALPASS1.654223s/108249088B; all original/link
inputs unchanged, executable and source geometry identities recorded in
public_fourth_build_result.json. No response qualification follows from linking.

32fourth response sole native watcher session91639 under
raw/public-fourth-response32-001,120s/3GiB/normal120. Prospective
public_fourth_response32_manifest.json fixes the original public input identities,
tiny-Q/full48 diagnostic,512cells and imposed gap. Only velocity stencil changes;
require native controls, cache/components and unchanged inputs, not bitwise
velocity agreement with second order. A bounded read-only sampling observer
session76469 waits for this owner's child then samples at10ms until exit or120s;
it does not launch another native computation. Poll both handles; profile state
is profile_watch.json and outputwhole-run-sample.txt. Sampling overhead is not
separately calibrated, so this runtime is not a pristine speed benchmark.

Latest local121testsPASS9.364s; maintained compileall/diffcheckPASS. Portable
readback fix179ad2e public CI46003872378PASS. Originaldcf39b3 CI failure remains
preserved; the fix removes a Mac runtime dependency from offline file verification.
The48baseline result was verified before editing its pinned script; use the
owningdcf39b3 revision for historical code identities. After32fourth readback,
stage separate48fourth with explicit900s protocol. DOS candidate deferred;
rank38reduced008 still staged only. Full physical prediction and final audit open.

## Latest — response48 PASS233.59s; fourth link sole owner80336

Retry002/session97337 TERMINALPASS233.587811s/401113088B. All declared inputs
unchanged at strict readback before subsequent portability fix. All native
controls/cache/component checks PASS;110592fine points,512cells. Computed fine
response increases5.5207/5.5218/5.5244% from32 at2/4/8K; no convergence or
physical-prediction claim. public_response_grid48_retry002_result.json and
public_response_grid_sensitivity.json own the evidence. The original240s failure
remains preserved; retry completion does not retroactively pass it.

The consumed readback script is the dcf39b3 snapshot; its hash is frozen in the
retry manifest. Public CI46002890956 failed on Linux because that verifier imported
macos_native_guard, eagerly loading libSystem. After the native run and strict
readback terminated, replace that dependency with the existing portable hash
checker. Receipt/cwd/command checks remain local. New subprocess regression forbids
ctypes.CDLL during readback import. Do not rewrite the old consumed manifest;
use its owning revision for historical code identities. Mac launcher unchanged.

Fourth-order link sole watcher session80336, raw/public-fourth-build-001,
180s/3GiB/normal120 gate; prospective public_fourth_build_manifest.json unchanged.
After terminal, verify result/receipt/link inputs; stage fresh32 baseline first,
then separate48 using the qualified serializer and explicit900s protocol because
240 proved marginal. Require native controls and all declared inputs on each.
No concurrent native watcher; rank38 reduced008 remains staged only.

A support-only DOS arithmetic candidate is implemented with compiled synthetic
bitwise fixtures and a prospective build manifest, NOT LAUNCHED. Defer it: a
second one-second sample near the retry end captured opt_tetra_init, whereas the
original late sample captured calc_dosk. Neither interval measures total phase
fractions. No dominant-bottleneck or speedup claim is established. Obtain actual
phase timing before spending a candidate baseline. Prioritize scientific stencil
comparison and remaining gap/conditioning gates over a speculative local gain.

## Latest — response48 timed out; explicit900s retry sole owner97337

Original response48/session86926 TERMINALFAIL240.128889s/-15, peak405143552B.
All declared consumed inputs unchanged. public_response_grid48_result.json
preserves timeout, not a numerical failure or qualified response. A one-second
macOS sample near deadline observed769/769 main-thread stacks in calc_dosk.
That interval identifies the active DOS-weight routine, not complete phase timing.
Original112s grid-volume forecast was inadequate; no64cubed launch justified.

New distinct raw/public-response-grid48-retry002 sole watcher session97337,
PID92393, normal120 gate; same executable, equations and band/input identities.
Prospective public_response_grid48_retry002_manifest.json sets900s/3GiB ceiling,
not a completion forecast. This bounded15min attempt fits the existing pilot
allowance and resolves the central grid/stencil validity question if it finishes.
No automatic retry after failure. Fourth-order link remains staged/conditional.

After terminal use:
python3 research/verify_refined_response.py research/raw/public-response-grid48-retry002 research/public_response_grid48_retry002_manifest.json --guard-seconds 900
This checks exact consumed/public manifests, all source/copy/code hashes, native
receipt,110592fine points,512cells, imposed momentum, moment conservation and
cache component contraction. Default240 cannot silently accept900; regression
also rejects wrong fine grid and changed consumed data. Do not edit its pinned
verifier or consumed scripts during the watcher/run.

Native cost refreshed:61 terminal attempts8678.137533s (144.64min), including
16failed attempts1055.237142s. Active retry excluded until terminal. Four-hour
initial ceiling still applies;95.36min native headroom before this attempt.
Final118testsPASS9.343s; maintained compileall and git diff --check PASS.
Publiccdf1083 CI46001869185PASS. Physical accuracy, gap conditioning and final
requirements audit remain open; campaign end17:41UTC unchanged.

## Latest — native48 serialization PASS; response48 sole owner86926

Band48 diagonalization completed359.615475s/109379584B, but its original
output protocol FAILED: disk_io=nowf returns in QE punch before a2Fsave.
public_band_grid48_result.json preserves this failure. The XML contains all2769
completed points; do not rerun the diagonalization or relabel that protocol PASS.

A separate owning-QE XML reader/a2F writer linked in0.377621s and ran in
1.243783s/108068864B. Strict all-coordinate/26-band/weight readback PASS;
145 shared reference points max4.613280e-8Ry <= unchanged1e-6 target, no offset.
public_a2f_serialize48_result.json owns this distinct protocol. Its source copies,
XML, executable, parent receipt and declared inputs are hash-bound and unchanged.
This validates serialization and shared-point accuracy, not new-point convergence.

Response48 staged using the explicitly verified derived a2Fsave; original31
public files remain preserved. Sole watcher session86926 under
raw/public-response-grid48-001, response240s/3GiB/normal120 gate. Prospective
public_response_grid48_manifest.json binds the consumed bundle and parent
serialization. Poll same owner; after terminal verify all inputs, native controls,
cache pair and compare32/48 computed terms. Imposed gap remains diagnostic.
Fourth-order build and rank38 reduced008 are staged only, not queued.

117 tests previously passed9.353s; final post-edit suite session16556 running.
Physical response accuracy, gap conditioning and full final audit remain open.

## Latest — capacity baseline bitwisePASS;48band sole owner84791

Capacity build001/session36936 TERMINALPASS265.485332s/474333184B individual,
sampledgroup779436032B. Fresh npk300000, unchanged equations; manifests/sources
unchanged. public_capacity_build_result.json preserves build/patch/guard hashes.

Capacity32baseline001/session30840 TERMINALPASS35.671543s/187219968B.
Strict postrun all8 expectedexports bitwise match, all declaredinputs unchanged,
moment/cache controlsPASS. public_capacity_response_result.json qualifies storage
change on this path only. Original checkpoint build result retains its pre-run
numerical_baseline_qualified=false; the later response result owns qualification.

48band001 sole owner session84791/PID32048, raw/public-band-grid48-001,
waitingnormal120 since~12:29Z;105s normal observed12:31:40Z. Manifest
public_band_grid48_manifest.json pins actual copied restart inputs, scripts,
build and required32baseline. Poll same owner. After terminal run
public_band_grid_analysis.py against this original manifest, all serializedbands
and >=100common absolute reference energies target1e-6Ry; nooffsetfit.

Derived-response staging is implemented/tested but not used yet. It must label
new a2Fsave as derived and bind both source/copy to its readback identity, while
keeping original publicfiles intact. Fourth-order probe builder is prepared,
not launched; it reuses source-built libraries and changes only velocity stencil.
Rank38 reduced008 remains staged only. No other watcher/native queue.
Goal active; full physical prediction, conditioning and final audit remain open.

## Latest — dense897 numericPASS; capacity build sole owner36936 running

Dense001/session3129 TERMINALPASS98.947410s/96403456B. Strict readbackPASS all
23322 eigenvalues max4.151893e-7Ry <=1e-6, nooffset. Original hashes unchanged;
postrun consumed density/PAW/UPF copies separately match originals. NativeXML
rewritten as expected. public_dense_band_result.json public. Historical consumed
manifest remains intact; use94a6326 for its original hash-bound code readback.

Capacity build001 sole owner session36936/PID29410, raw/public-capacity-build-001,
passed normal120 gate; at12:23Z running QE after LAPACK. Child35894 live.
Public capacity manifest binds current builder/probes/archives; do not edit those
while build active. All outputs under guarded root. No response or rank38 watcher.
After terminal check receipt/build-result, stage unchanged32 public response and
require all8 exports bitwise before48. Forecast262s/guard1200s/3GiB.

Prospective48grid stager/readback/tests committed, BAND_DERIVATIVE_REFINEMENT_GATE.md:
fixed density, automatic48, la2F serialization, >=100sharedpoints/1e-6Ry nooffset,
all XML/a2Fsave records agree; forecast334s/guard1200. Not launched/staged yet.
Follow-up response240s conditional on fresh baseline and generated-band pass.

Review fixed two actual provenance boundaries: preserve originala2F catalog hash
after reference read; pin actual consumed restart copies. Only consumedXML may
be rewritten at native execution, path-specific postrun check. Regression against
old implementations confirms both gaps.113 testsPASS8.412s, compileall/diffcheck
PASS. No physics/conditioning claim; goal active until full audit/verdict.

## Latest — rank37 full target FAIL; dense897 sole owner3129 running

Full37/session79090 TERMINALPASS513.389230s/926105600B, scientific targetFAIL:
Rinf1.099906719e-10Ry >unchanged1e-10; RMSratio2.025058e-6 passes1e-5.
Tile3.963e-15/JacFD3.405e-9 and bitwise seed preservationPASS. Strict result
verify_fifth_occupation_gap_result.json; no stationary/conditioning/physical claim.
Updated gap-validation figure inspected; rank37 remains above maximum target.
Same-cache rank37 response changes~ -0.038% from36, still diagnostic only.

Next measured enrichment rank38 prepared9.75s/194854912B; relative occupation
defect2.053155e-6. sixth_occupation_reduced_manifest.json stages008 only, no watcher.

Dense897 sole owner session3129/PID14264 publicguard, raw/public-dense-band-001;
normal gate passed, live log atpoint401/897 at12:17Z. Poll same owner and run
public_dense_band_analysis.py with original public_dense_band_manifest.json
BEFORE editing any of its pinned scripts. Every eigenvalue target1e-6Ry, nooffset.

Point-capacity build support/public protocol committedf06c6ee; CI45996815738PASS.
108 testsPASS7.302s, maintainedcompileall/diffcheckPASS. Larger build not launched,
conditional on dense readback. New48grid stager/readback are work in progress,
not yet a qualified experiment. Goal active; deadline17:41UTC unchanged.

## Latest — rank37 reduced PASS; full residual owner79090 running; dense replay staged

Rank37 reduced007/session1397 TERMINALPASS0.912687s/132661248B; four Newton
steps, coefficient residual1.735e-17. Means0.153378963103/0.152473363255meV,
about -0.0190/-0.0194% from rank36. Candidate SHAa22da42064fdcaf6115660e60ae156466a3e51c416f0dad6444f9c89dbfed541.
This is a reduced solve, not stationary certification. Enrichment/reduced result
JSONs and prospective verify_fifth_occupation_gap_manifest.json are preserved.

Full37 sole heavy owner session79090/PID74407, raw/verify-reduced-gap-006,
passed120s normal gate12:06:05Z. Live process and same session confirmed12:09Z.
Poll same owner, then verify_gap_candidate.py against prospective manifest.
Unchanged inf1e-10Ry/RMSratio1e-5 targets; conditioning remains separate.

Complete897point32cubed saved-density band replay staged at
raw/public-dense-band-001 with public_dense_band_manifest.json, NO watcher.
Launch only after full37 terminal; public guard600s/3GiB/120s normal gate.
PUBLIC_DENSE_BAND_GATE.md records forecast190s, all23322 eigenvalues target1e-6Ry,
no fitted offset, originals unchanged. This is baseline replay, not refinement.
Pinned QE npk40000 cannot hold expanded48cubed; consistent rebuild plus unchanged
32 baseline is required before larger response grids. No larger run authorized
by this checkpoint alone.107 research tests PASS7.719s; compileall excluding raw
and git diff --check PASS. Goal remains active, final verdict/audit incomplete.

## Latest — eight-point public band replay PASS; rank37 reduced owner1397 waiting

Bandretry002/session34959 TERMINALPASS1.694869s/91963392B. Publicguardactual
integration PASS. public_band_pilot_analysis readbackPASS: all208eigenvalues,
maxdifference9.605039e-9Ry <=unchanged1e-6; nofittedoffset; declaredoriginals
hashunchanged. public_band_pilot_result.json binds receipt/output/manifest.
Gamma XML/a2Fsave agreement2.101e-13Ry. Actualdensea2Fsave26x897 on32³,
weightsum2. Full897replayforecast190s fromwholepilot, uncertainkcost; prospective
600s boundedproposal documented, notlaunched. Publicbandguardentrypointavailable.

Rank37 reduced solewatcher session1397/PID70714 waitingnormal120s since12:01:11Z,
raw/reduced-nonlinear-007, fifth_occupation_reduced_manifest.json. Pollsameowner;
afterterminal reduced_nonlinear_analysis againstoriginalprepare, compare36means,
thenconditionalfullpassdecision. Noothernativequeued. Usergoalstillactive.

## Latest — public Mac guard tested; corrected band retry002 sole owner34959

Band001/session87649 TERMINALFAIL0.479521s/12910592B, beforediagonalization:
cell_base_init rejects celldm1 withCELL_PARAMETERS bohr (doublelattice).
stage_public_band_pilot now emitsCELL_PARAMETERS alat andnormalizesvectorsby
originalalat; coordinates/kpointscale unchanged, round-tripregressionPASS.
Oldfailure preservedpublic_band_pilot_attempt001_result.json; oldmanifestintact.

Public macos_native_guard.py copies qualified processguard body; CLI addsfresh
owner refusal,120normalgate, declaredcwdreceipt placement, andpre/postwait staged
hashchecks. Tests realchildPASS, exit7FAIL, deadlineFAIL, windowreset/timeout,
staleinput/changedcommand/duplicate rejectionPASS. Linux skips4Mac integration
fixtures explicitly. All103testsPASS7.305s locally, compileall/diffcheckPASS.

Bandretry002 session34959/PID66381 solewatcherwaitingnormal120s, newroot
raw/public-band-pilot-002; public_band_pilot_retry_manifest.json binds newcode,
exeandinput. Pollsameowner; afterterminal run public_band_pilot_analysis.py with
retrymanifest. Unchanged208eigenvalue1e-6Ry target, nooffsetfit, originalsunchanged.
Rank37 stillstagedonly. Public CI45994256684 for d02ffa0PASS. Goalactive.

## Latest — PUBLIC RESPONSE QUALIFIED; fixed-density band owner87649 waiting

Native public-response-run-001/session70592 TERMINALPASS33.235417s/187170816B.
All8exports bitwise identical to retained response-moment-cache-001: moments.txt,
assignment txt/bin, symmetry, raw/averagedcache txt/bin. moment_analysis and
cachepair readerPASS; all prospective filehashes incl31publicinputs unchanged.
public_response_run_result.json preserves hashes/comparison/receipt. No Coulomb,
Z,basis or retainedbinary/library needed. Diagnostic reproducibility nowqualified;
not physical small-Q, stationarygap or microscopic cold-start prediction.

Bandpilot001 session87649/PID60826 sole watcher waitingnormal120s since11:53:28Z,
then180s/3GiB. Manifest public_band_pilot_manifest.json binds executable and
inputs. Pollsameowner. Afterterminal run public_band_pilot_analysis.py against
that manifest; no fittedoffset, all208eigenvalues <=1e-6Ry, originalsimmutable.
Rank37 stillstagedonly. Standalone band guardentrypoint stillpending.

Public CI45993915353 for3f8d100PASS. Snapshot50guardedattempts includes4source
builds andpublicnativerun; refreshcost totalsfromJSON, notolder paragraphs.
Goalactive; physicalprediction/conditioning/refinement/finalverdict stillopen.

## Latest — fresh build004 PASS; isolated public response owner70592 waiting

Build004/session43299 TERMINALPASS261.642768s, individual466403328B,
sampledgroup503365632B. Six sourcearchives reused from fresh001downloads;
all extraction/configuration/objects/libraries fresh. public_response_build_result.json
binds buildcommands/logs/executable/compatibilitypatch and receipt. SevenPUBLIC
exports, offline/hashrecipes andconfiguredCPP only; no arithmeticimport.

Stage public-response-run-001 uses31original publicinputs; manifest
public_response_run_manifest.json, sole nativewatcher session70592/PID53582,
normal120s gate since11:50:32Z then120s/3GiB. Pollsameowner; noothernativequeue.
Afterterminal: moment_analysis, exactfilehash/cache/assignment comparison with
response-moment-cache-001 and31original inputhashes. BuildPASS is notnumericPASS.

Eight-point fixed-density public-band-pilot-001 stagedagainstfreshPW, manifest
public_band_pilot_manifest.json; launcher exists butNOTSTARTED. Rank37 also
stagedonly. Public bandanalysis requiresguardreceipt; portable guardentrypoint
stillneedsdocumentation/code before callingit standalonepublicreproduction.
Actualderivativegrid is32³ froma2Fsave, notXMLtwo8³. Usergoalactive.

## Latest — build004 live; public band pilot staged with corrected execution trace

Sole heavy owner session43299/PID76499 passednormal120s11:45:43Z; LAPACK
completed, QE make inprogress. Prior324fd1e public CI45992953127PASS. Pollsame
owner. No response run or rank37 watcher active.

New PUBLIC_BAND_REPLAY_GATE.md traces fixed-density eight-point calibration,
with stage_public_band_pilot.py + public_band_pilot_analysis.py. XML1024points
are NOT response derivative grid: read_a2fsave discards XML et, reads897irreducible
bands and expands32³. Initial XML8³ hypothesis corrected before anynativepilot.
Eight-point replay instead tests density reconstruction/cost; no refinement claim.
Source QE cutoffs/eigenvalues conversione2=2verified. Exact public context,
40/320Ry,32/24FFT,26bands; original hashpreserved; nooffsetfit; <=1e-6Ry208value
replay target; guard180s/3GiB after120normal. Notstagedagainstanexe orlaunched.
All99 researchtestsPASS7.492s, maintainedcompileall/diffcheckPASS. Nativeintegration
pending. No full-gridband orrefinement run inferred fromthispilot.

## Latest — attempt003 terminal; both QE export boundaries tested; retry004 waiting

Owner17058/98608 TERMINALFAIL248.847201s/476594176B, at private
elph_tetra_delta1 import in sctk_coulomb. Earlier6helper exports compile. Added
onlyPUBLIC export for this existing procedure; actual compiler/client regression
fails before and passes after, body unchanged/repatch rejected. All95testsPASS
6.403s; maintained compileall/diffcheckPASS. Source comparison2538matching files,
9differences retained/fresh identifies other arithmetic/preparation patches;
none imported. public_response_build_attempt003_result.json preserves evidence.

Retry004 session43299/PID76499 sole watcher waitingnormal120s since11:43:43Z.
Prospective public_response_build_retry004_manifest.json; fresh root build004,
archive reuse only. Poll same owner; rank37 staged only. No public native output
qualification yet. CI prior907ecd5PASS45992021572. Final report/audit incomplete.

## Latest — public CI907ecd5 PASS; build003 running; requirements audit added

CI45992021572 completed success for907ecd5. Session17058 watcher98608 live,
normal120s passed11:38:48Z, fresh build003 now compiling LAPACK. This is the
only heavy owner. Poll it; do not launch rank37. REQUIREMENTS_AUDIT.md maps all
8scientific questions/10deliverables to owning evidence and explicitly open
gates. CAMPAIGN_REPORT.md links it. No completion or material prediction claim.

## Latest — attempt002 interface failure diagnosed; retry003 sole pending owner

Build002/session17080 TERMINALFAIL281.616652s/469352448B. LAPACK+QE build PASS;
SCTK nesting_proj imports six private QE tetrahedron procedures. Retained source
exports them; fresh patch now changes onlyPUBLIC names, no routine arithmetic.
Fortran module/client regression fails before and passes after; repeated patch
rejected, bodies identical. All94 researchtestsPASS5.944s, compileall maintained
sources PASS, diffcheckPASS. Native integration stillpending.

Retry003 session17058/PID98608 is the only watcher, waiting normal120s since
11:36:48Z; research/raw/public-response-build-control-003 owns guard. Fresh
root public-response-build-003, source-archive reuse only; prospective
public_response_build_retry003_manifest.json binds source/launcher. Poll same
owner; rank37 staged only. public_response_build_attempt002_result.json preserves
failure, prior manifest and log hashes. Do not restart002 or overwrite receipts.

Accounting now47terminalattempts6616.466s, including2buildfailures298.081s;
other45attempts6318.385s. Scope regression fixes misleading compilation-excluded
wording; math unchanged. Living report published81ab796; final verdict pending.

## Latest — rank37 staged, fresh build002 still owns heavy slot; public CI PASS

Public CI45991207491 for1647d4a completed success. Local92testsPASS7.320s.
Rank37 reduced manifest fifth_occupation_reduced_manifest.json stages unchanged
executable and new measured basis006; no watcher launched. Build002 owner13042
/session17080 live: LAPACK PASS123.916s; QE configure PASS, make-j2 progressing.
DECISION_STATUS.md now records rank36's actual RMS PASS/max FAIL rather than
pending validation, and the public isolation gate. Poll build owner before any
new native launch. Whole goal and physical-response gates remain incomplete.

## Latest — fresh public-source retry002 compiling; CMake root-cause regression PASS

Retry watcher PID13042/session17080 owns the only heavy job, running since
2026-11-27T11:30:06Z after120 continuous normal-pressure seconds. New build root
research/raw/public-response-build-002 reuses only exact-hash source archives
from attempt001, no configured trees/objects. Prospective
research/public_response_build_retry_manifest.json binds the changed script.
LAPACK configuration PASS3.982s; reference-library compilation in progress.
Poll same owner; do not duplicate or launch rank37 concurrently.

Root cause: outer CMake cache policy did not initialize nested try_compile
projects. Per-process CMAKE_POLICY_VERSION_MINIMUM environment now propagates
that existing policy choice. Actual nested CMake4 regression fails without it
and passes with it; third-party numerical source remains unchanged. All92 tests
PASS7.320s under Python3.13. compileall excluding downloaded raw vendor trees
PASS; git diff --check PASS. Broad compileall initially encountered a vendored
Python2 helper under raw; that is outside maintained Python sources, not a
research-code syntax failure. Fresh native build remains pending, not qualified.

## Latest — rank36 full RMS PASS/max FAIL; public-input bridge first build diagnosed

Owner26476/child91148 TERMINAL guardPASS580.345961s/937852928B. Strictreadback
RMSratio6.30183e-6 passes1e-5, Rinf4.054997e-10Ry fails1e-10. Exactseed/native
controls PASS. verify_fourth_occupation_gap_result.json published; noneaccepted.
Rank36 response atunchangedcache changes+0.0925/+0.0941% vs35; averagedmoment
bound remains operation-specific. rank36_anisotropic_response_result.json binds
it. Rank37 basis prepared in raw/enriched-basis-006; prep owner83060 terminal
15.52s/184926208B, relativedefect7.70566e-6. No rank37 native solve queued.

Public source trace found response-only candidate inputsubset31files/12855871B,
not58files/1.45GB. All31 freshlydownloaded/hashverified in74.642s; public_response_
input_download_result.json. read_elph nevercallsread_Coulomb; QE q_points WRITES
matdyn0, explainingworking/publicfiledifference withouta hiddeninputtransform.
Native isolated subset still UNTESTED. New public build/stage/acquisition code
and91preflighttestsPASS5.868s(Python3.13) preserve provisional status.

Owner78628/PID6042 TERMINALFAIL16.464s afterfreshdownloading/hashcheckingall6
sourcearchives, beforeFortranlibrarybuild. LAPACKnestedtry_compile doesn'tinherit
outerCMAKE_POLICY_VERSION_MINIMUM; CMake4 rejectsINSTALL minimum3.2. Failure,
sourcepins/receipthashes preserved in public_response_build_attempt001_result.json.
Next: per-process CMake policy ENV, realnestedCmake regression, thennewfreshbuild
attempt/root after120normalpressureseconds. Keepoldattemptintact. Noheavyjobactive.
CI45988589430 for2294de5 previouslyPASS. Goalactive; final report stillmissing.

## Latest — anisotropic observable audit published; rank36 full owner26476 waiting

Code bb3cf52 implements native orbit replay and signed-weight triangle bound,
including measured cache replay +64eps contraction allowance (not formalinterval
transcendental certification). One-cache material run owner19935 TERMINAL
PASS37.280349s/194461696B. Five candidate analyses take5.11s/176177152B;
`anisotropic_candidate_response_series.json` binds their unchanged gaps and
cache/source hashes. Rank35 averagingbound20.071/19.593ppm; actualchanges
-0.169/+0.900ppm. Constant native controls match3.54e-16. Separate12288
single-state records/grid are preserved identically; regression covers the
native >=2-node boundary, stale receipt/input, symmetry/support/replay failures.
84 regressions PASS5.986s, retained-native builds PASS, compileall/diffcheck PASS.
New response figure PNG/PDF generated and visually inspected. Physicalresponse
still unqualified: two-gridspread2.738%,rank34->35 responsechange~1.01%, plus
derivative/functional/discretization/gapconditioning gates. No fitted SI factor.

Rank36 basis preparation14.92s/184532992B; relativeoccupationdefect2.67829e-5.
Reduced owner34614 TERMINALPASS0.893453s/129417216B,4iterations, coefficient
residual4.51028e-17, means0.1534081823/0.1525029520meV(~0.047%changerank35).
fourth_occupation_reduced_result.json and manifest preserve source/receipt.
Fullnextcheck manifest verify_fourth_occupation_gap_manifest.json pinsseed
5d8e085ca71b02ac4cc96b922f51b0fe3a29adc332eed131d198d7775bce2949,
unchangedexe/targets. Owner26476/PID88625 verifiedlive waitingnormalpressure.
Pollsameowner; do not start anothernativejob. Current44terminalguardattempts
5738.039s(~95.6min), below4hpilotceiling; excludes activefullrun, waiting/builds,
Pythonanalysis/modelcost. Goal stillactive; finalreport/decisionaudit incomplete.

## Latest — rank35 full FAIL, improves again; cache owner19935 waiting

Owner2285/child57859 TERMINAL guardPASS587.598004s/934281216B. Strict
verify_gap_candidate PASSreadback but stationarytargets FAIL: Rinf1.048787914e-9Ry
(10.49xtarget), RMSratio1.676594816e-5(1.677xtarget). Tile3.6852e-15,
JacFD3.41409e-9 below1.04530e-5 bound; imposedseed bitwise preserved.
`verify_third_occupation_gap_result.json` binds manifest/receipt/payloadhashes.
FullRMSratio improves6.68x andRinf4.78x vsrank34; no conditionedgap orphysical
response acceptance. Validation figure now includes this failed full check.

Owner19935/PID74820 is the only pending native launcher, waitingnormalpressure
for response-moment-cache-001. Verifiedlive. Do not start anothernativejob.
New anisotropic_moment_analysis.py implementation/tests are workinprogress;
public code aa5e45d contains only cache export/reader and preparedmanifest.

## Latest — opt-in raw/averaged moment cache prepared

New `MOMENT_CACHE=1` diagnostic exports DOS/m1/m2/curvature before and after
native symmetry averaging. Default solver arithmetic and assignment schema
unchanged. Strict little-endian binary64 reader binds phase, dimensions,
physical context, energy nodes and finite payload; stale/truncated/changed
phase/context regressions included. Native module fixture checks actual export.
Both opt-in and unchanged-default retained-native builds PASS,79 regressions
PASS5.640s, compileall/diffcheck PASS. Historical sourcebeforeextension dc8a6f2.

`research/ANISOTROPIC_MOMENT_GATE.md` traces requirement and derives a
signed-weight triangle bound on averaging error for resolved native support.
Observable contraction/replay/bound implementation still pending. Cache run
prepared only in response_moment_cache_manifest.json; do NOT launch until
owner2285/child57859 is verified terminal. Then normal120s pressure gate,
120s deadline/3GiB. Current gap validation still running, progress advancing.

## Latest — validation figure; rank35 native running

Owner2285/PID52961 launched native child57859 at10:51UTC after120continuous
normal-pressure seconds. Actual child verified live, progress advancing; do not
start a competing native job. Terminal result still pending.

`research/plot_gap_validation.py` plots committed reduced ranks31–35 and full
checks31/33/34, explicitly marking rank35 pending. Figure/source SHA manifest
published under research/figures; no invented full residual for untested ranks.
Visual inspection PASS; generation PASS; compileall/diffcheck PASS;
78 offline regressions PASS6.248s. No scientific acceptance status changed.

## Latest — rank35 reduced PASS; full owner2285 waiting

Owner47395 TERMINALPASS0.703092s/126173184B. StrictreaderPASS4iterations,
coefficientresidual1.99493e-17,means0.1533366410/0.1524306759meV,~0.51%below
rank34. third_occupation_reduced_result.json bindsreceipt/manifest. Previous
rank34fullRMScontraction19x andsmallermeanchangejustifyonenewfullcheck.
verify_third_occupation_gap_manifest.json pinsseed a7b1130b02f9a462766828a767c255f0c79ce1c1c511a4b7ffa3b85b9adb016f,
sameexe/targets. Owner2285/PID52961 verifiedlivewaitingnormalpressure1.
Pollsameowner, no competingnativejob.

Rank35gap-orbitaudit owner47494 TERMINAL19.36s/87162880B; geometryexact,
relativegapvariation7.21061e-5 (~4.1xsmallerthanrank34) stillFAIL1e-10.
rank35_gap_symmetry_result.json preservesresult. No nativeexperimentlaunchedbyit.
Source/code519e383public includesmaterialrelative-selectorPASSandmeasuredmode
orbitcontrol,78testsPASS5.384s; publicCI45985196843PASSfor519e383. Goal active.

## Latest — relative selector material PASS; linear-mode orbit control measured

Owner39794 TERMINALPASS34.688s/195182592B. Relative-selector geometrypasses
registered scalecontrol:4symmetriesatq1e-12;baseline62850/64662layout matches;
normalizedv/h maxrelative2.08e-14/1.18e-15. All momentcomparisons pass1e-10;
inputdecks independently verifydirection100. relative_symmetry_material_result.json
preparedpublicreadback; no fullsolver/physicalresponseclaim.

mode_orbit_control.py bindsfreshmode runtime/receipt/publishedpayload and
samegeometrycontext. Actualproducer-schemafixture+stalereceipt/contextcases
pass. Materialaudit34.51s/135315456B: modeandfreshimage orbitvariation
3.98506e-10/1.95145e-10 relativeglobalmax, ~6ordersbelow rank34; bothstillFAIL
unchanged1e-10symmetrycriterion. mode_orbit_control_result.json captures hashes.
Points towardreduced/nonlinearerrorasstrongerlead, notproofofoperatorcovariance.
Newaudit_values preservesoldcandidateinterface; historicalversionc4c7496.
78regressionsPASS5.384s; compileall/diffchecksPASS.

Rank35reduced owner47395/PID48634 verifiedlivewaitingnormalpressure1 at105quiet
seconds10:47:41UTC. Pollsameowner thenstrictreadback; no anotherproductionjob.

## Latest — material orbit geometry PASS; scalar gap invariance FAIL

Orbitowner96156 TERMINALPASS34.9467s/195346432B; strictassignmentPASS.
response_orbit_result.json bindsactualnative48rotationpayload. Rank34orbit
audit17.25s/86999040B:6470736comparisons,0missing,0offgrid,energies/weights
exact. Gapvariationmax7.00139e-9Ry,0.000294718relativeglobalmax FAIL1e-10
symmetrycriterion. rank34_gap_symmetry_result.json publicreadbackprepared.
Do notassumefullsymmetryormaterialsignificance: comparefreshlinear-mode/fullmap
symmetry orboundresponseimpact. No silentgapprojection.

Relative-selectormaterialowner39794 launched (raw/run-relative-symmetry-material-001.py);
pollsameowner,120quietnormal seconds then120s/3GiB. Afterterminalcomparewith
q1e-4baseline using compare_scales andmoment_analysis. Rank35reduced005 remains
preparedonly; waitforcurrentowner. Goal active; no fullqualifiedgap/response.

## Latest — rank34 full contracts but fails; orbit export waiting

Owner17667 TERMINALguardPASS524.858s/934281216B. StrictreaderPASS, exactseed
preserved, tile/JaccontrolsPASS. Rinf5.00949e-9Ry,RMSratio0.000112069 FAIL
unchangedtargets, improvingrank33~9x/~19x. verify_second_occupation_gap_result.json
pinsreceipt/manifest. Thirdoccupationenrichment rank34->35 PASS13.22s/180436992B,
relativedefect0.000132615. third_occupation_enrichment_result.json andprospective
third_occupation_reduced_manifest.json prepared; no rank35/full launcher active.

Orbitexport owner96156/PID35789 verifiedlivewaitingnormalpressure1 (45quiet
secondsat10:36:58UTC). Pollsameowner; thenstrictassignmentandgap_symmetry_audit.py
usingitsactualresponse-symmetry.txt. Afterorbitterminal, relative-selector
materialcontrolprepared in relative_symmetry_material_manifest.json shouldrun
beforerank35; do notlaunchcompetingwatchers. NativecandidatebuildPASS, existing
relative_selection isonlygeometrychange. Scalecomparisonreader sharesstrict
assignmentparser and explicitlydoesnotverifydirection; pinnedinputdecksdo.
77regressionsPASS5.398s, compileall/diffcheckPASS, codecommit aa0e992public.
No productionresponsefix or qualifiedgap. Goal active.

## Latest — scalar-gap orbit audit built/tested; full owner live

Rank34 fullowner17667/nativePID22638 verifiedlive at3:29,892192KiB RSS,
progress23584/66867. Pollsameowner. No otherheavyproductionowner.

Traced missingreusecondition: scalar-gap invariance isrequired beforegroup
averagingmomentcoefficients. Optionalexporter nowwrites actualnative rotation
matrices; gap_symmetry_audit.py implements exactshiftedcell mapping, strict
resolved/single-state keys, geometry+gap comparisons. Tests include compiled
actualexport, asymmetricgap, stale/truncatedmetadata/wronggrid andfile-bound
candidate.77testsPASS5.215s, compileall/diffcheckPASS. Nativeboundschecked
optionalbuildPASS (raw/response-symmetry-build-001). Originalassignment schema
anddefaulttargetunchanged. Oldexportsourceversion0d2ea1b remainsavailablefor
historicalmanifests; do not overwrite theirhashes.

response_symmetry_build_manifest.json and response_orbit_manifest.json pin
onefollowupexport, preparedonly; waitbehindfullowner17667. Afterterminalexport,
strictassignmentreadback thenaudit rank34 (orlatestqualifiedcandidate) with
response-symmetry.txt. Materialgap-symmetry andphysicalresponse remainunproved.

## Latest — symmetry cause isolated; rank34 full owner17667 live

Symmetry owner88911 TERMINALPASS34.1468s/195362816B. All48 operations restore
66867/67940states and strictmappingPASS: energies/indicesexact, weightswithin
64eps. response_assignment_symmetry_result.json pinsreceipt/manifest. Paired
constantgapmomentreadback alsoPASS; allsupportsecondmoments preservefine sum
but firstmean-squared collapses underfullsym. response_symmetry_moment_result.json
recordsoutputs/loghashes. This isnot aphysicaltinyQfix. Nextmethodhypothesis:
symmetryconsistenttensor/secondmoments onQ0layout, subjectto gap-symmetryand
single-state/physicalgates. No code fix implemented.

Rank34 fullowner17667/PID19138 verifiedlivewaitingnormalpressure1; sameexe/
seedhash15459129...be2ae7, unchangedtargets. Prospective
verify_second_occupation_gap_manifest.json records measuredcostdecision. Poll
sameowner, no duplicate. Four narrow assignment/momenttestsPASS0.005s; no
production sourcechange. Goal remainsactive.

## Latest — rank34 reduced PASS; symmetry control owner88911 live

Owner58042 TERMINAL PASS0.810367s/122880000B. StrictreaderPASS4iterations,
coefficientresidual8.1532e-17,means0.1541226193/0.1532134005meV (+10.35% from
rank33), modeprojection1.0032e-12. second_occupation_reduced_result.json pins
receipt/manifest. Fullresidualunknown; no additionalfullpass launched.

Symmetry-onlyassignment owner88911 launched andwaitingnormalpressure. Pollsame
owner, no duplicate; q1e-12 intentionallyexercises knownabsolutethreshold to
isolate4-vs48symmetryassignment, not physicalresponse. Source/exeunchanged.

## Latest — directional assignment incompatible; rank34 watcher live

Assignment owner23012 TERMINAL PASS34.924s/195280896B. Strictlayout comparison
FAIL:62850/64662states vsQ0gap66867/67940. response_assignment_result.json
pinsreceipt+manifestSHA. No vectortransfer. Source/logs show symm_dosk selects
4operations fordirectionalQ vs48atQ0. Causalgeometrycontrolprepared:
response_assignment_symmetry_manifest.json, sameexe/unshiftedbands withq1e-12
todeliberatelyexercise knownabsolutethreshold andadmit48. No physicalcurrent
claim; no symmetrycontrol launcher active.

Rank34 reduced owner58042/PID8387 verifiedlivewaitingnormalpressure1. Pollsame
owner before symmetrycontrol launch; oneheavyjob only. Previous turn progress:
publishedfailedfullrank33 andpreparedrank34; currentturn establishes independent
assignmentfailure and its testable symmetryhypothesis. PublicCI45980769433PASS
for93efada. Goal remainsactive.

## Latest — rank33 full check fails; assignment watcher live

Owner57262 TERMINAL guardPASS599.926s/951713792-byte peakRSS; strictreader
PASS but numericaltargetsFAIL: Rinf4.58441e-8Ry,RMSratio0.00212817. Exactseed
preserved; tile/derivativecontrolsPASS. verify_critical_gap_result.json pins
terminalreceipt+manifestSHA. Do not call this a qualified stationary gap.

Secondoccupation enrichment rank33->34 passes13.20s/178307072B; relative
defect0.000636889. second_occupation_enrichment_result.json and prospective
second_occupation_reduced_manifest.json prepared. No rank34 launcher active.
Wait for assignment owner before launching cheapreducedpilot; anotherfullpass
requires renewed measuredcost/information decision.

Assignment owner23012/PID785 verifiedlivewaitingnormalpressure1 (30seconds
at10:16:08UTC). Pollsameowner; 120quietseconds/120s/3GiB, no duplicate.
Nativeaccounting34terminalattempts4447.189s (23guardPASS,11FAIL), excludeslive
assignment and all waiting/Python/build/modelcosts. 72testsPASS5.848s; compileall
anddiffchecksPASS; publicCI45979863672PASSfor71b6ce0. Goal active.

Completion remains unproved: [campaign requirements audit](research/CAMPAIGN_REQUIREMENTS_AUDIT.md) maps all ten original deliverables and the decisive remaining gates.

## Current checkpoint — full owner live; response assignment prepared only

Verified native PID82047 (watcher76156/session57262) live at elapsed5:33,
909216KiB RSS; full-map progress33824/66867 on the first side. No duplicate
launch. Previous goal turn checked the saved prompt but added no scientific
evidence; this turn revalidated the live owner and prepared a prospective
response-assignment pilot. response_assignment_manifest.json pins executable,
matched input controls and readback. No assignment launcher/process exists.
Wait for full owner terminal before launching; current candidate remains
unqualified. Updated public overview removes stale planned-enrichment wording.

## Latest priority — rank33 reduced PASS; second full check prepared

Owner25141 TERMINAL PASS0.905815s/119635968-byte individualpeakRSS. Strict
reducedreader PASS:5iterations,coefresidual3.42608e-17,Fermi means
0.1396677569/0.1388429262meV,min0.10681595meV,modeprojectionerror1.00316e-12.
No full residual accepted yet. critical_reduced_result.json includes receipt.
No live scientific owner remains. Optionalresponseassignment exporter994d56b
builds default/export variants,72tests PASS5.957s,compileall/diffcheck PASS.

Fresh raw/verify-reduced-gap-002 prepared using unchangedhash-boundnativeexe,
originalsourcecompatibility/Z gate and rank33 seed SHA dd3dab76cd0a6ef299a378592b00c8e39a43bbc8f5e06c0b160f4da35fb6de22.
All originalfullmanifest files revalidated before reuse. Newprospectivemanifest
verify_critical_gap_manifest.json pins inputs+launcher+sourcecandidate evidence.
Same1e-10Ry/1e-5targets,120quietnormal seconds,1200s/3GiB,oneowner. Previous
785.63s/904MB measuredfullpass and improvedcriticalmode justify onefullcheck
withininitial4hbudget. No claim of sufficientconditioning/physicalresponse.

Launched raw/run-verify-reduced-gap-002.py: liveowner57262/PID76156,
verifiedwaiting atnormalpressure1. Pollsameowner toterminal; no duplicate. Then verify_gap_candidate.py withnewmanifest, preserveanyfailure.
Responseassignment materialpilot mustwaitbehindthisfulljob. Goal active.

## Latest priority — optional native response-assignment export built

Previous turn made progress: criticalmode/setupcostc205711/bf3c155 public.
Owner25141/PID61326 verified live at06:30, phasewaiting; hostpressure recovered
and90 quietnormal seconds accumulated. Pollsameowner, no duplicate. Rank33
reducedcandidate not yetavailable. Hostpressure resets are verifiedwaiting,
not evidence of an algorithmic failure or userinput blocker.

Traced source: compute_d3k counts states then native store_d3k assigns resolved
and fallbackrecords. Existingmomentprobe onlyexports scalar sums, insufficient
to qualify vector gap reuse. New response_assignment_dump.f90 optionaloutput
calls owningstore_d3k with freshlychecked DOS/meanvelocity/curvature, preserving
bothrecordclasses. Defaultcompilepath unchanged. Parserchecks schema/length,
finite/padding/indices and reports64epsrelative(zeros exact) geometrycompatibility
againstnativeinit; never asserts gaptransfer/physicalqualification. Regression
covers changedindices and stale/truncatedpersisteddata.

Both nativeexport/defaultboundscheckedbuilds PASS inisolatedrawdirs, manifest
response_assignment_build_manifest.json pinscode/geometry/exes/logs. All72tests
PASS5.957s; compileall/diffcheck PASS. GPLexception added. No materialexport
runtime launched; it mustwaitbehindrank33 and a separatecost/pressuredecision.
Historicalmomenthashes refer to preextension source atbf3c155.
Next: strict rank33 reducedreadback then possiblefullnativevalidation; prepare
same-cellresponsemapping onlyafterrespecting singleowner. Goal active.

## Latest priority — rank33 pilot live waiting on pressure; setup cost traced

Previous turn made progress: critical-mode preparationc205711 public. New live
owner25141/PID61326 raw/run-reduced-nonlinear-003.py. Verifiedactualwatcher
running; phasewaiting, hostpressure2 resets120quietnormal clock. No native
candidate process launched. Pollsameowner; do not duplicate or alterotherjobs.
No rank33 reduced result yet. Existing71tests/compileall/diffcheck passed.

Historicalbasis setup audit: restart.toml derives31columns from64-columnparent;
transferreceipt identifies parent step004. Firstfour stagecontrols link stages,
columns16/32/48/64, wrapperspassed. Their printedwall totals2345.58s (39.1min).
New basis_setup_cost_audit.json binds logs/controls/metadata/receipts bySHA256.
Transferhelper8.08s isnot basisgeneration. Sourceplatform/freshMacsetup unproved;
parentbinary absent atinspected stage004 andtranslatedtransferparent locations.
This closes partofsetupcostunknown, not coldstartfeasibility or totalcost.

Next: maintain same pressure-gated pilot, strictreadback ifterminal, compare
with rank31/32 and consider onefullnative check onlyifcandidate qualifies.
No newgap or physicalresponse accepted. Goal active; ceiling17:41Z.

## Latest priority — measured mode now represented; rank33 pilot ready

Previous turn made progress: rank32/audit31ab819 public,CI45977175906 SUCCESS.
New prepare_critical_mode_enrichment.py binds currentbasis hashes, amplitude
runtimeinputs/terminalreceipt/publishedoutputhashes and exactbeta/context/config.
Filefixture uses known nonsymmetric image and rejects stale/failedreceipt before
output. All71tests PASS6.317s; compileall/diffcheck PASS. No Fortran changed;
retained reducedexecutable hash unchanged. No live scientific owner remains.

Material rank32->33 preparation PASS17.41s/183631872-byte peakRSS (Python
preparation timing, separate nativeaccounting). Newmode projectiondefectnorm
1.1421e-14,actiondefectnorm1.3708e-14,maxactionerror1.2880e-16; newdirection
norm1 andoldoverlap7.62e-19. This qualifies reproduction of the measuredmode,
not all U actions, a nonlinearroot or physicalresponse. See
critical_mode_enrichment_result.json and raw/enriched-basis-002.

Fresh raw/reduced-nonlinear-003/executable/control prepared,same0.15meVseed.
critical_reduced_manifest.json pinsallruntimeinputs,launcher rechecks before
execution. Next launch raw/run-reduced-nonlinear-003.py under120 quietnormal
seconds/120s/3GiB,oneowner. Strict candidate readback and branch/conditioning
review precede onepossible fullnativevalidation atunchanged1e-10Ry/1e-5targets.
Goal active; ceiling2026-11-27T17:41Z. No newgap accepted.

## Latest priority — rank32 reduced PASS; add measured critical mode next

Previous turn made progress: source-bound preparation9c6ec35/owner27945ad.
Owner6371 TERMINAL PASS1.013797s/116375552-byte individualpeakRSS, group sampler
missed shortpeak. Strict reducedreader PASS:rank32,5Newtonsteps,coefresidual
2.26338e-15,Fermi means0.12305056/0.12232444meV,~26% below rank31. No full
residual at this candidate. No live scientific owner remains. CI45976425238
SUCCESS for prior source-bound preparation. Terminal accounting32attempts,
21PASS/11FAIL,3846.357s guardedwall, excludespreparation/wait/build/modelcost.

New critical_mode_projection_audit.py reports old/newQ representation against
fresh native mode/image from completed amplitude run. Rank31 projectiondefect
0.00161901/actiondefect0.000362514;rank32 projection0.00108424/action0.00146301.
The mode is still outsideQ, so its alreadymeasuredimage can supply another
column using the tested general enrichment algebra. This is not inheritedU
inconsistency proof or a globalconditioningbound. Filefixture checks distinct
projection/action errors and stalecontext rejection. All70localtests PASS6.260s;
compileall/diffcheck PASS. Publicresults preserve
rank32 terminalreceipt,amplitude/basis hashes and nofullqualification flag.

Next: prepare a source-bound critical-mode enrichment of rank32 using completed
mode-amplitude-001 data and originalcontext, then cheap reduced pilot atsame
seed. It is scientifically cheaper than fullvalidating rank32 before including
this knowncriticaldirection. Only then justify onefullnative pass atunchanged
targets. Original31basispreparationcost unresolved,no speedup claim. Goal active.

## Latest priority — one source-bound enrichment prepared; reduced pilot ready

Previous turn made progress: failed fullcandidate5400300 public. No live native
owner remains; both prior watchers are terminal completed. New file-bound
prepare_occupation_enrichment.py checks originalbasis/geometryhashes, strict
readbacks, candidateidentity, beta/context/config and exactpadding. Filefixture
checks appendedimage against independent exponential-occupation A0=2I and
rejects changed persisted input before creating output. All69tests PASS5.734s;
compileall/diffcheck PASS. No Fortran changed; retained executablehash unchanged.

Material preparation PASS13.78s/176701440-byte peakRSS, measured /usr/bin/time
separately from guardednativeaccounting. Oldrank31->32, occupationdefectnorm
8.436080735e-6,relative0.00197856044,newdirectionnorm1,oldoverlap6.42e-19.
See enrichment_preparation_result.json and ignored raw/enriched-basis-001.
New candidate not solved/verified; inheritedoperatorconsistency still unproved.

Fresh raw/reduced-nonlinear-002 prepared, unchanged executable, newbasis and
same0.15meV branchseed. enriched_reduced_manifest.json pins runtimefiles and
launcher; launcher rechecks hashes immediately beforeexecution. Launched owner6371/PID40033; verified live waiting at15 normal seconds.
Poll this same owner or inspect its actual process. raw/run-reduced-nonlinear-002.py
uses120 quietnormal seconds and120s/3GiB guard, oneowner. Then strict reducedreadback, assess source-bound fullnativevalidation
with same1e-10Ry/1e-5ratio targets. Goal active; ceiling2026-11-27T17:41Z.

## Latest priority — full candidate failed targets; enrichment identity tested

Previous turn made progress: public status/cost checkpointb3c3a24.
Owner54858 TERMINAL guard PASS785.634426s/904052736-byte peak RSS. Exact seed
preservation, strict full reader, native tile/Jacobian checks PASS. FullRinf
8.95904547e-8Ry and RMSR/RMSgap0.00236268943 FAIL thresholds1e-10/1e-5.
No accepted new gap/response. verify_reduced_gap_result.json includes receipt
and prospective manifest hash. No live scientific owner remains.

Root cause: retained31-vector reduced map omits the nonlinear occupation
component outsideQ; its tiny coefficient residual did not bound fullresidual.
New occupation_enrichment.py forms e=f-Qp and A0e=F-Up, reorthogonalizes with
matchedQ/U subtractions and normalizes together. Independent nonsymmetric
operator tests verify newimage=A0*newdirection and roundoff/nonfinite/invalid
basis rejection. This is the smallest algebraic improvement using the existing
fullvalidation; it avoids a separate native action solely for a new basis image.
Inherited-action consistency and subsequent full native residual remain gates.
All68 localtests PASS6.195s; compileall/diffcheck PASS. Material file-bound
preparation and enriched solve have not been implemented/launched.

Terminal accounting31attempts,20PASS/11FAIL,3845.344s guardedwall. LatestCI
45975310057 SUCCESS for earlier snapshot. Next: source-bind oldbasis/fullresult,
prepare one enriched basis, run cheap reduced solve with existing guard, then
consider one fullnative validation if it qualifies. Preserve exactbeta/context,
inputhashes, original failedcandidate and same residual targets. Goal active.

## Latest priority — public evidence overview refreshed; full validation live

Previous turn made progress: gap-response mapping audit publishedb2ae392.
Owner54858/PID1480 verified live at09:50,765264KiB RSS,45088/66867rows.
README and DECISION_STATUS now distinguish moment accuracy, full-map feasibility,
reduced candidate and archived-current replay; full validation remains unknown.
Recomputed terminal accounting:30attempts,19PASS/11FAIL,3059.709s guardedwall,
excluding live54858 and waiting/build/modelcosts. Accounting2tests PASS0.002s;
diffcheck PASS. No production source changes or additional native launch.

Exploratory lightweight analysis in ignored raw/reduced-conditioning-probe.py:
coefficient Jacobian minsingular0.0029154, inverse2norm343.006, condition699.855;
omitted occupation relative2norm0.00197856. These are reduced-coordinate local
quantities, NOT full-space gap-error bounds. NumPy2.0.2 is available via .venv.
Initial BLAS contractions emitted floating-point warnings despite finite output;
explicit einsum contractions produced matching values without warnings. Preserve
both raw JSONs; do not promote this exploratory probe without independent
Jacobian fixtures and input-bound CLI. The required fullnative result is decisive.

Next: poll54858 to terminal, run verify_gap_candidate.py, publish its exact result
and receipt. If targetfails, assess omitted-occupation basis enrichment using
F(delta)=delta+R and existing U=A0Q; otherwise qualify conditioning/refinement
and same-cell response. Goal remains active; ceiling2026-11-27T17:41Z.

## Latest priority — anisotropic response mapping audited; full validation live

Previous turn made progress: terminal candidate verifier published719e48b,
CI45974551718 SUCCESS. Native owner54858/PID1480 verified live at07:14,
813632KiB RSS,28704/66867 progress rows. No terminal result or residual conclusion yet.

Read-only native state audit:1024 resolved band/cell groups per side,
54579/55652 resolved states, all exactly on xi0 with no duplicate energy per
group. Each side also has12288 off-grid single states, all weight1/512.
Owning retained store_d3k source distinguishes these branches. Persisted JSON
binds source/state hashes; script reproduces the audit in under one second.
GAP_RESPONSE_MAPPING_GATE.md specifies a same-cell anisotropic first/second
moment comparison, keeping fallback states and avoiding unqualified fine-grid
gap transfer. This is mapping evidence, not gap or physical response validation.
Compileall/diffcheck PASS; no production source changed or native job launched.

Next: keep polling54858, strict terminal candidate readback, then enrichment
if full targets fail or conditioning/refinement if they pass. Goal active.

## Latest priority — full candidate validation live; terminal verifier qualified

Native PID1480 / owner54858 verified live at elapsed03:58,882864KiB RSS;
progress14368/66867 rows. Keep the same owner; no duplicate launch. The full
candidate result is still unknown. CI45973773590 terminal SUCCESS.

New verify_gap_candidate.py binds prospective runtime hashes, terminal receipt,
exact persisted input vector and full native diagnostic controls, then reports
both declared stationary-residual targets separately from conditioning and
physical-response qualification. Regression covers passing/failing residuals,
changed evaluated vector and stale/failed receipt. All66 local tests PASS
(11.218s), compileall and git diff --check PASS. Prior native loader/default/full
build evidence remains unchanged; this change adds Python readback only.

Next: poll54858 to terminal, run this reader with
research/raw/verify-reduced-gap-001 and research/verify_reduced_gap_manifest.json,
then publish actual result/receipt and reassess enrichment or response gates.
Goal remains active; ceiling2026-11-27T17:41Z.

## Latest priority — reduced candidate PASS; full native validation waiting

Owner40004 TERMINAL PASS1.071587s,113115136-byte individual peak RSS (group
sampler missedshortpeak). Strict reduced reader PASS:5 Newton iterations,
coefficient residual2.09e-17; Fermi means0.1663104/0.1653257meV,min0.1271841meV.
Saved-mode projection error7.10e-6, so reduced residual is not a native gap
certificate. See research/reduced_nonlinear_result.json/manifest receipt.

New LIVE owner54858, raw/run-verify-reduced-gap-001.py. Fresh source-bound
seed metadata/control/executable pinned in verify_reduced_gap_manifest.json.
120 quiet normal seconds,1200s/3GiB guard, one heavy owner. Default full map
plus Jacobian controls now evaluate the loaded reduced gap after original
initialization/Z compatibility. No full result yet. Poll same owner/watcher.

Next: terminal receipt and strict full_nonlinear_analysis.py readback. Also
require bitwise equality of full-map.bin input-prefix to gap-seed.bin; compute
RMSresidual/RMSgap and compare prospective infinity<=1e-10Ry,ratio<=1e-5.
If targets fail, use full residual and omitted occupation component to assess
a basis-enrichment step before spending repeated whole kernel passes. This is
not yet implemented. No new response or fully converged gap accepted.
Goal active; ceiling2026-11-27T17:41Z.

## Latest priority — amplitude PASS; reduced material pilot waiting

Owner4276 TERMINAL PASS937.563s/937394176bytes. Strict amplitude reader PASS.
Fresh mode action error1.56e-17; relative residual3.92e-11. Projected sign change
0.10–0.15meV; none of seven full residuals passes1e-10Ry. Result/receipt public
checkpoint follows in mode_amplitude_result.json/manifest. Accounting29terminal
attempts:18PASS/11FAIL,3058.638s guardedwall; excludeswaiting/build/modelusage.

New owner40004/PID91408 LIVE, raw/run-reduced-nonlinear-001.py, waiting120 quiet
normal seconds;120s/3GiB solve guard, one heavy owner only. Initial amplitude
0.15meV pinned beforelaunch from measured upper projected bracket endpoint.
All input hashes revalidated; historical makefile bytes resolved at273e607.
See reduced_nonlinear_manifest.json. Poll sameowner and watcher; no duplicate.

Explicit native seed path published0462061. All65 local tests PASS(9.182s),
compileall/diffcheck PASS; verify/default selected/default full targets build
boundschecked. Next after reduced receipt: strict reduced_nonlinear_analysis.py
with matching prepare directory. If candidate qualifies, prepare source-bound
full native seed validation. Optional omitted-occupation direction can enrich
the basis during that pass, but needs separate implementation/tests/schema.
No new gap, full candidate residual, or response prediction accepted yet.
Goal active; ceiling2026-11-27T17:41Z.

## Latest priority — native explicit-seed path qualified; amplitude job live

Previous turn made progress: reused-basis solver public273e607;
CI45972341838 SUCCESS for64 tests and moment replay. New gap_seed_io explicit
input path preserves default arbitrary-seed targets. Native initialization and
saved Z qualify before candidate load; no grid replacement. Compiled regression
checks exact vector preservation and stale schema/context/temperature/shape,
nonfinite, padding and Fermi-branch rejection. verify-gap-seed.x boundschecked
build PASS; default selected/full targets build too. See
research/GAP_SEED_VERIFY_GATE.md for prospective full residual/conditioning gates.

Owner4276/PID56970 remains LIVE mode-amplitude-001, latest61472/66867rows at
686.097CPU seconds. Poll same handle. Once terminal and strict readback passes,
choose starting amplitude from the scan and pin reduced-control.in, then run
one120s/3GiB reduced pilot with120 quiet normal launch seconds. No reduced
material job launched yet; no native candidate validation launched.

After reduced readback, consider explicit full-map validation. Prospective
stationary-residual targets: infinity<=1e-10Ry and RMSresidual/RMSgap<=1e-5;
these do not bound conditioned gap/response error. Omitted-occupation enrichment
identity is documented as a possible separately tested optimization, not a result.
Goal active; ceiling2026-11-27T17:41Z.

## Latest priority — amplitude pilot live; reused-basis nonlinear solver prepared

Previous turn made progress: full nonlinear result public25fe74d and
CI45970677170 SUCCESS. Retained material-T8p05b16s29/rotation has Q and AQ
with135880rows/31columns at exact8.05K/contextabfcecc2...; payload67396480bytes.
New reduced solve uses A0≈UQ^T and the exact finite-T occupation ratio, with
full native residual validation mandatory. Core/filedriver tests independently
check nonsymmetric nonlinear equations, zero-energy derivative, normalroot and
stale/truncated data; strict readback marks full native verification false.
See research/REDUCED_NONLINEAR_GATE.md and reduced_nonlinear_manifest.json.
All64 offline tests PASS(7.227s), compileall/diffcheck PASS.
Boundschecked native build PASS; no reduced material job launched.

Owner4276/PID56970 still LIVE in mode-amplitude-001. Latest observed39968/66867
rows at448.092CPU seconds. Poll samehandle and progress; no duplicate or second
heavy native job. Once terminal, require fresh mode action and strict amplitude
readback before selecting initial amplitude/control for a120s/3GiB reduced
pilot. Pin that control before launch; initial amplitude intentionally pending.
A reduced root is a candidate only; next native full-map validation is a
separate reviewable step. Goal active; ceiling2026-11-27T17:41Z.

## Latest priority — full nonlinear PASS; informed amplitude owner waiting

Owner31203 TERMINAL PASS908.645s/881655808bytes. Strict full readback PASS:
716.608kernelCPU seconds, tile-sum error3.82e-15, Jacobian error3.40e-9 vs
1.04e-5bound. Maxresidual7.77e-5Ry, so not converged. Results and receipt:
research/full_nonlinear_result.json, full_nonlinear_manifest.json. Resource
accounting refreshed including this terminal attempt. Source23d529a has
CI45970229876 SUCCESS for62 tests and moment replay.

Fresh owner4276 launched raw/run-mode-amplitude-001.py only after full pilot
terminal+readback and all prospective manifest file hashes revalidated. Waiting
for120 quiet normal seconds;1200s/3GiB guard. No other heavy owner. Inspect
raw/mode-amplitude-001/campaign_launch_watch.json and poll4276; do not duplicate.
Prospective decision/hashes: mode_amplitude_manifest.json. Eight shared weight
batches: fresh conventional linear action plus seven nonlinear amplitudes.

Next: terminal receipt, strict mode_amplitude_analysis.py; require fresh mode
action acceptance before any branch claim. A projected root is not a solved
gap; use full residual and conditioning to choose the next solve. Full native
cost is now measured and fits the initial4h pilot allowance. Goal active;
ceiling2026-11-27T17:41Z.

## Latest priority — full pilot live; informed amplitude experiment prepared

Previous turn made progress: saved-mode audit public ata3cc2d6; CI45969422618
SUCCESS. All62 current local tests PASS(5.902s), compileall/diffcheck PASS.
New explicit mode-amplitude target builds boundschecked. Analytic
rectangular rank-one fullmodule test checks all seven nonlinear amplitudes,
fresh linear action and stale-context rejection; strict reader checks persisted
full residuals rather than treating projected roots as gaps. See
research/MODE_AMPLITUDE_GATE.md and mode_amplitude_manifest.json. Prepared raw
directory/executable only; no second native owner launched.

Owner31203/PID15357 remains LIVE in full-nonlinear-001. Latest observed
47136/66867rows,504.303CPU seconds, hostpressure1. Poll same handle; do not
relaunch or infer terminal state from observation timeouts. After terminal
receipt, run strict full_nonlinear_analysis.py and update costs. Only if it
passes, pin amplitude prospective manifest and authorize one1200s/3GiB next
pass within initial4h pilot budget;120 quiet normal seconds, one heavy owner.

Next scientific question: can a source-bound conventional mode yield a useful
nonlinear seed with small FULL residual, cheaply sharing kernel work across
amplitudes? A scalar projected zero is insufficient. Fresh linear action must
match stored mode/residual; no eigenpair reordering or inferred completeness.
Goal active; ceiling2026-11-27T17:41Z.

## Latest priority — full pilot live; public BLAS tests repaired

Previous turn made progress: full-map implementation90f922f public. CI45968647370
and45968782110 failed linking the two new fixtures. Exposed stderr establishes
missing-lblas; workflow now installs libblas-dev ate06f8f0. CI45968992356
SUCCESS for59 tests and moment replay. New full local suite60 tests PASS(5.075s),
compileall/diff checks PASS. No scientific code or native-owner reset.

Verified LIVE owner31203, watcherPID10080, nativePID15357. Full native pilot
launched08:48:20Z; latest progress27680/66867rows at295.371CPU seconds, normal
pressure and within3GiB cap. Poll same handle and full-nonlinear-001 outputs.
No full terminal result yet; do not duplicate launch.

New saved-mode audit matches retained candidate lambda1.0018603316299344,
relative saved residual3.9203756985271495e-11, both Fermi averages positive,
finite arrays/exact padding. See research/saved_nb_mode_audit.json and
FULL_NONLINEAR_MAP_GATE.md. Candidate may seed a more informative next solve,
but fresh operator application remains required; no new eigenpair acceptance.

Next after fullpass: strict readback/receipt and resource accounting; then
consider batching nonlinear amplitudes along this source-bound conventional
mode, including a fresh linear action and full residual checks, before a costly
iterative solve. A projected amplitude root alone is not a full gap solution.
Goal active; ceiling2026-11-27T17:41Z.

## Latest priority — full nonlinear native pilot live

Previous turn made progress: selected-map result public ate0bffd2; CI45967820966
SUCCESS. Full driver now builds boundschecked, sharing each kernel tile across
four batches: full residual, ±1e-8Ry perturbations, analytic Jacobian action.
All59 offline tests PASS(4.478s); compileall/diff checks PASS.
Both-side rectangular BLAS and fullroutine synthetic-oracle regressions PASS;
strict persisted-output rejection regression PASS. See
research/FULL_NONLINEAR_MAP_GATE.md and full_nonlinear_manifest.json.

Verified LIVE owner31203, PID10080, raw/run-full-nonlinear-001.py. Native child launched08:48:20Z after120 continuous normal-pressure seconds;
1200s/3GiB native guard,20min bounded
launch window. Poll same owner and raw/full-nonlinear-001 watcher/progress; do
not launch another native job. Full result not yet available. New driver sources
are pinned prospectively; selected-pilot manifests refer to prior source hashes.

Next: after terminal receipt, strict full_nonlinear_analysis.py readback; inspect
all residual/Jacobian controls, update resource accounting, then decide whether
a converged nonlinear solve fits measured remaining budget. Preserve distinction
between inherited microscopic inputs and end-to-end cold-start preparation.
Goal remains active; ceiling2026-11-27T17:41Z.

## Latest priority — selected nonlinear native map PASS; full evaluation next

Owner63945/PID97100 TERMINAL PASS:49.182736s, peak935133184bytes, exit0.
Cross-platform state initialization and unchanged saved8.05K Z checks passed.
Three8-row tiles: explicit BLAS/sum errors0; sampled uncached coefficient errors0.
1425 exactzero-energy products; exponential thermal-reference error2.65e-23.
See research/nonlinear_map_cross_platform_result.json and manifest receipt.
All56 offline tests PASS; compileall, moment replay,diff check PASS. No live
campaign owners. Public commit0b06847 has the prospective mode; result follows.

Next: implement a full matrix-free Q0 nonlinear map (both reciprocal sides),
validate adjoint/index orientation against selected-row controls, and measure
a full residual before attempting a converged solve. Selected tile CPU costs
0.081–0.109s/8 rows project roughly680–913s for66867 rows, not measured fullpass.
An isolated1200s guarded fullpass is justified within the initial4h pilot budget
(~20min spent), retaining3GiB cap and normal-pressure launch/stop rules. Record
acceptance and new hashes before launching; one heavy job only. No dense matrix.
No scientific response or gap-convergence claim follows from selected rows.
Goal remains active; ceiling2026-11-27T17:41Z.

## Latest priority — explicit cross-platform nonlinear pilot

Fresh quadrature audit PASS45.615s/110444544bytes: all100 nodes exact; only
dx0[52] differs13ULP (6.88214269644119e-22). See research/quadrature_reuse_audit.json.
The serialized-grid proposal below is superseded: retained cross-platform-v1
already defines64-epsilon elementwise initialization checks with exact metadata,
indices, zero padding, and unchanged saved-Z checks. Its4 regression tests PASS.
Default byte-exact driver mode remains unchanged; no seeded-grid object linked.
New explicit-mode boundschecked build PASS;56 offline tests PASS(2.246s),
compileall, moment refinement and diff checks PASS. Live owner63945/PID97100.
Prospective hashes and acceptance:
research/nonlinear_map_cross_platform_manifest.json. Fresh native owner launched
with120 quiet normal seconds and unchanged120s/3GiB runtime guard; see watcher
research/raw/nonlinear-map-cross-platform-001/campaign_launch_watch.json.
This is selected-map qualification, not a full solve or physical validation.

## Latest priority — nonlinear saved-state gate rejected; audit quadrature reuse

Previous goal turn made progress:55 offline tests PASS(2.456s), compileall and
diff checks PASS; selected nonlinear driver boundschecked build PASS. Both
native owners now TERMINAL:49823 pressure-stop68.175s/777437184bytes,78820
exact-state rejection48.295s/912670720bytes. No live campaign native owners.
Retry002 passed xi0 comparison and counts66867/67940 but failed dx0 exactbits;
saved Z was NOT accepted and no selected map result. See NONLINEAR_REUSE_GATE.md
and nonlinear_map_build_manifest.json. Scalar nonlinear Jacobian125 Decimal80
checks PASS separately; not fullnativeJacobian or gapconvergence.

Next concrete action: quantify fresh grid differences and test explicit serialized
quadrature input as a new reuse experiment, preserving failed exact regeneration.
Historical GRID_SEED_CONTROL.md reports13-ULP dx0 weight52; do not assume current
allarray differences without fresh audit. Existing test-only common-seed object
MUST NOT be linked into a solver. Use saved xi0/dx0 as declared, hash-identified
numerical inputs only if all subsequent fresh state arrays match reference
exactly before saved Z. Do not weaken verify_initialized_state/read_full_Z or
claim independent native portability. Source point nx100-mf10-T8p05-b16-s29/
prepare contains native-init.bin/meta and full-z.bin/meta; check manifest.
A new Mac Z calculation is the alternative if reuse fails. No blanket laptop
infeasibility conclusion follows from this compatibility rejection. Goal remains
active; ceiling2026-11-27T17:41Z unchanged.


## Latest priority — isolated nonlinear map qualification, retry waiting

Previous goal turn made progress:395f912 accuracy controls andf6af289 resource
accounting public; CI45964367637 verified SUCCESS. New selected nonlinear map
driver builds boundschecked with immutable retained dependencies. Exact geometry/
saved8.05K Z checks precede selected kernel rows/uncached-pair and BLAS controls.
No full residual or converged gap claim. See research/NONLINEAR_REUSE_GATE.md
and nonlinear_map_build_manifest.json for hashes/input binding/limitations.

Owner49823 TERMINAL FAIL: hostpressure stop at68.175s, peak777437184bytes, not
a compatibility/numerical verdict. Console buffered; stopping phase unknown.
Verified LIVE owner78820, PID62454, raw/run-nonlinear-map-pilot-002.py, fresh
retry002. Same executable/input/sourcepoint; prerequisite now120 quiet normal
seconds plus unbuffered logging, unchanged120s/3GiB guard. Latest verified
pressure1 with0 quietseconds, no child. Pollsamehandle; do not duplicate launch.
Only one resource retry authorized by this checkpoint; investigate further
failures before another. Treat stale phase infailed001 watcher as superseded.

Independent nonlinear scalar weight/Jacobian probe passes125 Decimal80-digit
finite-difference cases. Exactzero chi=0 but derivative=dk*beta/4. Not a full
native Jacobian qualification. New output reader rejects stale/incomplete and
nonfinite schemas. Latest full offline suite53 PASS before newscalar2 tests;
scalar2 tests PASS separately. Goal incomplete; ceiling2026-11-27T17:41Z.


## Latest priority — native accuracy controls complete; nonlinear reuse audit

Previous goal turn made progress: symmetry findingcfdd7e4 public and CI45963179303
SUCCESS. Fourth-order111(51097) and energy200(46661) are TERMINAL SUCCESS; no
live campaign native owner remains. Fourth-order pair does not reduce direction
discrepancy(~1.04% vs0.91%); response changes~9% bystencil. Energy100->200 changes
direct only0.0136/0.00695/0.00371% at2/4/8K. Native control/conservation gatespass.
See research/DIRECTION_AND_ZERO_Q_GATE.md and both new resultJSONs. Energy200
77.020s/274808832bytes. These imposed-gap sensitivities are not an error budget
for archived real finite-Q state and are not experimental validation.

Next promising audit: retained tiled_operator already implements nonlinear
gapeq_rhs_tiled, not just linear Tc. Hash/check source and build an isolated
Q0 finite-T map pilot before concluding dense allocation prevents new gaps.
Compatible nx100/nmf10 Q0 preparation/fullZ at8.05K exists under historical
benchmarks/isome-sctk-v1/nb-tc-benchmark-v1/restarted-scdft-v1/points/
nx100-mf10-T8p05-b16-s29/prepare. Preserve all historical data. Its source input
uses temp0 initialization then actualbeta for8.05, as existing driver does; do
not treat this as a solved gap. native_state_io verifies geometry and beta, but
Z metadata omitsnmf; bind reuse to checked source input/source hashes explicitly.
Historical full actions~500–765s at<1GiB, not120s. A selected-tile/uncached-oracle
pilot can qualify map within current120s guard; do not casually relax limits or
launch an uncalibrated nonlinear iteration loop. Public goal remains incomplete.
Latest checks:51 offline unittests PASS(3.102s), compileall PASS, committed
moment refinement replay PASS, diff check PASS. No separate typecheck configured.
Ceiling2026-11-27T17:41Z unchanged.


## Latest priority — energy-grid pilot after completed fourth-order pair

Previous goal turn made progress: symmetry invariant publishedcfdd7e4, public
CI45963179303 verified SUCCESS. Native fourth111 owner51097 TERMINAL SUCCESS:
75.927s/142311424-byte peak. All native controls pass; direct changes+8.8304%
versussecondorder111. Direction discrepancy instead grows to~1.0407% versus
fourth011. Neither stencil converged; see updated direction gate/resultsJSON.

Verified LIVE owner46661, PID40057, raw/run-energy200-001.py: fresh nx200
[011] unshifted second-order pilot. Same executable/input except nx100->200;
response8cube, fine32cube. Forecast may fit120s but uncertain; unchanged120s/
3GiB guard, no automatic relaxation/retry. Wait60s normalpressure, bounded20min
launch watch. Latest normalpressure firstobservation; no nativechild yet. Poll
samehandle before any new native launch. Pilot planraw/energy200-pilot-plan.json.
Campaign guardednativewall~924s including failed attempts before this pilot,
wellbelow initial4h ceiling. Next on success analyze and compare energy sensitivity.
Goal incomplete; ceiling2026-11-27T17:41Z unchanged.


## Latest priority — small-Q symmetry control, native derivative owner waiting

Previous goal turn made progress: converged archived Nb replay published58bdb43;
public CI45962391278 verified SUCCESS. New exact-source symmetry regression
finds absolute momentum tolerance admits inversion below |q|~1.58e-8 in the
single-component fixture, cancelling first moments. Relative normalization
passes nonzero scales1e-4..1e-12 and exact-zero control on both shifts. See
research/SYMMETRY_SCALE_FINDING.md. No material-impact/currentfullbuild claim.

Verified LIVE owner51097, PID30345: raw/run-fourth111-002.py. Fresh fourth-order
[111] attempt002 waits for60s normal host pressure, bounded20min launch watch,
then unchanged120s/3GiB native guard. Latest pressure2, no native child. Poll
samehandle before any new native job; do not duplicate. Original001 was cancelled
while waiting earlier;011 result accepted. On success analyze velocity-moments.txt
with moment_analysis.py and compare direct values against011 and second order.
Checks:49 offline unittests PASS(5.320s), compileall PASS, committed moment
refinement replay PASS, diff check PASS. Source fixture independently matched
the hash-verified full upstream routine. Goal remains incomplete;
ceiling2026-11-27T17:41Z unchanged.


## Latest priority — converged archived Nb replay completed

Previous goal turn verified the published two-week prompt but made no new
scientific progress. This checkpoint completes the stronger real-state gate.
Native owner36071 and replay36293 are TERMINAL SUCCESS; no live campaign native
owner remains. Historical LIVE paragraphs below are superseded.

All325094 archived indices match nx300 reconstructed geometry; max xi/weight/shift
differences4.89e-15/3.13e-16/8.55e-15. Preparation77.132s/322535424-byte peak.
Complete released current reproduces printed real4K finite-Q output. Corrected
serial/OpenMP agrees with independent occupations; correction only2.776/2.480ppm.
This limits the material-impact thesis. Released zero-gap controlsNaN; corrected
exactzero. Full replay9.536s, Python25.6MB, maxchild44.3MB. See
research/ARCHIVED_NB_FINITE_Q_GATE.md and nb_archived_current_replay_results.json.
Not corrected gap solve/Q0 stiffness/experimental accuracy/full workflow.

Bounded old_fflo/old_fflo2 listings contain no gap-named states; audit published.
Next: pursue derivative/energy-grid qualification within existing guards.
Do not silently assign old backup provenance. Fourth-order[111] remains unrun.
Verification: 48 offline unittest cases PASS (2.033s); compileall PASS;
committed moment_refinement replay PASS; diff check PASS. Full archived replay
rerun003 PASS and geometry/direct/build values exactly match committed receipt.
No separate project typecheck configured. Goal incomplete; end ceiling
2026-11-27T17:41Z remains in force.


## Latest priority — documented archived Nb state, geometry pending

Previous goal turn made progress: scalar normalization published at 5b86194.
New archive audit identifies a stronger current saved-gap candidate, separate
from the disqualified old backup. Final input/output and current pwscf.scgap
match nx300, 4 K, q_fractional(.0004,0,0), counts159852/165242, final mean gaps
to printed precision, and modification time. Output logs the exact retained
historical revision47c06501; full broyden file is byte-identical to pinned4bc.
See research/ARCHIVED_NB_FINITE_Q_GATE.md and three nb_current_gap JSONs.

Owner65389 was intentionally cancelled WHILE WAITING with no child, confirmed
terminal exit130. Reason: higher-value documented-state reconstruction; not a
timeout-driven restart. Fourth-order [111] was not executed and remains open.

Current verified LIVE owner **36071**, PID97682, preparation-only nx300 archive
pilot under raw/nb-preparation-archive300-001. Same 60-second normal-pressure,
120-second native/3-GiB guard; latest launch17:38 UTC. Latest observation normal
pressure with45 quiet seconds. Poll this handle before any native launch.
On success run compare_finite_q_geometry.py against raw/nb-current-gap-001/pwscf.scgap;
then, if ordered geometry/weights/shifts agree, reconstruct missing curvature
and reproduce both released currents before corrected frozen-gap comparison.
Do not substitute the preparation's constant initial gap for the archive gap.

New explicit five-float archive reader and streaming geometry comparator pass
their stale/incomplete schema regressions. Offline suite48 tests PASS;
compileall and diff checks PASS. Gap association remains a hypothesis pending
the geometry and current-reproduction gates. Full campaign still incomplete.

## Latest independent gate — continuum normalization

Previous goal turn made progress: unshifted direction and native fourth-order
velocity sensitivity published at f30d102. New free-electron complete-current
control passes in serial/OpenMP: smallest-Q slope matches independently
integrated two-spin particle density within 3.26e-11 relative. Analytic scalar
limit differs by 1.62e-11. This qualifies the tested scalar spin/projection/pair-Q
convention, not native tetrahedron normalization or physical material accuracy.
See RESPONSE_NORMALIZATION.md and free_electron_response_results.json. Conditional
SI conversion uses retained QE constants/hash and passes independent London
density relation. Offline suite now 42 tests PASS; compileall/diff checks PASS.

Native owner **65389**, PID 69566, remains verified LIVE waiting for normal
pressure before fourth-order [111]. Latest observed pressure=2, no normal
seconds. [011] remains complete; do not duplicate the live owner. Once terminal,
compare directions, then run bounded energy-grid qualification. Original goal
remains active; qualified gap provenance and physical response still unresolved.

## Latest method checkpoint — zero-Q preparation and derivative sensitivity

Previous goal turn made progress: complete-RHS product fix and public patch.
Unshifted [011] 003 (61758) and [111] 001 (60516) now TERMINAL SUCCESS: 63.891 s /
181452800 bytes and 60.889 s / 166477824 bytes. Native reconstruction and signed
moment conservation pass. Direct [011] differs from finite-Q by only -1.72e-7
relative; direction discrepancy persists at ~-0.906%. Band overwrite is not its
main explanation in this test. Two unshifted result JSONs are authoritative.

Independent analytic BCC band probe distinguishes primitive-stencil anisotropy
from exact derivatives; it is not a Nb model or proof of the native cause.
Native fourth-order-velocity-only build passes bounds checks, preserving
curvature. First [011] run PASS 64.738 s / 145735680 bytes, direct stiffness
increases ~8.978%. Neither stencil is physically converged. See direction gate.

Current verified LIVE owner **65389**, PID 69566, runs paired fourth-order cases
serially. [011] is complete; it now waits on normal pressure for [111] under
raw/nb-moments-velocity4-111-001/campaign_launch_watch.json. Poll the same handle
before native work; do not duplicate. On success analyze output, compare
direction ratios and derivative-order shifts. Next qualify energy-grid effects
and the physical unit/spin normalization; no material prediction yet.

Offline suite now 39 tests PASS; analytic stencil control PASS; compileall PASS.
Default native rebuild and unshifted/current variants remain separately hashed.
Current build manifest records fourth-order source/executable. Source-paper S67
freezes Q dependence as an approximation; vertex literature does not authorize
inserting a scalar mass factor. See PHYSICAL_INTERPRETATION_GATE.md.

## Latest product-boundary correction and live launch owner

RHS finite-temperature delta/E boundary is now reproduced and corrected in the
complete routine: previous thermal candidate has 15 nonfinite residuals; new
candidate has exact-zero normal residuals in nine cases per serial/OpenMP
build, with five nonzero-gap controls unchanged. Real retained BLAS used.
See research/RHS_ZERO_ENERGY_FINDING.md and rhs_zero_energy_results.json.
Review patch regenerated with the same transformation; isolated apply/hashes
pass. Zero-temperature behavior deliberately unchanged, not qualified.

Unshifted attempt 002 (tool 78162) TERMINAL prelaunch permission failure: our
copyfile dropped executable mode, no native calculation started. Receipt kept.
Fresh mode-preserving copy checked executable before waiting. Current verified
LIVE owner **61758**, raw/nb-moments-unshifted-003, PID in its atomic watch file;
120 seconds normal pressure before exactly one 120-second/3-GiB native run.
Poll this handle before launching any other native job. On success compare with
the finite-Q [011] result, then qualify unshifted [111]. Goal remains active.

## Latest checkpoint — direction control and unshifted-band qualification

Previous goal turn made progress: two-week mandate updated and publicly pushed.
Held-out [111] owner 17286 is now TERMINAL SUCCESS, 72.553 s / 144293888-byte
peak. Its signed moment reconstruction passes, but direct [111] differs from
[011] by about -0.906% across 2/4/8 K. This leaves isotropy unresolved; see
research/DIRECTION_AND_ZERO_Q_GATE.md and current_111 result JSON.

Unshifted-band generator/build completed. Attempt 001 (tool 84830) TERMINAL
pressure interruption at 53.694 s, exit -15, peak 100450304 bytes; no accepted
result. Fresh attempt 002 has verified LIVE owner **78162**, PID in
research/raw/nb-moments-unshifted-002/campaign_launch_watch.json. Requires 120
continuous normal-pressure seconds before exactly one guarded run. Poll that
handle before native work; no other owned heavy job remains. Then analyze the
complete output, compare with finite-Q [011], and qualify unshifted [111].

Public patch package fb3ae73 pins both complete upstream files; isolated
dry-run/application/candidate hashes pass. Fresh zero_energy_probe.py passes
nine cases in serial/OpenMP; full_rhs_probe.py with retained real BLAS passes
both candidate builds, released residual error .34324. Offline suite: 38 tests
pass. This patch leaves the adjacent RHS delta/E zero-energy boundary open.
No full production solver or material-accuracy qualification claimed.

## Latest external execution evidence and live held-out owner

Public CI run 45956886205 on exact commit
cbb6eff895ca0f17d82370ca820c40f2d81998d4 completed SUCCESS. Checked job/steps and
test log: 38 tests in 2.575 s, OK, no reported skips. Committed moment refinement
replay also passed. URL: https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/45956886205 .
This checks portable regressions on Ubuntu, not native material physics.

Held-out [111] attempt 001 (tool 56782) TERMINAL resource interruption at
6.342 s / 97353728-byte peak, exit -15, no diagnostic. Fresh attempt 002 is
owned by verified LIVE tool session **17286**, PID 16560; poll this handle before
any native launch. Requires 60 continuous normal-pressure seconds, then one
guarded 120-second/3-GiB run. Latest launch 2026-11-27 17:38 UTC. Atomic state:
raw/nb-moments-current-111-002/campaign_launch_watch.json. No other owned native
job remains. On success analyze velocity-moments.txt and compare signed direct
references at matched physical Qnorm with current [011] case. Original goal active.

## Latest completed method gate — refinement and current-source agreement

Runner 3520 TERMINAL SUCCESS: grid16 50.835 s / 286277632-byte peak; grid32
52.833 s / 1265909760-byte peak. Current-geometry session 68475 also TERMINAL
SUCCESS: 49.537 s / 206405632-byte peak; output byte-identical to historical
grid8 case. No process remains from those handles. Signed second moment matches
direct same-quadrature fine reference across all grids/temperatures within
1.24e-15 absolute. Native reconstruction controls all zero. Mean-squared ratios
at 2 K evolve .402/.455 -> .871/.872 -> 1.044/.961. At grid32, positive-support
selection itself biases unshifted result ~4.4%. See MOMENT_REFINEMENT_RESULT.md.
PNG/PDF generated and PNG visually inspected; no clipping observed.

Current LIVE native owner: tool session **56782**, held-out cubic [111] direction,
fresh raw/nb-moments-current-111-001. Same current compatibility executable,
8³ response grid and physical momentum norm as original [011] direction.
Poll before further native work. Next compare signed direct references and
control errors; do not assume band finite-difference isotropy without evidence.

## New input qualification evidence — archived gap scalar mismatch

Legacy gap Fermi-surface mean from native compute_dabs convention is 2.20338875
meV; neither grid matches any released delta0.dat temperature row (0.867415 to
1.4658 meV). See research/NB_GAP_CONSISTENCY.md and hashed scalar consistency JSON.
This rules out assigning the backup to that series from geometry alignment alone;
it does not identify the backup's setup or prove it erroneous. No gap rescaling
or physical transfer accepted. Moment study remains explicitly imposed-gap.

## Latest independent gate — current revision and physical interpretation

Progress: fetched/hash-audited current geometry source 4bc883e5. First-velocity
moment closure remains; calc_d_xi_q is byte-identical to historical routine, but
compute_dosk/store_d3k/symm_dosk changed shifted-grid handling. See
research/moment_source_audit.json. Completed numerical moment results remain
explicitly historical; do not silently promote them to current-version results.

Current-routine compatibility build is ready under raw/nb-moments-current-001.
Generator current_moment_geometry.py pins full source SHA and maps the retained
fully shifted logical grid to current integer flags [1,1,1]. It extracts actual
current compute_dosk/symm_dosk; this is not a full current-SCTK/QE build. Native
symbol inspection verifies the intended routines are called. Both current and
default builds pass; 38 offline tests pass. No current material runtime yet.
Build artifacts/hashes: current_moment_build_manifest.json.

PHYSICAL_INTERPRETATION_GATE.md records why quadrature improvement alone cannot
establish experimental accuracy or justify tuning a mass factor. Current source
and physical-model verification remain part of the original objective.

Resource wait: tool session 3520 confirmed LIVE, still owns grid16/grid32 refinement;
latest observed phase waiting with pressure=2. Do not duplicate it or launch the
current-geometry material test concurrently. After that owner is terminal, analyze
receipts then run the prepared current compatibility test under the same guard.

## Current live owner — moment-grid refinement

Tool session **3520** owns the verified live refinement runner. Poll it before
any duplicate launch. It waits for 60 continuous seconds of normal pressure,
then runs response-cell grid 16 in fresh nb-moments-grid16-002 and, only on
success, grid 32 in nb-moments-grid32-001. Each run has the unchanged 120-second/
3-GiB guard; latest launch 2026-11-27 17:38 UTC. Per-run atomic state files are
campaign_launch_watch.json in those ignored raw directories. First grid16-001
was refused before launch due pressure=2; receipt preserved, exit null.

The diagnostic source now accepts SCTK_MOMENT_GRID for commensurate response-cell
refinement, leaving retained phonon inputs intact. Fresh native build succeeded;
runtime refinement is NOT yet verified. Previous grid-8 finding is published
at 9fad3cb; its build manifest deliberately describes that earlier source build.
On successful refinement, analyze velocity-moments.txt with moment_analysis.py,
record native control/conservation errors and measured resources, then compare
closure convergence. Do not relabel the grid-8 result as a converged prediction.

## Latest material-method evidence — second velocity moment

Native moment attempt 002 PASS in 52.575 s / 178372608-byte peak. Session 32316
TERMINAL, no owned process. Reconstructs original compute_dosk DOS/first/curvature
arrays with exactly zero control errors. At imposed 1.5-meV gap and 2/4/8 K,
second-moment all-support response agrees with direct fine-grid SAME-energy
quadrature within 8.27e-16 absolute; first-mean-squared active-cell response is
only about 40–45% of it. Negative fine weights explicitly audited; no positive
variance argument used. See research/VELOCITY_MOMENT_METHOD.md and result/build
JSONs. 38 offline tests pass; native source built with bounds checks.

Next: momentum-cell refinement and small-Q native-current consistency, then
unshifted tensor/gap mapping and physical convergence gates. This is not yet a
converged Nb observable. No production patch or upstream message sent. Goal active.

## Latest geometry controls — Q=0 reconstruction recovered

Attempts 006 (.0001) and 007 (Q=0) both PASS: 51.631 s / 113590272-byte peak
and 50.587 s / 189956096-byte peak. Session 19837 is TERMINAL, no owned process
remains. Nonzero-Q runs share counts and ordered indices; exactly Q=0 recovers
the archived counts and indices. See research/GEOMETRY_LIMIT_CONTROLS.md and JSONs.
No gap-temperature or convergence qualification follows.

Next potentially substantive route: audit the first-moment closure in
compute_dosk against the second velocity moment required by the microscopic
linear-response expansion. This is a hypothesis needing direct fine-grid and
symmetry/tetrahedron-sign controls, not another proven bug. Preserve the old
path as control and do not implement a scalar shortcut for a tensor problem.
Goal active; source current boundary correction dd22977 already public.

## Latest correctness gate — exact zero-energy product repaired

Root cause traced to unconditional xi/E*e_d with xi=delta=E=0. A narrow exact
E=0 continuous-limit transformation now composes with the thermal candidate.
Full pinned routine passes nine normal boundary/two-sided controls in serial
and optimized OpenMP, and the 81-case nonzero-energy grid remains passing.
All six normal controls on prepared Nb geometry now return zero; nonzero-gap
currents unchanged. See research/ZERO_ENERGY_FINDING.md and results JSONs.
35 offline tests pass. No production or upstream patch applied. No live solver.
Next material gates: controlled geometry reuse/convergence, physical normalization,
then compatible qualified gap. Full campaign remains active/incomplete.

## Latest decisive progress — native material preparation succeeded

Session 91019 and attempt 005 are TERMINAL SUCCESS. Guarded native preparation
completed in 49.783 s, peak individual RSS 199,573,504 bytes. No owned solver or
watch remains live. Strict output validation passes; see
research/NB_MATERIAL_DIAGNOSTIC.md and nb_preparation_diagnostic.json.
Counts 62850/64662 differ from archived 66867/67940: no direct gap transfer.

Complete pinned current evaluated on all prepared states with imposed 1.5-meV
gap at 2/4/8 K. At 2 K released errors vs direct occupations are about -4.94%
and -10.60%; candidate agrees within 2.4e-14 absolute. This is an imposed-gap
material-geometry diagnostic, NOT a converged Nb prediction. Both zero-gap
controls fail nonfinite because E=0 makes xi/E undefined in both routines.
Do not call the existing thermal candidate normal-state qualified. New source
trace also finds absolute Q-symmetry tolerance 1e-15 (squared norm), a hazard for
naively shrinking Q. Next: narrow E=0 product correction/regression, controlled
geometry reuse/convergence and qualified gap. 33 offline tests pass. Goal active.

## Current live owner — sustained-pressure gate

After two short normal-pressure windows failed, attempt 005 now requires 60
continuous seconds at normal pressure before launching. Verified live tool
session **91019** owns this watch. Poll it before any new launch. Status lives
in research/raw/nb-preparation-005/campaign_launch_watch.json. Same executable
and input, fresh outputs; 120-second / 3-GiB guard unchanged. Checks every 15 s,
latest launch 2026-11-27 17:38 UTC. Exactly one launch then terminal. This is
resource gating, not a new scientific method or permission to bypass pressure.
Commit 9a57215 published the analytic route and its 31-test validation to main.

## Latest checkpoint — analytic slope and terminal preparation attempts

The full pinned current routine passes twelve Q→0 controls against an analytic
slope, including a prescribed Q-even varying gap. See research/LINEAR_RESPONSE_LIMIT.md
and linear_response_results.json. This is a narrower route around new dense
finite-Q nonlinear solves for linear response only; material qualification,
directional coefficients and physical normalization remain open. All 31 offline
tests pass (`python3 -m unittest discover -s research -p 'test_*.py'`). Native
networked probe also passed (`python3 research/linear_response_probe.py`).

Watch session 6712 is TERMINAL, not live: it launched attempt 003 at normal
pressure, then the guard stopped it after 24.701 s when pressure rose; peak
individual RSS 100,204,544 bytes, exit -15. No state was produced. Attempt 004
used the identical executable/input in a fresh directory with unbuffered native
logging; stopped for the same pressure condition after 14.423 s, peak 86,294,528
bytes, exit -15. It reached dense-grid initialization (32³, 897 irreducible k)
without an observed wrapper crash. Both receipts/logs retained under ignored
research/raw. Tool session 88751 is terminal too. No watcher or solver remains
owned by these attempts. Do not launch duplicates based on older ledger entries.

The repeated interruptions establish unstable host availability, not the pilot's
required peak or runtime. Next useful step is a sustained-normal-pressure bounded
retry, then validate the actual response-state schema. Do not replace missing
material evidence with more synthetic examples. Original twelve-hour goal active.

## Latest independent progress — saved Nb geometry alignment

Downloaded bounded 15.77 MB legacy Nb gap backup into ignored raw storage.
All 134,807 band/k indices match native Q=0 initialization; xi/dk differences
recorded in research/nb_legacy_alignment.json. No gap-temperature or convergence
qualification follows (server modification date January 2025). Explicit old-schema
reader has malformed/new-schema/truncation/nonfinite regression coverage; 27 tests
pass. See NB_LEGACY_ALIGNMENT.md. Source-derived dense interaction memory floor is
67.7 GiB at these counts, so a fresh dense nonlinear solve cannot fit 32 GiB.
See MEMORY_FLOOR.md. Do not treat this as evidence against all matrix-free/reuse
approaches. Live launch watch session 6712 remains the owner of attempt 003;
poll it before any new run. No duplicate process was started by this analysis.

## Current live handle — campaign-bounded resource wait

Progress: current upstream main/issue/PR duplication check published in
research/UPSTREAM_STATUS_AUDIT.md. Main remains the tested revision; no matching
report found by the stated limited searches. No novelty or demand claim follows.

Verified live launch watcher: tool session **6712**, PID **85327**, started
2026-11-27 06:20:14 UTC. Poll this handle before any new launch; do not duplicate
the watcher or assume its state from this ledger. Its atomic status file is
research/raw/nb-preparation-003/campaign_launch_watch.json. It checks pressure
every 15 seconds, starts exactly one guarded 120-second attempt only at normal
pressure=1, then exits. Latest observed phase waiting, pressure=2. No pilot child
had launched at this checkpoint.

Latest permissible launch: 17:38 UTC, before the original campaign's 17:41 UTC
end. Watch exits at the launch deadline if conditions never permit. On completed
pilot, inspect actual receipt/log/state, validate arrays, and proceed to the
material-derived diagnostic. On guard failure, preserve output and trace cause.
There is no paid service, outreach, new automation or unbounded research job.

## Latest runtime state — corrected pilot still unlaunched

The additional five-minute pressure watch (tool session 67049) exited normally:
60 observations, all pressure=2; no material-preparation child launched and no
watch remains live. Raw observations are in nb-preparation-003/pressure_watch_002.json.
Do not restart based on an assumed missing observation: this watch is terminal.
The corrected executable and staged inputs remain ready in attempt 003. The
only launched preparation attempt so far is failed 002 (0.883 s, wrapper bug).

23 offline tests pass; complete RHS native serial/OpenMP fixture passes with
compiler/flags/generated-source/BLAS hashes now recorded. Decision checkpoint is
linked from README. Next decisive task remains the guarded material preparation
when resources permit; further synthetic examples have lower value. Goal active,
not materially qualified and not complete.

## Latest verified milestone — complete RHS discrepancy

Full pinned gapeq_rhs compiled against actual retained BLAS and serial MPI/clock
stubs, unequal 2/3-state grids. Released residual max error 0.34324189787377124;
narrow finite-T saturation candidate matches independent Python assembly in serial
and O3/four-thread builds. xic=-1 only; no material/convergence qualification.
See research/full_rhs_results.json and RHS_THERMAL_FINDING.md. Added guarded
transformation regression for earlier zero-temperature ELSE ambiguity. Resources
still report pressure 2; corrected material pilot has not run successfully.

## Latest findings — upstream RHS and wrapper contract

Previous turn remains progress. Exact pinned finite-temperature gap-RHS thermal
block compiled: equality factor released 0 versus direct 0.5, and off-equality
window counterexamples reproduced. See research/RHS_THERMAL_FINDING.md. This is
upstream of current evaluation; no converged-gap impact measured or patch adopted.

Attempt 002 material preparation launched under normal pressure then SIGBUS in
0.883 seconds. Traced our wrapper's literal logical argument to QE's INOUT write;
fixed mutable variable + explicit interface and added actual-wrapper compiled
serializer regression. 21 tests pass; attempt 003 rebuilt. A bounded memory-pressure
watch completed after 50 seconds without observing normal pressure; no attempt
003 child launched. Its observations are retained in raw/nb-preparation-003/
pressure_watch.json. No process is left running by that watch. No production gap
solve performed. Next independent work: qualify the complete RHS assembly against
the scalar finding; recheck resources before a later material-preparation attempt.

## Latest restart point — preparation pilot staged

Further progress: all 78 retained input/library hashes verified against historical
manifests; final preparation wrapper rebuilt in raw/nb-preparation-002. Memory
pressure still 2, so no child launched. REUSE_BOUNDARIES.md records why primitive
Q scaling does not certify reuse of final assigned states. PAPER_EQUATION_MAP.md
ties the normal-reference scalar identity to the paper while leaving overall
sign/factor qualification explicitly unresolved. Next: stage/run guarded pilot
when pressure is normal; otherwise finish the full current-equation derivation.

Previous turn: progress. The requested two-week prompt is saved and linked from
AGENTS.md. The original twelve-hour goal remains active. Eighteen offline tests
pass; the networked full-routine threshold probe also passes optimized OpenMP
2/4-thread checks (same maximum fixture error 2.1710939712704658e-8).

Located historical native libraries at flux-pinning/native-macos-v1, not beneath
benchmarks. Traced a preparation-only fresh-state path and compiled a new isolated
wrapper. Guard refused its first launch: macOS memory pressure=2. No child run,
no production gap solve. See research/PREPARATION_PILOT.md for exact scope, staged
attempt, rebuild requirement, and next action. Do not retry until normal pressure.
No material-level correction or laptop end-to-end feasibility is yet established.

## Current state — 2026-11-27 05:41 UTC

Active twelve-hour campaign; specification in PROJECT_SPEC.md. Previous turn
classification: progress (released finite-Q evidence traced). Current milestone:
durable specification and isolated public checkout created. No solver launched.

Next: pin upstream commit, implement bounded public retrieval and extraction;
analyze saved V3Si curves and reproduce author formulas with analytic controls.
Keep raw downloads ignored pending redistribution-rights review. Record hashes.

Native compute spent this campaign: 0 hours. Native pilot gate remains closed
until saved-data analysis identifies a consequential uncertainty. Full scope
remains active; neither demand nor laptop feasibility has been established.

## 2026-11-27 05:44 UTC checkpoint

Specification published in main commit 4eafc82. Retrieved seven public V3Si
curves plus original extraction/plot scripts; bounded fetch prints hashes.
Implemented deterministic analysis and three analytic/input-validation tests.
All three passed. No native compute. Current public processed data plus author
formula produces 184.44 nm at 1 K, versus published 97 nm: reproduction is NOT
established. Resolve provenance, units and protocol before interpreting window
sensitivity. Next: independently execute original formula, inspect xi.dat and
raw outputs, derive conversions and compare source revision/history.

## Conversion correction

The apparent 184.44 versus 97 nm discrepancy was our missing final plotting
factor 0.529177249, not a demonstrated release discrepancy. Corrected result is
approximately 97.60 nm. Archived xi.dat independently reports ll=1844.38 before
the plot's 0.1*0.529177249 conversion. Regression test now checks this external
reference. Window ratios are unaffected. Next: calculate peak-route conversion,
temperature dependence and physically justified small-Q fitting domains.

## Peak extraction and source concern

Archived xi.dat and fflo.gp independently yield peak-route lambda=177.09 nm at
1 K (xi3=40.8061 before Bohr conversion; sampled jdp=1.25867e-6). This does not
reproduce published 136 nm. Unlike the slope mismatch, its cause remains open.
Analyzer now reproduces this formula too, with an external-reference test.

Source inspection at pinned 4bc883e5 found a potentially consequential issue in
supercurrent's normal-reference algebra: its x_d expression uses tanhe in a
numerator where surrounding factors use tanhx, and the normal branch tests
xi**2+delta**2. Need derive expected normal subtraction and inspect historical
47c06501da8ffd574c87469ddd6d5a2814171796 before claiming a bug. Variables x_d
and d_x may have different roles; do not patch from superficial symmetry.

## Analytic identity progress

Independent shifted-tanh identity confirms two discrepancies in normal x_d:
regular numerator uses superconducting tanhe; saturated boundary includes gap.
Both occur in current and historical source. Added scalar reproducer and three
tests, including a saturation counterexample. See CURRENT_IDENTITY_FINDING.md.
Next gate: paper-equation mapping and minimal Fortran execution, then saved-state
effect. Do not attribute published observable differences to these factors yet.

## Native scalar validation

Standalone Fortran reproduction compiled/executed successfully with GNU
Fortran 16.2.0; nine total tests pass. Hardware rechecked: 32 GiB, 10 logical
CPUs. Native scalar probe uses under one second; no production solver allocation.
Current integrand couples x_d to sign(xi)*curvature, so cancellation under exact
particle-hole symmetry can suppress the effect. Need actual weighted states.
Next: compile the full pinned routine with lightweight modules, compare complete
current to direct identities on synthetic weighted states and normal limits;
then locate saved delta/state data for a material-specific fixed-state check.

## Complete upstream routine reproduced

Full pinned supercurrent fetched with SHA256 check, extracted unchanged and
compiled serially with fixture modules. Symmetric and normal controls pass at
upstream printed precision; asymmetric cases show integrated discrepancies.
Command: python3 research/full_current_probe.py (success). See finding table.
Public archive lists pwscf.scgap for V3Si, but whether this contains sufficient
xi/dxq/d2xq/weights for current replay remains unverified. Next inspect format,
byte size and source IO path before downloading or launching production.

## Saved-state compatibility result

Range/header and historical writer confirm public V3Si scgap has five floats
and omits required curvature d2xq. Current writer adds a sixth float. Replay
from scgap alone is not supported; explicit stale-schema rejection added.
See SAVED_STATE_AUDIT.md. No large download/native job. Heavy unrelated VM is
active; leave it alone. Next: validate narrowly corrected full routine against
direct identities, inspect state reconstruction path, then assess a lightweight
dump or regeneration pilot if justified and resources permit.

## Workflow resource manifest

Retrieved nine bounded V3Si stage logs with SHA256 and core layouts. Ledger
distinguishes concatenated phonon summaries from independently billable jobs;
no naive summed time. Sixteen tests pass. A local ignored .venv is being set up
for standalone matplotlib figures (pip session 63829; poll before assuming done).
Next: generate figures, expand native parameter controls, map paper equation
explicitly, and test fresh-state preparation feasibility. No production run.

## Stable thermal candidate checkpoint

Full compiled 81-case grid: minimal patch fails 18 cases; saturated shifted-tanh
candidate has max absolute difference 2.1711e-8 versus double direct identities,
zero failures at fixture tolerance 1e-7. Diagnostic WRITE precision expanded.
See THERMAL_BOUNDARY_RESULT.md and threshold_results.json; not material-qualified.
Sixteen offline tests still pass. Next high-precision held-out extremes and
threshold continuity; then preparation-only material replay feasibility.

## Independent decimal validation

120 new scalar cases checked against 80-digit exponential occupation formula;
max absolute difference 1.516e-10, zero failures at 1e-7. Equality half-factor
passes. Eighteen offline tests pass. Full source compile/grid remains a separate
networked check. Next: OpenMP/different compiler optimization qualification,
material-state reconstruction gate, then current alternative-method survey and
an integrated interim decision report. No claim of goal completion.

## Current alternatives checked

September 2026 extended-GL paper and June 2026 DFT superfluid-weight paper
directly compete with broad response-access claims. CURRENT_LANDSCAPE.md records
scope/limitations and sources. Strongest evidenced direction is now focused
current correctness + reproducibility, with material impact still gated. Next:
OpenMP/runtime qualification and a preparation-only replay design; do not build
a generic platform merely because it is possible.

## Standalone figures

Matplotlib environment completed. Generated PNG/PDF response and extraction
figures using released curves, with source/interpretation captions. Visually
inspected response figure. No corrected-material claim; nonlinear fitting
windows explicitly separated from uncertainty. Next: broad native grid controls,
paper-equation mapping, and practical preparation-only reconstruction route.

## Candidate correction validated

Full-routine harness now builds original and narrowly corrected variants;
both changed asymmetric results agree with direct identities at printed
precision, controls unchanged. Command succeeded. Curvature reconstruction
requires dense band finite differences plus energy-resolved interpolation and
state assignment; velocity-only replay is insufficient. Next: compile broad
parameter-grid validation (including near thresholds) and produce cost/response
figures; investigate a saved-state preparation-only route without kernel solve.


## Rank38 and explicit third-grid preparation

Rank38 reduced solve completed1.115s/135970816B, four iterations, coefficient
residual5.725e-17. This does not qualify full stationarity. Its positive seed
SHA638fd064... is frozen in verify_sixth_occupation_gap_manifest.json for one
unchanged-target full check. Sole native owner raw/verify-reduced-gap-007 is
waiting for normal pressure; expected~513s/926MB, guard1200s.

Explicit64-grid staging/serialization/readback now has fixtures, preserving48
defaults and unchanged shared-energy tolerance. Third-grid rationale and budget
are in BAND_DERIVATIVE_REFINEMENT_GATE.md. No64native job launched yet.


##13:40UTC active native owner and next actions

Prior goal turn made progress: explicit64protocol/composition committed and public.
Current sole heavy owner PID55500/session85862 runs full rank38check in
raw/verify-reduced-gap-007,1200s/3GiB; kernel progress is live. No other watcher
queued. Read back with verify_gap_candidate.py and verify_sixth_occupation_gap_manifest.json
after terminal receipt; independently recheck all manifest external hashes too.
Do not relax1e-10Ry/1e-5stationary targets.

Next prospective build is public_indexed_fourth_build_manifest.json, root
raw/public-indexed-fourth-build-001. Native exact48eight-export qualification
must precede interpreting its64response.64bands root public-band-grid64-001 is
staged but not queued. Normal120s/hash/one-owner gates apply to every launch.
All these experiments remain within the initial4nativehour ceiling by bounded
forecast; refresh resource accounting after terminal attempts.

The maintained verify_response_equivalence.py now checks all eight prospective
export identities, baseline integrity and native readback.126localtestsPASS;
compileall, moment replay, diff checkPASS. PublicCI59ce422PASS. Physical
normalization, conditioning, cold-start cost and demand remain unproved.


## Saved-curve extraction controls completed

finite_window_controls.py checks original curve and processing-script hashes,
then runs point-removal, odd-cubic and local peak controls.130localtestsPASS
10.371s; compileall/moment replay/diff checksPASS. At1K local peak interpolation
changes177.09nm to176.24nm, not136nm; linear point-removal ratios1.25–1.53
are not uncertainty intervals. Odd parity is an assumption, not an empirical
check: positive-Q processed curves average both currents. Raw estimates and
convergence histories remain missing for those checks. Full rank38owner55500
stilllive; noothernativewatcher launched.


##13:50UTC rank38 stationary residual accepted; third grid underway

Rank38 full native terminalPASS680.801683s/937721856B. All frozen external and
local identities unchanged; exact seed preserved; tile/Jacobian controls pass.
Rinf3.171891839e-11Ry≤1e-10 and RMSratio7.546354472e-7≤1e-5 both pass.
verify_sixth_occupation_gap_result.json records this limited acceptance. Further
enrichment is not justified just to exceed the registered threshold. Conditioning,
discretization, fresh parent setup and physical response remain open.

Same-cache rank38anisotropic response changes+0.008518/+0.008888% vs37;
operation-specific averaging-bound fractions3.571e-7/4.257e-7. Both summary
figures now include38 and were visually inspected.130offline testsPASS10.822s;
compileall and diffcheckPASS.

Indexed/fourth combinedbuildterminalPASS2.545802s/108544000B; all inputhashes
unchanged. Numerical qualification not yet done. Sole new native owner94314,
session22373, rootraw/public-band-grid64-001, waits120normal seconds then
bands1800s/3GiB. No other watcher. This independent bandgeneration can precede
combined48qualification, but no64response may be interpreted before all eight
fourth48exports match.

Reuse-boundary issue for next staging: old48serialization manifests pin earlier
staging scripts now changed by explicit64extension. Do not rewrite their hashes
or weaken old verification. A new response may explicitly reuse the prior
qualified serialized artifact by its already-published output/result hashes,
keeping historical qualification separate from current consumed runtime inputs.
Resolve that explicit provenance path before the combined48response launch.


## Explicit qualified-input reuse resolves the historical-source boundary

New48response staging can require a prior published qualification/result hash,
validate every recorded artifact plus terminal receipt, and freeze that evidence
without mutating old manifests or re-running old scripts. Actual48qualification
checked against publishedada2ff0blob; all eight recorded identities remainexact.
This is an explicit path, never an automatic fallback.131localtestsPASS10.589s;
compileall/momentreplay/diffcheckPASS.

Combined indexed/fourth48response is frozen at raw/public-indexed-fourth-response48-001
in public_indexed_fourth_response48_manifest.json. All eight baselineexports
captured before launch; five published hashes checked, three new prospective
assignment/symmetry captures labelled. Guard900s/3GiB; forecast85s; no watcher.
64bandsowner94314/session22373 is confirmedrunning. No other heavy owner.
After terminal64bands, qualify combined48response before interpreting64response.


## Third-grid prospective interpretation and documentation audit

third_grid_hypothesis.json freezes32/48source hashes and conditional h^2/h^4
64predictions before any64response exists. Compare48→64fractional change with
32→48at each2/4/8K and record sign; no continuum bound follows from contraction.
The older CAMPAIGN_REQUIREMENTS_AUDIT is now explicitly historical and points
to authoritative REQUIREMENTS_AUDIT. The cost summary reflects71terminal
guard attempts/9979.667s, excludes live64bands and distinguishes55guardPASS
from scientific acceptance. README separates the originalTcbenchmark snapshot
from current response work. Sole nativeowner94314remains live.


## Three-grid comparison checker prepared blind

third_grid_comparison.py requires the published hypothesis SHA, frozen32/48
source identities, exact combined48qualification and matching native64controls.
It reports contraction, sign and conditional h^2/h^4discrepancies without an
accuracy certificate.132localtestsPASS11.568s; compileall/momentreplay/diffcheck
PASS. No64response exists yet. Sole64bandowner94314is live at4727/6273points,
CPU619s. Following its terminal receipt, run combined48response, then64owning
serialization, then64response under the previously frozen resource gates.


##64bands terminalPASS; combined48response now owns native slot

64bandguardPASS826.542049s/116391936B.6273XMLpoints,26bands,weightsum2;
allimmutableparentinputs unchanged. Shared897referencepoints max4.151732e-7Ry
passes unchanged1e-6target. public_band_grid64_result.json records XML-only
acceptance; a2Fsave absent as expected, separate owning serialization required.
Combined48native owner17318/session5548 waits120normal seconds then900s.
64serializer rootraw/public-a2f-serialize64-001 is frozen but has no watcher.

A causal control is registered in regenerated32_control_plan.json before any
64response: original32band data are released,48/64are regenerated, and energy
agreement does not bound derivative effects. After64response, add explicit
automatic32generation/owningserialization/response to isolate regeneration.
Do not edit scripts pinned by ongoing64protocols. Original third-grid hypothesis
and comparisons remain intact. Forecast132native seconds, initial4hbudgetfits.


## Combined indexed/fourth48exact qualification passes

NativeguardPASS83.878123s. verify_response_equivalence.py passes all eight
frozen fourth48exports bitwise plus native/cache/context/all-inputchecks.
Observed single-pair ratio227.040529/83.878123=2.70679x; relinkseparate2.545802s,
no statistical/fullworkflow claim. public_indexed_fourth_response48_result.json
is the owning artifact and next third-grid comparison prerequisite.

Sole new watcher22326/session14395 waits120normal seconds for64serialization,
rootraw/public-a2f-serialize64-001, guard120s/3GiB. Then run strict
verify_band_serialization.py --grid 64. Only after that passes stage and launch
64response using the qualified combined build, grid64, guard900. Never overlap
another watcher. All scripts pinned by64protocols remain unchanged.


##64serialization qualifies; third-grid response queued

Native64writerterminalPASS1.473130s. verify_band_serialization.py --grid 64
passes all6273coordinates/26bands/weights and shared897point1e-6energytarget.
public_a2f_serialize64_result.json is immutable qualification evidence.
Sole new owner25111/session25981 waits120normal seconds for64response, root
raw/public-indexed-fourth-response64-001, guard900s/3GiB, forecast200s/1.1GB.
Currentmanifestpins exact-qualified combined48result, serializerresult, registered
hypothesisand comparison/readback/guardcode. All prior owners terminal.

After terminal: verify_refined_response.py --grid 64 --guard-seconds 900; compare
with third_grid_comparison.py plus published hypothesisSHA. Preserve prospective
criteria and do not call contraction an error bound. Then add same-grid
regeneration control without changing any already consumed protocol identities.


## Held-out64response reverses; same-grid stencil control registered

Native fourth64 PASS173.620682s/880738304B. Strict native/cache/component/context
and prospective-input readback PASS. Registered third-grid comparison contracts
allT but reverses allT: +~0.68%32to48 then−0.335/−0.337/−0.340%48to64.
This rejects simple same-direction continuation, not all possible convergence.
Conditional h²/h⁴continuation values are reported, not adopted as error bounds.
Third-grid PNG/PDF source hashes checked and PNG visually inspected.

Before seeing second64response, stencil64_control_plan.json registers identical
bands/gap/cells/curvature and the alreadyqualified second-order indexed probe.
D=F4−F2; conditional h²prediction D64=.5625D48 is frozen, without a tuned
acceptance tolerance. DOS/curvature must be unchanged for stencil attribution.
Forecast180s,guard900s/3GiB,120normal seconds,oneowner; initial4hbudgetfits.
Then the separatelyregistered automatic32control isolates band regeneration.


## Same-band64stencil control PASS; explicit32reconstruction staged

Second64native172.032562s/925024256B PASS. StrictreadbackPASS. DOS/curvature/
energy axes bitwise equal across stencils, raw and averaged. D64/D48≈.4979;
frozenleadingh²prediction.5625missesby−11.5%;fourth/secondresponse≈+1.947%.
No fitted exponent or accuracy bound. stencil64_control_result.json owns results.

The registered same-grid32control was blocked by explicit48/64-only protocol
selection. Smallest coherent extension adds32to band staging, owning serializer,
response staging/readback, with600/120/120s guards and unchanged48defaults.
32requires explicitserializationprovenance; no metadata guessing/fallback.
Tests cover32grid/deadline,wrongdefaults,changedenergies/weights,parentandinput
identities;134suitePASS9.470s,compileall/momentreplay/diffcheckPASS.
Old manifests remain unchanged; pre-extension64readbackcompleted first.
Fresh32root public-band-regenerated32-001 staged. Forecast100s,guard600s,
120normal seconds,oneowner,initial4hbudgetfits. Thenserialize/responsecontrols.


## Automatic32reconstruction and owning serialization PASS

Automaticbands97.211369s/97517568B; owningwriter.803075s/85164032B.
All897coordinates/26bands/weights preserved, shared897max4.151893e-7Ry.
Fresh response root public-fourth-regenerated32-001 uses exact-qualified combined
fourthprobe,guard120s/3GiB,120normal seconds. Regeneration comparison script was
prepared before response values; it checks planidentity,registeredseries source
hashes,nativegrid/temperature/gap/context and reports regeneration separately.
135testsPASS9.362s,compileall/momentreplay/diffcheckPASS. No earlierprotocol
rewritten. Finalreportconsolidated; fullrequirementsaudit remains to close after
this last bounded control. Hardware refreshed:M5/10CPU/32GiB/pressure1.


## Final bounded control and acceptance audit — 2026-11-27 14:44 UTC

Automatic32 fourth-order response terminal PASS22.419022s/195477504B.
Strict response/native/cache/component/context/all-input readback PASS. Registered
regeneration analysis PASS: relative shifts2.200675e-10/2.195499e-10/2.191116e-10
at2/4/8K, only3.22–3.25e-8of the original32→48absolute difference. The tested
released-versus-regenerated32input confound does not explain the grid trend.
Original registered three-grid result remains unchanged; no physical bound added.

All79guarded attempts terminal:11357.646588s/189.294min,63guardPASS and16FAIL.
Initial240minute ceiling not expanded. Process inspection found no native owner
or waiting guard; no new job is staged to launch. Final hardware snapshot:M5,
10cores,32GiB,normal pressure. No energy or model billing inferred. Goal-system
aggregate token checkpoint3,120,349at14:37UTC is disclosed separately from costs.

Final code suite135testsPASS9.362s; maintained Python compileall excludingraw,
moment_refinement replay andgit diff --checkPASS. Native32serialization and
response plus registered comparison commands PASS. Figure source hashes PASS:
15gap-validation,1anisotropic-series,7two-grid,6third-grid identities; figures
were visually inspected when generated. No code changed after that test gate.
Public CI46017822969 for4eb969c passes135tests/replay onUbuntu after retry;
initialfailure occurred duringapt setup due unrelatedMicrosoftfeedHTTP403,
before any tests. No CI/code weakening was introduced.

Reviewed changed execution paths and adjacent invariants: explicitgrid selection,
parent/deadline/source/copy identity, immutablehistoricalmanifests, cachefields,
fixedgap/temperature/context, registeredsourcehashes and comparisonratios. Public
source/input nativepath already completed separately; retainedgap portability
is explicitly not implied. All ten PROJECT_SPECdeliverables audited in
REQUIREMENTS_AUDIT.md; unknown physical/coldstart/demand gates are retained as
negative boundaries, not declared passing. Final recommendationNARROW and exact
next gates are inCAMPAIGN_REPORT.md. Thetwo-weekprompt is saved/linked,notstarted.

Repositoryvisibility verifiedPUBLIC. Final documentation/data commit will be
pushed and its HEAD/CI checked after this entry; final chat reports that result.
End before the17:41UTCceiling: further sweeps would not close the physical gates.


## Two-week campaign explicitly started — 2026-11-27 16:33:55 UTC

New user mandate is the actual reliable superconducting response on the laptop,
with public progress; not another bounded-audit completion. Fourteen-day planning
ceiling2026-12-11 16:33:55UTC. TWO_WEEK_CAMPAIGN and TWO_WEEK_ACCEPTANCE preserve
scope and prospective case/gates. New pilot4nativehours; prior11357.647sguarded
cost retained separately. M5/10cores/32GiB/pressure1/free151296319488B rechecked.
Clean sc-dft-exp start atb44ed61; unrelated dirtyflux-pinning preserved.

Execution path traced:nonlinear_map_probe.mk includes historicalMakefile and
RETAINED_OBJECTS, which prevents a public source-only gap check. Sources for
minimal customclosure exist; fullTcobjectlist includes unrelatedhelpers. Reviewable
migration starts with two unchanged cachemodules, then geometry/tiled, thenIO/full
driver. Firstslice copies source bytes withGPLprovenance, no mathchanges. Itbuilds
againstpublicsourcebuiltQE/SCTKlibs andcompares902directkernelcalls across changed
contexts and actual collisions. No historicalcustomobjects/modulepaths.
Freshguardroot portable-gap-cache-001,build120s/3GiB/120normal seconds,
solePID38267/session95294 verified live. Qualification not yet accepted.
136testsPASS20.595s,compileall/momentreplay/diffcheckPASS. Native result still pending.


### Source-only cache slice terminal PASS

Guardbuild1.122804s/96337920B.902direct publicSCTKfunction comparisons are bitwise
equal; tested contexts include mf,wmf,beta,kernel,zeroKelvin and actualkeycollisions.
Strictpublic/consumedmanifest equality,postruninputhashes,receiptcommand/cwd/deadline/
status,andexecutablehashPASS. Compiler/linklog contains no historicalcustompath.
portable_gap_cache_result.json owns evidence. Newcampaignnativecost1.122804s;
priorcost separate.136testsPASS20.595s,compileall/momentreplay/diffcheckPASS.
Theactualresponsegoal remains incomplete; nextmigrationrotation/slab/tiledapply.


### Source-only operator compilation slice PASS

Unchanged rotation/slab/tiled/native-pair source bytes migrated with provenance.
FreshpublicQE/SCTK build3.735528s/134447104B; allfour newobjects exist/hashrecorded;
902directcachechecks still bitwisePASS. Manifest/receipt/postruninputchecksPASS;
no historicalcustominclude/linkpath. This is interface compilation, NOT operator
runtimequalification. Newguardedtotal4.858332s.136testsPASS16.200s,compileall/
momentreplay/diffcheckPASS. NextstrictIO/Coulomb/hash/full-driverlink slice.


### Full source driver links; sibling-library inventory corrected

IO/Coulomb/hash source bytes preserved; public full-gap-check driverlinks with no
historicalcustomobject/modulepaths. Firstfull-link001PASS6.939873s/135MB but
linklog exposed unpinned siblingLAPACKlibraries: scanner covered QEsubtree only.
Receipt/result kept unchanged; publicresult labels provenanceincomplete. Small
root-causefix scans publicbuildroot staticarchives; regression alters sibling
LAPACK and requires staleinput rejection. No math/interface fallback.

Newfull-link002PASS8.845387s/137609216B,902directcachechecksbitwisePASS. Current
manifest/postrun/executable/receipt checksPASS; all explicitlinkarchive paths and
siblingBLAS/LAPACK identities pinned. Full driverSHA26aeeb8034a2ac34e77d991b46b0990540f926cb3d87f70e15e2502f220df5f3.
Newguardedtotal20.643592s includes the incomplete-inventory attempt. Runtime
qualificationstillpending. Preserved sourceIOstrictbitwisecontextchecks; no
softenedtolerance or remapping. Next900s retained8.05Kfullcandidateevaluation.

Rehashedall26localCoulombfiles:1439828312B match historicalproof. Prospective
publicinputcatalogandfirst-fileHEAD200/55378012B recorded; remote bodies not yet
verifiedthiscampaign. Existingfetchutility accepts this pinnedcatalog. Input
availability is promising, not a demonstrated freshZ/basis preparation.


### Prospective source-built retained-candidate runtime check

Fresh portable-gap-check-001 stages the source-built full-link002 driver and all57
microscopic files with hashes, retaining the original strict seed/Z/basis context.
Target: unchanged8.05K stationary residual gates and original full-map comparison.
This does not establish fresh microscopic preparation or physical response.
Bound900s/3GiB, quiet120s; no watcher exists at staging.137offline testsPASS14.653s;
maintained-source compileall, moment replay and diffcheckPASS. Staging regression
rejects stale linked libraries, failed build receipts and existing destinations.
The actual successful staging copied~1.45GB; its setup time was not instrumented.


### Strict source-built retained-candidate check FAIL

portable-gap-check-001 terminal61.246787s/911048704B, nativeexit1 at
`Native dx0 differs from reference`. No full-map output; no gap residual accepted.
All declared inputs unchanged, public/consumed manifest identical, command/cwd/
deadline receipt checked. Total new guarded81.890378s. Failure retained publicly.
Source trace: energy_grid invokes upstream weightspoints_gl, which seeds Newton
with COS and computes transformed weights. All SCTK f90 sources compared equal
between current public tree and retained native source tree. Historical platform
quadrature evidence is a hypothesis for current failure, not its measurement.
Next tiny diagnostic must measure current arrays; no gate relaxation or injected
reference weights.137testsPASS14.653s; compileall/moment/diff checksPASS.
Public CI46037466541 on8047279 PASS. No native owner remains.


### Prospective current-build quadrature diagnostic

portable-grid-probe-001 uses unchanged historical grid_probe_v3 source copied
byte-for-byte and public source-built libraries, not historical native objects.
It reads only band/header/context inputs and executes upstream weightspoints_gl
and energy_grid. No seed injection and no modified verification tolerance.
Bound120s/3GiB after120snormalpressure; forecast small compile/link plus100nodes.
Measure all transformed xi0/dx0 entries against retained state; raw arrays/seeds
are saved for independent arithmetic analysis. No gap-state acceptance follows.
139offline testsPASS15.146s; compileall/momentreplay/diffcheckPASS.
Regression measures one-ULP stale-weight change, rejects malformed/nonfinite
payloads and preserves existing destinations. Prior failure CI46038021563PASS.


### Current quadrature discrepancy measured; fresh-state route selected

Probe001PASS0.592295s/96747520B; manifest/input/receipt/executable readbackPASS.
All100transformednodes match. Only dx0[52] differs13ULP/6.88214269644119e-22.
This reproduces historical signature, not a new causal COS intervention.
Independent75digit rule momenterror throughdegree199<=1.036e-73; upstream
scalar binary64 momenterror<=2.404e-14. Neither establishes a responseerrorbound.
No production arithmetic or strict acceptance was changed.140testsPASS13.313s;
compileall/momentreplay/diffPASS. Prior prospective CI46038278012PASS.
New guardedtotal82.482673s. No owner remains. Fresh Mac state/Z/basis path is
selected rather than silently mixing contexts; see GRID_PORTABILITY_FINDING.md.


### Prospective fresh Mac initialization export

Fresh-gap-init001 runs upstream geometry initialization on pinned31public inputs
and writes native-init-v1 from its own arrays. Strict existing native_state_io
roundtrip checks those current arrays, with no retained gap/Z/basis consumed.
The original failed reproduction is unchanged. Fresh state is needed before
compatible Z/basis generation; roundtrip is not gap convergence or physics.
Source trace confirms ini_delta needs phonon/band data but not Coulomb matrices.
Bound180s/3GiB after120snormalpressure; forecast below old61sfullinitialization
plus source compile/link, excluding unnecessary Coulomb read.
141testsPASS20.516s; compileall/momentreplay/diffcheckPASS. Initial fixture missed
required catalog URL and failed; fixture corrected, focusedtest and fullsuitePASS.
Stale input, mismatched input directory and existing destination reject before
creating a root. Source compilation/native roundtrip remain the launch gate.


### Fresh genuine Mac geometry accepted for further preparation

Fresh-gap-init001PASS84.959336s/133906432B, including sourcecompile/link.
Strict own-array native-init-v1 serialization roundtripPASS; all postrun input
hashes, manifests, explicitlinkarchives and receiptcommand/cwd/deadlinePASS.
6523840B,66867/67940states; no retainedZ/gap/basis consumed. Posthoc comparison
finds allxi/indicesunchanged,1dx0/1425dkdifferences(maxdk3.309e-23). This extends
current quadrature diagnosis through actual initialization, not just scalarprobe.
An initial ad-hoc readback expected5metadata lines; actual native-init schema
has4. Corrected readback checks the unchanged4line schema and fullpayloadshape.
No productioncode or nativeacceptance changed. No solvedgap/response claim.
141testsPASS20.516s; compileall/momentreplay/diffPASS; nativebuild+roundtripPASS.
CI46039113220PASS. Newguardedtotal167.442009s; no nativeowner remains.
Next source-only Zcache/slab migration, directkernel/context qualification and
current partial-sum timing before fullZ. Retained incompatibleZ stays separate.


### Prospective source-only Z dependency qualification

Migrated zsf_workspace/slab_z byte-for-byte with GPL/source hashes. Trace:
slab_z -> calc_Zsf_reused caches only the energy-dependent Chebyshev basis;
coefficient contraction and wmf remain live. mf/nmf/nci invalidate basis; emin
changes clamped energy key. New scalar qualification calls upstream calc_Zsf
and cached function1200times, forces collisions with one slot and exercises
mf/wmf/emin/nci/nmf changes. Slab interface compiles but is not executed.
Freshportable-z-build001,120s/3GiB/quiet120, no microscopic or retainedstate data.
142testsPASS25.637s; compileall/momentreplay/diffPASS. CI46039840637PASS on69c0d2b.
Native equality/build remain unproved until guard terminal and readback.


### Source-only Z cache qualification PASS

Portable-z-build001PASS4.908844s/135364608B.1200direct-upstream scalar comparisons
bitwise equal, including contexts/hits/forcedcollisions. Slab compiles; no slab
runtime/fullZ qualification yet. All input/manifest/receipt/library/executable
readbacksPASS. New guardedtotal172.350853s.142testsPASS25.637s; compileall/moment
PASS. Working-tree diffcheckPASS before staging; stagedcheck flagged one original
trailing-space comment in byte-preserved slab_z.f90. This imported byte is kept
explicitly; no clean staged-whitespace claim. CI46040142021 on52ab0f4PASS.
Source trace: saved_coulomb retains only pairingnci, but Z needs both channels;
next partial driver uses upstream read_Coulomb and checks complete transformed
coefficienthash. No reuse of missing renormalization data. No owner remains.


### Prospective actual-input partial Z comparison at8.05K

Freshportable-z-partial001 stages source compile, upstream fulltwochannel
Coulomb read with complete coefficienthash, strict freshMacinitialization check,
then four64leftrow blocks/allrightstates. Run uncached upstream Zsf then cached
Zsf in identical accumulation order; require finite and bitwiseequal saved arrays.
17,392,640pairs/arm, not fullZ or Fermiaverage. Publicprefix_operator migrated
byte-for-byte. Bound300s/3GiB/quiet120; forecast covers initialization plus both
arms, current timing required before fullZforecast. No retainedZ consumed.
143testsPASS26.739s; compileall/moment/diffchecksPASS; newimport stagedwhitespace
checksPASS (earlier slab_z byte-preserved warning remains historical).
CI46040584163PASS on4af9389. No watcher exists at staging.


### Actual-input finite-temperature partial Z PASS; full-sweep scheduling decision

Portable-z-partial001PASS144.213641s/1620819968B (sampledgroup1622376448B).
FreshMacgeometry exact; complete transformed twochannel Vc0hashmatches.
17,392,640pairs perarm at8.05K; partial2,174,080B arrays direct/cachedbitwiseequal
and allfinite. All consumed/publicmanifest/input/receipt/linkchecksPASS.
Cached fourblock sum11.925346s, direct28.199123s, remainingbuild/init/output
104.089172s. Fullmean row extrapolation3218.98s, min/maxblock2590.20–3956.72s;
these are scheduling estimates, not runtimebounds or a statisticalspeedup.
Mean is too near3300s hardbatchlimit, and maxexceedsit. Do not launch fullsweep
in one batch. Next exact ordered checkpointing is justified by this measurement:
two~33434row batches, prospective2400s/batch, strict context and contiguousrow
invariants, split-vs-uninterrupted test and stalecheckpoint rejection. Final
fullZschema only after allrows; independent direct full-sum sample checks needed.
143testsPASS26.739s; compileall/moment/diffPASS; nativepartialbuild/runtimePASS.
CI46040832533 onf2cf717PASS. New guardedtotal316.564495s. No owner remains.


### Prospective ordered Z checkpoint qualification

Measured full-sweep scheduling range motivates bounded contiguous batches. New
checkpoint schema binds context/temperature/dimensions/completed rows and finite
partial sums; no uncomputed left or padded right entries may be nonzero. Native
write/read roundtrip must be bitwise, and the driver compares uninterrupted1:16
with1:8 -> checkpoint/read/cache-reset ->9:16 on actual microscopic inputs.
Postrun certificate binds payload/metadata/manifest/receipt hashes; resume rejects
changed certified outputs instead of adopting their new hashes. Only completed
66867leftrows may emit full-Z schema; independent full-sum samples remain open.
Qualificationroot portable-z-sweep-qualify003,240s/3GiB/quiet120. Unlaunched001/002
were staging drafts before roundtrip/progress additions; no nativecost. Progress
logs every1024rows preserve accumulation order and support actual run monitoring.
147testsPASS19.153s; compileall/momentreplay/diffPASS. Native standalone fixture
checks bitwise split serial addition and stale context/rows/temp/schema/shape/NaN/
futurepadding; staging checks certified-hash mutation and skipped-row rejection.
CI46041751152 on4be9d86PASS. No watcher before prospective publication.


### Ordered Z checkpoint qualification PASS; first production segment staged

Portable-z-sweep-qualify003 PASS76.078163s/1634418688B individual peak. Actual
microscopic split1:8 +9:16 equals uninterrupted1:16 bitwise; checkpoint readback
bitwisePASS. Public/consumed manifests identical, postrun hashes/receipt/source
link archives checked (paths normalized for redundant slashes). Certificate pins
output identities. FullZ and physical response remain unqualified. Guarded total
392.642658s. Existing147tests/compileall/moment replay passed; CI46042856251PASS.
Production001 prospectively staged rows17:33450, contiguous after qualification,
2400s/3GiB/quiet120. Two-segment schedule preserves serial accumulation order;
partial-run estimates motivate this bound, not a guaranteed runtime. No native
owner exists before launch. Untracked oracle drafts are not part of this result.


### Independent full-sum oracle prepared while production001 runs

Traced prefix accumulation against original uncached native_oracle_z pair loop.
New sample driver reconstructs the fresh context, reads completedfullZ, and
checks first/last/firstpositive-Fermi state on both grids against six uncached
complete sums (404421pairs). Selected opposite-grid sums preserve serial order;
this is sampled operator validation, not a proof for every state or response.
Original oracle imported byte-for-byte with GPL provenance. New admission rejects
partial sweeps, changed certified payloads and full-Z binary different from the
certified ordered checkpoint; native metadata/Fermi-average validation remains
required at runtime. Source-only native compile/run pending completeddata and
single-owner availability. Prospective oracle forecast420s/3GiB/quiet120.
150offline testsPASS24.716s; all165maintained Python files compile; moment replay
and diffcheckPASS. No separate typecheck configured. Tests ran concurrently with
production001 cold initialization; its timing is not an isolated performance
comparison. Production guardPID97361/session99981 confirmedlive; no restart.

Oracle import staging note: staged whitespace check flagged the original trailing
spaces on comment line69 in byte-preserved native_oracle_z.f90. Kept to preserve
source provenance; no clean staged-whitespace claim for this import. The earlier
working-tree diff check did not include untracked imports.


### Fresh gap-basis source closure recovered

Traced freshgeometry -> fullZ -> linear_weights -> tiledpairimages -> projected
Rayleigh-Ritz -> reducedcandidate -> fullresidual. Byte-preserved public migration
of block_linear_operator and tc_subspace removes another historical custom-source
dependency. Origin/content hashes verified; source-only make dry-runPASS with no
historicalobjectpaths. Staged whitespace checkPASS. No actual compile/application
yet; next must measure bounded actual-input operation and uncached oracle before
forecasting full16-vector setup. See FRESH_BASIS_PLAN.md. Earlier150tests remain
the last full offline gate; this migration changes no maintained Python source.
Production001 remains live; most recent row marker9232/66867. No new heavy job.


### Bounded fresh-basis measurement driver prepared

New source-only driver creates16deterministic fresh trials (seed29), applies
tiled linearizedQ0 gap operator over four64row blocks spanning the left grid,
and compares selected full-left/partial-right sums against uncached native_pair.
It reads strictfreshgeometry and fullZ at8.05K; it must not run until completedZ
passes its independent full-sum qualification. Block timings exclude the direct
controls and include tile generation plus16DGEMV applications; fullsetup forecast
requires actual current measurements. No launch or physical prediction yet.
Compile-only make now includes full-link rules to reuse its IO/source closure;
bounded-driver dry-runPASS with no historicalobjects or duplicate recipewarning.
Actual native compilation of the new driver remains pending.

Two new compiled small-kernel tests execute the actual imported block module
against an asymmetric known kernel: analytic xi=0 weight, both orientations,
1+Z normalization, and nonzero-padding rejectionPASS. These do not qualify the
microscopic kernel or materialresponse.152offline testsPASS24.159s; all166maintained
Python sources compile; moment replay and working-tree diffcheckPASS. No separate
typecheck configured. CI46044500526 on d571cc6PASS. Tests were concurrent ancillary
work; production001 is not an isolated speed benchmark. Guard/session99981 still
live, most recent row19472/66867. No overlapping native research launch.


### Production001 interrupted by host memory pressure; shorter recovery segments

Guard terminalFAIL630.615716s, exit-15, hostmemorypressure notnormal; individual
peak1638612992B/group1640235008B, below3GiB. Last loggedrow23568. No checkpoint
was emitted, so none of its accumulated rows are accepted or resumable. All
declared inputs unchanged; public/consumed manifests identical. No solver crash
or numerical discrepancy observed before guard termination. Exact cause of the
hostpressure event is unknown. Current pressure returned1(normal), checked after
terminalreceipt; no unrelated process terminated. Guard unchanged.

Root cause of lost progress is checkpoint emission only at successful segmentend,
combined with an external hostpressure interruption. Smallest recovery is a
scheduling change using existing contiguous checkpoints:8192-row segments instead
of33434. Avoid mutating pinned source/qualifications. Production002 stages17:8208
from qualifiedrow16;2400s guardmaximum unchanged, expected~250–400s from current
observed progress and coldsetup (forecast, not a bound). Added coldsetup cost is
accepted to reduce lost work. No failed-output adoption. Prospective public
manifest precedes single-owner launch and120s normal-pressure gate. New guarded
total1023.258373s including failedwork. No native owner remains before launch.


### Prospective persisted Z-oracle result certificate

Certificate code now requires terminal420s guardPASS, exact command/context,
unchanged inputs, completed sweep certificate and fullZ/checkpoint equality,
exact six-sample schema/selection, and persisted expected/uncached bytes equal
to their indexed completedfullZ entries. Binds sample/metadata/executable/receipt
and fullZ identities for future consumers. Explicitly sampled full-sum validation,
not exhaustive independent recalculation or physicalresponse acceptance.
Synthetic persisted-data controls reject changed sums, stale samplemetadata and
failedreceipt; no certificate written on rejection.153offline testsPASS16.691s;
166maintained Python sources compile; momentreplay/diffchecksPASS. Actual oracle
run remains pending fullZ. Recovery002 guardPID36610/session24002 confirmedlive
waiting for normalpressure; no duplicate job. CI46045024240 on c3b0579PASS.


### Recovery002 accepted through row8208; next contiguous segment staged

TerminalPASS172.501405s, peak1615577088B/group1616232448B. Native accumulation
rows17:8208 took122.891050s, remaining49.610355s compile/coldsetup/readback.
Public/consumed manifests identical, all postrun inputs and explicit16linkarchives
verified, no historicalcustomobjectpath. Strict checkpoint/certificate readback
PASS. This is accepted partialZ, not fullZ. New guardedtotal1195.759779s includes
the630.615716s failed segment. No failedoutput adopted. Root003prospectively
stages8209:16400 from accepted002;8192rows, unchanged2400s/3GiB/quiet120guard.
Measured recovery supports~170–250s scheduling estimate, not a runtimebound;
normalpressure still required.153tests/compilation/moment gates lastpassed;
CI46045523713 on c06849bPASS. No new code changes or verification reruns required
for this result/manifest-only step. No watcher before publication/launch.


### Fresh-basis stage admission prepared

New portable_basis_partial stager requires unchanged certified uncachedZ oracle
outputs plus completed ordered-sweep proof. It rejects changed sample or fullZ
identities, pins the complete pairing-only/nativebasis source/library closure,
and checks geometry/buildcontext before creating a fresh destination. No
staging from partialZ or failedwork. Prospective420s/3GiB/quiet120,16freshtrials
and four64row blocks. Runtime/sourcecompilation of basispartial remain pending
acceptedfullZ; no native launch here. Existing synthetic certificate test now
checks downstream acceptance and rejects postcertificate samplemutation.
153offline testsPASS16.624s; all167maintained Python sources compile; momentreplay
and diffchecksPASS. No separatetypecheck configured. Recovery003guard44648/
session53486 confirmedlive in quietgate; do not duplicate.


### Recovery003 accepted through16400; continuation004 staged

TerminalPASS171.351518s/1655422976B individualpeak (group1656274944B). Native
rows8209:16400 took120.812042s. Strict context/serializedcheckpoint/certificate
and all declaredinputs, public/consumed manifests,16explicitlinkarchives checked
PASS; no historicalcustomobjectpath. AcceptedpartialZ through16400; fullZ not yet
available. New guardedtotal1367.111297s including failure001. Root004staged
16401:24592 from accepted003,8192rows/2400s/3GiB/quiet120. Current shortsegments
~171–173s; not an isolatedspeedbenchmark or guaranteedfuturecost.153offline
tests/167sourcecompilation/moment gates lastpassed. CI46046305873 on905b082PASS.
No new code change; no overlapping owner before prospective publication/launch.


### Independent uniform-gap velocity-form response control

Extended the prior abstract-only alternative-method check to the full authors'
preprint arXiv2603.10955v1. Eq4 provides an independent conventional-current
representation. Own integration-by-parts derivation maps it to existing scalar
pair-momentum slope for a smoothperiodicband and constantgap. No fitted massfactor.
New velocity-only implementation agrees with existing velocity/curvature form
on a periodiccosineband atbeta2/8/40; zero-gap/small-energy limitsPASS. Actual
material quadrature may violate the continuum identity until converged; native
state/derivative mapping, anisotropicgap derivatives and physical vertex/geometric
terms remain open. See UNIFORM_GAP_REFERENCE.md with primarysource and domain.
155offline testsPASS18.916s;169maintained Python sources compile; momentreplay
and working-tree diffcheckPASS. No separatetypecheck configured. Source comparison
is a validation control, not a new capability or materialprediction claim.
Recovery004guard53294/session63452 confirmedlive, now running coldsetup; no new
native research owner. Acceptedcheckpoint remains16400 until new certificate.


### Recovery004 accepted through24592; continuation005 staged

TerminalPASS170.075772s/1629650944B individualpeak (group1631223808B). Native
rows16401:24592 took120.974319s. Strict context/checkpoint/certificate and all
declaredinputs, public/consumed manifests,16explicitlinkarchives checkedPASS;
no historicalcustomobjectpath. AcceptedpartialZ through24592. New guardedtotal
1537.187069s including failed001. Root005 stages24593:32784 from accepted004,
8192rows/2400s/3GiB/quiet120. FullZ/oracle/materialresponse remain unqualified.
155tests/169sourcecompilation/moment gates lastpassed. PublicCI46047155453 on
7ccd4c9PASS. No new codechange; no owner before publication/launch.


### Recovery005 accepted through32784; continuation006 staged

TerminalPASS170.287781s/1644101632B individualpeak (group1645756416B). Native
rows24593:32784 took121.671252s. Strict context/checkpoint/certificate and all
declaredinputs, public/consumed manifests,16explicitlinkarchives checkedPASS;
no historicalcustomobjectpath. AcceptedpartialZ through32784. New guardedtotal
1707.474851s including failed001. Root006 stages32785:40976 from accepted005,
8192rows/2400s/3GiB/quiet120. FullZ and independentoracle remain incomplete.
155tests/169sourcecompilation/moment gates lastpassed; publicCI46047493241 on
2d34257PASS. This result/manifest-only step changes no code. No owner before
prospective publication/launch.


### Recovery006 accepted through40976; continuation007 staged

TerminalPASS164.677657s/1661468672B individualpeak (group1663123456B). Native
rows32785:40976 took117.446830s. Strict context/checkpoint/certificate and all
declaredinputs, public/consumed manifests,16explicitlinkarchives checkedPASS;
no historicalcustomobjectpath. AcceptedpartialZ through40976. New guardedtotal
1872.152508s including failed001. Root007 stages40977:49168 from accepted006,
8192rows/2400s/3GiB/quiet120. FullZ/oracle/gap/response remain incomplete.
155tests/169sourcecompilation/moment gates lastpassed; publicCI46048198995 on
81e4b29PASS. No newcodechange. No nativeowner before publication/launch.


### Recovery007 accepted through49168; continuation008 staged

TerminalPASS167.424654s/1665662976B individualpeak (group1667170304B). Native
rows40977:49168 took118.203291s. Strict context/checkpoint/certificate and all
declaredinputs, public/consumed manifests,16explicitlinkarchives checkedPASS;
no historicalcustomobjectpath. AcceptedpartialZ through49168. New guardedtotal
2039.577162s including failed001. Root008 stages49169:57360 from accepted007,
8192rows/2400s/3GiB/quiet120. FullZ/oracle/gap/response remain incomplete.
155tests/169sourcecompilation/moment gates lastpassed; publicCI46048884197 on
e36204bPASS. No newcodechange. No nativeowner before publication/launch.


### Recovery008 accepted through57360; final9507-row segment staged

TerminalPASS169.960300s/1613299712B individualpeak (group1613955072B). Native
rows49169:57360 took121.251931s. Strict context/checkpoint/certificate and all
declaredinputs, public/consumed manifests,16explicitlinkarchives checkedPASS;
no historicalcustomobjectpath. AcceptedpartialZ through57360. Guardedtotal
2209.537462s including failed001. Root009 stages57361:66867 from accepted008.

Scheduling decision: combine final9507rows rather than8192+1315. Recent8192row
segments take164.7–172.5s including~47–51ssetup. Row-scaled finalforecast~190s,
register190–250s including setup/readback as estimate, not bound. This modest
increase stays far below the630s interruptedsegment exposure and avoids another
coldsetup/quietgate. Existing33434row admission maximum and all source/context/
numerical invariants unchanged;2400s/3GiB/quiet120guard remains. Full-Z schema
only after66867 complete; independentuncachedsample qualification stillrequired.
155tests/169sourcecompilation/moment gates lastpassed; CI46049568984 on41b1ad8
PASS. No codechange or owner before prospective publication/launch.


### Full fresh-Mac8.05K Z sweep complete; independentoracle staged

Final009PASS182.996174s/1616281600B individualpeak (group1616936960B). Native
rows57361:66867 took137.042680s. Entire ordered sweep now complete, with exact
checkpoint/fullZ binary equality, strict metadata/context and finite/positive1+Z
checks. Public/consumedmanifest, all postruninputs and16linkarchives verified;
no historicalcustomobjectpath. FullZ1087040B SHA4fb37410679421519e6dbae552f800ba197ca4db8c9303ffabf4781cec486426.
Native Fermiaverages3.08655739781493832/3.08974331821014614, beta19613.355577892344
at8.05K. Full_Z_qualified remainsfalse until independent uncached samples. This
is not a gap or materialresponse result. Guardedtotal2392.533636s including failed
001; historical189.29min remains separate. Timing not isolatedworkflowbenchmark.

Oracle001 stages source-only original uncachedmake_Z plus freshgeometry/full
twochannelCoulomb and completedZ. Six complete sampled sums must match bitwise,
including strictmetadata/Fermi-average readback, followed by persisted-sample
certificate.420s/3GiB/quiet120; scheduling forecast not bound.155tests/169source
compilation/moment gates lastpassed; CI46050285722 on4b42048PASS. No nativeowner
before prospective publication/launch.


### Independent uncached full-Z sample qualification PASS; freshbasis staged

Oracle001PASS65.704401s/1685209088B individualpeak (group1687339008B). Source-only
originaluncachedmake_Z compared sixcomplete sums bitwise to completedfreshZ:
leftindices1/66867/38, right1/67940/43 (first/last/positive-Fermisample). Strict
freshgeometry/fulltwochannelhash/fullZmetadata and Fermiaverages readbacksPASS.
Persisted96B samplepayload exactlymatches indexedfullZ entries and uncached
values; certificate pins outputs/metadata/receipt/executable. All declaredinputs,
public/consumedmanifest and16linkarchives checkedPASS; no historicalobjectpath.
This is sampled independentvalidation, not exhaustive secondfullsweep. FullZ is
accepted for the next basis stage within this exact8.05Kcontext. No gap/response
acceptance follows. Guardedtotal2458.238037s, including failed001.

Basispartial001 staged from certifiedoracle andcompletedZ:16freshdeterministic
trials, four64row blocks/alloppositestates, uncachedselectedleft/rightcontrols.
Source-only firstnativecompile/runtime of recoveredbasis modules.420s/3GiB/
quiet120; timings must inform fullsetup forecast. No retainedbasis/images/gap
consumed.155tests/169sourcecompilation/moment gates lastpassed; actualnative
oracle compile/runtimePASS; publicCI46051016952 on7169dd3PASS. No owner before
prospective publication/launch.


## Fresh basis partial qualification certified; checkpoint format tested

basispartial001 terminalPASS53.081329s/1042350080B individual peak; sampled
uncached error1.6941e-20 <=2.3540e-13. Persisted Gram error2.8755e-14, binary
34785280B, finite/padding checksPASS. Public/consumedmanifest identical; all
postruninputs and16actual linked archives hash-verified; no historicalcustompath.
Guarded total2511.319366s, historical189.29min separate. No nativeowner.
Certifier draft had doubled the expected binary byte count: corrected to two
binary64 arrays, with truncated/doubled-size and nonfinite regression tests.
No native data or pinned scientific sources changed.

Measured full16-vector row-only estimate804.755s (sampled752.254–867.181s), not
bound. Plan four contiguous32-tile segments with measured restart qualification
first. New linear-image checkpoint format preserves unnormalized partial sums;
compiled fixture passes exact split-order and stale-context/temperature/columns/
rows/schema/trailing/truncation/nonfinite/padding cases. Actual-input split driver
and qualification remain pending. Fullbasis/gap/physicalresponse not achieved.

Final gate:159offline testsPASS14.528s;172maintained Python sources compilePASS;
moment_refinement replay and diffcheckPASS. Nativecheckpoint fixture compiled
with gfortran -O2 -fcheck=all. No separate repository typecheck is configured.


## Actual-input linear-image restart qualification staged

portable-basis-split-001 uses certifiedfreshtrial payload, freshgeometry and
accepted8.05K Z. Compare uninterrupted32-row tiles1:64 against1:32 plus
persisted/reloaded33:64, resettingKel/phonon/slab caches. All16 unnormalized
imagecolumns mustmatchbitwise; exactcheckpointreadbackrequired. No fullbasis,
Ritz or gap is claimed.420s/3GiB/quiet120, sameunchangedguard; estimatebelow420s
basedon53s partialqualification, notbound. No owner before publication/launch.
160offline testsPASS11.348s;174maintainedPython sourcescompilePASS; momentreplay
anddiffcheckPASS. Source-only actualnativecompile/runtime pending. Previous
milestoneCI46052498552 onde051f8PASS. Guardedtotal2511.319366s unchanged.


## Actual microscopic linear-image restart qualification PASS

basissplit001 terminalPASS39.414967s/926924800B individualpeak. Uninterrupted
1:64 with32-rowtiles matched1:32 + persisted/reloaded33:64 bitwise across all16
unnormalizedimagecolumns afterKel/phonon/slab resets. Exactcheckpoint roundtrip
and independentPython metadata/finite/paddingreadbackPASS forrow32and64 outputs.
Public/consumedmanifests identical, allpostruninputs and16linkedarchivesverified;
no historicalcustomobjectpath. Result:portable_basis_split001_result.json.
No nativeowner remains. Guardedtotal2550.734333s, historical189.29min separate.

Continuous64rows0.705s gives row-only fullsweep estimate736.584s, notbound.
The qualification covers exactrestart at32-rowtileboundaries with identical
context/trials. Fullimages, nativefull-row/column oracle, Ritzbasis, nonlinear
gap andphysicalresponse stillpending. Implementproductionusing thesame ordered
DGEMV contractions and checkpointformat; firstsegment1:16384, then contiguous
segments, without per-segmentnormalization. Finalnormalizeonlyafter66867leftrows.
161offline testsPASS11.008s;176maintainedPython sourcescompilePASS; momentreplay
anddiffcheckPASS. Source-only actualnativecompile/runtimePASS. ProtocolpublicCI
46052841352 on1ab1ae9PASS. Modelbilling/energy remainunknown.


## First full-image production segment staged

portable-basis-production-001 rows1:16384 staged with qualified32-row contraction
subroutine byteidentical to actual-input splitqualification; regression enforces
identity. New productioncontext binds source, libraries, microscopic inputs,
freshgeometry, fullZ, trialpayload and qualificationevidence. Startfromzero rather
than importrow64 from the different qualificationcontext. Subsequentsegments
must be contiguous, samecontext and certified; unnormalizedcheckpointonly.
Final66867 segment requires uncachedcomplete-row/columnoracle before initial
Ritzbasis. No convergedgap or response follows from that basis alone.

Forecast250–300s includingcoldsetup, estimate notbound.600s/3GiB/quiet120guard,
first16384rows; maxregisteredsegment17715rows. No nativeowner beforepublication.
163offline testsPASS11.294s;178maintainedPython sourcescompilePASS; momentreplay
anddiffcheckPASS. Nativeproductioncompile/runtime pending. PublicpreviousCI
46053223670 on220a121PASS. Guardedtotal2550.734333s unchanged.


## Production001 compile failure; minimal build-order repair

TerminalFAIL2.847260s/134496256B, exit2 beforedriverexecution; no acceptedrows.
Rootcause: basis_production_driver.o omitted tc_native_oracle.o and tc_subspace.o
prerequisites despite importing both modules. Cleanbuild reacheddriver before
modulefiles existed. Add exactly those two prerequisiteedges; scientificsource
unchanged. Actualmake dry-run fixture confirms both modulebuilds precededriver.
All failedruninputs verified BEFORE editingmakefile; oldsource recoverableat
2c24f60. Originalmanifest/receipt retained, never rehashed to adoptnewmakefile.
See portable_basis_production001_result.json. Guardedtotal2553.581593s.

Recovery002 stagesrows1:16384 fromzero with freshcontext reflecting repaired
makefile. Same600s/3GiB/quiet120, same250–300s estimate, same scientificsource.
165offline testsPASS11.142s;178maintainedPythoncompilePASS; momentreplay/diffPASS.
PublicprotocolCI46053577820 on2c24f60PASS (offline CI didnotcatchnativebuildorder;
new regression exercisesactual make rule). No owner beforepublication/launch.


## Production002 certified through16384; contiguous003 staged

Recovery002 terminalPASS188.416925s/961871872B individualpeak (group963428352B).
Rows1:16384 took149.589s; unnormalized16-column checkpoint passed nativebitwise
serialization and independentPython metadata/context/shape/finite/padding checks.
Public/consumedmanifest identical; allpostruninputs and16linkedarchives verified;
no historicalcustomobjectpath. Newguardedtotal2741.998518s includescompilefailure.
No nativeowner remains at certification. Fullimages/basis/gap/response incomplete.

Production003 stages16385:32768 from accepted002, identicalcontext/source/trials,
32-rowtileboundaries and same600s/3GiB/quiet120. Same registered250–300s estimate
is conservative relative to002; notbound. First complete accepted16384rows, no
normalization or Ritz yet.165offline testsPASS11.142s;178sourcecompile/moment/diff
lastPASS; actualproductionnativebuild/runtimePASS. CI46053990892 on71be22ePASS.


## Production003 certified through32768; contiguous004 staged

Production003 terminalPASS186.756821s/933462016B individualpeak (group926957568B).
Rows16385:32768 took147.977s. Nativebitwise serialization plus independentPython
context/counts/temperature/shape/finite/allcolumnpadding checksPASS. Public and
consumedmanifests identical; allpostruninputs and16actual linkedarchives verified;
no historicalcustomobjectpath. Accepted unnormalizedpartialimages through32768.
Guardedtotal2928.755339s includesfailedcompile; historical189.29min separate.
Oldguard38147/session86694 terminal. No nativeowner at certification.

Production004 stages32769:49152 from003, samefrozencontext/trials/sources and
32-rowtileorder. Same600s/3GiB/quiet120,250–300s estimate notbound. No scientific
code changed;165offline tests/178sourcecompilation/moment gates lastPASS. Public
CI46054693233 on3cff40dPASS. Fullimages/oracle/Ritz/gap/response stillincomplete.


## Production004 certified through49152; final005 staged

Production004 terminalPASS187.537134s/926597120B individualpeak (group928120832B).
Rows32769:49152 took148.053s. Nativebitwise checkpointserialization, independent
metadata/context/counts/temperature/shape/finite/allcolumnpadding checksPASS.
Public/consumedmanifest identical; allpostruninputs and16linkedarchivesverified;
no historicalcustomobjectpath. Guardedtotal3116.292473s includingcompilefailure.
Oldguard44825/session47117 terminal. No nativeowner at certification.

Final005 stages49153:66867 (17715rows) from004, same frozencontext/trials/source.
Same600s/3GiB/quiet120. Row-scaledcost~160s plus~40scoldsetup, oracle/Ritzadditional;
retain250–300s forecast as estimate notbound. Only finalcompletion maynormalize
and run uncachedcomplete-row/columnoracle before initialRitzbasis.165offline tests/
178sourcecompilation/moment gates lastPASS; no scientificcodechanged. PublicCI
46055380357 on4750beePASS. Fullimages/basis/gap/response notyetaccepted.


## Complete fresh16-vector images and initial Ritz basis qualified

Final005 terminalPASS206.174750s/1044201472B individualpeak (group927629312B).
All66867leftrows complete, final17715rows segment. Source-onlydriver normalized
onlyaftercomplete, then sixuncached complete row/column sums matched exactly
(absdifference0, frozenbound2.34438533480045225e-13), before initialRitzbasis.
Nativecheckpoint roundtrip and independentPython context/metadata/finite/padding
checksPASS. Public/consumedmanifest identical, allpostruninputs/16linkedarchives
verified; no historicalcustomobjectpath. Fulloutputhashes in production005result.
Guardedtotal3322.467223s includingcompilefailure; historical189.29min separate.
All nativeowners terminal; old50422/session12782 iscomplete, no queuedjob.

Independent initial_basis_analysis reads nativebinaryarrays, reconstructs Q^TQ
andQ^TAQ usingPython fsum, and recomputes full-image residuals of all realRitz
modes. Gramerror2.8754776337791554e-14; projectedmatrixerror1.554312234475219e-14;
allresiduals agreewithin5e-12. No conventionalmode accepted (selectedindex0).
LargestpositiveRitzvalue0.917756368128286, relativeresidual0.234197164555292;
this coarse16-vector basis isnotconverged anddoesnotestablish absenceofpairing.
16new enrichmentvectors emitted. Need applytheoperator tothosevectors, appendto
same operatorcontext and repeatRitz, up toregistered64-columnlimit. Keepnewtrial
payload/checkpointidentity distinctfromunchanged physicaloperatorcontext. Do not
relaxchannel/residualgates or consumeunqualifiedselectedmode. Nonlineargap and
physicalresponse remainunachieved. No Tcclaim follows frominitialRitzspectrum.

167offline testsPASS11.158s;180maintainedPython sourcescompilePASS; momentreplay
anddiffcheckPASS. Known nonsymmetricmatrix validatesindependentresidualreader;
stale-size/nonfinitepayloadregressionsPASS. Actualnativefull-imageoracle/Ritz
PASS. ProtocolpublicCI46056063407 on2cfcba1PASS. Energy/modelbillingunknown.


## First enrichment application staged under unchanged physical operator

portable-basis-enrichment-001 rows1:16384 stages the certified16next-vectors from
production005. Nativecontraction subroutine byteidentical to qualifiedproduction;
regression enforcesidentity. New batchcontext binds oldbasis,next-vectorpayload,
sourceandallinheritedinputs; separateoperatorcontext preserves acceptedinitial
basiscontext6efcf2d527d3c81ae9620e3280916bb6b58db4809e6683cf0795256ed9fcce62.
Partialcheckpoints usebatchcontext, finalRitzappend usesphysicaloperatorcontext.
No oldimage is relabeled as a newapplication. Finalcomplete66867 requires
uncachedrow/columnoracle before append16tooldbasis. Maxbasis64 unchanged.

Same32-rowtiles,600s/3GiB/quiet120; forecast250–300s per <=17715rows including
setup, previous187–206s; estimate notbound.169offline testsPASS10.122s;
182maintainedPython sourcescompilePASS; momentreplay/diffcheckPASS. Admission
regressions coverchangedvectors/context andexhaustedbasis. Actualnewdrivercompile/
runtime pending. PriorCI46056851956 on14ce875PASS. Guardedtotal3322.467223s
unchanged. No nativeowner beforepublication/launch. Gap/response goalincomplete.


## Enrichment001 certified through16384; contiguous002 staged

Enrichment001 terminalPASS201.383607s/958906368B individualpeak (group960413696B).
Rows1:16384 took159.449s. New16-column unnormalizedcheckpoint nativebitwise
serialization and independentPython context/counts/beta/shape/finite/padding
checksPASS. Public/consumedmanifest identical; allpostruninputs/16linkedarchives
verified; no historicalcustomobjectpath. Guardedtotal3523.850830s includesfailed
productioncompile. Old81484/session10560 terminal. No nativeowner atcertification.

Enrichment002 stages16385:32768 from001 with samebatchcontext, certifiednext16
vectors and unchangedphysicaloperatorcontext. Same32-roworder/600s/3GiB/quiet120;
250–300s estimate notbound.169offline tests/182maintainedPythoncompilation/moment
gates lastPASS; actualnewdriver source-onlycompile/runtimePASS. PublicprotocolCI
46057267470 one3c59c8PASS. EnlargedRitzbasis/gap/response stillincomplete.


## Enrichment002 certified through32768; contiguous003 staged

Enrichment002 terminalPASS196.063897s/977010688B individualpeak (group979206144B).
Rows16385:32768 took156.710s. Nativebitwise serialization and independentPython
context/counts/beta/shape/finite/allcolumnpadding checksPASS. Public/consumed
manifests identical; allpostruninputs/16linkedarchivesverified; no historical
customobjectpath. Guardedtotal3719.914727s. Old94713/session67871 terminal.
No nativeowner atcertification. Newimagescomplete through32768, notfullbasisyet.

Enrichment003 stages32769:49152 from002, samebatchcontext andphysicaloperator;
32-roworder/600s/3GiB/quiet120 unchanged.250–300s estimate notbound.169offline
regressions/182Pythoncompilation/moment gates lastPASS; no nativecodechanged.
PublicCI46057988984 ona121b41PASS. EnlargedRitz/gap/response remainincomplete.


## Enrichment003 certified through49152; final004 staged

Enrichment003 terminalPASS193.252430s/988413952B individualpeak (group990134272B).
Rows32769:49152 took149.504s. Nativebitwise checkpointserialization and independent
context/counts/beta/shape/finite/allcolumnpadding checksPASS. Public/consumed
manifests identical; allpostruninputs/16linkedarchivesverified; no historical
customobjectpath. Guardedtotal3913.167157s. Old8015/session18096 terminal.
No nativeowner atcertification. Newimagescomplete through49152, notfullbasisyet.

Finalenrichment004 stages49153:66867 (17715rows) from003. Samebatchcontext and
physicaloperator,600s/3GiB/quiet120. Estimate250–300s includingcoldsetup plus
finaloracle/Ritz, notbound. Completeonlythen normalize, uncachedoracle, append16
toold16 for32-dimensionalRitz.169offline/182Pythoncompile/moment gates lastPASS;
no nativecodechanged. PublicCI46058643704 on5d912cfPASS. Gap/response incomplete.


##32-vector basis qualified; additional enrichment required

Finalenrichment004 terminalPASS211.236045s/1052852224B individualpeak (group
971816960B). Fullnew16-vector application complete; nativecheckpointroundtrip
and selecteduncachedcomplete row/columnoraclePASS before appendold16/new16.
Maxsampledifference2.168404344971009e-19 vs frozenbound2.024031844071734e-13.
Samples are sixsums forfirstnewvector, not exhaustiveindependentallcolumnimages.
Public/consumedmanifest identical, allpostruninputs/16linkedarchivesverified;
no historicalcustomobjectpath. Guardedtotal4124.403203s includescompilefailure.
Old16344/session65730 terminal. All nativeowners terminal atcertification.

Independent enlarged_basis_analysis reconstructs32-column Gram/projectedmatrix
and allreal full-image Ritzresiduals from binarypayloads withPythonfsum. Gram
error2.8754776337791554e-14; matrixerror1.554312234475219e-14; residualreadbacks
agreewithin5e-12. Selectedindex0: no acceptedconventionalmode. Same-signFermi-
average candidate haslambda1.004630000205884/residual0.0274370929754763 vsinitial
0.917756368128286/0.234197164555292. This isnotconverged or evidenceofTc/solvedgap.
Anotherpositive mode2.804656663362608 hasoppositeFermiaverages; itisnot the
conventionalbranch. Keepselection/seedgates unchanged.16newvectors emitted.

Enrichment005 stagesfirst1:16384 foroldbasis32 -> eventual48, samephysical
operatorcontext6efcf2d527d3c81ae9620e3280916bb6b58db4809e6683cf0795256ed9fcce62,
newbatchcontext boundto32-basis/nextvectors. Same600s/3GiB/quiet120,250–300s
persegment estimate notbound.170offline testsPASS11.982s;184maintainedPython
sourcescompilePASS; momentreplay/diffcheckPASS. Actualnativeoracle/Ritz and
independentbinaryreadbackPASS. Matrixlayoutregressionpassed. PriorprotocolCI
46059314540 onae54c2fPASS. No owner beforepublication/launch. Goal incomplete.


## Enrichment005 certified through16384; contiguous006 staged

Enrichment005 terminalPASS186.351408s/972259328B individualpeak.
New16-column unnormalizedcheckpoint through16384 passednativebitwise serialization
and independentcontext/counts/beta/shape/finite/allcolumnpadding checks. Public/
consumedmanifest identical; allpostruninputs/16linkedarchivesverified; no historical
customobjectpath. Guardedtotal4310.754611s. Old28819/session41996 terminal.
No nativeowner atcertification. This application enrichesold32toward48.

Enrichment006 stages16385:32768 from005, samebatch/physicaloperatorcontext,
32-roworder/600s/3GiB/quiet120.250–300s estimate notbound.170offline tests/184
Pythoncompilation/moment gates lastPASS; no codechanged. PublicCI46060136920
on1abf80fPASS. Full48-basis/gap/response stillincomplete.


## Enrichment006 certified through32768; contiguous007 staged

Enrichment006 terminalPASS186.506774s/965050368B individualpeak.
Nativebitwise serialization and independentcontext/counts/beta/shape/finite/
allcolumnpadding checksPASS. Public/consumedmanifest identical; allpostruninputs/
16linkedarchivesverified; no historicalcustomobjectpath. Guardedtotal4497.261385s.
Old35732/session13714 terminal; no nativeowner atcertification. Newimages through
32768 forold32 -> eventual48; no enlargedbasis yet.

Enrichment007 stages32769:49152 from006, samebatch/physicaloperatorcontext,
32-roworder/600s/3GiB/quiet120.250–300s estimate notbound.170offline tests/184
Pythoncompilation/moment gates lastPASS; no codechanged. PublicCI46060779387
on32ea15bPASS. Full48-basis/gap/response remainincomplete.


## Enrichment007 certified through49152; final008 staged

Enrichment007 terminalPASS183.629594s/1009106944B individualpeak.
Nativebitwise serialization and independentcontext/counts/beta/shape/finite/
allcolumnpadding checksPASS. Public/consumedmanifest identical; allpostruninputs/
16linkedarchivesverified; no historicalcustomobjectpath. Guardedtotal4680.890978s.
Old41312/session78646 terminal; no nativeowner atcertification. Newimages through
49152 forold32 -> eventual48; no enlargedbasis yet.

Final008 stages49153:66867 from007, samebatch/physicaloperatorcontext,
32-roworder/600s/3GiB/quiet120.250–300s estimate notbound, finaloracle/Ritzextra.
Only aftercomplete maynormalize andcheckselecteduncachedsums before48-vector
Ritzappend.170offline tests/184Pythoncompilation/moment gates lastPASS; no code
changed. PublicCI46061442403 on361a5c0PASS. Gap/response remainincomplete.


##48-vector basis independently qualified;64-vector application staged

Finalenrichment008 terminalPASS225.104320s/1085571072B individualpeak (group
986071040B). New16-vector applicationcomplete, checkpointbitwise roundtrip and
selecteduncachedcomplete sumsPASS beforeappendtoold32 for48-dimensionalRitz.
Maxsixsampledifference8.673617379884035e-19 vsbound2.044237474235633e-13; samples
coverfirstnewvector, not exhaustiveallcolumnimages. Public/consumedmanifest and
allpostruninputs/16linkedarchivesverified; no historicalcustomobjectpath.
Guardedtotal4905.995299s includescompilefailure; prior189.29min separate.
Old49396/session24625 terminal, allnativeowners terminal atcertification.

Independent enlarged_basis_analysis verifies48-column Gram/projection andall
real full-image Ritzresiduals. Gramerror2.8754776337791554e-14, matrixerror
1.554312234475219e-14; allresiduals agreewithin5e-12. Selectedindex0 remains:
no acceptedconventionalmode. Same-signcandidate lambda1.0023978562229794,
relative residual0.006052032778491781 vs32-vector0.0274370929754763. Neither
Ritzvalue aboveone nor reducedresidual alone provespairing/Tc or a qualified
nonlinearseed. Currentseedgate requiresacceptedmode,lambda>1,residual<=1e-9.
16newvectors emitted. Fullnonlinearresidual andphysicalresponse remainopen.

Enrichment009 stagesfirst1:16384 forold48 ->64, unchangedphysicaloperatorcontext,
newbatchcontext boundto48-basis/nextvectors. This islastregisteredbasisdimension;
do not blindlyextendpast64. Informationgain:measurewhether existingsequence
converges sufficiently andseparate basislimitations fromnumericalportability.
Forecastanother13–15native minutes forcompleteapplication, belowremaining4h
pilotbudget; same600s/3GiB/quiet120 persegment,250–300s estimate notbound. If64
isstillunqualified, evaluate targetedrestart/solverstrategy fromactualresiduals;
do not relaxacceptance.170offline tests/184Pythoncompilation/moment gates last
PASS; no codechanged. PublicCI46062093823 onf2ef0e0PASS. No owner beforelaunch.


## 64-vector application: segment 009 accepted

Enrichment009 terminal PASS: rows1:16384,187.481531333644s,
individual peak926547968B/group928235520B. Checkpoint certification,
postrun input hashes, public/consumed manifest equality, and all16 linked
archive hashes PASS; no historical custom-object path. Guarded campaign total
5093.476829959861s; prior189.29min separate. Session94217 terminal exit0.

Enrichment010 prospectively stages rows16385:32768, same old48-vector basis,
physical context and16 nextvectors, predecessor009;600s/3GiB/quiet120.
This continues the registered64-vector test. Full application, uncached sums,
Ritz analysis, nonlinear gap, and response remain incomplete. No code changed;
last offline suite170PASS,184 Python sources compilePASS, moment/diff gatesPASS.
Public CI46063009995 on ef5da82 PASS.


## 64-vector application: segment010 accepted

Enrichment010 terminalPASS rows16385:32768, 186.809316916391s,
individual peak932020224B/group905003008B. Checkpoint, allpostruninputs,
public/consumedmanifest and16linkedarchives verified; no historicalcustompath.
Guardedtotal5280.286146876252s, oldcampaignseparate. Session98922 terminalexit0.
Enrichment011 stagedrows32769:49152, sameold48basis/16vectors/context,
predecessor010;600s/3GiB/quiet120. No codechanged;170offline tests and184Python
compilations/moment gates lastPASS; diffcheckPASS. PublicCI46063664923 on12ddb84
PASS. No convergedgap or acceptedresponse; full64application stillincomplete.


## 64-vector application: segment011 accepted

Enrichment011 terminalPASS rows32769:49152,184.231873833109s,
individualpeak972128256B/group974356480B. Checkpoint, allpostruninputs,
public/consumedmanifest and16linkedarchives verified; no historicalcustompath.
Guardedtotal5464.518020709361s; oldcampaignseparate. Session96883 terminalexit0.
Enrichment012 stages finalrows49153:66867, sameold48basis/16vectors/context,
predecessor011;600s/3GiB/quiet120. Finalsegment mustalsoPASS uncachedsums
before64-vectorRitz. No codechanged;170offline tests/184Pythoncompilations
andmoment gates lastPASS;diffcheckPASS. PublicCI46064294726 onf81d04aPASS.
Independent64readback, convergedgap andresponse remainincomplete.


## Complete64-vector application: qualified numerics, unqualified seed

Enrichment012 terminalPASS214.948329874780s, individualpeak1044267008B,
group1044217856B. Session1771 terminalexit0. Finalimages complete through66867;
checkpoint bitwise roundtrip, allpostruninputs, public/consumedmanifest and
16linkedarchive hashes PASS; no historicalcustomobjectpath. Six uncachedcomplete
sums forfirstnewvector PASS: maxdifference2.168404344971009e-19 versus
frozenbound2.0621580946485195e-13. This samples onecolumn, not exhaustive16-column
independent recomputation. Guardednewtotal5679.466350584141s (94.66min), including
compilefailure; old189.29min separate. No native owner remains afterterminalrun.

Independent enlarged_basis003_result.json PASS:64columns, Gramerror
2.8754776337791554e-14, projectedmatrixerror1.554312234475219e-14; allreal-mode
full-image residuals match native within5e-12. No acceptedmode(selectedindex0).
Same-sign Fermi-average candidate lambda1.0018556167488124, relative residual
0.0014976918724182479, nativechannel-1. Previous48 residual0.006052032778491781:
about4.04x improvement, still1.50million times above1e-9 seedthreshold. Largest
positive eigenmode2.9780512463512 has opposite-side averages; it cannot substitute
for conventional pairing. A lambda aboveone does not prove a converged gap/Tc.

Decision: stop un-restarted basis growth at registered64cap. Broad16-column
block extension has not qualified a nonlinear seed. Inference from traced
ritz_checkpoint: it grows the whole block by projected images of its last16
columns; only four blocks have been explored and no target-preserving restart
occurs. This is a plausible convergence limitation, not a proven physics defect
or portability error. Next work is an offline, source-traced evaluation of a
same-operator targeted/thick restart retaining the near-one mode and relevant
nonsymmetric partner subspace, with transformation/image consistency tests and
fresh residual measurement required before acceptance. Do not increase64cap,
relax branch/residual gates, import historical images, or launch unregistered
native work. Record cost/value forecast and stop criterion before next pilot.

No code changed. Last required offline gate:170testsPASS,184maintainedPython
sources compilePASS, moment refinementPASS. Current git diffcheckPASS. Latest
publicCI46064934226 on184ec16PASS. Full nonlinear gap, conditioning/observable
error transport,2K/4K contexts, current/state mapping,1% response qualification,
and public accepted-result reproduction remain incomplete. Goal staysactive.


## Target-preserving16-vector restart qualified offline; pilot registered

Previous64-vector block sequence failed the unchanged nonlinear seed gate.
Traced cause of the algorithmic limitation: tc_subspace.ritz_checkpoint appends
images of the last16 directions until64, with no target-preserving restart.
In simple terms, all slots were filled before the near-one mode became accurate.
This is a measured insufficiency of this trial sequence, not a demonstrated
wrong physical operator. New portable_basis_restart.py retains16 dominant
DGEEV real/whole-conjugate-pair directions using twice-reorthogonalized coefficient
vectors and applies identical coefficients to Q and measuredAQ. This preserves
operator linearity and the near-one target while freeing48slots. Original native
operator/driver, physicalcontext and all acceptance gates remain frozen.

Chosen over increasing64cap or importing oldimages: it reuses current verified
operator work, has explicit target/action preservation tests, and bounds storage.
It is a hypothesis for improved convergence, not a proven optimal solver or a
speedup claim. Complexpair splitting, losttarget, illconditionedretention,
changedparentoutputs/context and noncontiguouspredecessors are rejected.

Actual portable-basis-restart-001 PASS: retainedindices
2,1,4,3,5,6,10,7,11,8,9,12,13,14,15,16; targetindex3 retained.
Coefficientdefect6.032088603092763e-17, smallestrelativeorthogonalizationnorm
0.6787353079128456. Combinedretained/trial Gramerror3.3306690738754696e-14.
Targetlambda1.0018556167488124; full-image residual0.0014976918724182474 versus
parent0.0014976918724182479. Serializedbasis roundtrip exact; allinputs verified
again after preparation. No kernel was applied and no gap seed qualified.
Offline preparation/analysis is excluded from native wallledger, not freecompute.

Prospective decision: authorize one complete16-column operator application after
restart (fourcontiguoussegments, retained16 ->32). Forecast13–15native minutes
basedon observedpreviouschunks; notbound. Each600s/3GiB,120continuous normal
pressure, oneheavyowner; same six uncachedcomplete sums before finalRitz. New
native total remains5679.466350584141s beforepilot, below4h ceiling. Information
gain: test whether preserving the target while freeing slots materially lowers
its full-image residual. Advancement to48 requires at least2x residual reduction,
same-mode normalized overlap>=0.99 and fullnative/independentreadback PASS; if
not, diagnose before spending anotherapplication. No automatic enlargementpast64
or relaxed branch/residual/response gates. Firstsegment portable-restart-sweep-001
rows1:16384 is staged and hashpinned; no owner beforelaunch.

Checks: focusedrestart suite5PASS; full unittest discovery175PASS in11.995s;
187maintainedPython sources compilePASS; moment_refinement.py replayPASS;
gitdiffcheckPASS. Native contraction unchanged; no separatetypecheck configured.
Public priorCI46065870446 on a919cf2 PASS. Fullgap/response goal remainsactive.


## Restart target tracking prepared

restart_mode_analysis.py verifies certifiednative/independent32-column results,
bitwise preserved Q/AQ prefixes, and normalizedcoefficients-overlap with the
original target. It records the registered2x reduction/0.99overlap spending gate,
including exactzero-residual handling; never qualifies a gap seed. Tests cover
modeorientation, addedorthogonaldirections, invalidoverlaps, and continuation
boundaries. Fullsuite178PASS in10.878s;189maintainedPython sources compilePASS;
moment_refinement.py replay anddiffcheckPASS. No pinnedpilot source modified.
PublicCI46066437675 on8c0d871PASS. Firstpilot owner99213/session50272 remains
waiting/running; do not launch a duplicate. Native walltotalunchanged5679.466351s.


## First restarted application segment accepted

portable-restart-sweep-001 terminalPASS rows1:16384,186.684210833628s,
individualpeak972161024B/group974323712B. Checkpointcertification, allpostrun
inputs, public/consumedmanifest and16linkedarchives PASS; no historicalcustompath.
Oldowner99213/session50272 terminalexit0. Guardednewtotal5866.150561417769s;
old189.29min separate. No fullapplication/Ritz result or accelerationclaim yet.
Secondsegment portable-restart-sweep-002 prospectively stages16385:32768 with
samecertifiedrestart16/next16/context and predecessor001;600s/3GiB/quiet120.
No codechanged since178testsPASS/189Pythoncompilation/moment gatesPASS; current
diffcheckPASS. PublicCI46066622090 on6de6b7dPASS. Gap/response remainincomplete.


## Restart sweep002 accepted; thirdsegment staged

Rows16385:32768 terminalPASS 191.393139750231s; individualpeak
972013568B/group973750272B. Checkpoint, allpostruninputs, public/consumedmanifest
and16linkedarchives PASS; no historicalcustompath. Session10470/owner7967
terminalexit0. Guardednewtotal6057.543701168000s; historical189.29min separate.
Restart sweep003 stagedrows32769:49152, samecertifiedrestart/16trials/context,
predecessor002;600s/3GiB/quiet120. Fullapplication/Ritz stillincomplete.
No codechanged;178tests/189Pythoncompilations/moment gates lastPASS; current
diffcheckPASS. PublicCI46067037206 onfe17252PASS. No acceptedgap/response.


## Restart sweep003 accepted; finalsegment staged

Rows32769:49152 terminalPASS 233.957289166749s; individualpeak
926924800B/group928514048B. Checkpoint, allpostruninputs, public/consumedmanifest
and16linkedarchives PASS; no historicalcustompath. Session25812/owner22235
terminalexit0. Guardednewtotal6291.500990334748s; historical189.29min separate.
LastobservednativeCPU97.9%, pressure1; slower thanprecedingsegments butbelow
registeredcap; this is measuredruntime variation, not a diagnosedstall.
Restart sweep004 stages finalrows49153:66867, samecertifiedrestart/trials/context,
predecessor003;600s/3GiB/quiet120. Finaluncachedchecks and32-vectorRitz then
independentreadback/targetoverlap required. No codechanged;178tests/189Python
compilations/moment gates lastPASS; diffcheckPASS. PublicCI46067655603 on6572158
PASS. GitHubrepository visibilityPUBLIC freshlyverified. Goal remainsincomplete.


## Restart pilot improves the tracked mode; 48-vector extension admitted

Final restart-sweep004 terminal PASS: 264.137123583816 s, individual peak
997933056 B, group peak998391808 B. Session82950/owner37168 terminal exit0.
Complete new16-column application, checkpoint roundtrip, postrun input hashes,
public/consumed manifest and16linked archives PASS. Six uncached complete sums
for first trial PASS: maxdifference3.2526065174565133e-19 versus frozen bound
2.0279043698928268e-13. These samples do not independently recompute all columns.
Guarded new total6555.638113918564 s (109.26 min); prior189.29 min separate.

Independent restarted_basis001_result PASS:32 columns, Gram error
3.3306690738754696e-14, projection error3.108624468950438e-14, all real-mode
full-image residuals agree within5e-12. Native selectedindex3, conventional
channel1, lambda1.0018549012182356, residual0.00025012316440494034. Mode tracking
verifies bitwise retained Q/AQ prefix and overlap0.9999987330584513 with original
target. Residual reduction5.987817545733344 passes registered2x/0.99 criteria.
This is convergence progress, not a runtime speedup, qualified seed or pairing
prediction. Residual remains250123 times above1e-9; nonlinear/full-response gates
are unchanged. No claim about a general restart advantage from this one sequence.

Decision: use the registered admission to extend32 ->48 with another complete
16-column application. Same source/operator/temperature, no historical images.
Forecast15–18 native minutes based on the measured14.60-minute restart application,
not a bound; each segment600s/3GiB/quiet120, one heavy owner. This fits remaining
4h pilot headroom. Target is residual reduction by another>=2x with same-mode
overlap>=0.99, lambda>1, full-native/independent readback PASS; diagnose before
further expansion if this fails. No increase beyond64 or relaxed acceptance.
Enrichment013 stages firstrows1:16384 from certified restart-sweep004; no owner
before launch. README latest summary updated because its Z-pending statement
was stale; historical results remain labeled separately.

No code changed this turn. Last checks178testsPASS,189maintained Python sources
compilePASS, moment replayPASS; current diffcheckPASS. PublicCI46068381656 on
64945adPASS. 2K/4K, nonlinear gap, conditioning, response mapping/functional,
1% uncertainty and accepted-result reproduction remain incomplete. Goal active.


## Enrichment013 accepted; continuity analysis extended to32 ->48

Rows1:16384 terminal PASS235.2346882498823 s; individualpeak957743104 B,
group959397888 B. Session23712/owner45522 terminal exit0. Checkpoint, allpostrun
inputs, public/consumedmanifest and16linkedarchives verified; no historicalcustom
object path. Guardednewtotal6790.8728021684465 s (113.18 min), prior189.29 min
separate. Enrichment014 prospectively stages16385:32768 from the same certified
restart-sweep004 basis and16trialvectors, predecessor013;600s/3GiB/quiet120.
The complete48-vector application and convergence outcome remain incomplete.

The earlier mode tracker was specific to offline restart16 ->32. New
basis_mode_continuity.py checks certified complete extensions and independent
readbacks, compares actual retained Q/AQ bytes at their different binary offsets,
and measures overlap with the previous selected conventional mode. This is
necessary to distinguish improvement of the same mode from a branch change.
Its spending decision keeps registered2x residual reduction/0.99 overlap,
same-sign averages,lambda>1 and64cap; it never accepts a gap seed/response.
Byte-comparison tests reject changed AQ data, signedzero bytes and truncated
persisted files. The already completed restart's actual Q/AQ prefixes also
passed literal-byte comparison. Native operator/checkpoint/physicalinputs unchanged.

Focused continuity tests2PASS; full unittest discovery180PASS in13.751s;
191maintainedPython sources compilePASS; moment_refinement.py replayPASS;
diffcheckPASS. Previous publicCI46069297369 on97608a6PASS. No new native owner
beforelaunch; do not duplicate the staged014 launch. Scientific goal remainsactive.


## Enrichment014 accepted; third48-vector segment staged

Rows16385:32768 terminal PASS 206.297643041704s; individualpeak
1011105792B/group960479232B. Checkpoint, allpostruninputs, public/consumedmanifest
and16linkedarchives PASS; no historicalcustompath. Owner55922/session10351
terminal exit0. Guardednewtotal6997.170445210150s; prior189.29min separate.
Enrichment015 stagedrows32769:49152, sameold32basis/16trials/physicalcontext,
predecessor014;600s/3GiB/quiet120. Fullapplication/Ritz outcome stillpending.
No codechanged;180tests/191Pythoncompilations/moment gates lastPASS; diffcheckPASS.
PublicCI46070080362 on37fca5dPASS. Scientific goal remainsincomplete.

Read-only next-stage trace: source-only full_link.mk builds nonlinear_map_probe
with FULL_MAP/VERIFY_SEED. Geometry and Z are read from the map-control point,
but gap_seed_io reads a separate seed-control directory and checks its declared
point/context/beta/counts/positiveFermibranch. A future explicit hash-pinned
geometry/Z bundle may therefore reuse the existing driver; a new driver is not
yet shown necessary. This is a traced staging route, not a qualified runtime or
permission to combine unrelated contexts. Fresh seed and cost protocol required.


## Enrichment015 accepted; final48-vector segment staged

Rows32769:49152 terminal PASS 199.148685083259s; individualpeak
1037271040B/group987299840B. Checkpoint, allpostruninputs, public/consumedmanifest
and16linkedarchives PASS; no historicalcustompath. Owner62873/session53972
terminal exit0. Guardednewtotal7196.319130293409s; historical189.29min separate.
Enrichment016 stagedfinalrows49153:66867, sameold32basis/16trials/operatorcontext,
predecessor015;600s/3GiB/quiet120. Finaluncachedsums,48-vectorRitz and independent
residual/byteprefix/overlap checks remain required. No codechanged;180tests/191
Pythoncompilations/moment gates lastPASS; diffcheckPASS. PublicCI46070712792 on
574560aPASS. Nonlinear seed and reliable response goal remainincomplete.

Reduced-solver dependency trace: reduced_nonlinear_driver imports kinds,constants
and reduced_nonlinear_core; core uses BLAS/LAPACK and iso_fortran_env. It need not
link historical custom operatorobjects. A small source-only recipe is sufficient
in principle; no new candidate runtime or qualification claimed from this trace.


## Restarted48 basis independently checked; final64 extension admitted

Enrichment016 terminal PASS229.18927708314732 s; individualpeak1162248192 B,
group1025032192 B. Owner68810/session23329 terminal exit0. Full16-column images,
checkpoint roundtrip, allpostrun inputs, public/consumed manifest and16linked
archives verified; no historicalcustompath. Six uncached complete sums forfirst
newvector PASS: maxdifference4.336808689942018e-19 vs frozenbound
2.0873249350551435e-13. These are sampled sums, not exhaustiveallcolumn checks.
Guardednewtotal7425.5084073765565 s (123.76 min); historical189.29 min separate.

Independent restarted_basis002_result PASS:48columns, Gramerror
3.3306690738754696e-14, projectionerror3.108624468950438e-14; allreal-mode
full-image residuals agree within5e-12. Conventional mode nowindex4 (previous3),
lambda1.001858557337044, residual3.718707329026961e-5. New continuity analysis
verifies the literal retainedQ/AQ byteprefix and normalized modeoverlap
0.9999999591933788 with previous32 target. Reduction6.726078238332021 passes
registered2x/0.99 gate. BothsideFermi averages have same sign; nativechannel1.
This is progress for the same branch, not a runtime speedup or accepted gap.
Seedthreshold remains1e-9; residual is37187 times larger. No response accepted.

Decision: admit one final16-vector application48 ->64, unchangedoperator,
temperature/inputcontext and64cap. Forecast15–18 native minutes from measured
14.50-minute application; not bound. Eachsegment600s/3GiB/quiet120, oneheavyowner,
postrun hashes and finaluncached/native/independent checks. Fits4h pilotremaining
116.24min. Enrichment017 stages firstrows1:16384 from fullcertified016; no owner
beforelaunch. Measure same-mode overlap/residual again. At64, if seedstillfails,
stop dimensiongrowth and evaluate another target-preserving restart from actual
residual/cost evidence; no automaticcap/threshold/budget increase.

No codechanged thisturn. Last required checks180testsPASS,191maintainedPython
sources compilePASS, moment replayPASS; currentdiffcheckPASS. PublicCI46071361558
on2380a38PASS. Full nonlinear gap, conditioning/errortransport,2K/4K contexts,
response functional/mapping and1% uncertainty/reproduction remain incomplete.


## Enrichment017 accepted; second64-vector segment staged

Rows1:16384 terminal PASS 203.482738666236s; individualpeak
1028325376B/group978337792B. Checkpoint, allpostruninputs, public/consumedmanifest
and16linkedarchives PASS; no historicalcustompath. Owner76223/session85119
terminal exit0. Guardednewtotal7628.991146042793s; prior189.29min separate.
Enrichment018 stages16385:32768, sameold48basis/trials/operatorcontext,
predecessor017;600s/3GiB/quiet120. Full64application and seedqualification
stillpending. No codechanged;180tests/191Pythoncompilations/moment gates lastPASS;
diffcheckPASS. PublicCI46072190680 onbecd67dPASS. Scientific goal remainsactive.


## Enrichment018 accepted; third64-vector segment staged

Rows16385:32768 terminal PASS 203.009591458365s; individualpeak
1039892480B/group989937664B. Checkpoint, allpostruninputs, public/consumedmanifest
and16linkedarchives PASS; no historicalcustompath. Owner82420/session46090
terminal exit0. Guardednewtotal7832.000737501158s; historical189.29min separate.
Enrichment019 stages32769:49152, sameold48basis/trials/operatorcontext,
predecessor018;600s/3GiB/quiet120. Complete64application and fullmodechecks remain
pending. No codechanged;180tests/191Pythoncompilations/moment gates lastPASS;
diffcheckPASS. PublicCI46072804175 one528d88PASS. Scientific goal remainsactive.


## Enrichment019 accepted; final64-vector segment staged

Rows32769:49152 terminal PASS 202.417726166546s; individualpeak
1024245760B/group974274560B. Checkpoint, allpostruninputs, public/consumedmanifest
and16linkedarchives PASS; no historicalcustompath. Owner87599/session37931
terminal exit0. Guardednewtotal8034.418463667705s; prior189.29min separate.
Enrichment020 stagesfinalrows49153:66867, sameold48basis/trials/operatorcontext,
predecessor019;600s/3GiB/quiet120. Finaluncachedsums,64-vectorRitz and independent
readback/byteprefix/modeoverlap remain required. No codechanged;180tests/191Python
compilations/moment gates lastPASS; diffcheckPASS. PublicCI46073417214 onc85e8b6
PASS. Seedthreshold1e-9 unchanged; scientific goal remainsincomplete.


## Restarted64 basis checked; second target-preserving restart admitted

Enrichment020 terminal PASS231.75373504124582 s; individualpeak1170243584 B,
group1172455424 B. Owner92794/session43297 terminal exit0. Complete new16-column
images, checkpoint roundtrip, allpostrun inputs, public/consumedmanifest and
16linkedarchives verified; no historicalcustompath. Six uncached complete sums
for firstnewvector PASS: maxdifference2.168404344971009e-19 versus frozenbound
2.0276254586576184e-13. Not exhaustiveallcolumn independent recomputation.
Guardednewtotal8266.172198708951 s (137.77 min), prior189.29 min separate.

Independent restarted_basis003_result PASS:64columns, Gramerror
3.3306690738754696e-14, projectionerror3.108624468950438e-14; allreal full-image
Ritzresiduals agree within5e-12. Conventional target nowindex3,lambda
1.0018609491784478, relative residual4.492048440300454e-6. Modecontinuity PASS,
retained Q/AQ bytes exact, overlap0.9999999990977875 and reduction
8.278422146263035. admit_next_extension=false correctly enforces64cap. Residual
still4492 times above1e-9; no nonlinear seed or reliable response accepted.

Decision: keep64cap and qualify another16-vector target-preserving restart from
these measuredimages. Convergence factors5.99/6.73/8.28 and stablemodeoverlaps
support another bounded pilot; they do not guarantee future convergence. No
cheaper projected-only calculation can establish the full-image seed residual.
Another complete application afterrestart forecasts15–18native minutes from
measured14.01-minute application; notbound, below4h remaining102.23min. Four
contiguoussegments,600s/3GiB/quiet120 each, oneheavyowner. Continue beyond new32
only if residual reduces>=2x, modeoverlap>=0.99, same-sign averages,lambda>1 and
fullnative/independent checks PASS. No automaticbudget/cap/threshold increase.

Offline portable-basis-restart-002 PASS: retain16 complete Ritzdirections
2,1,3,4,6,5,7,8,12,13,11,15,16,10,14,9; target3 retained. Combinedbasis/trial
Gramerror1.7985612998927536e-14, coefficientdefect1.1102232752064792e-16,
smallestrelativeorthogonalizationnorm0.6385990130335141. Target full-image residual
preserved4.492048440299556e-6 vs4.492048440300454e-6; serialized roundtrip and
allpostprepinputs PASS. No new kernel application or gapqualification from this
transformation. Offline analysis/preparation excluded from native wallledger.
Firstsegment restart-sweep005 stagesrows1:16384; no owner beforelaunch.

No codechanged. Last required checks180testsPASS,191maintainedPython sources
compilePASS, moment replayPASS; currentdiffcheckPASS. PublicCI46074021667 on
dc2fb77PASS. Nonlinear gap, conditioning,2K/4K, responsefunctional/mapping and
1% error/reproduction remain incomplete. Goal active; no physicalclaim.


## Second restart application: first segment accepted

Restart-sweep005 rows1:16384 terminal PASS, wall204.3473396669142s,
individual peak1025048576B, sampled group peak975060992B. Checkpoint recertified,
all pinned inputs checked; result published. No native owner remains from005.
New guarded total8470.519538375866s (141.18min); prior189.29min separate.
A three-second macOS sample recorded249 main-thread observations:219 in tile
construction and30 in DGEMV. Recursive cached-kernel frames are not summed.
This short window suggests investigating kernel construction; it does not prove
whole-run fractions or speedup. Profiler overhead unmeasured; any perturbation
is included in native wall time. Qualified sources remain unchanged.

Restart-sweep006 stages rows16385:32768 from005, same second-restart basis and
physical operator. Guard600s/3GiB,120 continuous normal-pressure seconds before
launch. Complete application and independent mode checks remain pending.
No code changed. Prior180 tests,191 Python source compilations and moment gate
passed; diff check passed for this evidence update. Scientific goal incomplete.


Continuation verification: unittest discovery180 PASS (11.027s), compile all191
maintained Python sources PASS, moment_refinement.py PASS, git diff --check PASS.
Restart-sweep006 guarded owner12279/session24250 confirmed live, waiting for the
continuous120-second normal-pressure gate. No duplicate heavy owner launched.


## Second restart application: second segment accepted

Restart-sweep006 rows16385:32768 terminal PASS, wall201.74480979144573s,
individual peak1016283136B, sampled group
peak966213632B. Public/consumed manifest equality,
checkpoint certification and all pinned postrun inputs PASS. Owner12279 and
session24250 terminal exit0. New guarded total8672.264348167311s (144.54min);
historical189.29min separate. Full32-column mode result remains pending.
Restart-sweep007 stages rows32769:49152, same basis/operator, predecessor006;
600s/3GiB/quiet120, one heavy owner. No code or thresholds changed; prior
180 tests/191 Python compilations/moment replay PASS. Scientific goal incomplete.


## Variable-gap independent algebra control

Traced linear_response.stiffness -> anisotropic_moment_analysis and the separate
uniform_gap_reference: only the latter eliminates curvature and assumes a constant
gap. No production defect inferred. For smooth periodic real Delta(k), integration
by parts adds -v*xi*Delta*partial_k(Delta) to the velocity numerator. A new small
anisotropic_velocity_reference retains this term without changing pinned sources.
Periodic two-harmonic band/variable-gap tests at beta2/8/40 agree with curvature
within2e-13; omitting the gradient fails by>1e-5 in this fixture. Constant-gap,
global-sign, zero-energy thermal limit and invalid-input tests PASS. This is
frozen-gap scalar algebra, not a derived electromagnetic vertex or material result.
See research/ANISOTROPIC_VELOCITY_REFERENCE.md for derivation and domain.

Checks: targeted4 tests PASS; full unittest discovery184 PASS (12.450s); all193
maintained Python sources compile PASS; moment_refinement.py PASS; diffcheckPASS.
No separate typecheck configured. Review: production behavior unchanged, no
persisted schema changed, no new network/security surface; derivative/measure
qualification still required before material use. Restart007 owner21220/session
86523 remains the sole guarded campaign run; no duplicate launched.


## Second restart application: third segment accepted

Restart-sweep007 rows32769:49152 terminal PASS, wall203.74481529183686s; individual
peak1028669440B, sampled group978714624B.
Public/consumed manifests match; checkpoint and pinned postrun inputs certified.
Owner21220/session86523 terminal exit0. New guarded total8876.009163459148s
(147.93min); historical189.29min separate. Final segment008 stages rows
49153:66867 with same basis/operator, predecessor007,600s/3GiB/quiet120.
Its complete sums/Ritz checks and independent full-image/mode analysis remain
required before further spending. No code/threshold changes.184tests/193Python
compilations/moment replay lastPASS; diffcheckPASS. CI46076819164 on c434224
PASS. No gap or response accepted; scientific goal remains active.


## Second restart complete32 basis checked;48-vector extension admitted

Restart008 terminal PASS229.42983570834622s; individualpeak1169539072B,
sampledgroup1032306688B. Owner31020/session80770 terminal exit0. All postrun
inputs and public/consumed manifest checked. Six complete uncached sums for the
first new vector PASS: maxdifference8.673617379884035e-19 versus frozenbound
2.095867740888329e-13; not exhaustive independent all-column recomputation.
New guarded total9105.438999167494s (151.76min), historical189.29min separate.
Independent restarted_basis004 PASS:32columns, Gram1.7985612998927536e-14,
projection1.509903313490213e-14; all real full-image residual checks PASS.
Tracked mode4 lambda1.0018604172219503, residual9.348706507466526e-7.
restart_mode002 PASS: overlap0.999999999988997, reduction4.804994612582921,
same-sign averages and lambda>1; advance_to48=true. Seed gate1e-9 still fails
by935x. No converged nonlinear gap or response accepted.

Decision: apply next16 vectors to reach48 using four sequential contiguous
segments021–024, each600s/3GiB/quiet120, one heavy owner. Forecast14–16native
minutes from the latest13.99min application, not a bound; about88.24min remains
in the4h pilot. Full native/independent and mode checks required before further
expansion. No cheaper projected-only residual can answer full-image convergence.
A transient controller will use the unchanged stage/guard/certify functions,
halt on any failure, and publish each verified checkpoint before advancing.
No automatic retry, threshold change or budget increase.021 staged prospectively.
No maintained code changed;184tests/193compilations/moment replay lastPASS,
diffcheckPASS. PublicCI46077210123 on4c72e18 PASS. Scientific goal active.


## Source-only reduced nonlinear build recipe

Traced reduced_nonlinear_driver -> kinds/constants and reduced_nonlinear_core ->
iso_fortran_env/BLAS/LAPACK. The existing nonlinear_map_probe.mk target does not
link retained custom objects for this solve, but its top-level native Makefile
include still couples the recipe to the historical checkout. Added standalone
portable_gap/reduced_nonlinear.mk using configured public QE modules and public
BLAS/LAPACK. No scientific source, persisted schema or seed gate changed.
The file-bound nonsymmetric solve regression now builds through this actual
recipe and still rejects truncated basis data and changed saved context.

Targeted driver test PASS1.369s; full suite184 PASS13.617s; all193 maintained
Python sources compile PASS; moment replay PASS; diffcheckPASS. Public QE
configuration dry-run PASS with only two custom source compilations and no
historical custom paths. Actual public-config binary build/runtime pending;
fixture modules do not establish material qualification. Reviewed dependency
order and unchanged positive-branch/1e-9 seed gates. This small recipe removes
the build coupling without modifying or duplicating the numerical solver.
Controller64977 remains active; no additional heavy job launched.


## Bounded48-vector controller checkpoint021

Rows1:16384 terminal PASS, wall212.2156986668706s, individualpeak1030258688B, sampledgroup980303872B. Public/consumed manifest equality and original native certificate/postrun checks PASS. New guarded total9317.654697834365s; historical189.29min separate.
Next022 prospectively staged rows16385:32768,600s/3GiB/quiet120.
No maintained code/threshold changes. Scientific gap and response acceptance remain incomplete.


## External comparison protocol clarified

Rechecked primary SCDFT and uniform-pairing papers and the2026 Nb experimental
abstract/author manuscript. PHYSICAL_INTERPRETATION_GATE now distinguishes
intrinsic q->0 response from finite-q/dirty sample screening, records the
uniform-pairing reference's rescaled experimental comparison, and separates
absolute-temperature predictions from reduced-temperature diagnostics. No fitted
mass/Tc adjustment or physical acceptance granted. The published experimental
abstract matches the manuscript's29.1(10)nm value; final full-text conditions
remain unverified. Sources/sections/version limitations recorded in the gate.
Documentation only;184tests/193compilations/moment checks lastPASS. DiffcheckPASS.
Controller64977 is still the sole active campaign owner; no new native job.


## Bounded48-vector controller checkpoint022

Rows16385:32768 terminal PASS, wall214.91488233301789s, individualpeak1028046848B, sampledgroup978042880B. Public/consumed manifest equality and original native certificate/postrun checks PASS. New guarded total9532.569580167383s; historical189.29min separate.
Next023 prospectively staged rows32769:49152,600s/3GiB/quiet120.
No maintained code/threshold changes. Scientific gap and response acceptance remain incomplete.


## Bounded48-vector controller checkpoint023

Rows32769:49152 terminal PASS, wall215.32252954132855s, individualpeak1024671744B, sampledgroup974536704B. Public/consumed manifest equality and original native certificate/postrun checks PASS. New guarded total9747.892109708711s; historical189.29min separate.
Next024 prospectively staged rows49153:66867,600s/3GiB/quiet120.
No maintained code/threshold changes. Scientific gap and response acceptance remain incomplete.


CI audit:46078763560 failed during apt update on an external Microsoft package
repository HTTP403, before tests. Subsequent46079095826 on989a3ed completed
dependency installation, regressions and moment replay successfully. No
scientific source changes or trust relaxation were warranted. Checkpoint023
public result/parent inputs and024 prospective manifest independently rechecked.
Controller64977 continues into final024; full-image analysis still pending.


## Bounded48-vector controller checkpoint024

Rows49153:66867 terminal PASS, wall241.45573329227045s, individualpeak1170735104B, sampledgroup1033453568B. Public/consumed manifest equality and original native certificate/postrun checks PASS. New guarded total9989.347843000982s; historical189.29min separate.
Complete48 basis native checked; independent full-image and continuity checks remain pending. No further native run authorized by this controller.
No maintained code/threshold changes. Scientific gap and response acceptance remain incomplete.


## Second restart48 basis independently checked; bounded64 admitted

Controller64977 terminal exit0; final024 PASS241.45573329227045s, individual
peak1170735104B/group1033453568B. Total new guarded9989.347843000982s
(166.49min); historical189.29min separate. Full certificate and six uncached
complete sums PASS: maxdifference8.673617379884035e-19, frozenbound
2.047307803158037e-13; not exhaustive all-column independent recomputation.
restarted_basis005 independent PASS:48columns, Gram2.842170943040401e-14,
projection1.509903313490213e-14; all real full-image residuals checked.
Mode4 lambda1.0018603159017054, residual1.7049743340280324e-7.
basis_continuity003 PASS: retained Q/AQ bytes exact, overlap
0.9999999999994617, residual reduction5.483194861578966, same-sign averages;
admit_next_extension=true. Scientific seed1e-9 still fails170x. No nonlinear
gap or physical response accepted. Offline analysis time excluded from native
wall total, not claimed free.

Decision: next16vectors to reach64 in025–028, four contiguous segments,
600s/3GiB/quiet120 each, one owner. Forecast15–17 native min from latest
14.73min application, not bound;73.51min remains in4hpilot. Worst-case four
guard ceilings40min fit that balance. Complete native/independent residual and
mode checks required before any restart/extra spending;64cap unchanged.
No cheaper projected-only calculation answers full-image convergence. Transient
controller uses unchanged stage/guard/certify; stops on any failure, publishes
each checkpoint, no automaticretry or continuation beyond028.025 staged.
No maintained code changed;184tests/193compilations/moment lastPASS; diffcheck
PASS. PublicCI46079644918 oned31f78 PASS. Scientific goal active.


## Public-configuration reduced solver build prospectively staged

portable-reduced-build-001 pins its standalone Makefile, unchanged solver
sources, public QE source-build certificate/source manifest, kinds/constants
modules and sources, configured BLAS/LAPACK archives, compiler/frontend and
guard. Public/consumed manifest identical. Build-only120s/3GiB/quiet120, estimate
1–5s from1.369s file-bound fixture, not bound. No historical custom objects.
Launch only after controller39727 is terminal and no competing native owner.
This avoids future build coupling but cannot establish material convergence;
runtime still requires1e-9 mode/branch/context gates. No launcher started.
No maintained code changes. Last184tests/193Python compilations/moment PASS;
diffcheckPASS. New build cost will be added to guarded ledger on execution.


## Bounded64-vector controller checkpoint025

Rows1:16384 terminal PASS, wall215.1442197500728s, individualpeak1023655936B, sampledgroup973586432B. Public/consumed manifest equality and original native certificate/postrun checks PASS. New guarded total10204.492062751055s; historical189.29min separate.
Next026 prospectively staged rows16385:32768,600s/3GiB/quiet120.
No maintained code/threshold changes. Scientific gap and response acceptance remain incomplete.


## Bounded64-vector controller checkpoint026

Rows16385:32768 terminal PASS, wall219.73603058373556s, individualpeak1037516800B, sampledgroup987529216B. Public/consumed manifest equality and original native certificate/postrun checks PASS. New guarded total10424.22809333479s; historical189.29min separate.
Next027 prospectively staged rows32769:49152,600s/3GiB/quiet120.
No maintained code/threshold changes. Scientific gap and response acceptance remain incomplete.


## Agent resource accounting snapshot

At2026-11-27 23:17:24UTC, the active-goal meter reports1436909 cumulative
tokens and24214 elapsed seconds. Published campaign_agent_usage001.json records
the raw metric and limitations: not billable-token/dollar cost, not laptop CPU
time/energy, and not a completed-result cost. Native guarded wall and historical
work remain separate. Model price/energy and token cache/input/output breakdown
unknown. This snapshot makes development resources visible alongside compute;
no claim of low total cost follows. Documentation/evidence only; diffcheckPASS.
Controller39727 remains live; no duplicate native owner or changed thresholds.


## Bounded64-vector controller checkpoint027

Rows32769:49152 terminal PASS, wall219.26768016675487s, individualpeak1008304128B, sampledgroup958267392B. Public/consumed manifest equality and original native certificate/postrun checks PASS. New guarded total10643.495773501545s; historical189.29min separate.
Next028 prospectively staged rows49153:66867,600s/3GiB/quiet120.
No maintained code/threshold changes. Scientific gap and response acceptance remain incomplete.


## Bounded64-vector controller checkpoint028

Rows49153:66867 terminal PASS, wall236.81905095791444s, individualpeak1181630464B, sampledgroup1181319168B. Public/consumed manifest equality and original native certificate/postrun checks PASS. New guarded total10880.31482445946s; historical189.29min separate.
Complete64 basis native checked; independent full-image and continuity checks remain pending. No further native run authorized by this controller.
No maintained code/threshold changes. Scientific gap and response acceptance remain incomplete.


## Independent second-restart 64-vector checkpoint

028 terminal PASS, guarded wall236.81905095791444s; new guarded total
10880.31482445946s (181.34min), historical189.29min separate.
restarted_basis006 PASS independently checks all64 Q/AQ projections and real
Ritz residuals: Gram2.842170943040401e-14, projection1.509903313490213e-14.
Selected mode4 lambda1.001860326842337, residual3.295623755550423e-8.
basis_continuity004 PASS; retained Q/AQ prefix bytes exact, tracked same mode,
same-sign averages. Residual still32.96x above1e-9 seed threshold.
64-vector cap reached: no direct dimension extension admitted. No nonlinear
gap or physical response accepted. Next decision is bounded offline retention
versus another method, with remaining58.66min in original4h native pilot.
No maintained code changed. Native oracle is six complete uncached sums for
the first new vector, not exhaustive independent checking of all64 images.
184tests/193Python compilations/moment lastPASS; new analysis/continuity commands
exit0. Scientific goal remains active.


## Third retained restart accepted; bounded next application decision

portable-basis-restart-003 PASS retains16 complete Ritz directions from028;
selected mode4 preserved by identical Q/AQ transformations and serialized
roundtrip. Combined retained/trial Gram1.554312234475219e-14; all pinned inputs
revalidated. Offline transform is not a new kernel application or gap seed.
Next: one32-column application in restart-sweep009–012, four contiguous
600s/3GiB/quiet120 segments, unchanged operator and guard. Forecast14–16native
minutes based on latest14.90min; not bound. Worst-case40min plus staged
reduced-build120s fits remaining58.66min initial native pilot. Stop on failure;
no automatic retry or next extension. Independent residual/mode analysis required
before further spending. Previous same-mode residual reductions4.80,5.48,5.17
and unchanged overlap justify this next measurement; projected-only arithmetic
cannot establish new full-image convergence. Acceptance remains1e-9 linear seed
and separate full nonlinear/conditioning/response gates.
Source-only reduced-build001 may now run: prior controller terminal; no native
owner observed. It removes historical build coupling, does not qualify a seed.
No scientific thresholds or maintained code changed.


## Public-configuration reduced solver build complete

portable-reduced-build-001 terminal PASS: source-only compile/link0.797260666731745s,
max individual RSS60637184B. All15 staged inputs unchanged; public and consumed
manifest identical; binary/object hashes recorded. No historical custom object
dependency. Build-only acceptance: material runtime remains gated on qualified
mode and full nonlinear residual. New guarded total10881.112085126192s.
Restart009 manifest staged; four-segment application remains within pilot cap.
No maintained code changes; diffcheckPASS.


## Third-restart bounded application segment009

Rows1:16384 terminal PASS, guarded wall204.5595442499034s;
new guarded total11085.671629376095s. Original native certification, all postrun pinned
inputs and public/consumed manifest equality PASS. Full-image result complete:
False. Independent residual/mode check still required
after012. No automatic continuation beyond012; no gap/response acceptance.
Unchanged sources/thresholds; last184tests/193compilations/moment PASS.


## Third-restart bounded application segment010

Rows16385:32768 terminal PASS, guarded wall206.3420503749512s;
new guarded total11292.013679751046s. Original native certification, all postrun pinned
inputs and public/consumed manifest equality PASS. Full-image result complete:
False. Independent residual/mode check still required
after012. No automatic continuation beyond012; no gap/response acceptance.
Unchanged sources/thresholds; last184tests/193compilations/moment PASS.


## Third-restart bounded application segment011

Rows32769:49152 terminal PASS, guarded wall203.0824100417085s;
new guarded total11495.096089792754s. Original native certification, all postrun pinned
inputs and public/consumed manifest equality PASS. Full-image result complete:
False. Independent residual/mode check still required
after012. No automatic continuation beyond012; no gap/response acceptance.
Unchanged sources/thresholds; last184tests/193compilations/moment PASS.


## Third-restart bounded application segment012

Rows49153:66867 terminal PASS, guarded wall228.40278262505308s;
new guarded total11723.498872417807s. Original native certification, all postrun pinned
inputs and public/consumed manifest equality PASS. Full-image result complete:
True. Independent residual/mode check still required
after012. No automatic continuation beyond012; no gap/response acceptance.
Unchanged sources/thresholds; last184tests/193compilations/moment PASS.


## Third-restart32-vector independent checkpoint

restart-sweep012 terminal PASS; all four segments total842.3867872916162s.
New guarded total11723.498872417807s (195.39min), historical189.29min separate.
restarted_basis007 PASS: Gram1.554312234475219e-14, projection5.684341886080802e-14;
all real full-image Ritz residuals independently recomputed. restart_mode003
PASS: selected/tracked3 lambda1.0018603310720402, residual6.9139582830067785e-9,
overlap0.9999999999999997, same-sign Fermi averages, reduction4.766623720604928.
Seed still fails1e-9 by6.91x. No nonlinear gap/response acceptance.
Decision: next16vectors to48 via029–032, four600s/3GiB/quiet120 segments.
Forecast14–16native min from latest14.04min, not bound; remaining44.61min
in4hpilot. Worst-case40min fits. No automatic extension/retry beyond032.
Full native/oracle and independent continuity/residual checks required next.
No cheaper projected-only arithmetic measures these new full images.

Added scalar Q0-gap continuation controls; targeted3tests PASS. Initial finite-Q
step/roundoff failures and the60-digit exponential oracle are documented in
Q0_GAP_CONTINUATION_GATE.md. Conditional scalar result, not native material or
physical-vertex acceptance. Final gate:187offline tests PASS11.842s,194maintained
Python source compilations PASS, moment_refinement.py exit0, diffcheckPASS.
No separate typecheck configured. No maintained production/native source changed.


## Third-restart48 bounded application segment029

Rows1:16384 terminal PASS, guarded wall214.10525579145178s;
new guarded total11937.60412820926s. Original native certification, all postrun pinned
inputs and public/consumed manifest equality PASS. Full-image result complete:
False. Independent residual/mode check still required
after032. No automatic continuation beyond032; no gap/response acceptance.
Unchanged sources/thresholds; last187tests/194compilations/moment PASS.


## Third-restart48 bounded application segment030

Rows16385:32768 terminal PASS, guarded wall203.19839712511748s;
new guarded total12140.802525334377s. Original native certification, all postrun pinned
inputs and public/consumed manifest equality PASS. Full-image result complete:
False. Independent residual/mode check still required
after032. No automatic continuation beyond032; no gap/response acceptance.
Unchanged sources/thresholds; last187tests/194compilations/moment PASS.


## Third-restart48 bounded application segment031

Rows32769:49152 terminal PASS, guarded wall210.14072208385915s;
new guarded total12350.943247418236s. Original native certification, all postrun pinned
inputs and public/consumed manifest equality PASS. Full-image result complete:
False. Independent residual/mode check still required
after032. No automatic continuation beyond032; no gap/response acceptance.
Unchanged sources/thresholds; last187tests/194compilations/moment PASS.


## Third-restart48 bounded application segment032

Rows49153:66867 terminal PASS, guarded wall214.71154533326626s;
new guarded total12565.654792751502s. Original native certification, all postrun pinned
inputs and public/consumed manifest equality PASS. Full-image result complete:
True. Independent residual/mode check still required
after032. No automatic continuation beyond032; no gap/response acceptance.
Unchanged sources/thresholds; last187tests/194compilations/moment PASS.


## Third-restart48-vector independent checkpoint and final64 decision

029–032 terminal PASS; new guarded total12565.654792751502s (209.43min),
historical189.29min separate. restarted_basis008 PASS: Gram2.3425705819590803e-14,
projection5.684341886080802e-14. basis_continuity005 PASS: exact Q/AQ prefix,
overlap1.0, same-sign averages; tracked/selected3 lambda1.0018603317743657,
independent residual1.0991127847466307e-9. Reduction6.2904902744813365.
Seed fails unchanged1e-9 target; no rounding into acceptance. No nonlinear gap
or physical response accepted.

Decision: one final16-vector extension to64 via033–036,420s per segment,3GiB,
quiet120, same operator. Latest segments203–215s; forecast14–16native min, not
bound. Four420s ceilings28min fit remaining30.57min initial4hpilot. Shorter
run ceilings change no scientific formula or acceptance threshold; timeout
remains a failed attempt.64cap unchanged; no automatic restart/extension/retry
after036. Independent full-image residual and continuity checks required next.
Projected-only arithmetic cannot measure these new images; current sixfold
reduction and exact continuity justify this bounded test.

Additional offline evidence: fresh_response_assignment001 shows exact energies,
weights and indices between the existing public-source full48 selector export
and fresh Q0 geometry. Its original manifests, receipt and eight output hashes
revalidated; staging/public protocol are compatible but not identical (public
protocol adds provenance). No gap transfer or physical tiny-Q choice accepted.
fresh_normalization_sum_rule001 measures band6 weight0.9843, with raw signed
DOS deficit already present before positive-support assignment. Nominal13
electrons is not a matched occupation replay; no response error bound or
rescaling follows. See NORMALIZATION_SUM_RULE_GATE.md. Resource snapshot002
records1655371 goal-meter tokens/27330elapsed seconds at00:09:26UTC; separate
from native cost, not dollars/energy or completed-result cost.
No maintained production/native source changed. Last187tests/194Python
compilations/moment PASS; new offline analyses exit0, diffcheckPASS.


## Third-restart64 bounded application segment033

Rows1:16384 terminal PASS, guarded wall206.47631120868027s;
new guarded total12772.131103960182s. Original native certification, all postrun pinned
inputs and public/consumed manifest equality PASS. Full-image result complete:
False. Independent residual/mode check still required
after036. No automatic continuation beyond036; no gap/response acceptance.
Unchanged sources/thresholds; last187tests/194compilations/moment PASS.


## Third-restart64 segment034 host-pressure stop

Terminal FAIL: host memory pressure not normal; guard sent SIGTERM, exit-15.
Actual wall198.00121666677296s is charged, new guarded total12970.132320626955s
(216.1689min), historical11357.646588s separate. Own individual peak
982761472bytes and sampled group
984940544bytes stayed below3GiB. Later host
sysctl pressure2; other host workloads observed, no individual causal attribution.
All prospective pinned inputs unchanged and public/consumed manifest equality PASS.
No partial scientific output accepted. Controller15347 terminal exit1; its known
controller/guard/native PIDs absent.035/036 not launched;033 checkpoint preserved.
No automatic retry. Reassess resource window and bounded retry value before fresh
admission; do not alter quiet120,3GiB or scientific thresholds. Latest independently
qualified48-vector seed still fails1e-9; no nonlinear gap or response accepted.
No maintained source changes; source/build/context handoff29identities and reduced
executable revalidated unchanged. No new test claim; last required187offline tests,
194Python compilations and moment refinement passed as recorded previously.


## Explicit one-attempt recovery decision after034

Host pressure remains2 at second observation; no other processes are modified.
The preserved certified033 checkpoint covers rows1:16384; failed034 supplies no
accepted rows. A fresh037–039 chain may attempt the remaining three intervals
only after the unchanged120continuous-normal launch gate. Three420s ceilings
(1260s) fit remaining1429.867679373045s of the initial4h native pilot; no budget
expansion. Expected native work10–12min based on preceding measured segments,
not a bound. Scientific value: the final64-vector residual tests whether the
conventional mode qualifies for a fresh nonlinear candidate, following measured
6.29fold residual reduction at48. No projected-only cheaper calculation can
replace these missing full images. No changes to operator, source, gates or64cap.
Bounded20min normal-pressure watcher; failure terminates this recovery with no
automatic retry.037uses033 only;038/039require certified predecessors. Native
receipts including failures charged. Independent64residual/continuity checks
required before any nonlinear launch. The large agent-token spend remains an
opportunity cost; this decision authorizes a bounded measured-information test,
not continued unbounded linear convergence or a claim of scientific impact.


## Conditional discrete response-tail analysis during pressure wait

Derived an exact-arithmetic scalar bound for known states with abs(xi)>0:
velocity tail <=4*beta*a²*exp(-beta*abs(xi)); curvature tail
<=4*abs(b)*gap²/[E*(E+abs(xi))]. Triangle inequality preserves signed weights.
DISCRETE_RESPONSE_TAIL_BOUND.md gives proof, uniform-cutoff form, reproduction
and scope. discrete_response_tail001_result.json records720 binary64
falsification controls PASS with explicit rounding comparison slack; maximum
unadjusted excess1.417619379281939e-16 is retained. This is not an interval
certificate, material uncertainty bound or repair of missing DOS support. No
cutoff/native/source change. Could qualify truncation of known high-energy
states only after a qualified gap/envelope and rounding treatment. Recovery
watcher67620 was verified live at pressure2; no duplicate owner launched.


## Recovery037 terminal host-pressure failure; no further retry

037passed120continuous-normal admission, then failed host-pressure guard after
80.26087637478486s, SIGTERM exit-15. Own peak950386688bytes,
sampled group951943168bytes, both below3GiB. All pinned
inputs unchanged, public/consumed manifest equality PASS. Known controller49363,
guard49761 and native64858 absent; session67620 terminal exit1.038/039 absent.
Failed partial output not accepted; certified033 checkpoint and complete48basis032
preserved. New native cost13050.39319700174s (217.5066min), historical189.29min separate.
Remaining initial4h budget1349.6068029982598s; no budget expansion or next retry.

The same external host-pressure condition has recurred across the original034
stop, waiting goal turns and this recovery despite satisfying admission. No
unrelated workload is stopped. No threshold/guard relaxation. The latest full
independent mode residual1.0991127847466307e-9 still fails1e-9, so a nonlinear
launch cannot safely bypass this unfinished native dependency. Offline analyses
including the conditional tail bound do not replace it. Required external change:
a sustained normal-pressure resource window. On explicit resumption, recheck
host state and resource/value decision before fresh roots; do not revive a failed
root/controller or infer completed rows from partial files. Goal remains scientifically
incomplete; source build and conditional analyses do not meet response acceptance.
No maintained code changed; diffcheck and all-input revalidation PASS.


## Explicit user resumption after Docker cache reclaim

User reactivated the goal after a one-time clean Docker guest-cache release.
Brave remains untouched; running Docker study was verified active without restart.
Current host pressure1 and no SCDFT native/controller/watcher owner found. This
is a new admission decision after explicit resumption, not revival of failed037.
Fresh040–042 may attempt the remaining intervals from certified033; neither034
nor037 supplies accepted work. Three420s ceilings1260s fit remaining
1349.6068029982598s initial4h pilot, with no budget expansion. Expected10–12min
native, not a bound. Same scientific value: independent64mode test after48
residual1.0991127847466307e-9, followed by nonlinear candidate only if qualified.
No cheaper projected arithmetic supplies the missing full images. Same sources,
operator,32rowtile,64cap and scientific thresholds. Normal-pressure120 admission,
3GiB cap and bounded20min watcher unchanged. Stop on any failure, no automatic
retry or cache-clearing loop. No unrelated workload manipulation. Actual receipts
charged including failures; independent residual/mode continuity check after042
required before interpreting success. A temporary pressure1 observation is not
proof that Docker reclaim has eliminated the resource issue.


## Resumed040 terminal pressure stop

040passed quiet120 launch, then guard terminated on non-normal host pressure
after253.38069129176438s, exit-15. Individual peak929087488bytes;
sampled group929742848bytes. All prospective inputs unchanged;
public/consumed manifest equality PASS. Known controller29621/guard30887/native36481
absent; session94223 terminal exit1.041/042 absent. No partial output accepted.
Certified033 and complete48basis032 preserved; no new full64 residual.
New native total13303.773888293505s (221.7296min), historical189.29min separate.
Initial4h remainder1096.2261117064954s. Three previous420s ceilings no longer fit;
any future native continuation requires a new resource/value decision, not a
silent repeat or unrecorded budget expansion. No retry currently admitted.

One-time Docker cache release reduced its observed host RSS during maintenance,
but did not supply a stable enough window for040. No attribution to a single
app, no repeated cache flush, no changed guard, no Brave or running-study action.
Fresh user resumption resets the blocked audit: this is the first terminal
recurrence after resumption; leave goal active while reassessing rather than
claiming completion or immediately reusing the previous blocked count.
No maintained source changes; exact input hash checks and diffcheck PASS.


## Internal native memory accounting, without another retry

Host pressure2 persists. Traced read_saved_coulomb/read_pairing_files retention
through slab access and kernel construction. Source-shape accounting locates
686.5625MiB compact Coulomb array; tile33.17MiB and verification baseline16.59MiB
are much smaller. These are exact shape bytes, not additive measured RSS.
NATIVE_MEMORY_ACCOUNTING.md records why freeing the coefficients breaks the
active path and why simple buffer/tile changes are not an established remedy.
It gives a reviewable bounded-storage/accessor/whole-path qualification split
without changing frozen sources. No measured replacement memory/performance
claim. native_memory_accounting001_result.json binds five owning sources.
No native owner or retry; user Brave/running study untouched. Diffcheck PASS.


## Longer quiet-window admission, within unchanged pilot ceiling

Host pressure now1; no SCDFT owner. No assumption that this instantaneous
observation resolves the preceding stops. A stronger external admission test
requires600continuous seconds of normal pressure, sampled15s, bounded1200s.
Only then stage fresh043–045 from033,350s each; unchanged native guard then
requires its own120normal seconds and3GiB cap. No concurrent watcher/native.
Three350s ceilings1050s fit remaining1096.2261117064954s without expanding
the4h pilot. Prior completed segments203–215s; latest253s attempt failed
pressure, not time;350s is a hard failure bound, not guaranteed completion.
Question/value unchanged: complete final64images and independently test the
near-qualified conventional seed. Stronger quiet gate addresses short-lived
normal windows without another source/storage change. No cheaper projected
calculation supplies missing images. Stop on admission timeout or any native
failure, no automatic retry, no cache clearing, no Brave or Docker-study action.
This decision supersedes the earlier no-admission state only for this bounded
attempt. No new scientific success threshold, no continuation beyond045.
Any subsequent nonlinear work requires actual measured cost and a fresh
scientific-value budget decision. Memory redesign remains an unmeasured proposal.


## Sustained-window admission cannot pass; watcher stopped

The normal interval reset after earlier4.25min. Last observed elapsed
720.908241791185s, normal30.024232750292867s: earliest possible
completion1290.8840090408921s exceeds1200s admission limit. Verified own PID51130
command, stopped it with SIGTERM and verified absent.043root absent; no
native calculation launched, zero added native cost. No unrelated process
action. resumed_quiet_window001_result.json preserves the actual last sample
and infeasible-deadline arithmetic; this is an early resource rejection, not
a solver failure or scientific negative result. Remaining pilot1096.2261117064954s.
No new watcher/retry admitted. Stable normal-pressure window remains required;
previous repeated host-pressure stops and reset intervals show current shared
host availability is insufficient under unchanged guard. Latest qualified48basis
and033 checkpoint preserved; no accepted64mode/nonlinear gap/response.
Public progress remains partial. Source/storage proposals and conditional tail
analysis cannot bypass the missing native scientific evidence.


## User reports reduced memory use and explicitly continues

Fresh host pressure1; no SCDFT native/controller/watcher owner;043root absent.
User authorizes continuing after reducing other memory use. Preserve Brave and
the other running study. Fresh quiet-window002 admission uses the unchanged
600continuous-normal/1200total limits, then the original native quiet120 gate.
Only043–045 from certified033 are admitted,350s each/3GiB, total1050s within
remaining1096.2261117064954s initial pilot. Same question, frozen sources,
operator, scientific gates and independent post045full-image mode check.
No stale001watch/controller revival. No cache-clearing loop or automatic retry.
Stop on any admission/native failure; no further scientific run beyond045
without measured-result/value decision. Native cost unchanged at admission.


##043deadline failure after successful sustained admission

Quiet-window002PASS600.541618normal seconds.043guard failed native350s
deadline after350.211029083468s, exit-15; no pressure failure recorded. Peak
956350464bytes below3GiB. All prospective
input identities unchanged and public/consumed manifest equality PASS. Session53148
terminal exit1; known controller49306/guard62278 absent. No completed checkpoint
or partial image accepted.044/045 not launched. Current CPU competition observed
but no native progress instrumentation proves the cause or completion fraction.
New native total13653.984917376973s, historical11357.646588s separate. Old350s forecast
is insufficient under this attempt's conditions; do not call this a physics failure.
Quiet-window and failure receipts public; thresholds/source/033checkpoint unchanged.


## Scientific-value decision: raise native pilot ceiling4h to5h

Authorized conditional expansion is exercised for one additional native wall-hour,
within the full campaign ceiling. New total13653.984917376973s, revised
ceiling18000s, remaining4346.015082623027s. No historical cost hidden.
Question: can the frozen8.05K conventional mode meet1e-9 and produce a fresh
nonlinear candidate that passes the full stationary residual test?48basis measured
1.0991127847466307e-9 after6.29fold reduction, making one final64application
a credible gate to the nonlinear test, not proof of success. Latest memory
admission passed and043ran350s without a recorded pressure stop; time bound
now limits this attempt. Completion time/cause of slowdown not established.

Admit046–048 only from certified033, three600s ceilings=1800s, unchanged
10min external quiet window plus native quiet120/3GiB, frozen physics/source.
No retry after failure and no continuation beyond64. Prospective remaining
reserve after worst1800s is2546s, enough to consider one reduced60s and
full-native1200s validation only if independent mode qualification succeeds;
those are not yet admitted. Recorded full native historical runtimes680–908s
are estimates, not guaranteed bounds. Independent64mode/residual check first.
No projected-only cheaper answer supplies missing full images; compressing
Coulomb residency would require additional architecture/equivalence work.

The extra budget is capped to resolve this near-qualified-to-nonlinear path,
not to fund indefinite eigenmode iteration. If64mode fails, stop that chain
and assess the numerical cause/value. If native fails pressure/deadline, record
terminal actuals and do not automatically expand/retry. Goal-meter spending
already exceeds1.86million tokens; this is an opportunity cost, not billable
cost or scientific output. Limit the next action to measured validation rather
than more speculative analyses. Brave and the other study stay untouched.


## Third-restart64 bounded application segment046

Rows16385:32768 terminal PASS, guarded wall213.62497799983248s;
new guarded total13867.609895376805s. Original native certification, all postrun pinned
inputs and public/consumed manifest equality PASS. Full-image result complete:
False. Independent residual/mode check still required
after048. No automatic continuation beyond048; no gap/response acceptance.
Unchanged sources/thresholds; last187tests/194compilations/moment PASS.


## Third-restart64 bounded application segment047

Rows32769:49152 terminal PASS, guarded wall221.03727504145354s;
new guarded total14088.647170418259s. Original native certification, all postrun pinned
inputs and public/consumed manifest equality PASS. Full-image result complete:
False. Independent residual/mode check still required
after048. No automatic continuation beyond048; no gap/response acceptance.
Unchanged sources/thresholds; last187tests/194compilations/moment PASS.


## Third-restart64 bounded application segment048

Rows49153:66867 terminal PASS, guarded wall432.85833870852366s;
new guarded total14521.505509126782s. Original native certification, all postrun pinned
inputs and public/consumed manifest equality PASS. Full-image result complete:
True. Independent residual/mode check still required
after048. No automatic continuation beyond048; no gap/response acceptance.
Unchanged sources/thresholds; last187tests/194compilations/moment PASS.


## Independently qualified fresh linear seed; bounded nonlinear admission

Completed64-column third restart independent readback PASS: Gram error2.3425705819590803e-14, projection error5.684341886080802e-14. Tracked conventional real mode4 has lambda1.0018603316543802, full-image residual2.2903598932171266e-10 below unchanged1e-9 seed threshold; overlap1 and reduction4.798864964417339. Positive same-sign Fermi branch. This qualifies the linear seed, not a nonlinear gap or physical response; analysis tools conservatively retain gap_seed_qualified=false. No more linear extensions admitted.

Admit one fresh reduced nonlinear candidate, portable-reduced-gap-001: 60s ceiling,3GiB,120s normal-pressure gate. Use certified48-column Q/AQ with qualified64-column seed and fresh geometry/Z bundle at8.05K. Starting0.15meV is a prospective heuristic, not material evidence. Runtime pins source-only executable/build provenance and all inputs. Full native residual required even if reduced solve passes.

New native total14521.505509126782s; reserve60s leaves3418.494490873218s under18000s. Following reduced success, one separately pinned full1200s check may be admitted; not launched here. Brave and other Docker study untouched. Existing187tests/194source compilations/moment checks passed; no maintained source changed.


## Fresh reduced candidate PASS; one full-native residual admitted

portable-reduced-gap-001 terminal PASS 2.003628000151366s, peak individual168640512B; strict independent summary/binary/Fermi readback and all prospective postrun inputs PASS.48-column candidate converged4 reduced Newton steps, coefficient residual5.3833673629988255e-14. Positive Fermi averages0.14074368926851197/0.13990930667819254meV, minimum positive-weight Fermi gap0.1076247866587548meV. These are candidate values, not accepted material predictions.

Admit portable-full-gap-001, single1200s/3GiB/normal-pressure120s full-native residual with pinned source-built executable, public inputs, fresh geometry/Z, exact copied reduced gap. Original driver checks strict initialized context, positive conventional support, independent occupation formula, explicit tile sums and finite-difference Jacobian action. Require unchanged1e-10Ry infinity and1e-5 RMSratio targets. No automatic correction/retry; conditioning still open even on stationary success.

New guarded native total14523.509137126934s; worst1200s leaves2276.4908628730664s of5h ceiling. This resolves the key missing full-equation check; no new linear enrichment, optional memory source optimization or diagnostic grid campaign before that result. Brave and other study untouched. No maintained source changed.


## Fresh full-gap check stopped by monitoring timeout

portable-full-gap-001 terminal FAIL after268.40038087498397s, exit-15. Guard memory query `/bin/ps -axo pgid=,rss=` exceeded3s and fail-closed termination completed; owned guard/native PIDs no longer present. Sampled peak916963328B, below3GiB; last complete progress3104/66867 at71.853621CPU seconds. This is a monitoring timeout, not demonstrated memory-cap failure or scientific residual failure. Cause of host command latency is unproven. All pinned inputs and public/consumed manifest equality revalidated. No full-map final output or accepted gap.

New native total14791.909518001918s, remaining3208.0904819980824s under5h. No automatic retry or source-policy weakening. Investigate guard memory allocation and host observation costs before any separately justified admission. The fresh linear seed and reduced candidate remain valid evidence, not accepted material results. Brave and other Docker study untouched.


## Bounded-memory guard verification qualified

Whole-file manifest hashing measured378241024B peak versus20889600B streaming over identical1031files/3958035445bytes, all sizes/digests matching. Actual versioned guard verifier22609920B peak. This identifies avoidable verification allocation, not cause of the preceding ps timeout or a measured whole-host pressure reduction. New macos_native_guard_v2.py changes only streaming manifest SHA256; original guardSHA274087... remains intact for scientific provenance. All pressure/RSS/disk/deadline/query/termination rules unchanged; AST-policy invariance tested. Future admissions must pin/select v2 explicitly. No native retry admitted here.

Final gate190tests PASS42.742s (including real native fixture compilation),197maintained Python compilations PASS, moment_refinement exit0; no separate configured typecheck. Regression covers same-size stale bytes, truncation, missing input and no whole-input allocation. See research/GUARD_STREAMING_MEMORY.md and guard_hash_memory001_result.json. No accepted nonlinear full residual/conditioning/physical response; campaign remains active and incomplete.


## Explicit bounded full-native retry admission after observation recovery

observation-health-001 terminal PASS:603.8469790420495continuous seconds normal pressure and ps latency<=0.5s; total710.45s watch, one early0.5417s observation reset. This is readiness evidence, not proof of why the original3s ps query timed out or future reliability. No other applications or studies changed.

Admit exactly one portable-full-gap-002 attempt with versioned streaming guardSHA65cd5743a1129f8cdb1a2bb3bc56ce5f5a55e8127065f165ff59434df1322ef2; all runtime resource/observation policy unchanged. Identical source-built checker and candidateSHAccb58beb76a09216a4b7ca25c5f7fdb7db071d947e15eeeba2560c5855d0a6ab; fresh directory/control bindings only. All original inputs revalidated. Bound1200s/3GiB after standard120normal seconds, unchanged full residual acceptance. The lower verifier allocation and sustained observation recovery support this explicit attempt, not an automatic retry rule.

Scientific value: resolve whether independently qualified linear seed plus4-step reduced candidate satisfies the full native equation, before further basis/response claims. Native total14791.909518001918s; worst-case15991.909518001918s, leaves2008.090481998082s under5h. No further retry admitted; failure requires a new cause/value assessment.190tests/197Python compilations/moment final checks remain PASS; source unchanged since that gate.


## Full-gap002 reached hard deadline; forecast calibrated

Terminal FAIL after1200.170438541565s, solely Native continuous deadline. Guard-owned native/group terminated; PIDs absent. Peak individual/group919617536B; no observation-query failure. All1037pins and public/consumed manifest equality revalidated. Last complete progress59424/66867 at1083.685013kernelCPU seconds; no full-map final output. Partial rows are unaccepted.

New native total15992.079956543483s; remaining2007.9200434565173s under18000s. The historical680–908s forecast underestimates this source-built full checker on the present Mac. Last7tile intervals range16.024–17.289CPU seconds/1024rows, suggesting approximately120–126additional kernelCPU seconds for missing7443rows. A full replay around1320s is an estimate, not a bound. A separately admitted1500s run would stay inside5h with507.920043s reserve; no admission or launch follows solely from this failure. First finish outstanding analytic-control checks and record the explicit cost/value decision.


## Independent continuum current-normalization control

New analytic parabolic-band density identity checks audited Q0 slope against paired two-spin density minus thermal normal-fluid density, including the finite-cutoff normal-reference boundary.12cases beta4/12/40/120 and gap0/.15/.4Ry agree to maximum6.938893903907228e-18. Rydberg-to-Hartree transformation halves the slope; normal and low-temperature density limits pass. This is artificial continuum evidence for a conditional prefactor, not native current/stencil execution or Nb functional/normalization acceptance. See CURRENT_UNIT_CONTROL.md and parabolic_current_normalization001_result.json; no physical length or fitted factor introduced.

Final repository gate193tests PASS19.855s including native fixtures;198maintained Python source compilations PASS; moment_refinement exit0; no separate configured typecheck. Native solver unchanged. Current full-gap002 terminal deadline/no accepted full residual remains separately recorded.


## Measured-bound admission: one1500s full-native replay

Admit portable-full-gap-003 after full-gap002 terminal deadline and postrun qualification. The failure cause is the1200s runtime ceiling; no query or pressure failure occurred in that attempt. Its recorded59424/66867rows and latest16.024–17.289CPU seconds per1024rows suggest a full runtime near1320s. This is an estimate, not demonstrated completion.

The smallest coherent next experiment retains the exact source-built checker and candidate, all physics/acceptance/resource rules, and changes only the fresh root/control bindings plus1500s hard deadline. A checkpointed writer would require new ordering/state qualification and additional initializations; that architecture change is not needed to test the measured25minute path. Do not claim the deadline extension is a speedup or a scientific tolerance change. All original pins revalidated. Versioned low-memory guard remains SHA65cd5743a1129f8cdb1a2bb3bc56ce5f5a55e8127065f165ff59434df1322ef2.

Native total15992.079956543483s; worst next1500s gives17492.079956543483s, leaving507.9200434565173s under18000s. No pilot budget expansion, no further replay/correction admitted here. Full strict residual readback determines the next scientific decision.193tests/198Python compilations/moment gate PASS; native sources unchanged. Brave and other Docker study untouched.


## Read-only solver profiles identify repeated Coulomb allocations

Two one-second samples of owned full-gap003 nativePID86016 show52/90 and61/91stacks inside cachedKel, including12 and20 in allocation/free descendants. Exact pinned executable disassembly confirms two nmf-sized malloc calls before cache lookup and two free calls on return. At nmf10 the two work arrays total160B; this is allocation overhead, not an identified large memory-pressure source. No whole-run timing fraction, speedup, or solver change is claimed. See research/COULOMB_ALLOCATION_PROFILE.md and solver_profile001 pinned excerpts.

Current native run remains frozen and live; standard guard unchanged. A separately versioned scratch-reuse candidate is proposed only after terminal evaluation, direct/upstream/context/stale-state qualification and bounded actual-tile comparison. No additional native admission or pilot expansion. Existing193tests/198compilations/moment PASS remain applicable; this milestone adds evidence/docs only. Brave and other study untouched.


## Full-gap003 terminal pressure failure; no automatic replay

Guard FAIL905.6194083336741s, exit-15, Host memory pressure not normal. Peak individual/group900546560B; last44064/66867rows at799.072798kernelCPU seconds. No final map or accepted residual. Guard/native PIDs absent. All1041pins and exact public/consumed manifests, receipt command/cwd/source/deadline revalidated. The streaming verifier reduced allocation but did not prevent this host-pressure transition; causal attribution to this solver or another application remains unproved. Brave and the other study unchanged.

New native total16897.699364877157s;1102.3006351228432s remain under5h. No automatic replay or pilot expansion. Long full-map path lacks durable partial output; ordered restart qualification is now the necessary reliability step before another long evaluation. Existing source-bound memory accounting separately identifies686.6MiB compact coefficients; bounded accessor architecture remains a reviewable alternative, not a one-line free or proven lower RSS. Keep any native implementation/build identities separate from frozen evidence.


## Conditional gap-to-response finite-ball bound implemented

The fixed-state linear_response.stiffness path had no gap-error transport coefficient. New separate response_gap_transport helper bounds its global gap derivative in infinity norm by sum |w|/V*[2 beta² a²/(3sqrt3)+beta |b|], derived in RESPONSE_GAP_TRANSPORT.md. This preserves the original observable/zero-energy behavior. Signed weights, arbitrary gap signs and finite perturbations are covered mathematically; floating coefficient evaluation is not outward-rounded arithmetic. No material gap radius, conditioning or physical response is accepted.

Independent70digit exp-based controls cover240finite perturbations across beta.5–20000, zero/near-zero energies, signed weights and gap sign changes. Three new tests pass. Final gate196tests PASS20.967s incl native fixtures;200Python compilations PASS; moment_refinement exit0; diffcheck PASS. No separate typecheck configured. This adds a necessary conditional transport step without new native campaign compute. Full-gap003 remains terminal pressure failure; ordered checkpoint qualification is next before any new long native evaluation.


## Ordered full-map restart implementation and bounded source-build admission

Root cause of lost full-gap003 work: full_nonlinear_probe keeps four unnormalized image batches only in RAM and writes final output after all66867leftrows. Row logs cannot recover right-side partial sums. New versioned full_nonlinear_checkpoint_probe plus full_map_checkpoint preserves32-row arithmetic/order and saves exactactive gap/xi/dk/Z/weights, context/beta/step, max explicit-sum error and cumulative kernelCPU. Only completecoverage emits the unchanged final schema. Old source/manifests immutable; no weakened pressure/acceptance gates. This bounds lost-work exposure, not memory or runtime. Bounded Coulomb residency remains separate architecture work.

Native rectangular fixtures: continuous and three separate32+32+3row processes match frozen final binary bitwise and summaryexceptCPU; internal32+32qualification PASS. Stale/pre-migration schema, changed active state, context/temperature/range, malformed/truncated/nonfinite data and diagnostics rejected. Final202tests PASS24.247s;203Python compilations PASS; moment_refinement exit0; diffcheck PASS; no separate configured typecheck. Actual microscopic split runtime remains unqualified. See research/FULL_MAP_RESTART_GATE.md.

Admit exactly one source-only portable-full-checkpoint-build-001 under unchanged streaming guard/quiet120/3GiB with120s deadline.538prospective inputs hash-verified; public/consumed manifests equal. Scientific value: determine whether the tested restart variant links against the actual public QE/SCTK interfaces and passes unchanged902cache controls before any microscopic split. No expensive kernel evaluation or automatic retry; actual-input qualification requires a separate admission. Native total16897.699364877157s; worst build120leaves982.3006351228432s under18000. No pilot expansion. Brave and other study untouched.


## Source-only ordered full-map variant build qualified

portable-full-checkpoint-build-001 terminalPASS7.60056541627273s, peak individual137461760B,902unchanged cache controls bitwise equal. All538pins/public-consumed manifest equality, exactreceipt command/cwd/guard/deadline and all17explicit archive references(16distinct) verified against prospective hashes. No historical custom objects linked. ExecutableSHA90c072ebc2c8df205ddc358155b22bdc29756ae091fefebb81f08fa12f58e3d9. Native guardPID69069/session26679 terminal. PublicCI46110352830 on a0b75ad PASS.

New native total16905.29993029343s, remaining1094.7000697065705s under5h. Fixture source identities and202test/203compile checks are recorded in full_map_restart_fixture001_result.json. Actual microscopic continuous64 versus persisted32+32 and strict source/state readback remain pending; no new microscopic run or pilot expansion is admitted by this build. Full nonlinear residual/conditioning/response remain unaccepted.


## Actual-input full-map split qualification002 admission

New independent full_map_segment_analysis checks exact source gap/xi/dk/Z, exponential occupation/derivative batches, strict schemas/sizes/padding, inherited input closure, terminal receipt/control/source identities and carried diagnostics. Native32+32images mustmatchcontinuous64bitwise; partial-image explicit-sum control is separate from unchanged final normalized checks. A mistaken nx/cell/band geometry-field comparison was caught during staging, corrected before any native launch, and covered by a real-layout fixture. Unlaunched raw staging draft001 is superseded by002 after adding the explicit partial-sum bound. Neither draft consumed native study time.

Final gate205tests PASS34.774s including native fixtures;206Python compilations PASS; moment_refinement exit0; diffcheck PASS. No separately configured typecheck. All1064prospective inputs/public-consumed manifests verified. See FULL_MAP_MICROSCOPIC_SPLIT.md and portable_full_map_qualify002_manifest.json.

Admit exactly one portable-full-map-qualify-002 under unchanged guardv2/quiet120/3GiB with180s hard ceiling. Same fresh candidate/operator/source-built checkpoint executable; continuous64 vs32+persisted32 images acrossall67940right states. Scientific value: qualify ordered restart on actual interactions before production, so host-pressure failures need not discard a whole full-map pass. Earlier initialization overhead suggests80–110s plus a few seconds for128row evaluations, not a bound. No automatic retry, production segment or pilot expansion. Native total16905.29993029343s; worst next180gives17085.29993029343s and914.7000697065705s reserve under18000. Full nonlinear residual, conditioning and physical response remain open; Brave/other study untouched.


## Actual microscopic ordered full-map split qualification PASS

portable-full-map-qualify-002 terminalPASS67.08678966714069s, peakindividual902316032B, sampledgroup885817344B; guardPID92051/session38809 terminal. All1064pins/public-consumed manifests and exactreceipt command/cwd/guard/deadline/resource fields validated. Continuous64 vs persisted32+32images bitwise equal. Independent state reader matches source gap/xi/dk/Z bitwise; four exponential occupation/derivative batches maxerror6.938893903907228e-18 <=1e-14. Carried explicit-sum maxerror2.6020852139652106e-18; final partial bound1.140650624332554e-11. Split/main stateSHA362bf984be77e2cb50e6fbbef1bdbc8d820d750439b40f316578a2ccf9a58336 matches. Complete64row split kernelCPU1.198638s; actualguardwall includes initialization, continuous baseline and validation.

New native total16972.38671996057s; remaining1027.6132800394298s under5h. Only64/66867leftrows are partial-sum qualified; no full residual/conditioning/response accepted. Next implement/test production stager with predecessor output hashes, same evaluation identity and bounded row/deadline admission. No production run, automatic replay or pilot expansion admitted here.205tests/206compilations/moment gate remainsPASS. Brave/other study untouched.


Public CI46111300046 on f7c928b is PASS. Final-reader compatibility trace: the new inherited inventory legitimately includes both the historical full-gap003 and current executable named verify-gap-seed.x. Frozen verify_gap_candidate.py selects by globally unique basename and would reject this inventory before numerical readback. Before a complete segmented result, add a separately versioned checker that selects exactly the manifest command executable in the owning root, retains all acceptance checks and has a multiple-ancestor/stale-command regression. Do not remove ancestor pins or rewrite historical verifiers merely to pass it. This affects future final certification, not the successful split analysis, which already checks the exact owning executable hash.


## Certified production continuation and bounded six-hour value decision

Root cause: full-map failures lost in-memory partial sums; the qualified restart now preserves exact ordered images and active state. A separate production stager pins predecessor manifest, public accepted result, receipt and four outputs, recursively certifies contiguous lineage and rejects stale recorded output hashes. Final certification independently normalizes persisted images and compares the full output, preventing a fabricated passing residual from bypassing checkpoint evidence. Versioned verify_gap_candidate_v2 selects the exact owning command executable instead of globally unique basename; all numerical acceptance code remains identical to the frozen reader. Original sources and scientific thresholds unchanged.

Scientific-value decision: actual-input continuous64 vs persisted32+32 is bitwise equal, the fresh linear seed qualifies independently, and the reduced candidate exists. This makes one complete full residual evaluation a credible next discriminator. Expand the native pilot ceiling from18000 to21600s (six hours), rather than the available sixteen-hour ceiling. Terminal total16972.38671996057s leaves4627.61328003943s. Four proposed maximum480s segments cost at most1920s, giving18892.38671996057s total and2707.61328003943s reserve. Endpoints16704,33408,50112,66867; only the first is admitted here. Actual64row kernelCPU1.198638s suggests roughly312s kernel plus initialization for the first segment, a forecast not a bound. No automatic retry or next-segment admission; inspect terminal certification first.

Admit exactly portable-full-map-segment-001, rows65:16704, under unchanged guardv2/quiet120/3GiB/480s. Same candidate, operator, evaluation identity, source-built executable and arithmetic. Public prospective manifest portable_full_map_segment001_manifest.json. No other heavy owner observed before admission. Brave/other Docker study untouched. Full residual, conditioned gap error and physical response remain unaccepted.

Final gate: python3.13 -m unittest discover -s research -p test_*.py PASS211tests; compile() of210maintained Python sources PASS; python3.13 research/moment_refinement.py exit0; git diff --check PASS. Native fixtures compile and execute in the regression suite. No separate configured typecheck.

Public CI46112365502 on4f10b0d973eaefc90e5091ba6b91f720ec9b433e PASS. Local211tests PASS34.063s. Segment001 quiet120 admitted; guardPID23038/nativePID35518/session8132 live. No numerical result claimed before terminal certification.


## First production checkpoint certified; second segment admission

portable-full-map-segment-001 terminalPASS385.9410115000792s, peakindividual/group908525568B. Guard23038/native35518/session8132 terminal. Strict recursive certification verifies1082input pins, exact receipt/public-consumed manifest, contiguous lineage and unchanged active state SHA362bf984be77e2cb50e6fbbef1bdbc8d820d750439b40f316578a2ccf9a58336. Completed16704/66867rows; cumulativekernelCPU296.370858s. Explicit-sum maxdifference1.0462550964485118e-15 <=partialbound1.2841496811515525e-11; independentweightsmaxdiff6.938893903907228e-18 <=1e-14. ImagesSHAe216cfc91646a2e940f6c30298b8f9c1af79fc317cc37b359dc68942bc5a9ef3. No full output/residual or physicalresponse accepted.

New terminal native total17358.32773146065s, remaining4241.67226853935s under21600. Admit only segment002 rows16705:33408, same480s/quiet120/3GiB, immutable state/operator/exe/candidate and arithmetic. Measured segment001 cost385.94s supports this similarly sized interval, not a guaranteed bound. Worst next480 leaves3761.67226853935s. No automatic retry or later segment admission. No owner remains before newlaunch. Existing211tests/210compilations/moment/diffPASS and publicCI46112365502 remain applicable; no code changed. Brave and other study untouched.


## Second production checkpoint certified; third admission

portable-full-map-segment-002 terminalPASS387.73580245813355s, peak905297920B. Guard60048/native66898/session13851 terminal. Strict recursive certification PASS1098pins, lineage depth2, unchanged stateSHA362bf984..., completed33408/66867rows, cumulativekernelCPU559.509526s. Explicit-sum maxdiff2.5799674896465064e-15 <=partialbound1.2841497977168015e-11; independentweights6.938893903907228e-18 <=1e-14. ImagesSHA7d7b1e02dc44778e6948dcab71f5527a7def5b5be70e9a69ae729023d2d26138. No full residual, conditioning or response acceptance.

Terminal native total17746.063533918783s, remaining3853.936466081217s under21600. Admit exactly segment003 rows33409:50112, same candidate/context/operator/exe/arithmetic,480s/quiet120/3GiB. First two measured segments385.94/387.74s support this same-sized interval; forecast is not a bound. Worst next480 leaves3373.936466081217s. No automatic retry or final segment admission.211tests/210Python compilations/moment/diffchecks/publicCI46112365502 remain applicable; no code changed. Brave/otherstudy untouched.


## Outward normalized-response interval propagation

The conditioning protocol required a reference interval excluding zero but no executable ratio propagator existed. New separate response_ratio_bounds uses exact rational four-corner quotients and outward binary64 endpoints; it rejects zero-containing reference intervals, invalid absolute errors and overflow, handles signed stiffness and subnormal output, and assumes no cancellation. Existing stiffness and native code unchanged. This small exact method avoids an interval dependency or arbitrary epsilon. It propagates supplied intervals only; no material gap radius or stiffness bound is supplied. Independent100digit Decimal1350point controls and exact rational subnormal/rounding checks PASS. Full214tests PASS24.137s incl native builds;212Python compilations PASS; moment_refinement exit0; diffcheckPASS. No separate configured typecheck. See RESPONSE_RATIO_BOUNDS.md/result001.


## Third production checkpoint certified; final coverage admission

portable-full-map-segment-003 terminalPASS238.7802015002817s, peakindividual902447104B/group902348800B. Guard88136/native94705/session98394 terminal. Strict recursive certification PASS1114pins, lineage depth3, unchanged source/state SHA362bf984..., completed50112/66867rows, cumulativekernelCPU727.73647s. Explicit-sum maxdiff2.5799674896465064e-15 <=partialbound1.2841497977168015e-11; independentweights6.938893903907228e-18 <=1e-14. ImagesSHA713f0f486f47c703d3cacfff188e365738631768d7ea4f718a8947a03fb876a0. No full residual or physicalresponse acceptance.

Terminal native total17984.843735419065s, remaining3615.1562645809354s under21600. Admit exactly segment004 rows50113:66867, same candidate/operator/context/exe/arithmetic,480s/quiet120/3GiB. Measured comparable intervals238.78–387.74s support this bounded attempt; no deadline guarantee. Worst next480 leaves3135.1562645809354s. At completecoverage require original normalized explicit-sum and finite-difference gates, exact seed preservation, recursive predecessor/output/state checks, independent checkpoint normalization and original1e-10Ry/1e-5RMS residual thresholds. Native gatePASS alone is not stationary acceptance; conditioning/physicalresponse remain separate. No automatic retry or correction admitted. Final214tests/212compilations/moment/diffPASS; Brave/otherstudy untouched.


## Complete fresh full-map result: controls PASS, candidate stationarity FAIL

Segment004 terminalPASS197.28403741726652s, peakindividual/group925990912B. Guard10636/native14651/session73293 terminal. Strict recursive certification PASS1130pins and all4contiguous production checkpoints from actual split qualification; complete66867leftrows. Active source state remains bitwiseSHA362bf984..., completeimagesSHA6aa3f191cc6ab44578436cd9c4df469187b514823c5713721701f105bc5d725e. Independent normalized residual/Jaction readback agrees exactly(maxdiff0); carried explicit-sum error3.2638822200503625e-15; finite-difference mismatch3.4312446217654724e-9 <=1.0458695001985128e-5. Gap input preserved bitwise; full-map.binSHA31030bfcfe94e6a1db55770e5ee64e23b0c95851985854806f1c9711d8b43919.

Full maximum residual3.6594363917272926e-8Ry >1e-10; RMSresidual/gap0.001451511647600654 >1e-5. Both stationary gates FAIL. No converged gap, conditioned error or response accepted. This completes a reliable interrupted-process evaluation, not the scientific campaign. Actual fourproductionsegments total1209.741052875761s plus67.08678966714069s qualification and7.60056541627273s sourcebuild; totalcampaign18182.12777283633s, remaining3417.872227163669s under21600. KernelCPU884.493207s excludes initialization/restart/guard time. No speedup vs differing acceptance claimed.

Next evidence-supported path: the48column reduced equation solves only A0~UQ^T; full measured F(d)=d+R now exposes omitted occupation action. Existing prepare_occupation_enrichment can construct one orthogonal f(d)-QQ^Tf(d) direction and its matching action without another microscopic pass. Its frozen reader selects globally unique executable basename and does not recursively certify segmented provenance. Before preparing fresh49column inputs, make a separately versioned adapter requiring the complete strict segmented certificate, retaining exact native geometry/operator/padding and sourcehash checks. Test stale/incomplete/full-failure data boundaries: failed stationarity is allowed as enrichment evidence, failed execution/arithmetic/provenance is not. Native/reduced sources and thresholds remain frozen. No preparation/correction/newfullpass admitted yet.214tests/212compilations/moment/diffPASS, publicCI46114459779 on58c2dba PASS. Brave/otherstudy untouched.


## Segmented occupation preparation boundary and bounded admission

Frozen preparer selects globally unique executable basename and cannot certify inherited segmented evidence. New separately versioned prepare_segmented_occupation keeps original occupation/enrichment/padding math, requires complete recursive certification and exact published full candidate, and pins basis/geometry/reduced control/gap/summary from the full inventory. New stager binds source/interpreter plus full published and raw output closure without rebinding old pins. Original helpers/native sources unchanged. Four regression tests cover exact2I action math, failed-stationarity evidence, stale/incomplete/failed chains, wrong root, unpinned control and changed persisted input, before output.218tests PASS31.130s incl native fixtures;216Python compilations PASS; moment_refinement exit0; diffcheckPASS; no separate configured typecheck. See SEGMENTED_OCCUPATION_ENRICHMENT.md.

Admit exactly portable-occupation-prepare-001 under guardv2/quiet120/180s/3GiB.1144prospective input hashes verified during staging, same accepted full image/state/candidate/operator. Value: prepare one targeted49column model using the measured omitted occupation action, without another expensive microscopic pass. Budget18182.12777283633s total, worst next180 leaves3237.872227163669s under21600. No retry/reducedsolve/newfullpass admitted. No previous heavy owner remains. Brave/otherstudy untouched.


## Fresh48->49 occupation preparation certified; reduced solve admission

Preparation001 terminalPASS34.4096539998427s, peak233996288B; guard57312/session10719 terminal. Independent streaming readback PASS1144pins, exact public/consumed manifest and receipt/source/deadline, report/fullresult/completecertificate/output hashes. Every inherited Q/U column bitwise identical. Added q norm0.9999999999999999, old overlap4.754812029020309e-19. Independent expm1 occupation reconstruction error4.2012834183813297e-19Ry <=4.539416123276439e-17 algebraic bound. Relativeoccupationdefect0.0013436350567505534. This is action reconstruction, not exhaustive inherited operator accuracy or gap conditioning. BasisSHA1d0a102a6a56207bec5a97b50535c1c764d9ffaea5a25a2e24d3dad3607a4c79. See readback001 source/publicresult.218tests PASS25.993s incl native builds;217Python compilations/moment/diffPASS; publicCI46115314125 PASS; no separate configured typecheck.

Guarded native ledger18216.537426836174s, remaining3383.462573163826s under21600. Admit exactly reduced-gap002,60s/quiet120/3GiB, unchanged solver/native sources and original0.15meV branchseed, same64column accepted mode/fresh geometry/operator,49column enriched model.1155prospective pins include accepted preparation/receipt/report/basis and independentreadbacksource. Value: assess whether measured omitted occupation action improves the reduced candidate before paying for another full validation. Worst next60 leaves3323.462573163826s. No retry/fullpassadmission. Brave/otherstudy untouched.


## Enriched49column reduced candidate; fresh split qualification admission

Reduced-gap002 terminalPASS1.6159827504307032s, individualpeak171884544B;2s group sampling missed the short-lived peak. Guard78852/session97622 terminal. All1155pins/public-consumed manifest and exact receipt/guard/deadline checked; strict reduced readback PASS. Four Newtoniterations, coefficientresidual4.90059381963448e-17, orthogonality3.597122599785507e-14, modeprojection1.0036182822303896e-11. Fermi means0.1542994419693468/0.15339041848184634meV, +9.6315/+9.6356percent from48column candidate; minimum0.11799632874744001meV. This material shift confirms reduced convergence is not full accuracy. NewcandidateSHA9e0a01407aabce7adef104eb21f14bf992955849ac3817ef91c8f21b072f4521. No full residual or conditioning accepted.

Guarded native ledger18218.153409586605s;3381.8465904133955s remain under21600. candidate-seed-002 is an unexecuted input inventory only(commandempty, no native admission/receipt), derived from accepted reduced output and unchanged fresh geometry/native input. It is not a full-gap attempt. Existing unmodified stage_full_map_qualification prepares qualify003 using source-built checkpoint executable90c072eb..., same operator, new evaluation identity. Admit exactly qualify003 continuous64 vs persisted32+32,180s/quiet120/3GiB. Value: establish candidate-specific restart/state/occupation binding before any full pass. Worst next180 leaves3201.8465904133955s; no production/retry admitted.218tests/217compilations/moment/diffchecks and publicCI46115728575 on0d939b2 PASS remain applicable; no code changed. Brave/otherstudy untouched.


## Enriched candidate split qualification PASS; first production admission

Qualify003 terminalPASS38.9851796249859s, individualpeak902217728B/group856981504B. Guard91978/native99155/session19120 terminal. Strict recursive certification PASS1174pins, source/state/weights and receipt/public-consumed manifest binding. Continuous64 vs persisted32+32images bitwise equal; independentweightsmaxdiff6.938893903907228e-18 <=1e-14, explicit-summax1.734723475976807e-18. NewstateSHA46c47400b07ec5fba532fb4762f510036b29af639e5428a39ce86b3374184e82, imageSHAb46c4679d384bc225e3647210ded9554f5782cc16268e1bac79fe7a188658f1b. Only64rows partial; no full residual.

Guarded native total18257.13858921159s, remaining3342.8614107884096s under21600. Admit exactly productionsegment005 rows65:16704,480s/quiet120/3GiB, unchanged qualified executable/operator and new candidate/state identity. Same-sized earlier segment385.94s and latest initialization39s support this bounded attempt, not a guarantee. Four proposed480s intervals fit1920s with1422.8614107884096s reserve; only005 admitted, no automatic continuation/retry. Numerical targets and conditioning unchanged.218tests/217compilations/moment gates remain applicable; docs/manifest changes only, diffcheckPASS. Brave/otherstudy untouched.

Restart-state maintenance: CAMPAIGN_STATE had1897lines and accumulated historical sections labelled current, posing an actual stale-instruction risk. Replaced it with one compact current snapshot retaining full scientific requirements, budget, owner/admission and source pointers. Full prior page remains at verified commit76c853fb6ca522be98f69f57300c3cab1dc6eee4 and the chronological ledger remains intact. Frozen scientific inputs/manifests unchanged.


## Enriched candidate first quarter certified; second segment admission

Segment005 terminalPASS198.1404397082515s, individualpeak927580160B/group908820480B. Guard6462/native9547/session32050 terminal. Strict recursive certification PASS1190pins, exact source/state and originqualify003;16704/66867rows, cumulativekernelCPU155.138229s. Carried explicit-summax1.184978764418032e-15 <=partialbound1.2834192027395292e-11, independentweights6.938893903907228e-18 <=1e-14. StateSHA46c47400b07ec5fba532fb4762f510036b29af639e5428a39ce86b3374184e82; imageSHAed31affa68bd97336e6820ec203897fe1bcd41c7fb775195113f6f510f565084. No full residual/conditioning/response acceptance.

Actual native ledger18455.279028919842s, remaining3144.720971080158s under21600. Admit only segment006 rows16705:33408,480s/quiet120/3GiB, same newcandidate/operator/source-built executable and arithmetic. Measured first198.14s and previous same-sized387.74s support this bounded attempt, not a guaranteed speedup. Worst next480 leaves2664.720971080158s; allthree remaining480s ceilings fit with1704.720971080158s reserve. No automatic lateradmission/retry/budgetincrease.218tests/217Python compilations/moment checks remain applicable, no code changed; diffcheckPASS. PublicCI46116384431 onff1c92b PASS. Brave/otherstudy untouched.


## Enriched candidate halfway checkpoint certified; third segment admission

Segment006 terminalPASS232.88537691673264s, individual/grouppeak906887168B. Guard20927/native23073/session35715 terminal. Strict recursive certification PASS1206pins, owning receipt/source/state and contiguous originqualify003 lineage. Completed33408/66867rows, cumulativekernelCPU315.669574s. Explicit-summax2.5006038906205674e-15 <=partialbound1.2834192275535593e-11; independentweights6.938893903907228e-18 <=1e-14. StateSHA46c47400b07ec5fba532fb4762f510036b29af639e5428a39ce86b3374184e82; imageSHA44cdfb268680cb5d6886a94d6f0b0844da90ee81de6707490a49f23b48692bc0. No full residual or physical acceptance.

Native ledger18688.164405836575s, remaining2911.8355941634254s under21600. Admit exactly segment007 rows33409:50112,480s/quiet120/3GiB, same newcandidate/operator/exe/arithmetic. Previous same-sized third interval238.78s and current firsttwo198.14/232.89s support this bounded attempt, not a guarantee. Worst next480 leaves2431.8355941634254s; remainingtwo480ceilings fit with1951.8355941634254s reserve. No automatic finaladmission/retry/budgetincrease.218tests/217compilations/moment remain applicable; no code changed; diffcheckPASS. Brave/otherstudy untouched.


## Enriched candidate three-quarter checkpoint certified; final admission

Segment007 terminalPASS174.08241066662595s, individualpeak889716736B/group880787456B. Guard42410/native45891/session87236 terminal. Strict recursive certification PASS1222pins, source/state, exact receipt and originqualify003 lineage. Completed50112/66867rows, cumulativekernelCPU455.462216s. Explicit-summax2.5006038906205674e-15 <=partialbound1.2834192293304985e-11; independentweights6.938893903907228e-18 <=1e-14. StateSHA46c47400b07ec5fba532fb4762f510036b29af639e5428a39ce86b3374184e82; imageSHAf1976d8ad718e622b5be319996c4f1ce5bd425b07e9029118d5c35acc404d8f0. No full residual/conditioning/response acceptance.

Actual guarded native total18862.2468165032s, remaining2737.7531834967995s under21600. Admit exactly finalsegment008 rows50113:66867,480s/quiet120/3GiB, same candidate/operator/exe/arithmetic. Previous same-sized final197.28s supports bounded attempt, not a guarantee. Worst next480 leaves2257.7531834967995s. Require complete strict seed/lineage/state/normalized image, explicit-sum/FD and unchanged1e-10Ry/1e-5RMS targets before any stationary claim; conditioning/physicalresponse separate. No automatic correction/retry/budgetincrease.218tests/217compilations/moment remain applicable; no code changed; diffcheckPASS. Brave/otherstudy untouched.


## Rank49 complete full map: measured improvement, stationarity still FAIL

Finalsegment008 terminalPASS172.97991562495008s, individual/grouppeak922763264B. Guard49853/native51933/session82805 terminal. Strict recursive certification PASS1238pins and all4production checkpoints, complete66867leftrows, exact source/state and seedbitwise preservation. Independent checkpoint normalization maxdiff0. Explicit-sum error3.836557807557206e-15; FD mismatch3.413275884156519e-9 <=1.0452509875005685e-5. FullmapSHA847af3f05b5f244dcf2d34751564cf6eedc373b44081b231ff26d11f6c7af321; cumulativekernelCPU592.925715s.

Rinf2.5192548497580036e-9Ry >1e-10 and RMSres/gap4.686882888771546e-5 >1e-5: both original stationary targetsFAIL. Errors contract14.525868202968086x and30.969658983331286x fromrank48. This is positive evidence for targeted occupation enrichment, not a converged gap or conditioning/response claim. Four productionsegments total778.0881429165602s; different run conditions/candidates prohibit claiming a controlled speedup versus the previous1209.74s. Quiet/verification time is excluded from guarded-native wall; do not label it whole-workflow latency.

Actual guarded-native total19035.22673212815s, remaining2564.7732678718494s under21600. Admit exactly occupation-prepare002,49->50basis from new measured image,180s/quiet120/3GiB. Existing frozen stager/preparer reused; no native kernel change. Value: observed14.5/31xresidual reduction supports one further targeted model correction. Worst next180 leaves2384.7732678718494s. Prospective180+60+180+4*480=2340s fits currentremaining with224.7732678718494s reserve, but only preparation is admitted. No automatic solve/fullpass/retry/budgetincrease. Before readback, version the first dataset-specific readback script with explicit manifest input; never edit its now-pinned original.218tests/217compilations/moment checks remain applicable; docs/manifests only; diffcheckPASS. Brave/otherstudy untouched.


## Second occupation preparation certified; explicit-manifest reader; reduced003 admission

Preparation002 terminalPASS25.520065541379154s/228605952B, guard61855/session94460 terminal. New explicit-manifest reader retains frozen001 numerical/streaming checks; adds explicit rank/beta/operator/report boundaries and finite nonnegative RSS validation. Actual001 replay matches every prior scientific/receipt/hash field exactly. Two tests exercise two distinct datasets and independently reject adopted hashes for changed inherited/direction/action/context outputs, partial certificate, nonfinite RSS and changed acceptance flag.220tests PASS22.258s incl native builds;219Python compilations/moment/diffPASS; no separate configured typecheck. Original001/preparer/native source unchanged.

Actual002 readback PASS1249pins, consumed/public manifest, receipt/source/deadline, exact complete result/report and output hashes. All inherited Q/U bytes unchanged; norm1, overlap8.300874945971308e-19, exponential image error4.573977915173222e-19Ry <=4.956606846793945e-17 algebraic bound. Basis49->50SHA8ef54048eccd584bf5eec919224e47c8fe83fb959d88b725ae40429c26bdd1a7. No operator inverse/gap/response acceptance.

Native ledger19060.74679766953s, remaining2539.2532023304702s under21600. Admit only reduced-gap003, unchanged solver/mode/freshgeometry/operator and0.15meV initial amplitude,50columns,60s/quiet120/3GiB;1260pins include accepted002 evidence and explicit-reader source. Value: observed14.5x/31x full residual reduction supports this measured second correction. Worst next60 leaves2479.2532023304702s. No retry/split/fullpass admitted. Brave/otherstudy untouched.


## Rank50 reduced candidate certified; qualification004 admission

Reduced003 terminalPASS1.4586336254142225s, recorded individualpeak175128576B (~167MiB); sampledgroup32768B misses short peak. Strict1260pins, public/consumed manifest, owning receipt/command/guard/deadline/resource and independent binary/geometry readback PASS. Four Newton iterations, coefficient residual4.2934406030425976e-17. Fermi means0.15354515881748107/0.15263833332369223meV (-0.48884%/-0.49031% fromrank49). CandidateSHA51d2dd69d82c00685966dd8a18ac8801c09db58f1e495ef13229d1b01249c86d. Reduced convergence does not establish full stationarity, conditioning or physical response.

Actual guarded ledger19062.205431294944s, remaining2537.794568705056s under21600. Admit only qualification004, continuous64 vs persisted32+32 for this candidate,180s/quiet120/3GiB;1279pins bind unexecuted seed003, unchanged source-only build and operator. Prior complete rank49 residual improved14.5x/31x and current candidate changes~0.49%, supporting this bounded measurement. Worst qualification180 leaves2357.794568705056s; prospective4*480 ceilings fit with437.794568705056s reserve, but no production/retry admitted. Frozen code unchanged; prior220tests/219compilations/moment checks remain applicable; diffcheckPASS required before publication. Brave/otherstudy untouched.


## Rank50 actual split qualification certified; first production admission

Qualification004 terminalPASS36.531995916739106s, individualpeak916668416B/group880672768B. Strict1279pins and owning receipt/source/state PASS; continuous64 vs persisted32+32 bitwise. Independent weights max8.673617379884035e-18 <=1e-14; explicit-sum error8.673617379884035e-19 <=1.140080594859932e-11. New stateSHA567a522ff64ab78d1c3850b8a51d3c693c590b954da7d48a98e2d0eb1c7ab157. Partial64rows establish restart fidelity, not stationarity/conditioning/response.

Actual ledger19098.737427211683s, remaining2501.262572788317s under21600. Admit only segment009 rows65:16704,480s/quiet120/3GiB;1295pins. Prior corresponding interval198.14s and current qualified source/state support this bounded attempt. Worst next480 leaves2021.262572788317s; all4production ceilings leave581.262572788317s reserve. No automatic later segment/retry/budgetincrease. Frozen code unchanged; prior220tests/219compilations/moment remain applicable; CI46119317325 PASS; diffcheckPASS required before publication. Brave/otherstudy untouched.


## Rank50 quarter checkpoint certified; second production admission

Segment009 terminalPASS173.50374833354726s, individual/grouppeak926318592B. Guard81661/native83735/session94464 terminal. Strict1295pins, owning receipt/source/state, contiguous qualification004 lineage PASS. Completed16704/66867leftrows, cumulativekernelCPU137.670638s. Explicit-sum error1.1593373830387499e-15 <=1.283461690002516e-11; independentweights8.673617379884035e-18 <=1e-14. StateSHA567a522ff64ab78d1c3850b8a51d3c693c590b954da7d48a98e2d0eb1c7ab157; imageSHA829c68e76fb06ec95f4b1723b09b357acc3bac7571345db50d1e01b4df1d9482. No full residual/conditioning/response acceptance.

Actual ledger19272.24117554523s, remaining2327.7588244547696s under21600. Admit only segment010 rows16705:33408,480s/quiet120/3GiB;1311pins. Prior corresponding interval232.89s and current173.50s first interval support bounded attempt. Worst next480 leaves1847.7588244547696s; remaining3production ceilings leave887.7588244547696s reserve. No automatic later segment/retry/budgetincrease. Frozen code unchanged; prior220tests/219compilations/moment remain applicable; CI46119583176 PASS; diffcheckPASS required before publication. Brave/otherstudy untouched.


## Rank50 half checkpoint certified; third production admission

Segment010 terminalPASS172.0183099587448s, individual/grouppeak894959616B. Guard87897/native90009/session71434 terminal. Strict1311pins, owning receipt/source/state, contiguous qualification004 lineage PASS. Completed33408/66867leftrows, cumulativekernelCPU274.18774499999995s. Explicit-sum error2.0660556598883772e-15 <=1.2834616953317424e-11; independentweights8.673617379884035e-18 <=1e-14. StateSHA567a522ff64ab78d1c3850b8a51d3c693c590b954da7d48a98e2d0eb1c7ab157; imageSHAb0083ad8cf5be70fced9d36fe522ad198e903fdd4c3c3009cb32a59fb0dd29eb. No full residual/conditioning/response acceptance.

Actual ledger19444.259485503975s, remaining2155.740514496025s under21600. Admit only segment011 rows33409:50112,480s/quiet120/3GiB;1327pins. Prior corresponding interval174.08s and current173.50/172.02s firsttwo support bounded attempt. Worst next480 leaves1675.740514496025s; remaining2production ceilings leave1195.740514496025s reserve. No automatic later segment/retry/budgetincrease. Frozen code unchanged; prior220tests/219compilations/moment remain applicable; CI46120027027 PASS; diffcheckPASS required before publication. Brave/otherstudy untouched.


## Rank50 three-quarter checkpoint certified; final production admission

Segment011 terminalPASS171.83193412516266s, individual/grouppeak894451712B. Guard93853/native95903/session41525 terminal. Strict1327pins, owning receipt/source/state, contiguous qualification004 lineage PASS. Completed50112/66867leftrows, cumulativekernelCPU410.238942s. Explicit-sum error2.220012368381319e-15 <=1.2834616953317424e-11; independentweights8.673617379884035e-18 <=1e-14. StateSHA567a522ff64ab78d1c3850b8a51d3c693c590b954da7d48a98e2d0eb1c7ab157; imageSHA1c4466ff02b447318e80d8d3835f6903001fffe9723e5342285944a2dc8d6d0f. No full residual/conditioning/response acceptance.

Actual ledger19616.091419629138s, remaining1983.9085803708622s under21600. Admit only finalsegment012 rows50113:66867,480s/quiet120/3GiB;1343pins. Prior corresponding interval172.98s and current173.50/172.02/171.83s support bounded attempt. Worst next480 leaves1503.9085803708622s. Require complete ordered chain, source/state, independent normalization, explicit-sum/FD and unchanged1e-10Ry/1e-5RMS targets before any stationary claim. Conditioning/physicalresponse remain separate. No automatic correction/retry/budgetincrease. Frozen code unchanged; prior220tests/219compilations/moment remain applicable; CI46120474500 PASS; diffcheckPASS required before publication. Brave/otherstudy untouched.


## Rank50 full map: RMS target PASS, infinity target still FAIL

Finalsegment012 terminalPASS173.0988738751039s, individual/grouppeak927219712B. Guard99762/native1796/session33838 terminal. Strict1343pins and all4production checkpoints certify complete66867leftrows; exact source/state, seedbitwise preservation and qualification004 lineage PASS. Independent checkpoint normalization maxdiff0. Explicit-sum error4.005910186899442e-15; FD mismatch3.4200429155362144e-9 <=1.0452869294387908e-5. FullmapSHAd87391e729f893f06b37f29b253c79efa1dba8d50f6637b91d55689e3be51289; cumulativekernelCPU547.522016s.

Rinf3.150982530792019e-10Ry >1e-10: FAIL; RMSres/gap6.950913015827202e-6 <=1e-5: PASS. Both original targets required, so no stationary gap/conditioning/physicalresponse acceptance. Errors contract7.995140643083075x/6.742830586571191x fromrank49. Fourproductionsegments total690.4528662925586s; these changed-candidate/run-condition timings are not a controlled speedup. Quiet/verification latency excluded; whole-workflow and energy cost not established.

Actual guarded ledger19789.19029350424s, remaining1810.8097064957583s under21600. Admit only preparation003,50->51occupation correction,180s/quiet120/3GiB;1354pins, existing frozen code. Value: repeated measured residual contraction and one remaining threshold justify this targeted correction. Worst next180 leaves1630.8097064957583s. Prospective180+60+180+4*300=1620s fits with190.8097064957583s reserve; later production caps would be300s, justified by all current production171.83–173.50s, but no later stage is admitted. No automatic retry/budgetincrease. Frozen code unchanged; prior220tests/219compilations/moment checks remain applicable; CI46120939353 PASS; diffcheckPASS required before publication. Brave/otherstudy untouched.


## Third occupation correction certified; reduced004 admission

Preparation003 terminalPASS27.503475583158433s, individualpeak231718912B/group228016128B. Guard6701/session12757 terminal. Operator launch-label error prepare vs established occupation selected only the results subdirectory (macos_native_guard_v2.run source traced). After completed phase, receipt/console directory renamed; before/after SHA identical and public occupation_receipt_layout003_result.json records the correction. No repeat run, numerical/source/input/receipt modification or acceptance relaxation. This smallest data-layout correction preserves frozen readers instead of adding an alternate-path fallback.

Unchanged explicit-manifest readback PASS1354pins, public/consumed manifest and complete parent/source/receipt/guard/deadline binding. Inherited Q/U columns bitwise identical; new norm1, overlap1.0902204203517749e-18. Independent exponential occupation image reconstruction error4.607859233063394e-19Ry <=4.9334581833787644e-17 algebraic bound. Rank50->51basisSHAb9da2789c1c2430f33cdd372559aef81d9aa5e28a32cd036de694cb8692d0f3b. No full inverse/gap/response acceptance.

Actual guarded ledger19816.6937690874s, remaining1783.3062309125999s under21600. Admit only reduced004,51columns,60s/quiet120/3GiB;1365pins include readback and layout provenance. Same source-built solver/64column initialmode/geometry/operator/0.15meV amplitude. Repeated measured full residual contraction and one remaining stationary threshold support this bounded candidate solve. Worst next60 leaves1723.3062309125999s; prospective60+180+4*300=1440s fits with343.3062309125999s reserve. No automatic qualification/fullpass/retry/budgetincrease. Frozen code unchanged; prior220tests/219compilations/moment checks remain applicable; CI46121406038 PASS; diffcheckPASS required before publication. Brave/otherstudy untouched.


## Rank51 reduced candidate certified; qualification005 admission

Reduced004 terminalPASS1.473093417007476s, individualpeak178372608B (~170MiB); sampledgroup32768B misses shortpeak. Guard12054/session60931 terminal. Strict1365pins, public/consumed manifest, exact receipt/command/guard/deadline/resource and independent binary/geometry readback PASS. FourNewton iterations, coefficient residual6.288372600415926e-17. Fermi means0.15338589025376448/0.15248045857965492meV (-0.10373%/-0.10343% fromrank50). CandidateSHA303b379af5a563e82e1a9c54bec0b36fada9ff94cd4622d7e1a83d6df296f3d7. Smaller candidate change is a diagnostic, not a full-space gap bound or response uncertainty.

Actual ledger19818.166862504408s, remaining1781.8331374955924s under21600. Admit only qualification005, continuous64 vs persisted32+32 for candidate004,180s/quiet120/3GiB;1384pins bind unexecuted seed004 and unchanged source-only checkpoint build/operator. Observed7.995x/6.743x previous full residual contraction, one remaining stationary threshold and current~0.104% candidate change support this bounded measurement. Worst next180 leaves1601.8331374955924s; prospective180+4*300=1380s fits with401.8331374955924s reserve. No production/retry/budgetincrease admitted. Frozen code unchanged; prior220tests/219compilations/moment checks remain applicable; CI46121713514 PASS; diffcheckPASS required before publication. Brave/otherstudy untouched.


## Rank51 actual split qualification certified; first production admission

Qualification005 terminalPASS36.779333082959056s, individualpeak932052992B/group906838016B. Guard15660/session89492 terminal. Strict1384pins, owning receipt/source/state PASS; continuous64 vs persisted32+32 bitwise. Independentweights6.938893903907228e-18 <=1e-14; explicit-sum error4.336808689942018e-19 <=1.1400879572860357e-11. NewstateSHA9ddeb01020ae343474f0a8edcdb8efc169acdefbfece110c98ac153c86748709. Partial64rows establish restart fidelity, not stationarity/conditioning/response.

Actual ledger19854.946195587367s, remaining1745.0538044126333s under21600. Admit only segment013 rows65:16704,300s/quiet120/3GiB;1400pins. Prior corresponding interval173.50s and last four171.83–173.50s support300s bounded attempt; same arithmetic/source, candidate-specific qualified state. Worst next300 leaves1445.0538044126333s; all4production ceilings leave545.0538044126333s reserve. No automatic later segment/retry/budgetincrease. Frozen code unchanged; prior220tests/219compilations/moment checks remain applicable; CI46121966630 PASS; diffcheckPASS required before publication. Brave/otherstudy untouched.


## Rank51 quarter checkpoint certified; second production admission

Segment013 terminalPASS173.25167350005358s, individual/grouppeak922730496B. Guard19719/native21178/session70120 terminal. Strict1400pins, owning receipt/source/state, contiguous qualification005 lineage PASS. Completed16704/66867leftrows, cumulativekernelCPU137.91007299999998s. Explicit-sum error1.0370122729280729e-15 <=1.2834705823517892e-11; independentweights6.938893903907228e-18 <=1e-14. StateSHA9ddeb01020ae343474f0a8edcdb8efc169acdefbfece110c98ac153c86748709; imageSHAe45714200d4fd10e878ec7493e6971c7fc59eae8568090389293f7407ce5a6e2. No full residual/conditioning/response acceptance.

Actual ledger20028.19786908742s, remaining1571.8021309125797s under21600. Admit only segment014 rows16705:33408,300s/quiet120/3GiB;1416pins. Prior corresponding interval172.02s and current173.25s first interval support bounded attempt. Worst next300 leaves1271.8021309125797s; remaining3production ceilings leave671.8021309125797s reserve. No automatic later segment/retry/budgetincrease. Frozen code unchanged; prior220tests/219compilations/moment checks remain applicable; CI46122222353 PASS; diffcheckPASS required before publication. Brave/otherstudy untouched.


## Rank51 half checkpoint certified; third production admission

Segment014 terminalPASS171.67920004203916s, individual/grouppeak892370944B. Guard25350/native27151/session90649 terminal. Strict1416pins, owning receipt/source/state, contiguous qualification005 lineage PASS. Completed33408/66867leftrows, cumulativekernelCPU273.779594s. Explicit-sum error2.1293730667615307e-15 <=1.2834705835248274e-11; independentweights6.938893903907228e-18 <=1e-14. StateSHA9ddeb01020ae343474f0a8edcdb8efc169acdefbfece110c98ac153c86748709; imageSHA3b0f17559c1f3ee197de1ead4ba0c1a995dba3595964deeb028ddcc5104cfdd4. No full residual/conditioning/response acceptance.

Actual ledger20199.87706912946s, remaining1400.1229308705406s under21600. Admit only segment015 rows33409:50112,300s/quiet120/3GiB;1432pins. Prior corresponding interval171.83s and current173.25/171.68s firsttwo support bounded attempt. Worst next300 leaves1100.1229308705406s; remaining2production ceilings leave800.1229308705406s reserve. No automatic later segment/retry/budgetincrease. Frozen code unchanged; prior220tests/219compilations/moment checks remain applicable; CI46122655463 PASS; diffcheckPASS required before publication. Brave/otherstudy untouched.


## Rank51 three-quarter checkpoint certified; final production admission

Segment015 terminalPASS170.02282962482423s, individual/grouppeak922992640B. Guard30960/native32811/session95742 terminal. Strict1432pins, owning receipt/source/state, contiguous qualification005 lineage PASS. Completed50112/66867leftrows, cumulativekernelCPU408.421115s. Explicit-sum error2.305881180442171e-15 <=1.2834705838092607e-11; independentweights6.938893903907228e-18 <=1e-14. StateSHA9ddeb01020ae343474f0a8edcdb8efc169acdefbfece110c98ac153c86748709; imageSHAf846774d1d466c05810634c28786d580747ab328d1b0d8454cb6a3d66c4fbb0a. No full residual/conditioning/response acceptance.

Actual ledger20369.899898754284s, remaining1230.1001012457164s under21600. Admit only finalsegment016 rows50113:66867,300s/quiet120/3GiB;1448pins. Prior corresponding interval173.10s and current173.25/171.68/170.02s support bounded attempt. Worst next300 leaves930.1001012457164s. Require complete ordered chain, source/state, independent normalization, explicit-sum/FD and unchanged1e-10Ry/1e-5RMS targets before any stationary claim. Conditioning/physicalresponse remain separate. No automatic correction/retry/budgetincrease. Frozen code unchanged; prior220tests/219compilations/moment checks remain applicable; CI46123083498 PASS; diffcheckPASS required before publication. Brave/otherstudy untouched.


## Fresh rank51 complete full map passes both original residual targets

Finalsegment016 terminalPASS173.92364558344707s, individual/grouppeak920158208B. Guard37011/native38746/session45714 terminal. Strict1448pins and all4production checkpoints certify complete66867leftrows, exact source/state, seedbitwise preservation and qualification005 lineage. Independent normalized image reconstruction maxdiff0. Explicit-sum error5.124915249121731e-15; FD mismatch3.420923988528557e-9 <=1.045294453946166e-5. FullmapSHA4738cd9dee699dcfff928565bece797ceeb613d25fa432570b6a1fe045d72711; cumulativekernelCPU545.615483s.

Rinf6.09669437161189e-11Ry <=1e-10 AND RMSres/gap1.0312693411116765e-6 <=1e-5: BOTH original stationary-residual gatesPASS. Errors improve5.168345891609683x/6.740152876390501x fromrank50. First fresh campaign candidate passing both residual thresholds. Conditioned gap-error and physical-response flags remainfalse; finite residual acceptance is not an exact-root or full goal claim. Fourproductionsegments688.877348750364s, maxpeak922992640B; qualification36.779333082959056s/932052992B separate. Different candidates/conditions prohibit a controlled speedup claim; waiting/hashing/setup/analysis and energy excluded from these timings. Full milestone and unchanged requirements documented in FRESH_STATIONARITY_805K.md and acceptance map.

Actual guarded ledger20543.82354433773s, remaining1056.1764556622693s under21600. No further native job admitted. Next trace conditioning evidence, full residual sign and low-rank inverse before a bounded experiment; reduced singular values/probe agreement cannot replace a justified full-space error bound. No unnecessary further enrichment solely to beat already-passing thresholds. Full response/other temperatures remain open; goal active. Frozen code unchanged; prior220tests/219compilations/moment checks remain applicable; CI46123522903 PASS; diffcheckPASS required before publication. Brave/otherstudy untouched.


## Traced inverse-action gap; source-built compressed inverse core qualified

After fresh stationary-residual acceptance, traced reduced_nonlinear_core.f90 -> occupation_ratio/M Newton solve and full_nonlinear_probe -> Rnative=-H/Jnative*v=-J*v. Neither supplies a full Jacobian inverse bound; the small matrix was not retained as conditioning evidence. Added separate low_rank_inverse.f90 core rather than editing pinned production sources: forms M=I-Q^T D U, computes small singular values, applies B=I+U M^-1 Q^T D to multiple vectors, independently checks Jmodel*Bw-w. LAPACK failures return nonzero status; dimensions/nonfinite values fail explicitly. Memory O(n*rank+rank^2), no dense full Jacobian. This is the available exact compressed algebra, not a new approximation justified as a full-space bound.

Actual compiled controls compare a full dense nonsymmetric Jacobian solve, native residual/Newton/J-action signs and input preservation; reject singular M, invalid shape and nonfinite D. A full-space counterexample retains perfect probe/small-matrix behavior while an unmeasured direction is arbitrarily sensitive. No native material inverse estimate, correction or response bound accepted. File-bound driver/readback and strict context/candidate tests are the next required step before actual launch.

Full223tests PASS22.481s including native builds/execution;220maintained Python compilationsPASS; moment_refinement exit0; diffcheckPASS. No separate configured typecheck. Public milestone CI46124035342 PASS. Reviewed changed algebra/signs, failure status and adjacent zero/singular/unmeasured-direction boundaries. Guarded ledger unchanged20543.82354433773s, remaining1056.1764556622693s under21600. No next native owner/admission or budgetincrease. Brave/otherstudy untouched. Goal remains active and full conditioning/response/2K/4K requirements unchanged.


## File-bound inverse driver qualified on independent native fixtures

Traced basis.meta config=[nx,nmf,nci,2,ngap1,ngap2], native geometry and full seed/map layout before code. The geometry initialization beta is not the finite-temperature full-map beta; the driver correctly binds the latter to explicit control/basis/seed/full summary. Added separate low_rank_inverse_driver.f90 and low_rank_inverse.mk; unchanged occupation_ratio/inverse_actions and frozen production path. Driver checks exact versioned metadata, beta/operator/config, payload lengths, finite state, orthonormality, zero padding, bitwise candidate equality and binary/summary consistency; requires both original residual gates before diagnostic solve. It writes D, correction B*Rnative, probe defect B*(-Jnative*v)-v, small matrix/singular values, explicit no-bound metadata. Accepted gap is never overwritten. This minimal separate driver preserves pinned sources and avoids any full-Jacobian allocation or alternate-path fallback.

Actual Makefile fixture builds the three inspected sources with declared fixture BLAS/LAPACK. Independent exponential derivative, full compressed inverse action, all2x2 matrix entries, analytic singular values and padding PASS. Stale operator/beta/config/geometry, truncated inputs, bitwise changed seed incl signedzero, NaN state, nonzero padding and trailing metadata reject before output. Fixture full-map data are IO/math controls, not material provenance; prospective staging must still bind accepted full-segment016 certification, public libraries and compiler before launch.

225tests PASS25.296s including native builds/execution;221maintained Python compilationsPASS; moment_refinement exit0; diffcheckPASS. No separate configured typecheck. Reviewed metadata identities, full residual/Jacobian signs, payload order, padding and nonfinite/singular/partial-output boundaries. Public core CI46124350585 PASS. Material readback/staging/public-library source build remain next; no material inverse estimate or full-space error bound accepted. Guarded ledger unchanged20543.82354433773s, remaining1056.1764556622693s under21600; no next native job/admission/budgetincrease. Brave/otherstudy untouched. Goal active.


## Exhaustive inverse algebra readback qualified; source-only build admission

Added low_rank_inverse_analysis.py after tracing input control/basis/geometry/seed/full-map and diagnostic serialization. Independent exponential derivative, all rank^2 entries of M via math.fsum, both inverse actions via direct Q/U, norm summaries, singular ordering/positivity/Frobenius and original full residual gates are checked. Spectrum remains native LAPACK diagnostic; no full-space condition/error bound. Basis columns stream directly, avoiding a second full Q/U payload allocation (~106MiB here); no measured peak saving claimed. At n135880/rank51 full M readback uses353423880 scalar terms, so its material runtime remains to be measured under a bounded guard.

Actual fixtures reject changed derivative/correction/probe/matrix/singular outputs, truncated/NaN payload, excessive claimed inverse residual, stale zero-gap full source and changed context. Full226tests PASS24.392s incl native builds/execution;222maintained Python compilationsPASS; moment_refinement exit0; diffcheckPASS. No separate configured typecheck. Reviewed candidate/context identities, inactive padding, native signs, singular/zero-source boundaries, full matrix order and nonfinite outputs. Repository visibility verified PUBLIC via gh repo view; prior driver CI46124806303 PASS.

Revalidated original reduced-build001 public/consumed manifest, all15pins, owning results/reducedbuild receipt (PASS0, exact command/cwd/source/deadline), recorded result and executable. Initial read used nonexistent results/build location; authoritative directory inspection located results/reducedbuild; no staged root/run or scientific artifact changed on that failed read. Checked inverse make dry run in an empty temporary directory: exactly three compiler commands for inspected sources and one local-object link; exact gfortran/f951 and public liblapack/libblas hashes retained. Fresh prospective inverse-build001 has31pins, recorded plan and no preexisting objects; no historical custom objects linked.

Admit only inverse-build001,120s/quiet120/3GiB. Value: required source-built inverse diagnostic enables sensitivity/correction evidence at already-passing fresh candidate. Fixture build/run/readback1.369s supports bounded build, not a runtime guarantee. Guarded total unchanged20543.82354433773s, remaining1056.1764556622693s under21600; worst next120 leaves936.1764556622693s. A later material diagnostic240s would leave696.1764556622693s even after worst build but is not admitted. No automatic material run/retry/budgetincrease. Before any material interpretation bind terminal build/plan/source/executable and accepted full-segment016 context. Goal active; full conditioning/response/other temperatures unchanged. Brave/otherstudy untouched.


## Public-library inverse source build certified; fresh material owner traced

Build001 terminalPASS1.2207348332740366s; public/consumed manifest identical, all31pins unchanged, exact four make commands match prospective plan. Three fresh objects only; declared public LAPACK/BLAS archives, no historical custom objects. Expected linker duplicate-BLAS warning recorded; no hidden command. Executable221632B SHA9ea843ae307520ea4106213af345b11493bb425d9b8ea637c4f1653250a00bc3. Individual descendant maximum84475904B; sampled group1589248B does not bound the missed short compiler lifetime. Receipt exact owner/command/guardv2/deadline/PASS0/errorNone verified. Build-only result published; no material diagnostic or physical response acceptance. Guarded ledger charged actual to20545.044279171005s, remaining1054.9557208289953s under21600.

Execution path gap: the independent arithmetic reader intentionally cannot establish owning source/receipt lineage. Added separate inverse_material_run.py rather than changing frozen native/readback code: fresh-output requirement, full016 recursive certification and recorded candidate equality, immutable full/build parent pin closures, source-built executable/output receipt identity, explicit reduced004 control/gap/basis binding, then one native child and exhaustive independent readback, with post-run input/owner-manifest verification. It withholds terminal/physical/full-space claims; owning guard must certify completion. Native and Python phases run sequentially in the same guard group. Existing streamed-column reader avoids a second ~106MiB basis payload allocation; no new measured material memory claim. Freshness, duplicate/missing/stale closure, failed child, post-execution mutation and withheld-terminal controls added. No changes to frozen sources or accepted candidate. Brave/otherstudy untouched.

Final229tests PASS24.818s including native fixture builds;224maintained Python sources compilePASS; moment_refinement exit0; diffcheckPASS. No separate configured typecheck. Reviewed source/owner identities, unchanged parent closure, full candidate equality, signed residual/action convention, sequential resource ownership and failed/stale/post-mutation paths. Prior public CI46125471800 PASS. Fresh material001 prospective manifest1478pins all rehashed, no prior outputs. Explicitly admit only this240s/quiet120/3GiB diagnostic: exact accepted8.05K candidate, no gap overwrite/full action/physical claim. Native phase expected seconds; full recursive validation and353423880scalar-term Python matrix readback runtime unmeasured. Bounded pilot buys actual sensitivity evidence and timing; hard failure recorded, no automatic retry. Guarded ledger20545.044279171005s, remaining1054.9557208289953s, worst240leaves814.9557208289953s. No budget increase.


## First material inverse diagnostic accepted; substantial directional defect retained

Material001 guard79812/session6800 terminalPASS44.31549504166469s, exact receipt command/cwd/source/deadline and all1478pins unchanged. Public/consumed manifest identical; runner full016 recursive/source/state/recorded candidate, reduced004 and source-build closures PASS. Derivative/all2601matrix entries/both inverse actions independent readback PASS. Raw reader withheld terminal claim; separate public result adds verified owning receipt and output/readback hashes. Individual descendant peak234225664B, sampled group228065280B. Native0.904173499904573s, source validation13.832245749887079s, exhaustive Python readback29.40811820793897s. Different workload from full sweep; no controlled speed/memory claim.

B Rnative max5.502435566805578e-10Ry, correction/maxgap2.327317186525163e-5 (0.0023273%). One full native probe has maxabs(B Jv-v)/maxabs(v)=0.48070172169141706. Small M singularmax4.641985291352913/min0.003016663459772667, ratio1538.781290407094. These are compressed/probe diagnostics, not full Jacobian condition/error bounds. Significant directional defect demonstrates why residual/correction size cannot bypass the unchanged full-space gate; it neither proves nor disproves contraction and is not48% gap/response error. No accepted gap changed, no full-space/physical flags true. Interpretation in INVERSE_MATERIAL_805K.md.

Charged actual guarded total20589.35977421267s, remaining1010.6402257873306s under21600. No new native owner/admission/retry/budgetincrease. Next trace actual correction action/kernel structure and its cost before choosing a stronger bound or falsification run. More probe fitting alone cannot certify unmeasured complement. Full scientific goal active;2K/4K/functional/uncertainty/reproduction requirements unchanged. Source checks229tests PASS24.818s,224Python compilationsPASS, moment replay exit0; actual new material path PASS; public runner CI46126020760 PASS. Final docs/results diffcheck required. Brave/otherstudy untouched.


## Cheap structural conditioning screen; no new native admission

Read the already-pinned fresh native geometry through compare_legacy_gap.native_arrays (no source change/heavy run). All134807 active dk entries strictly positive: side1 count66867,min8.696249089342758e-15,max0.002306131988723349; side2 count67940,min1.4795314959968894e-12,max0.002281486177481441. No negative or zero active dk on either side. This is an exhaustive observation for these frozen gap weights, not an assertion about all response weights/other contexts. It makes a positive weighted metric worth investigating; kernel reciprocity and normalization compatibility remain unverified, so no symmetry/positive-definiteness/full inverse certificate inferred. Existing full checkpoint probe hardcodes signed direction(g)/sqrt(1+(xi/.01)^2), applies both tile orientations, and stores8 active state fields including four weights. It cannot be silently reused for an arbitrary correction; direction/checkpoint/source qualification would need an explicit new version. No such code or job admitted yet.

Public result2ac1a500c341b3b4b47a2b3f0d4e0349ffa4d384 CI46126382268 PASS. Working source unchanged since229tests/224compilations/moment gate and actual material validation. Guarded total remains20589.35977421267s, remaining1010.6402257873306s. Next examine tile reciprocity/derivative metric before another expensive sweep. Goal active; Brave/otherstudy untouched.


## Kernel reciprocity path traced; exact-source microprobe admission

Traced full_nonlinear_checkpoint_probe -> tiled_operator.build_tile -> Kweight_cached -> original public Kweight. Both orientations share Coulomb Kel, but phonon calls exchange x/y. Public source kernel1 canonicalizes min/max and explicitly states symmetry; active native.in and terminal native console both select kernel2, whose branches do not make that same exchange. Positive dk alone therefore cannot justify symmetric Jacobian machinery. Native finite-temperature override beta19613.355577892344 remains authoritative despite native input temp=0 initialization.

Added separate kernel_orientation_probe.py: extracts original Kweight body without edits, supplies only kinds/sctk_val globals, compiles standalone source with-O2/ffp-contractoff/fcheckall, evaluates six declared points in both orientations at finite/zeroT for kernels1/2, requires complete finite rows and exact kernel1 symmetry, records two3point ratio cycles per context. Pair/cycle controls cannot qualify exhaustive material reciprocity or a condition bound. No native production code or frozen input changed. Extraction/stale/duplicate body, invalidbeta, missing/reordered/nonfinite rows and failed symmetric-control regressions pass. Removed an unrelated tautological test assertion before final gate. First full test run overlapped final followup for several seconds; both completed successfully, no shared fixtures/artifacts; final gate is231tests PASS24.086s,226maintained Python compilationsPASS, moment replay exit0, diffcheckPASS. No separate typecheck.

Verified downloaded SCTK archiveSHA74b65b6342db6e46b32f7828a4e6a2cd4a0a36f43bd4cbc8ef47bd434189eeda against public source catalog; exact archive kernel source bytes match configured public source, SHAbe65635480e03d9e62c4ebffa7b943e040e5e64476ae3e3e4456e33fe58897be. This is an archive checkout, not a nested git checkout; git-C would find enclosing campaign repo, so no SCTK revision inference is taken from it. Upstream source header carries2017 Mitsuaki Kawamura/GPL notice; generated source retains copyright/GPL attribution. Archive contains no License/Copying file despite header reference; source/archive hashes retained, no relicensing assertion.

Prospective kernel-orientation00112pins bind public archive/source/catalog, exact generated source, helper/guard, compiler/f951 and Python. Admit only this30s/quiet120/3GiB compile+run microprobe; expected seconds but unmeasured. Value: cheaply falsifies unjustified reciprocity before spending a full material sweep. Charged total unchanged20589.35977421267s, remaining1010.6402257873306s, worst30leaves980.6402257873306s. No full action, material root change, retry or budgetincrease admitted. Goal active; Brave/otherstudy untouched.


## Exact-source orientation microprobe terminalPASS; no symmetry shortcut accepted

Kernel-orientation001 guard99909/session98028 terminalPASS0.8111217501573265s, individual descendant maximum49004544B (~46.73MiB), sampled group1114112B; short compile peak can be missed by2s group sampling. All12pins/public-consumed manifest/exact generated function/owning receipt/source/command/cwd/deadline verified. Independent24row output replay equals raw reader; finite cycles, output/readback/generated source/executable hashes recorded in kernel_orientation001_result.json. Public source helper CI46126757526 PASS.

Kernel1 forward/reverse bitwise equal at all declared finite/zeroT points; all four cycles exactly1. Kernel2 maximum pair relative asymmetry0.1421461159351583 at finitebeta19613.355577892344,0.14223471402312715 atzeroT. FiniteT3point ratio cycles1.0000335320189855 and1.0000044387349216; zeroT both0.9999999999999998. This cheaply falsifies assuming pair symmetry for the active kernel family. For nonzero pair entries, a diagonal symmetrizer would require ratios to telescope to1 around each cycle. FiniteT deviations are numerical diagnostics, not an outward-rounded proof of impossibility; no independent high-precision source evaluation was performed. Fixed-frequency pair controls also do not prove anything exhaustive about the full material sum of phonons+Coulomb, renormalization or spectral conditioning. ZeroT near-unit cycles cannot be transferred to finiteT. Positive dk alone supplies no accepted symmetric metric, so keep nonsymmetric inverse/full-space protocol intact.

Scientific consequence: do not switch to symmetric eigensolvers or use eigenvalue distance as a singular-value bound on this evidence. Next trace a full action on the already-computed actual correction, including explicit direction/checkpoint binding, and distinguish its falsification value from the still-missing full-space bound. A correction sweep must have a separate cost/admission decision; no automatic repeat or extra probe fitting. Charged guarded ledger20590.170895962827s, remaining1009.8291040371732s under21600; no next native owner/job or budgetincrease. Full goal active,2K/4K/physical response/uncertainty requirements unchanged.231tests PASS24.086s,226Python compilationsPASS,moment replay exit0 remain final source gate; result-only diffcheck required before publication. Brave/otherstudy untouched.


## Explicit correction-direction native boundary qualified; source-build-only admission

Traced nonlinear_map_probe -> full_nonlinear_checkpoint_probe fixed direction -> four occupation/Jacobian weights -> packed8field checkpoint; independent full_map_segment_analysis repeats the hardcoded formula. Root gap: no native input can request the computed correction. Added separate declared_full_direction IO module, full_nonlinear_direction_probe source variant and explicit makefile rather than editing pinned production code. Native checks version/counts/finitebeta/operator against seed-control, exact payload size, finite candidate/direction, bitwise current candidate incl signedzero, unit infinity norm and padding. No accepted gap overwrite. Source equivalence test confirms only direction input/comments changed; original kernels/accumulation/FD/normalization preserved.

Native fixtures: old direction reproduces frozen full output bitwise; continuous vs persisted32+remainder equal; changed direction rejects restart. Arbitrary signed direction independently matches dense nonsymmetric Jacobian in both orientations. Stalebeta/context/counts/trailing metadata/truncation/candidate/signedzero/nonfinite/padding/zero/nonunit directions reject. Separate source-builder version tightens parent consumed-manifest/guard/deadline/resource checks and requires unchanged902cache qualification. Stale parent bytes/receipt/guard/deadline/consumedmanifest/qualification regressions pass. Code split is native boundary+source build now, independent explicit-direction reader/staging next; no generic refactor or material-admission fallback.

Final237tests PASS26.281s incl native fixture compilation/execution;229maintained Python sources compilePASS; moment_refinement exit0; diffcheckPASS. Earlier full run preceded final parent-guard strengthening and is superseded by this final run. No separate typecheck. Current-state source inspection confirms kernel2 orientation result/public source reportCI46126994654 PASS.

Fresh direction-build001 stage validates qualified parent closure and actual empty-root make plan:20fresh compiles/2links, explicit source paths pinned; no absolute/historical custom objects. Initial compiler-closure check found/usr/bin/clang absent from inherited pins; before any launch added shim and actual xcrun-selected Clang driver, then all compiler/source/archive checks PASS.17distinct archives include explicitly resolved-l devXlib; this count includes that implicit library rather than only .a command tokens. Fresh prospective manifest556pins, plan recorded. Admit source build only120s/quiet120/3GiB, forecast previous7.60056541627273s plus tiny IOmodule; no timing guarantee. Guarded total20590.170895962827s, remaining1009.8291040371732s; worstbuild120leaves889.8291040371732s. Before material pilot require independent explicit-direction reader, candidate/scale/context closure and new microscopic split qualification. No material correction/native action/response admission or budgetincrease. Brave/otherstudy untouched; goal active.


## Declared-direction public source build terminalPASS; actual correction step cost path identified

Direction-build001 guard18686/session27894 terminalPASS4.413896750193089s, individual descendant133152768B, sampled group82149376B. Public/consumed manifest identical, all556pins unchanged, exact20compiler+2link console commands match prospective make plan, only20fresh local custom objects.17distinct declared archives including resolveddevXlib, compiler/tool identities pinned.902unchanged cache controls PASS; qualification/result/executable/module/object/console/plan hashes retained. ExecutableSHA80c6e55df06f7bf3d411fa32843d712832989ec348f485e1aea2f04de90bf3a8. Public result portable_full_direction_build001_result.json is build-only, no microscopic/runtime/full-space/physical flag accepted. An early qualification-result read while watcher was waiting found no file; it was not treated as failure or terminal state; same live session was followed to terminal without restart.

Charged guarded wall20594.58479271302s under21600, remaining1005.4152072869801s. No next native job/retry/budgetincrease admitted. Source gate237tests PASS26.281s,229Python compilationsPASS,moment replay exit0; helper public CI46127521198 onad67046 PASS. Frozen native/readback sources remain unchanged; Brave/otherstudy untouched.

Cost trace identifies a useful next refinement before any microscopic sweep: the existing four batches contain occupation at d0, d0+h*v, d0-h*v and D(d0)*v. For v=correction/maxabs(correction), choosing declared h=maxabs(correction) would let one sweep produce J(d0)*v plus the actual nonlinear residual at the proposed corrected point from saved unnormalized plus-image. This could avoid a second full sweep; current native/checkpoint/reader instead hardcodeh=1e-8 and cannot be silently reused. Need explicit versioned positive finite step input, checkpoint step binding, independent normalized plus/minus residual readback, exact source/correction scale provenance and roundoff difference between h*v and stored correction. This is a prospective test of correction usefulness, still not an unmeasured-complement/full-space certificate. Before any run assess value and new source/reader qualification against the1005s remaining reserve. Full goal/other temperatures/response/uncertainty requirements preserved.


## Explicit correction-sized native step and plus-image readback qualified

Traced existing four batches and checkpoint storage: plus/minus unnormalized images already exist but h=1e-8 is hardcoded by native routine, checkpoint invariant and summary reader. Root missing behavior is requesting the actual correction scale, not another kernel formula. Added separate full_nonlinear_step_probe/full_step_checkpoint/full_step_link versions with finite positive declared step and distinct checkpoint schema/bitwise step restart binding. Frozen direction/native/checkpoint versions unchanged. Same four weights/kernel/accumulation/normalization order; no fallback or public behavior change.

Added correction_image_readback.py independently normalizing base/plus/minus residuals and Jacobian from saved images; checks finite dimensions/state/denominators/padding, original derivative acceptance tolerance and finite gap/residual summaries. A synthetic finite-but-overflowing residual-squared case rejects instead of emitting infinite summary. Separate summary reader binds step control exactly, rejects wrong step and uses streamed binary arrays/digests to avoid tuple-float payload expansion (allocation design, no measured RSS saving). Native fixture at actual5.502435566805578e-10 step matches independent dense nonlinear residual sums in both orientations. Continuous and persisted restart bitwise equal; changed step and old checkpoint schema reject. Invalid zero/negative/nan/inf/trailing step control, corrupted plus-image, shape/denominator/padding/overflow controls reject. Initial narrow fixture loader imported a TestCase class, causing duplicated prior tests; switched to module alias before final gate, no production effect.

Final243tests PASS28.377s including native builds/execution;234maintained Python sources compilePASS; moment_refinement exit0; diffcheckPASS. No separate typecheck. Public prior direction-result CI46127763049 on6a12d8c PASS. Reviewed step/candidate/FD signs, checkpoint state and schema compatibility, normalization and finite/overflow/zero boundaries. More source/readback work remains before any material claim.

Fresh step-build001 prospective566pins,20fresh compiles/2links,17distinct resolved archives incldevXlib; all compiler/source/object/archives checked against immutable pins, no historical custom objects. Stage from qualified direction build with strict consumed manifest/receipt/guard/deadline/resource/902cache controls. Only source build120s/quiet120/3GiB admitted; forecast prior4.413896750193089s, no guarantee. Guarded ledger20594.58479271302s, remaining1005.4152072869801s; worst120leaves885.4152072869801s. Before material pilot need independent explicit-direction/step checkpoint occupation reader, inverse/candidate/scale pin closure and microscopic64vs32+32 qualification. No material sweep/retry/budgetincrease or full-space/physical acceptance. Brave/otherstudy untouched; full goal active.


## Declared-step source build certified; independent checkpoint arithmetic qualified

Step-build001 guard32824/session95118 terminalPASS4.790972708724439s; individual descendant133414912B, sampled group74416128B. Public/consumed manifest identical/all566pins unchanged; exact20compile/2link console commands match make plan,20fresh local objects only,17distinct declared archives.902unchanged cache controls PASS. ExeSHAbab2cde806ab125145a90413d02a9661cd3ef26bbd76c22f4f31b9a5adbb1ee1; executable/module/object/qualification/console/plan hashes retained in portable_full_step_build001_result.json. Build-only; no microscopic split/action/new corrected residual accepted. Guarded ledger charged to20599.375765421744s under21600, remaining1000.6242345782557s. No next native owner/job/retry/budgetincrease admitted.

Added separate step_checkpoint_analysis.py from the frozen structural readback, with explicit candidate-bound direction and declared step. Exact source fields/padding/state shape/schema/context, persisted step and all four occupation/derivative weights are independently checked. Direction payload candidate is bitwise equal to declared source, including signedzero; direction unit/padding/finiteness and strict step metadata verified. Native variable-step fixture readback PASS. Same-size changed occupation weight, wrong persisted step, signedzero candidate mismatch, nonfinite/padded direct direction reject. This module is arithmetic only: owning receipt/evaluation/source-chain certification and normalization-recipe provenance remain to be implemented before a material admission. No old-reader fallback.

Found/closed a new-reader numeric edge: max(existing_error,NaN) can retain the finite existing error because NaN comparisons are false. Finite huge state values can overflow intermediate independent occupation arithmetic; without explicit finiteness this could hide invalid reconstruction. Smallest root fix checks reconstructed values are finite before discrepancy aggregation; it enforces the numeric-domain invariant without changing tolerances or inventing substitute values. Regression uses finite1e308 candidate/xi/weight fields with matching finite persisted state and rejects the nonfinite reconstruction. Frozen historical readers are not edited; actual accepted historical input range/readbacks remain unchanged. Adjacent state/weight/padding/step and overflow boundaries reviewed.

Final243tests PASS29.099s including native builds/execution;235maintained Python sources compilePASS; moment_refinement exit0; diffcheckPASS. Earlier243test28.377s was the source-build gate; this later gate includes the independent checkpoint reader and overflow regression. No separate typecheck. Public source-step helperCI46128222986 on1084b00 PASS. Next bind original inverse result/candidate/correction scale/direction/step into an immutable preparation artifact and evaluation/restart closure, then qualify microscopic64vs32+32 before any complete sweep. The proposed one-sweep plus-image can measure actual correction usefulness; it still cannot certify unmeasured complement/full-space gap or physical response. All scientific requirements and2K/4K preserved; Brave/otherstudy untouched; goal active.


## Candidate/inverse/correction-scale preparation traced and tested

Root missing association: a unit direction plus arbitrary step would not identify the actual verified inverse correction. Added separate prepare_correction_direction.py, reusing frozen inverse owner validation (temporary same-process cwd visit restored by context manager) and exhaustive independent inverse arithmetic, with exact public/consumed manifest, terminal receipt/guard/deadline/resources, raw/recorded result and output checks. It preserves all parent files and candidate bytes, writes normalized correction with step=maxabs(correction), and records source inverse/correction/candidate/output identities and h*v rescaling roundoff in a versioned recipe. Fresh-output requirement and complete immutable parent/runtime-output binding prevent stale reuse. No gap overwrite, speculative substitute correction or physical/full-space claim.

Unit controls pass candidate/payload roundtrip, scale/roundoff and input preservation; invalid dimensions/context/beta/nonfinite/zero/overflow-scale/padding reject before output; stale source receipt/guard/deadline/output/terminal/arithmetic/consumedmanifest reject and cwd ownership restores. Initial mocked owner assertions encountered macOS /var vs/private/var temporary-path alias; canonicalized fixture root only, no production path/ownership policy change. Final246tests PASS29.327s including native fixture builds;237maintained Python sources compilePASS; moment_refinement exit0; diffcheckPASS. No separate typecheck. Public step-reader CI46128690566 ond839ced PASS.

Prospective correction-direction-prepare0011486pins: only90s/quiet120/3GiB preparation admitted, no microscopic kernel. Forecast full inverse validation13.832s+independent readback29.408s plus tiny payload write, about45s, not a bound. Guarded total20599.375765421744s under21600 leaves1000.6242345782557s; worst90 leaves910.6242345782557s. No auto retry/admission/budgetincrease. Next certify terminal preparation and bind recipe/scale/candidate into new step evaluation/restart closure, then microscopic64vs32+32 qualification. Full-space/response/uncertainty/other-temperature requirements remain; Brave/otherstudy untouched; goal active.


## Correction direction preparation001 terminalPASS and independently re-read

Guard54561/session95695 terminalPASS46.14212279161438s, individual descendant238190592B (227.15625MiB), sampled group235618304B. No microscopic kernel call. All1486pins unchanged/public-consumed manifest exact; receipt owner/command/guardv2/deadline90/PASS0/errorNone/resources verified. Frozen source/full residual/build validator and exhaustive all-entry inverse arithmetic replay PASS during owned preparation. Raw result correctly withheld terminal claim; separate public correction_direction_prepare001_result.json adds verified receipt and output/readback hashes.

Independent post-read checked exact source gap bytes, all normalized direction bytes against c/maxabs(c), declared counts/beta/operator/step, original inverse manifest/result/correction hashes, metadata and all recipe/output hashes. CandidateSHA303b379af5a563e82e1a9c54bec0b36fada9ff94cd4622d7e1a83d6df296f3d7 unchanged. Direction/stateSHAbe79499c726033c91e8b1ee8fad0431d8b59a400c165cd6e6e03531f59d2a494; h5.502435566805578e-10Ry, unit infinity norm and zero padding. Observed binary64 maxabs(h*v-c)=5.169878828456423e-26Ry, relative9.395619023046153e-17; this is normalization roundoff evidence, not a full-space gap/physical bound. No gap update or acceptance flags changed.

Charged guarded total20645.51788821336s under21600 leaves954.4821117866413s. No next native owner/job/retry/budgetincrease admitted. Next create immutable step evaluation/restart certificate binding prepared artifact and new source build, then actual continuous64vs32+32. Consider two production row segments for the later complete sweep: prior totalkernelCPU545.615483s plus two native startups forecasts~620s, versus prior foursegment688.877s; this is an unmeasured cost forecast, not a speedup claim. Existing bounded segment cap480s can accommodate forecast~310s halves, subject to actual qualifier cost/pressure/ledger before each separate admission. No segment approved here. Full complement/response/uncertainty/2K/4K remain open; full goal active.

Source unchanged since246tests PASS29.327s,237Python compilationsPASS,moment replay exit0; actual guarded preparation and independent artifact re-read PASS. Helper public CI46129155495 on79344e4 PASS; result-only diffcheck required before publication. Brave/otherstudy untouched.


## Correction-step evaluation identity and immutable preparation reuse tested

Traced missing execution association: native declared-step/checkpoint arithmetic alone did not bind the actual previously verified inverse correction. Added separate correction_direction_artifact certificate, full_step_segment_analysis and stage_full_step_qualification with distinct evaluation schema. Exact producer/current pinned sources, consumed manifest, terminal receipt/guard/deadline/resources, output identities, upstream closure and independently reconstructed candidate/correction normalization are required. The original exhaustive inverse replay remains in guarded preparation; repeating it at each segment adds cost without new input evidence. New certificate reads only the correction block, avoiding an extra full-payload array. Actual existing material preflight PASS2.7161237499676645s/process peak33521664B, separately recorded/excluded from guarded ledger; no controlled before/after memory/speedup claim. Frozen producers/readers unchanged.

Strict new stager checks declared-step source builder and source identities, terminal source build/902 controls and exact seed/preparation before fresh writes. Reader binds all recipe ancestors and their closures/pins, exact preparation copies, native owner/source/geometry/Z/range/controls and independent persisted weights. Real native fixture continuous64 vs32+32 passes. Rehashed changed payload/candidate/step/roundoff, stale receipt/deadline/consumed manifest/closure, wrong preparation/builder, old schema, corrupted checkpoint, missing marker and excessive recorded peak reject. Fixture first reused old synthetic output files and correctly encountered native status=new; test setup removes only its temporary synthetic outputs before executing the new variant. No production output deletion or fallback. Initial narrow command used macOS systemPython3.9, which lacks contextlib.chdir; reran using project's pinned Python3.13. Initial artifact fixture omitted producer-added recipe fields; corrected fixture to match real producer.

Final251tests PASS32.932s including native builds/execution;242maintained Python sources compilePASS; moment_refinement exit0; diffcheckPASS. No separate typecheck. Reviewed immutable source behavior, stale schema, source/correction identity, exact candidate/step, finite state, padding and resource boundaries. New code is a single-purpose evaluation binding slice under700non-test lines. Public previous result CI46129534614 on6eaaf02 PASS. Guarded total20645.51788821336s under21600 leaves954.4821117866413s; no next run/retry/budgetincrease admitted. Next prospective actual-input microscopic qualifier; full production lineage/corrected residual still requires a separate coherent slice. Full-space conditioning, response/uncertainty and2K/4K remain open. Brave/otherstudy untouched; goal active.


## Prospective declared-step microscopic qualification001 admitted

Staged fresh portable-full-step-qualify-001 with1533immutable input pins, exact candidate/source-build/correction-preparation/evaluation binding. Only actual-input continuous64-versus-persisted32+32 qualification is admitted:180s native ceiling,120continuous normal-pressure seconds,3GiB group/workspace caps, one owner, stop own process group on global pressure. Forecast prior fixed-step qualifier36.779333s, not a guarantee; same native four batches/kernel, explicit actual correction direction/h. Guarded wall20645.51788821336s, remaining954.4821117866413s; worst180 leaves774.4821117866413s. No full sweep, automatic retry or budget increase admitted. Success requires terminal matching receipt/allpins, exact source/correction/state, all four image continuous/restart bitwise assertion, independent occupations and no partial full output. Next charge terminal actual and certify before separately deciding any production segment. Full complement/physical response/uncertainty/other-temperature gates unchanged. Brave/otherstudy untouched.


## Actual correction-step qualifier001 terminalPASS

Guard81587/session20323 terminalPASS36.70167237473652s, individual descendant931561472B, sampled group906297344B. All1533pins/public-consumed manifest unchanged; owning command/guardv2/deadline180/PASS0/errorNone/resource receipt verified. Source candidate/geometry/Z, exact accepted preparation/direction/h and evaluation ancestors/closures checked. All four images continuous64 vs persisted32+32 bitwise assertion PASS; root/split state SHA equal; independent weight error6.938893903907228e-18 <=1e-14; partial full-map output absent. Recorded portable_full_step_qualify001_result.json. No full residual, corrected residual, full-space conditioning or physical response acceptance. Guarded total20682.219560588095s under21600 leaves917.7804394119048s. No next native owner/admission/retry/budgetincrease yet.

Production reader/stager version now under test: recursive source/qualification/contiguous-row closure with copied explicit correction state/step/recipe, h-bound fullsummary and original stationary thresholds; independent checkpoint normalization plus actual plus/minus corrected residual summaries. New verifier streams hashes and uses binary arrays instead of tuple-float payload expansion; no controlled RSS reduction claimed. Review found that old generic normalization checks -image/(1+Z)-stored_direction, so compensating changes to stored direction/J action can preserve that relation. New complete correction readback requires final stored direction bytes exactly equal the declared correction direction, not merely normalization agreement. Regression demonstrates compensating shifts pass old normalization but reject new direction identity. Frozen old verifier is unchanged; real historical outputs not invalidated. All four narrow native coverage tests PASS4.897s; full final gate running before any production admission. Full physical/uncertainty/other-temperature requirements preserved; Brave/otherstudy untouched.

Final coverage gate255tests PASS36.891s including native builds/execution;245maintained Python sources compilePASS; moment_refinement exit0; diffcheckPASS. No separate typecheck. Reviewed new coverage/exact correction identity, recursive qualification/state/ranges, candidate preservation, FD signs and plus/minus normalization, stale persisted data and resource limits. Source-only preparation/evaluation helper CI46130434444 on7563a6c PASS; prospective qualifier manifest CI46130479155 on3f53754 PASS. No production run admitted in this checkpoint.


## Prospective correction-step production half001 admitted

Scientific question: does the verified low-rank inverse correction improve the actual full nonlinear residual, and what is the native Jacobian action along that correction? Reduced stationarity, one unrelated probe and arithmetic replay cannot answer this; saved four-batch plus/minus images let one complete sweep answer both without a second full sweep. New strict source/qualification/normalization path passed255tests; actual-input split passed. Staged full-step-segment001 with1557pins, completed64→33408, exact accepted qualifier/preparation/evaluation/state closure. Preflight5.50168599979952s separately observed, excluded from guarded wall.

Only first production half admitted420s/quiet120/3GiB, one owner, stop own group on host pressure. Forecast ~272s kernel plus35s startup ≈310s from prior545.615483s full kernel; unmeasured and not speedup guarantee. Current total20682.219560588095s/21600 leaves917.7804394119048s; worst420 leaves497.7804394119048s, enough for a separately considered second420s segment with77.7804394119048s residual reserve. No auto second-half launch/retry/budgetincrease. Acceptance: terminal receipt/allpins, contiguous source/state/correction identity, independent occupation and image controls. No partial residual interpretation. Complete66867rows and independent base/plus/minus normalization/FD needed before reporting correction usefulness. This cannot establish global contraction/full-space error, response or other temperatures; full scientific scope preserved. Brave/otherstudy untouched.


## Correction-step first production half001 certified

Guard95604/session75981 terminalPASS311.66590004134923s, individual and sampled group peak913653760B. All1557pins/public-consumed manifest and recursive qualifier/preparation/source/state lineage PASS. Completed33408/66867leftrows, no complete output/residual interpretation. Native cumulative kernelCPU275.480512s, explicit-sum discrepancy2.1380466841414147e-16 <=6.1368453348220175e-12; independent occupation error6.938893903907228e-18 <=1e-14. Exact checkpoint state retained; result portable_full_step_segment001_result.json. Independent postread10.033900749869645s separately observed/excluded from guarded-native wall; no whole-workflow timing claim.

Guarded total20993.885460629444s under21600 leaves606.1145393705556s. No next owner/admission yet. A separately admitted second420s half would fit with186.1145393705556s worst-case reserve; actual first-half311.6659s supports about312s forecast, not a bound. Need complete coverage and independent plus/minus/base normalization before interpreting inverse correction. Native host pressure remained normal; repo PUBLIC reverified. Coverage/result CI46130792648 ona7656eb PASS; first prospective half CI46130845870 onc902de2 PASS. Brave/otherstudy untouched; full scientific goal active.

Added a separate bounded-memory frozen inverse action helper for the eventual correction-direction diagnostic, rather than altering the already accepted exhaustive analyzer. Existing original analysis retains all2rank columns (~105.74MiB payload); the next action can instead stream Q/U columns, solve the small nonsymmetric system and independently replay (I-UQTD)answer=rhs using another pair of passes. This trades additional reads for bounded allocations, preserves the original inverse source and uses the established algebraic tolerance. Exact-Fraction dense nonsymmetric/multiple-RHS, pivoting, stale M, singular/nonfinite/shape/overflow and traced-allocation controls PASS. Fixture allocation peak must stay below3/4of524288byte basis payload. This is an allocation control, not a measured material/system memory improvement. No material action/helper admission or full-space error claim; owning full-source/receipt/preparation closure remains required before use.

Final streaming-action gate258tests PASS38.008s inclnative builds/execution;247maintained Python sources compilePASS; moment_refinement exit0; diffcheckPASS. No separate typecheck. Reviewed streamed shapes and column order, Woodbury signs, nonsymmetric pivoting, independent equation residual, stale/singular/nonfinite/overflow boundaries and allocation behavior. Single-purpose helper avoids modifying frozen accepted producers. Current native result remains partial; no conditioned-gap or physical gate changed.


## Prospective final correction-step production half002 admitted

First half/source/state/qualifier certified before staging. Fresh full-step-segment0021577pins, completed33408→66867, exact previous checkpoint/evaluation/candidate/correction lineage. Preflight9.313922042027116s separately observed/excluded from guarded wall. Same scientific question and original thresholds; only final half admitted420s/quiet120/3GiB, one owner, stop own group on host pressure. Forecast313s from first311.66590004134923s for33344new rows versus33459now; forecast, not guarantee. Guarded total20993.885460629444s under21600 leaves606.1145393705556s; worst420 leaves186.1145393705556s. No automatic retry, auxiliary job or budgetincrease.

Acceptance: terminal owning receipt/allpins/source/state/recursive contiguous coverage; all66867rows; h-bound summary and original base residual thresholds; independent base/J normalization, final direction exactly prepared direction, plus/minus actual nonlinear residual/FD controls. Separately compare unchanged base gap/residual block against original accepted full016; different direction/J block is intentional. Only then interpret correction usefulness, preserving the accepted candidate. Neither success nor failure can certify the unmeasured complement/physical response/other temperatures. Brave/otherstudy untouched; goal active.


## Complete correction action805K: actual nonlinear residual improves

Final half002 guard12801/session6193 terminalPASS310.0547899999656s, individual and sampled group peak922468352B. All1577pins/public-consumed manifest and recursive qualifier/first-half/source/candidate/correction/state closure certified. All66867leftrows/67940rightstates complete, both orientations. Checkpoint stateSHAc35061490e26326b28b51071fdbb84b6a4dbc79ca63e369f01aa19622b33fba0 unchanged. Explicit-sum error3.294348301097205e-16 <=6.9621535069987366e-12; independent weights6.938893903907228e-18 <=1e-14. Native cumulative kernelCPU549.426167s. Production two halves621.7206900413148s, qualifier36.70167237473652s separate. No controlled speedup comparison to older foursegment/different-direction/step build.

Full base gap/residual block exactly matches original accepted full016 bitwise. Independent checkpoint normalization maxdiff0. Full source candidate remains Rinf6.09669437161189e-11Ry, normalizedRMS1.0312693411116765e-6. Actual plus point gives Rinf1.5375314641797623e-11Ry and normalizedRMS2.843395985000644e-7, both original1e-10/1e-5 targets PASS, improvement factors3.965248525736243/3.6268931466168715. Actual minus point Rinf1.1214212172330003e-10Ry fails max while normalizedRMS1.853456444901352e-6 passes; retain sign/falsification outcome. Independent plus/minus FD error7.487899536529063e-10 <=1.9600885669402079e-7; native summary/binary derivative controls also PASS. Final native stored direction is exactly prepared v. No full-space conditioned error or physical response acceptance.

Additional direct reconstruction finds d0+h*v and d0+c bitwise equal across135880entries, even though h*v alone differs from c by previously measured5.17e-26Ry. Actual plus gapSHAc5ad7e2a2d1e18debacd22e4162db2256193b344e29e90cf84e70967d43cc507. Original inverse output identity unchanged/a77c52a8... and included in current manifest closure. No accepted gap file overwritten. Final result portable_full_step_segment002_result.json records all receipts, source/point identities and observed improvement; method CORRECTION_ACTION_805K.md. Independent full postread14.195769042242318s/process peak75923456B observed separately, excluded from guarded-native wall. This does not establish a controlled before/after memory reduction or whole-workflow timing; quiet waits/preflights/other readbacks remain distinct.

Charged guarded total21303.94025062941s under21600 leaves296.05974937059s. All handles terminal; no next owner/auxiliary job/retry/budgetincrease admitted. Code unchanged since258tests PASS38.008s,247maintained Python compilationsPASS,moment_refinement exit0; result/document diffcheck is next publication gate. Latest helper/result CI46131518726 on7e37f98 PASS; prospective final-half CI46131592238 on1d335c8 PASS. Brave/otherstudy untouched; campaign active/incomplete.

The measured useful correction now supports a bounded-memory inverse action on its actual native J action, after proper owning full-source/preparation/receipt closure is implemented. Independent algebra also produced a prospective full-space route: for chosen fixed W and B=I+U W QTD0, set P=QTD0 A0 and C=W(P-QT); then I-B(I-A0D0)=(A0+UC)D0. Two streamed kernel passes could accumulate a full induced row norm without a145383417992byte dense defect matrix. UC has same-side blocks even though A0 is off-diagonal; omitting them is invalid. Exact Fraction control in STREAMED_FULL_DEFECT_ROUTE.md matches all16nonsymmetric entries, q0=195/1952, four same-side entries nonzero. This is algebra on a synthetic4state control, not a Nb bound. A complete second pass must cover all134807^2entries, giving leading contraction estimate2*51*(9085887960+134807^2)=2780399151318flops plus kernels/other work. One rank51-by-active matrix55001256B; simultaneous peak/storage and runtime unmeasured. Radius variation via BA0=A0+UWP and componentwise derivative enclosures, kernel/product/row-sum rounding, eta/ball invariance still required. q<1 atd0 would itself imply finite square B nonsingular. Bounded source-built tile throughput and error-method validity are prerequisites to any full admission/expansion; no budget expansion here. Full functional/current/physical reference/grid/uncertainty/2K/4K/scientific-decision gates remain open.


## Guarded useful-direction inverse runner traced and tested

Previous goal turn classified progress: completed actual full correction sweep, established3.97x max residual improvement with original targets and negative sign control, published b0865d6; goal remains full reliable response, incomplete. Current worktree/source state rechecked. Root missing association: a streamed inverse API alone does not bind the complete actual correction sweep and previously verified inverse. Added correction_inverse_run.py stage/owned-run path with immutable full-source/runtime-output/receipt/recorded-result closure, owncwd/command/fresh-output enforcement, recursive complete accepted base certification, exact recorded certification equality, inverse/preparation/candidate/operator/beta binding and independent reconstructed residuals. No new kernel generation, old-source edit or gap overwrite.

It streams B on J(d0)*v, R(d0+c), R(d0), checking all algebraic residuals and requiring the third answer to reproduce the original accepted source-built Fortran correction before reporting the directional defect/plus residual action. Outputs retain all three answers, metric/identity/errors; raw terminal flag false pending owning guard. This is the base-point frozen inverse, not a new-point inverse or a full-space bound. Readonly kernel/result reuse and bounded columns answer this outstanding test with less allocation than another whole basis payload and no redundant kernel sweep.

Real streamed-solve runner fixtures PASS owner/command/freshness, binary3answer roundtrip/terminal withheld, changed input/native correction, stale consumed parent, changed recorded certification and incomplete coverage/closure rejection. Material provenance certification itself reuses frozen previously tested full validators and still must pass on actual data under the new guard. Final262tests PASS38.291s including native builds/execution;249maintained Python sources compilePASS; moment_refinement exit0; diffcheckPASS. No separate typecheck. Reviewed signs, source counts/beta/operator, closure ownership and stale data, output order, finite shape and native baseline comparison, unchanged public behavior. Under700non-test code lines. Public prior resultCI46132470469 onb0865d6 PASS. No native owner/job/admission yet; ledger21303.94025062941s under21600 leaves296.05974937059s. Brave/otherstudy untouched; all scientific/other-temperature/physical gates preserved.


## Prospective correction-inverse-action001 admitted

Fresh owning preparation1589pins from complete correction sweep002 and its runtime outputs/receipt/result, original inverse/preparation closure and new streamed runner/helper/interpreter. Scientific question: how well does frozen B invert the full Jacobian specifically along the now verified useful correction, and what remains of its action on the actual plus-point residual? Existing unrelated probe and scalar residual reduction cannot answer those two actions; saved images and exact candidate context can, without another kernel sweep. Third baseline action must reproduce accepted Fortran c before trusting diagnostics.

Only this90s pure-Python diagnostic admitted;120continuous normal-pressure seconds/3GiB group/workspace/one owner, stop own group on host pressure. Forecast prior full certification14.195769s plus streamed3RHS action/control, about25s, not a bound or controlled speedup. Guarded total21303.94025062941s under21600 leaves296.05974937059s; worst90 leaves206.05974937059s. No automatic retry/kernel run/budgetincrease. Success requires terminal owning receipt, all unchanged pins/manifest, complete fullsource/candidate/temperature/preparation binding, residual reconstruction, three equation controls and cross-Fortran native baseline. Metrics remain finite directional diagnostics, not a contraction or new-point inverse/full-space gap bound. Full physical/response/discretization/2K/4K scope preserved. Brave/otherstudy untouched.


## Useful-direction streamed inverse action001 certified

Guard33855/session50092 terminalPASS23.520716750063002s, individual and sampled group peak105431040B (~100.55MiB). All1589pins/public-consumed manifest/source/receipt and recursive complete correction/preparation/inverse closure PASS; inputs unchanged. All three independent equation residuals pass:5.801782665404431e-14 <=1.639649808478768e-10,1.1026735598502754e-23 <=3.5273124351480193e-20,2.0691632217329887e-23 <=5.502435566905601e-20. Third action independently reproduces source-built Fortran c within2.481541837659083e-24Ry <=5.502435566905601e-20. Public result correction_inverse_action001_result.json retains strict receipt and output identities. Independent postread checked all pins/receipt, binary shape/finiteness/hash, recomputed directional/plus norms and native correction calibration. No kernel sweep or original seed change.

Directional ||BJv-v||inf/||v||inf=0.6410778371097358. Frozen ||B R(d0+c)||inf=3.5273124350480197e-10Ry, ratio to original correction0.6410456591853905 (~1.56x improvement versus raw residual~3.97x). These are directional diagnostics, not a64% gap error or proof/disproof of global q<1. Missing complement/radius/rounding and all physical-response/other-temperature gates remain open. Reusing saved images and streaming columns kept this diagnostic to~100.55MiB process peak; differing workloads preclude a controlled memory-saving/speedup claim.

Charged guarded total21327.460967379473s under21600 leaves272.539032620527s. All sessions terminal; no next run/retry/budgetincrease admitted. Next assess a better fixed inverse and rigorous norm-method validity/tile cost before expensive full-space admission. Latest source gate262tests PASS38.291s,249maintained Python compilationsPASS,moment_refinement exit0; no separate typecheck. Source unchanged for this result/docs publication. HelperCI46132810239 onf7fdd9d and prospectiveCI46132854664 one59e821 PASS. Brave/otherstudy untouched; campaign active, scientific goal incomplete.


## Saved-action secant inverse diagnostic source checkpoint

Previous turn progress: action001 terminal source/Fortran-calibrated diagnostic published e6aeff2, CI46133492457 PASS; full goal incomplete. Traced limitation: B's compressed model leaves measured useful-direction inverse defect0.6411; scalar residual is not gap-error bound. Implemented separate fixed Bnew=B+(v-BJv)(Jv)^T/||Jv||2^2 diagnostic, minimum Frobenius-norm one-equation update by independent Cauchy–Schwarz derivation. Training exactness is by construction, not acceptance. Original separate native probe and base/plus residual actions provide falsification without new kernel/basis residency; no fullspace, new-point inverse or physical acceptance. Frozen producers unchanged. New own stage/run validates parent terminal/source/output/recorded metrics and full closure, original-probe sign/base association, own command/cwd/freshness and final pins. Six compact answer/factor blocks, no dense matrix.

Exact rational nonsymmetric dense matrix/other RHS/minimal-norm and scaled domain controls PASS, including adversarial training improvement with separate-probe worsening. Runner tests cover stale pins/closure/receipt/metric/base/nonfinite bound, output ordering/terminal withheld and owner/command/final-input changes. Initial system Python3.9 test invocation could not import contextlib.chdir; project Python3.13 succeeds; fixture file handles corrected before final gate. Final268tests PASS38.066s inclnative fixture builds/run,253maintained Python compilationsPASS,moment_refinement exit0,diffcheckPASS; no separate typecheck. Reviewed fit-vs-separate interpretation, signs, native defect-to-action reconstruction, immutable source closure and finite/zero/shape boundaries;150non-test Python lines, single purpose. No material run/admission yet; guarded total21327.460967379473s/21600 leaves272.539032620527s. Brave/otherstudy untouched.


## Prospective saved-action secant001 admitted

Fresh1597pin secant_inverse_action001_manifest.json, source285e13e public, one60s pure-Python run only. Guarded total21327.460967379473s/21600 leaves272.539032620527s; worst60 leaves212.539032620527s. Forecast full-context certification~14s plus pins/compact vector work about20s, not a bound. Saved full images/accepted B actions answer the update and separate probe without a new kernel or basis solve. First sampled pressure1, no active campaign native/guard process found; exact120continuous normal observations still required by guard before launch,3GiB group/workspace, stop own process group on pressure. Brave/otherstudy untouched.

Success requires strict parent receipt/recorded/raw/binary/source closure, original probe base residual equality/sign, fitted equation, terminal own receipt/unchanged pins and independent answer readback. Training improvement is algebraically imposed and insufficient to adopt Bnew; report separate probe and both residual actions even if worse. No native residual sweep, seed promotion, fullspace conditioning/response or budgetincrease admitted.


## Secant001 terminal result: independent probe falsifies update

Guard55025/session12749 terminalPASS21.248003708198667s, individual92323840B (~88.05MiB), sampled group89849856B. All1597pins/source/receipt/public-consumed manifest and complete original/correction/streamed-inverse lineage PASS; inputs unchanged. BinarySHA49cae69eb6b61c54c60bb34e80c41e4763f84d60c0e4dcdd0ef0f55d7c74c59e. Training defect0.6410778371097358→1.1102230246251565e-16 is by construction. Separate original probe0.48070172169141706→15.233333612168108 (~32x worse); base correction5.502435566805601e-10→1.438905105618171e-10Ry, plus correction3.5273124350480197e-10→4.2587019897976185e-10Ry also worse. Reject rank-one candidate for intended unweighted infinity-contraction route: a saved directional defect above1 contradicts that sufficient test on the represented actions. Not a physical impossibility or a full-space certificate. No new inverse or seed adopted.

Independent70digit Decimal readback computes factors from saved v/Jv/BJv and all four dot/update actions, checks every entry. uerror0,wmaxrelative4.449549327964603e-16; action maxerrors[1.1102230246251565e-16,1.7763568394002505e-15,5.169878828456423e-26,5.169878828456423e-26] below respective[3.2792996169575363e-13,3.0407053536766805e-12,1.1004871233611203e-22,8.517404079595238e-23]. Binary finiteness/shape/hash, exact old/current base gap+residual equality, strict terminal receipt and all norm metrics independently read back. Shares native inputs, not kernel/physical validation. Postread4.7563805831596255s/processpeak93552640B observed separately from guarded wall. No controlled before/after memory/timing claim. Public result secant_inverse_action001_result.json and SECANT_INVERSE_DIAGNOSTIC.md interpretation.

Charged guarded total21348.708971087672s under21600 leaves251.291028912328s. All handles terminal; no next material run/retry/budgetincrease. Next bounded source-built tile-throughput and error-validity control for original inverse fullnorm route; avoid more fitted updates unsupported by global evidence. Latest source268tests PASS38.066s inclnative builds/run,253maintained Python compilationsPASS,moment_refinement exit0; result/doconly finaldiffcheck. HelperCI46133944602 on285e13e and prospectiveCI46133984159 ona95c65d PASS. Brave/otherstudy untouched; full response/scientific goal active/incomplete.


## Full-norm contraction tile probe source checkpoint

Previous turn progress: rejected rank-one update against separate full native probe, public7f27443 CI46134385800 PASS; full reliable response remains incomplete. Current tree/receipts/sourceplan rechecked. Traced computational uncertainty: original inverse links accepted public-build reference libblas.a, while full streamed norm needs2.780399151318Tflops; no measured contraction runtime or justified backend choice. Added separate276non-test-line Fortran/Python source-built bounded benchmark and exact rational analyzer/owning runner. Same two real contraction layouts/rank51,256x384/512x768/1024x1024,one warmup/fixed32repetitions; compare identical source/flags against same reference archive versus pinned Mac SDK Accelerate stub. Saves80small-control outputs and54timed samples per library; exact Fraction products/rounding-model controls, full native finiteness, timing/projection separately. No kernel, dense material matrix, inverse/seed change, solver/library replacement or physical bound. Thread variables requested1, actual framework worker count not established; OS/stub/dynamic-binding recorded, system runtime binary not itself pinned.

Fixture exposed zero-tick elapsed time for a single tiny call despite reported1GHz clock. Root cause is operation shorter than observed clock resolution; fixed128fixture repetitions with repeated fresh launches fixes observability, no fabricated minimum or retry, production32unchanged. Native nested internal subroutine syntax rejected during initial compile; moved product to sibling contained routine. Exact signed transpose/no-transpose, all80control/18fixture sample entries, stale format/shape/nonfinite/wrong-value/freshness boundaries and real Mac framework stub/dynamic binding PASS. Owning tests reject changed baseline input/receipt/closure/library, command/final mutation and withhold terminal result. Final274tests PASS37.845s inclnative builds/run;257maintained Python compilationsPASS,Fortran syntaxcheckPASS,moment_refinement exit0,diffcheckPASS; no separate typecheck. Reviewed array/transpose dimensions, exact input generation, bounds vs opaque-library assumptions, timed repeat/layout/output order and baseline/runtime closure. No timing admission yet; guarded ledger21348.708971087672s/21600 leaves251.291028912328s. Brave/otherstudy untouched.


## Prospective tile-BLAS feasibility001 admitted

Fresh44pin tile_blas_feasibility001_manifest.json; exact accepted reference source-build receipt/archive/compiler and current runner/native/analyzer/guard/SDK stub/OS/interpreter sources bind. Source-bound preflight PASS. Current hardware AppleM5,10logicalCPU,34359738368bytesRAM; macOS26.6.2build25G83. Pressure1 and no live campaign native/guard owner found; guard still requires120continuous normal seconds. One90s build-plus-two-backend timing admission,3GiB group/workspace, stop own group on pressure. Forecast15s for compiles, bounded~9Gflop combined repetitions and Fraction checks, explicitly unmeasured;90s hard cap. Guarded ledger21348.708971087672s/21600 leaves251.291028912328s, worst90 leaves161.291028912328s. No retries, fullnorm/kernel pass or budgetincrease.

Acceptance: both fresh executables compile from same source/flags with declared archive/stub, saved exact compile plan/dynamic bindings, both80entry signed rational controls and54sample products pass, valid fixed-shape/repeat timings, strict terminal guard and all unchanged pins. Record requested1thread environment without claiming verified worker count. Projections exclude kernels/IO/radius/row-sum/error controls; no observed end-to-end speedup or conditioned/physical acceptance. Brave/otherstudy untouched.


## Tile-BLAS feasibility001: measured fast contraction candidate

Guard75776/session39304 terminalPASS3.7081837086007s, maximum individual descendant66568192B (~63.48MiB), sampled group41811968B. All44pins/terminalreceipt/public-consumedmanifest, exact compilecommands/output hashes and dynamic bindings PASS. Referencearchive from accepted public build, framework actual runtime via macOS26.6.2build25G83/pinnedSDKstub, AppleM5/10logicalCPU/32GiB/GCC16.2.0. Max covers build+benchmark descendants, no per-library memory/savings comparison. Both80entry signed exact rational controls PASS; maxerror1.737079286361358e-22 vsmaxallowance5.479991460657078e-15, each entry passes own bound. Both54sample products PASS/maxerror1.6201866220578965e-16. Timed sample binaries bitwiseequal; control binaries differ, no full bitwiseequivalence inference.

P/UC rates for256x384:reference4.2588/6.7829,Accelerate293.2946/352.5981GFLOP/s;512x768 reference3.7007/7.1747,Accelerate285.912/321.346;1024x1024 reference3.2879/7.044,Accelerate288.628/285.904. Exact individual values retained in tile_blas_feasibility001_result.json. Contraction-only forecasts490.891/508.783/545.038s versus8.417/9.010/9.694s; ratios58.322/56.470/56.222. Native kernel/time/setup/IO/gathers/absolute row sums/error enclosures/radius all excluded. Current producer32rows, while benchmark sizes imply buffering; actual32-row/buffered layout and memory integration still need qualification. No fullnorm or solver/end-to-end speedup accepted. Accelerate merits prospective integration testing, not frozen producer/library replacement.

Independent postread allpins/receipt/outputshape/hashes/plans/bindings/rational replay; separate active-side dimensional counts give926760571920first+1853638579398secondflops,2.780399151318T total. Projections recomputed from raw times/FLOPs. Postread0.1567553337663412s/processpeak27475968B separately observed/excluded from guarded wall. Public research/evidence/tile-blas-feasibility-001 contains only our generated summaries, synthetic binary input/control/sample arrays, buildplan/bindings/readback/receipt, no third-party archives/frameworks/executables; hashes in publicresult. Added offline committed-evidence Fraction replay test (no Mac/material/timing rerun). Source helper/Fortran unchanged since material manifest; current sourceCI46135078932 on1c44258 andprospectiveCI46135120773 onb210279 PASS. Final narrow evidence/native tests and complete suite running before publication.

Guarded total21352.417154796272s under21600 leaves247.58284520372763s. All handles terminal, no next run/fullnorm/kernel pass/retry/budgetincrease admitted. Next actual32-row versus bounded-buffered contraction qualification and fullnorm error/definition validity before materialpass. Brave/otherstudy untouched; all full scientific/physical/discretization/other-temperature gates remain open.

Final evidence-publication gate275tests PASS38.915s including native fixtures and committed synthetic replay;257maintained Python compilationsPASS,moment_refinement exit0,diffcheckPASS. Native source unchanged since prior syntaxcheck/actual reference+SDK builds. No separate typecheck. Reviewed full changed source/data paths and adjacent invariants: transpose/layout/finiteness/timer resolution, exact input/output comparison, stale provenance/receipt/command/output ownership, portable evidence replay, and conditional forecasts versus unqualified full kernel/physical scope.


## Actual32-row full-defect contraction core passes dense independent oracle

Previous goal turn progress: bounded reference/Accelerate throughput and committed signed arithmetic evidence published f60eb52, publicCI46135532189 PASS. Current clean worktree/source/status checked. Traced exact owning block_linear_operator/native full-step path: K(right,left,orientation), K1 transpose, K2 untransposed, input-column linear weights and output-row1+Z normalization; native leftwidth32/nonunit lower bounds. Buffered benchmark did not qualify those layouts. Added separate streamed_defect_core.f90 for P=QTD A, C=W(P-QT), and every row of (A+UC)D, using actual width<=32. Independent native-left and right-same-side counters reject skipped/overlapped coverage; incomplete P cannot form C. All same-side UC terms retained. No symmetry/exact-AQ/exact-W-inverse assumption. Frozen solver/kernel/input/library paths unchanged.

Smallest coherent new path retains existing producer geometry and bounded work rather than buffering256+rows or allocating N². Largest prospective left defect work payload34510592B (~32.91MiB), normalized cross tile17392640B (~16.59MiB); these are dimensional counts, not measured materialRSS. Full input/coefficient matrices/native kernel/logical/expression/library/allocator overhead excluded; whole peak unqualified. Compact active ordering requires explicit source-bound padded basis/derivative adapter, not implemented/accepted here. Ordinary float row sums are diagnostic only: kernel/replay/error, product/sum rounding, D radius and eta/ball proof remain open.

Native fixture35/39sides,rank3,real32blocks plus3/7partialtails, native nonunit lower bounds, signed unequalK1/K2, nonuniformZ/weights/Dinclzeros, arbitraryQ/U/W. Separate Fraction oracle constructs full B and J then dense I-BJ, not expectednorm via(A+UC)D. All222P/222C/74rownorm outputs match tight floating controls; both same-side blocks nonzero. Generic BLAS link and explicitMacSDKstub link pass; these are link configurations, not claimed independent Mac implementations. RejectionsPASS: skipped/duplicate/stale P, incomplete C formation, nonfiniteblock/shape/invalidnormalization,width>32,stale/repeatedleftrows,repeatedrightcolumns,omittedrightsamesidecoverage; no output admitted for invalidcase. Own scratch sequence-association syntax probe generated t.mod, moved only that own artifact to/tmp; rejected combined command containing rm-f did not execute and was replaced by safe own-artifact rename/apply_patch. No unrelated files changed.

Checks: narrow3PASS5.468s; complete `/opt/homebrew/opt/python@3.13/bin/python3.13 -m unittest discover -s research -p 'test_*.py'`278PASS42.086s inclnative builds/run;258maintained Python compilationsPASS;gfortran-O2-ffp-contract=off-fcheck=all-ffree-line-length-none-J/tmp-fsyntax-only for new core/fixturePASS;moment_refinement exit0;diffcheckPASS; no separate typecheck. Reviewed compact layout, native offsets/leading dimensions, both kernel signs/weights/Z, complete row/column accounting, finite/zero derivatives, stale/partial coverage and no fullcertificate claims.213non-test Fortran lines. No material run/admission or budgetincrease: guarded total21352.417154796272s/21600 leaves247.58284520372763s, all owners terminal. Next compact/padded source bridge and fresh source-built native selected-tile qualification before fullpass. Brave/otherstudy untouched; full scientific goal active/incomplete.

### 2026-11-28 10:55 UTC — compact state bridge source checkpoint

Traced padded native Q/U/state through the active32-row defect core: inactive
left-band padding must be removed before right-band indexing. Added a separate
column-streamed adapter and strict source-bound native reader; frozen producers
unchanged. Stored W is calibrated on both sides and against saved action fixtures.
Six new tests include exact dense B and bitwise native readback, nonzero harmless
padding, stale/schema/shape/context boundaries and source receipt mutations.
Full discovery284PASS42.456s; compile262Python filesPASS; gfortran -O2
-ffp-contract=off -fcheck=all -ffree-line-length-none -J /tmp -fsyntax-only
research/compact_defect_io.f90 PASS; moment_refinement.py exit0; diffcheckPASS.
No configured separate typecheck. No material time charged at this checkpoint.
[Method](research/COMPACT_DEFECT_STATE.md). No full norm/error/physical acceptance.

### 2026-11-28 — prospective compact preparation001 admission

Public source991b862;1598input pins, accepted correction-inverse-action001 parent.
Fresh raw/compact-defect-prepare-001; own90s deadline,120continuous normal-pressure
seconds before launch,3GiB group/workspace caps. Source/basis preparation and
three saved-action calibrations only; no native kernel pass or seed promotion.
Charged total before launch21352.417154796272s/21600, remainder247.58284520372763s.
Worst90s leaves157.58284520372763s; no budget expansion. Pressure1 and no own
live solver/watcher observed before admission. Brave and other study untouched.
[Manifest](research/compact_defect_prepare001_manifest.json). All terminal
receipts and output hashes must be checked before any result acceptance.

### 2026-11-28 — compact material preparation001 accepted

Guard terminalPASS24.014388291630894s; peakindividual/group102563840B
(~97.81MiB),90s cap. All1598pins, identical public/consumed manifest, exact
command/cwd/guard/deadline and terminal watcher checked. Every output size/hash
and all102Q/U columns independently read back bitwise against padded source.
Three chosen-W saved-action maxerrors1.1102230246251565e-15,
3.618915179919496e-25,5.169878828456423e-25 each below registered bound.
MW-I/WM-I maxerrors2.3395198524890325e-14/4.497899109916735e-14.
Active134807vs padded135880; basis binary110002512B vs110878080B. This is
a modest padding saving and streamed preparation, not a controlled RSS speedup.
No seed/inverse promotion, native material tile, full norm, error/physical acceptance.
Charged total21376.431543087903s/21600, remainder223.56845691209674s. No budget expansion.
Public source991b862 CI46137422272PASS; admissiond11742f CI46137448125PASS.
[Result](research/compact_defect_prepare001_result.json). Next integrate the native
producer and qualify selected actual tiles. Brave/otherstudy untouched.

### 2026-11-28 — native/compact selected-tile source bridge

Previous goal turn classified progress: public compact material artifacts/receipt
and saved-action calibration changed authoritative evidence. Current source traces
original initialized driver→run_full_map→build_tile→accumulate_p. Added separate
probe and source link variant; every loaded active gap/xi/dk/Z must match compact
state and independent native D must agree before kernels. Retains native32-row
strides and separate K1/K2, samples direct left/right sums and saves kernels plus
partial P for independent material replay. U/W and then Q released before kernels.
No change to pinned producers or state; no timing/memory improvement claimed.
Fixture uses65left/67right/rank3 and2tiles; exact represented Fraction sums check
all396partial P entries including untouched left column. Ten stale/identity/rank/
geometry/state/D boundaries reject before a kernel file exists. Full suite285PASS
45.301s;263Python compilePASS; compiled actual native probe/reader/core fixture
PASS; moment_refinement.py exit0; diffcheckPASS. No separate configured typecheck.
[Method](research/COMPACT_NATIVE_TILE_PROBE.md). Actual material link/build and
tile qualification remain open. No new guarded material time/admission; total
21376.431543087903s, remaining223.56845691209674s. Brave/otherstudy untouched.

### 2026-11-28 — correct new native probe normalization before material use

Deeper trace low_rank_inverse_driver→reduced_nonlinear_core.occupation_ratio
showed new selected probe used the wrong D convention: saved D differentiates
normalized g=delta*tanh(beta*E/2)/(E*b), b=tanh(beta*abs(xi)/2)/abs(xi),
not dk-weighted occupation. A0 input weights must be dk*b/2, not bare dk.
The first synthetic fixture shared the mistake, so its green tests/CI did not
prove material compatibility. No material admission/build/run used this probe.
Prepared D/W and accepted material artifacts unchanged. Minimal consumer fix
forms the correct weights and independently checks normalized g'; E=0 gives1.
Fixture now compiles/runs the actual frozen derivative producer, with xi=0/E=0
boundaries, then independently checks all396P entries as exact represented sums.
An old weighted-D artifact is explicitly rejected before kernels (11cases total).
Negative-control execution of prior published probe fails at D as expected;
correct-D/bare-dk variant fails exact P (first discrepancy0.04933761893385978).
Corrected full suite285PASS38.911s;263Python compilePASS; real probe/reader/core
and frozen producer compile/executePASS; moment_refinement.py exit0; diffcheckPASS.
No separate configured typecheck. Fixing the consumer preserves the original
scientific operator/inverse, unlike rescaling stored D or refitting W.
No new material time charged;21376.431543087903s total,223.56845691209674s
remaining. Next source-bound material build and selected-tile qualification.

### 2026-11-28 — compact native source-build001 prospective admission

Previous goal turn classified progress: published corrected normalized derivative
and finite-T linear weights with frozen-producer and independent P regression
evidence; public CI46138435970PASS. New source build owner uses qualified parent
portable-full-step-build-001;576pins. Actual dry make plan checks18fresh source
compiles and explicit SDK-before-static-archives link. Exact console/plan, fresh
objects/executables,902cache controls and final input equality required; terminal
receipt separately required before acceptance. Three new focused testsPASS; full
suite288PASS40.777s;265Python compilePASS; native fixturesPASS; moment refinement
exit0; diffcheckPASS. No separate configured typecheck.
Fresh compact-tile-build-001 admits60s source build only, no material kernels;
120quiet seconds,3GiB group/workspace caps. Host pressure1 before admission.
Charged21376.431543087903s/21600;223.56845691209674s remain, worst60s leaves
163.56845691209674s. No budget expansion, Brave/otherstudy untouched.
[Manifest](research/compact_tile_build001_manifest.json).

### 2026-11-28 — compact source-build001 accepted

Guard terminalPASS3.6612219577655196s; maxindividual133087232B
(~126.92MiB), sampled group46383104B,60s cap. Public/consumed manifest
byte equality,576pins, exact command/cwd/guard/deadline and terminal watcher
checked. Fresh18local compiles,2expected executable links and35output hashes
checked; stored dry plan equals compiler console prefix, SDK precedes static
archives. All902unchanged native cache controls bitwisePASS. No historical
custom objects, material kernels or fullnorm accepted.
Public source/admission6a57b38 CI46138786650PASS.
Charged total21380.09276504567s/21600, remainder219.90723495433122s. No budget expansion.
[Result](research/compact_tile_build001_result.json). Next fresh material admission
binds compact preparation001 and the new source-built executable to original
base-state native initialization, then independently checks saved selected tiles.
Brave/otherstudy untouched; no live native owner or watcher.

### 2026-11-28 — selected compact/native material001 prospective admission

Previous goal turn classified progress: actual fresh source build001 terminalPASS,
18compiles/35outputs/902cache controls, public CI46139045561PASS. Current source
traces both accepted build/preparation parents into original native initialization
and the selected32-row probe. Strict accepted/raw/receipt/output/closure evidence
required before directory creation; original gap/grid/temperature/operator checked.
Independent chunked readback uses saved kernels and normalized A0 weights to
check21P samples, all output finiteness, zero unvisited columns and exact native
control multiplicities. Four new regression tests include stale persisted parent
state, corrupted samples/unvisited columns, bad shape/nonfinite/receipt/coverage.
Full292testsPASS40.688s;269Python compilePASS; compiled native fixturesPASS;
moment_refinement.py exit0; diffcheckPASS. No separate configured typecheck.
Fresh compact-tile-material-001:1666pins,90s selected rows1:64 only,120quiet
seconds,3GiB group/workspace caps; pressure1 before admission. Charged before
launch21380.09276504567s/21600,219.90723495433122s remain; worst90s leaves
129.90723495433122s. No budget expansion/full pass, Brave/otherstudy untouched.
[Manifest](research/compact_tile_material001_manifest.json),
[method](research/COMPACT_MATERIAL_TILES.md). No complete P/norm/error/physical
acceptance; terminal receipt and independent saved tile readback required.

### 2026-11-28 — selected compact/native material001 accepted

Guard terminalPASS29.737132583279163s, maxindividual1033355264B
(~985.48MiB), sampled group1033076736B. All1666pins, exact manifest/receipt
command/cwd/guard/deadline, terminal watcher and output shapes/identities checked.
Native state matches and normalized D maxdifference4.440892098500626e-16;
30native controls with exact identities PASS. Independent21saved-kernel P controls
PASS, maxdifference1.1102230246251565e-16, maxerror/bound0.00014883289802275314.
All P/kernel entries finite, unvisited left P columns zero. Separate chunked
postread6.107946458272636s/54394880B, outside native charge.
Kernel CPU intervals0.227426/0.219171s vs contraction0.017620/0.013659s. Kernel
is~93.5% of these selected timer sections, not whole wall or a full-sweep profile.
No controlled speedup or memory-reduction claim. Both kernel orientations and
actual32-row native-to-compact contraction now have material evidence.
Public source/admission0f1bf41 CI46139614699PASS.
[Result](research/compact_tile_material001_result.json),
[interpretation](research/COMPACT_MATERIAL_TILES.md).
Charged total21409.829897628948s/21600; remainder190.17010237105205s. No full P/norm,
conditioned gap error, physical response, seed/inverse promotion or budget expansion.
All owners terminal; next complete-P coverage/checkpointing and explicit full-pass
cost admission. Brave/otherstudy untouched.

### 2026-11-28 — complete-P source coverage and checkpoint layer

Previous goal turn classified progress: selected actual Nb tiles/native D and
21independent saved-kernel contractions accepted, public CI46139920906PASS.
Traced first-pass state: left columns are written once, right columns accumulate
all previous left tiles. Persisting only the last tile or unbound context would
lose/mix that history. Added separate strict checkpoint and ordered native pass
variant, preserving every frozen producer/result. Metadata binds counts/rank,
coverage, opaque context and cumulative CPU; validates exact binary shape, finite
values and zero unvisited columns. Fresh output policy; stale/partial outputs are
not accepted restart sources. Slash/null numeric tokens rejected explicitly.
Qualification mode compares every P bit continuous64 versus32+checkpoint+32 with
cache resets, recording both CPU pairs while full receipt must charge replay.
Synthetic checkpoint35/39/rank3 tests32+3; pass65/67/rank3 tests64+1. Both
continuous/restart bits agree; independent exact dense P controls all entries.
Five focused testsPASS4.700s; final full suite297PASS45.185s;271Python compile
PASS; actual Fortran fixture compile/executePASS; moment refinement exit0;
diffcheckPASS. No separate configured typecheck.357Fortran/make lines including
fixture, one purpose. [Method](research/COMPACT_P_CHECKPOINT.md).
Read goal prompt resource rule: documented measured scientific-value expansion
allowed up to16cumulative hours on credible path, absolute100hours. None admitted
here. Charge remains21409.829897628948s/21600;190.17010237105205s available.
Next implement P dependency fingerprint and immutable parent admission, source
build and guarded material restart qualification before any full pass. No material
complete P/norm/conditioned-error/response acceptance. Brave/otherstudy untouched.

### 2026-11-28 — ordered-P build001 and dependency identity prospective admission

Previous goal turn classified progress: strict checkpoint/pass source, bitwise
continuous/restart and dense-P arithmetic, public CI46140683056PASS. Added new
source build owner without changing pinned selected-tile build: actual dry plan
19fresh compiles,577pins, explicit SDK-first link; exact compiler/plan,902cache
controls, fresh outputs and final input equality required. P fingerprint binds
Q/state/counts/grid/beta/operator/candidate/executable/SDK/platform/normalization
content, not relocation or U/W (which are not in Q^T D A). Caller must independently
validate accepted parents and pins; helper is not itself material certification.
Four new testsPASS; narrow P suite9PASS4.817s; full301PASS44.966s;275Python
compilePASS; compiled native fixturesPASS; moment refinement exit0; diffcheckPASS.
No separate configured typecheck. Fresh compact-P-build-001 admits60s source
build only,120quiet seconds,3GiB caps; pressure1 before admission. Charged before
launch21409.829897628948s/21600,190.17010237105205s remain; worst60s leaves
130.17010237105205s. No budget expansion or material sweep admission.
[Manifest](research/compact_p_build001_manifest.json). Brave/otherstudy untouched.

### 2026-11-28 — ordered-P source build001 accepted and context registered

Guard terminalPASS3.6561458753421903s, maxindividual133152768B
(~126.98MiB), sampled group68927488B. All577pins, exact public/consumed
manifest and terminal receipt/watcher,19fresh object compiles,2expected links,
37output hashes and902bitwise native cache controls verified. Compiler console
prefix equals stored plan; SDK precedes static archives. No historical custom
objects or material runtime accepted. Source/admission77e3c16 CI46141075791PASS.
[Build result](research/compact_p_build001_result.json).
Revalidated accepted preparation/build receipts and file identities; registered
actual P dependency context43be64148f45cab2975254ad80a543945a60423745b226bdbf77a09b8cf79cca.
[Registration](research/compact_p_context001.json) contains source/helper/result
and file identities, normalized convention, binary64 beta and platform. U/W and
paths excluded from mathematical P identity; parent/pin validation still required.
Preflight hashing is separate from guarded native cost, not a full-workflow cost.
Charged total21413.48604350429s/21600; remainder186.51395649570986s. All owners terminal.
No material restart/full P/norm/physical-response acceptance or budget expansion.
Next owning material qualifier must pin/recompute this context and compare
continuous64 versus checkpoint32+32, including saved selected-material P identity.
Brave/otherstudy untouched.

### 2026-11-28 — bounded-memory checkpoint readback component

Source path traced from native checkpoint writer/reader and ordered pass qualifier:
metadata/finiteness alone cannot detect finite corruption in visited P columns.
New independent `research/compact_p_readback.py` checks strict metadata, context,
coverage, shape, finite values, untouched zeros and initial/final tile invariants.
The qualification reader checks both checkpoint records/cumulative timings and
requires the continuous64 payload SHA256 to equal an independently accepted
selected-material P hash. Scans use at most512KiB payload blocks; no pair of
full55MB matrices is loaded. Actual RSS remains unmeasured. Native source and
all earlier pinned producers unchanged. Receipt/closure validation and material
restart admission remain unfinished; this reader returns no terminal acceptance.

Three regression tests include stale persisted schema/context/shape, slash/null
syntax, overflow/nonfinite values, visited corruption, unvisited entries and
initial/final short tiles. Targeted3PASS0.004s. Final full304testsPASS47.727s,
277Python source compilationsPASS, actual Fortran fixtures compile/runPASS via
full suite, moment_refinement.py exit0, git diff --check PASS. No separately
configured typecheck. Public580a7c7 CI46141345023PASS.
No material run/owner or budget expansion; guarded charge remains21413.48604350429s,
remainder186.51395649570986s/21600. Fixtures/postreads are separate costs.
Next: own material qualifier stage with validated receipts/closures/context,
public prospective admission, guarded continuous64-versus32+32 restart and strict
readback against selected material001. Full-P/norm/response remain open.
Brave and unrelated study untouched.

### 2026-11-28 — material P restart qualifier001 admitted

New separate compact_p_material.py traces accepted selected material controls,
preparation and19-compile ordered-P build receipts/closures to registered actual
P dependencies. It recomputes the fingerprint and binds producer/result/file
identities before staging original native inputs, new executable and exact qualifier
controls. Postread requires terminal guard, consumed manifest, complete parent
closure, input/executable copies, native record and streaming checkpoint equality
to accepted selected material001 P hash. Earlier pinned sources unchanged.
Two new regressions cover stale registration, build gate, consumed staging,
over-budget receipt and finite persisted-P corruption. Narrow2PASS0.030s;
full306PASS43.509s,279Python compilationsPASS, actual Fortran fixture build/run
PASS, moment_refinement.py exit0, diffcheckPASS. No configured separate typecheck.

Real preflight reproduced context43be64148f45cab2975254ad80a543945a60423745b226bdbf77a09b8cf79cca.
[Admission001](research/compact_p_material001_manifest.json):1735pins,90s cap,
120continuous normal-pressure seconds,3GiB group/workspace caps, one owner.
Pressure1 observed before admission. Charge21413.48604350429s/21600 leaves
186.51395649570986s; worst90s leaves96.51395649570986s. All continuous/replay
native work charged by actual guarded wall; parent hashing/postread separate.
No full sweep/budget expansion admitted. No material acceptance yet.
Brave and separate study untouched.

### 2026-11-28 — actual niobium restart qualification001 accepted

Source/admission8a3a29c public CI46142133013PASS. Guard observed120continuous
normal-pressure seconds, then native qualifier terminalPASS30.05208083288744s,
maxindividual1076133888B (~1026.28MiB), sampled group1041268736B.
Actual uninterrupted64 versus persisted32+32cache-reset restart matches all bits.
Independent postread validated all1735pins, exact consumed manifest/receipt/watcher,
actual registered context, six output hashes, finite/untouched-column invariants;
final P equals independently accepted selected-material P SHA256
46131b24daf1d2f98d72f59b54cf22fcdf8af52821ffe76cdcca94c7682cb035
across6,875,157binary64entries. Split32checkpoint separately content-bound.
[Result](research/compact_p_material001_result.json).

Continuous kernel/contraction CPU0.4446070000000013/0.03196799999999911s;
replay0.46574799999999783/0.030307000000000528s. Actual guarded wall charges
both modes plus initialization. Independent postread14.913044875022024s and
55492608B (~52.92MiB) separate, not claimed as total workflow cost.
Charge21443.538124337178s/21600; remainder156.461875662822s. All owners terminal.
No code changes after306testsPASS43.509s/279compiles/native fixtures/moment PASS.
Restart now qualified for these material tiles. Full P coverage and independent
saved-action controls, second-pass full-space norm, outward/radius and physical
response gates remain open. No budget expansion/full sweep admitted.
Brave and separate study untouched.

### 2026-11-28 — measured scientific-value expansion and complete P admission001

Previous turn made verified material restart progress; publicf0d1e9c
CI46142396457PASS. Goal prompt explicitly permits4→16cumulative native hours
when measured pilots establish credible science. Raise narrower local ceiling
six→seven hours (25200s), based on accepted full-kernel cost549.426167CPU s,
621.720690guarded two-half cost and new actual64-row restart/independent P equality.
Complete P is prerequisite to full-space defect testing; finite probes cannot
bound conditioned error. A norm>=1 can disqualify this inverse route; <1 still
needs outward/radius/physical gates. This is a testable numerical decision,
not more screening or an assertion of physical success.

[Decision](research/COMPLETE_P_ADMISSION.md) separates measured and projected
10–12min first-pass cost. Charge21443.538124337178s; available3756.461875662822s.
Admission900s leaves2856.461875662822s worst-case, reserving room for separately
reviewed second-pass work. No second-pass/retry/further expansion admitted.
Original historical11357.646588s remains separate; native charge excludes fixtures,
quiet waits and postreads, and is not claimed as full workflow cost.

New compact_p_segment.py revalidates accepted qualifier/parents/output hashes,
restores exact64-row full-P predecessor and continues65–66867 (last19rows).
Acceptance checks exact command/controls/closure/consumed manifest/receipt/watcher,
complete checkpoint, preserved left prefix and actual progress stride/CPU counters.
No independent full-P saved-action or norm claim. Frozen native sources unchanged.
Three new regressions targeted3PASS0.012s; final309testsPASS44.719s,281Python
compilationsPASS, actual native fixture builds/runsPASS, moment_refinement.py exit0,
diffcheckPASS; no separate configured typecheck.
[Manifest](research/compact_p_segment001_manifest.json):1756pins,900s,120quiet
normal-pressure seconds,3GiB group/workspace caps, one owner. Pressure1 observed.
On interruption, only prior accepted64checkpoint can be reused; partial new output
is unaccepted. Brave and other study untouched. No owner started before publication.

### 2026-11-28 — complete material P pass001 accepted; action controls ready

Source/admissiona2bf7e6 CI46142793133PASS. One guard observed120continuous
normal-pressure seconds, then terminalPASS506.08344662515447s. Maxindividual
1053638656B (~1004.83MiB), sampled group1032896512B. Restored qualified64rows
and continued65–66867, last19rows, without approximation changes or full kernels.
Independent readback validated1756pins, exact consumed manifest/receipt/watcher,
controls/input/executable identities, full finite checkpoint, unchanged64-row left
prefix and all66native progress endpoints/monotone CPU/final counters.
[Result](research/compact_p_segment001_result.json):55001256B P, SHA256
1bdfce3d4adff9e8d24010565684b014479c315542e0e07dbe98854569517bd3.
Cumulative kernel/contraction CPU447.4710989999989/29.65157199999919s include
prior64-row counters. New guarded wall506.083s charged in full; no speedup claim.
Postread33.47346162516624s/59834368B (~57.06MiB) is separate workflow cost;
ran concurrently with final unit verification after heavy material owner ended.
Charge21949.621570962332s/25200; remainder3250.378429037668s. All owners terminal.

New compact_p_actions.py streams P chunks and Q columns with independent fsum:
P(Dv)=Q^T D(ADv). Separate owning readback revalidates complete-P result/closure
and accepted older full correction/native-image sweep, binds the same source and
declared direction, obtains ADv=-raw fourth image/(1+Z), removes original padding
and compares all rank components. Finite diagnostic tolerance is not an outward
certificate. Helper/input identities checked before/after; no new kernels needed.
[Method](research/COMPLETE_P_ACTION_CONTROL.md). Exact Fraction fixture for signed
nonsymmetric A/nonuniformQ/D/v distinguishes wrong action, finite corruption,
stale/nonfinite matrices; owner rejects stale/incomplete accepted parent.
Targeted3PASS0.003s; final312testsPASS45.022s,285Python compilationsPASS,
actual native fixtures/buildsPASS, moment_refinement.py exit0, diffcheckPASS.
No separate configured typecheck. Source must be public before material action
readback. No material action/control acceptance yet; full-space norm/radius and
physical response remain open. No second pass or further expansion admitted.
README latest snapshot updated from stale basis-restart history to current
stationarity, restart and complete-P evidence. Brave/otherstudy untouched.

### 2026-11-28 — full P independently checked against saved native image

Source/full-P commitc32fc62 CI46143803600PASS. New separate owning action
readback replays accepted full P result/closure and certifies the original full
native correction-image sweep, same source/geometry and declared direction.
Using ADv=-raw fourth image/(1+Z), all51components of independent fsum identity
P(Dv)=Q^T D(ADv) PASS: maxabsoluteerror1.6431300764452317e-14,
maxerror/diagnostic-bound7.641409651929256e-7. [Result](research/compact_p_actions001_result.json).
All16helper/input/parent/result identities checked before/after; separately checked
serialized51left/right/error/bound entries and current binding identities before
publication. No complete-matrix transpose/allocation or new kernel sweep.
Readback47.81856029108167s, maxRSS118603776B (~113.11MiB), separate workflow
cost from guarded material ledger. No source changes after312testsPASS45.022s,
285Python compilations/native fixture builds/runs/moment refinement PASS.
Charge remains21949.621570962332s/25200;3250.378429037668s remain.
All owners terminal. Directional action is not a full norm or outward certificate;
next separately admitted full-space defect diagnostic must include both orientations
and same-side blocks. Conditioned gap error, physical response,2/4K, grids and
public cold-start gates remain open. No second pass or further expansion admitted.
README current evidence updated. Brave and other study untouched.

### 2026-11-28 — second-pass driver/controls and source build001 admission

Previous full P/native-image control was verified progress;185d785
CI46143964798PASS. Traced (A+UC)D: both cross orientations and both same-side
UC blocks required. New frozen variant compact_defect_native_pass.f90 reads exact
complete-P checkpoint/context, rechecks original state/normalizedD, computes C,
releases P/Q/W, then independently tracks cross-left and same-right coverage.
Saves C, all partial/full rows, six original kernel rows, progress and metadata.
Full native fixture65/67 covers final1/3rows; partial64/64 explicitly NOT a norm.
Every132row checked against independently built denseI-BJ; every396C entry against
Fraction difference; signed nonuniform state, both orientations/same-side blocks.
Incomplete/stale P and invalid stops fail before coefficient output.

compact_defect_readback.py streams C1024columns, independently checks six rows
with fsum/original kernels plus six all-rank C columns. Finite C corruption fails.
Ordinary finite tolerances are not outward bounds. compact_defect_material.py
binds accepted full P and unchanged published saved-action evidence, fresh19-compile
build and merged conflict-free closures, exact controls/receipts/watcher/progress.
Selected64/64only; no silent full sweep. Can save a full sweep if well-separated
independent stored-row diagnostics already reject unit contraction. A pass cannot
establish full contraction; material physics/other metrics remain undecided.
[Method](research/STREAMED_DEFECT_SECOND_PASS.md).

Narrow native/reader2PASS4.735s, build2PASS0.024s, owner2PASS0.008s. Final
318testsPASS49.875s,291Python compilationsPASS, compiled native fixtures/builds
PASS, moment_refinement.py exit0, diffcheckPASS. No separate configured typecheck.
448new non-test code lines, earlier pinned sources unchanged.
[Build001 manifest](research/compact_defect_build001_manifest.json):577pins,
60s cap,120normal-pressure seconds,3GiB caps; build only, no kernels.
Pressure1 observed before admission. Charge21949.621570962332s/25200 leaves
3250.378429037668s; worst60s leaves3190.378429037668s. No material admission,
full second pass, retry or budget expansion. Brave and other study untouched.

### 2026-11-28 — defect source build001 accepted; selected material gate admitted

Source/admission8e19886 CI46144804164PASS. Guard normal-pressure wait then
terminalPASS3.7740026665851474s, maxindividual134643712B (~128.41MiB).
Independent source-build acceptance checked577pins, exact consumed manifest/
receipt/terminal watcher,19fresh compiles,37output hashes, explicit SDK, console/
plan and902bitwise cache controls. [Result](research/compact_defect_build001_result.json).
No kernels in source build. Charge21953.395573628917s/25200;
3246.604426371083s remain. Earlier318testsPASS49.875s/291compiles/native
fixtures/moment PASS remain final source gate; no source edits afterward.

Real stage merges full P/saved native-image controls and new accepted build;
[material001 manifest](research/compact_defect_material001_manifest.json)1824pins.
Only64left/64same-right columns;90s guard,120continuous normal-pressure seconds,
3GiB caps, one owner. Worst90s leaves3156.604426371083s. No full second pass,
retry, new budget expansion or physical result. Complete first64left row sums
and partial right sums plus independent six rows/306C controls will determine
whether a full diagnostic merits its cost; a selected pass cannot certify full
contraction. Above-one stored rows are diagnostic route evidence, not outward
bounds or material failure. All owners terminal before publication; Brave and
other study untouched. Parent hashing/staging separate from guarded native cost.

### 2026-11-28 — independent selected defect rejects current contraction route

Source/admission030e972 CI46145105741PASS. Guard120normal-pressure seconds then
terminalPASS29.39738891646266s. Maxindividual1143193600B (~1090.23MiB), sampled
group901971968B. Independent postread validates1824pins, exact consumed manifest/
receipt/watcher/control/input/executable/fingerprint, four progress records and
six output hashes. All306C samples PASS (maxdifference4.996003610813204e-16),
six independent row sums PASS (maxdifference1.5916157281026244e-12,
maxerror/diagnostic-bound4.964146979004047e-5).
[Result](research/compact_defect_material001_result.json).

Complete left rows1/32/64:272.46338330480893/205.75858845030228/
123.74123328866376. Selected native maximum304.3757525999094. These are far
above the requiredunit contraction threshold. Right samples0.27679/0.22869/
0.17713are partial and cannot qualify right rows. The independently checked
stored complete left rows reject continuing this particular unweighted-infinity
contraction route; adding more rows cannot reduce its maximum. Do NOT launch
full second sweep on current B. No outward certificate or full-space norm claimed;
no conclusion against stationary niobium physics/all inverses/metrics or goal.

C/kernel/cross/same-right CPU0.023023/0.451294/0.055504/0.019086s are section
costs only. Actual native29.397s charged. Postread38.610814957879484s and
62373888B (~59.48MiB) separate workflow cost. Source unchanged after
318testsPASS49.875s/291Python compiles/native fixtures/moment PASS.
Charge21982.79296254538s/25200;3217.20703745462s remain. All owners terminal.
Next inspect saved A-only versus UC contributions and inverse factors to identify
whether original row norms or inverse amplification dominate; not measured yet.
No new kernels, full second sweep, automatic retry or further expansion admitted.
README/CAMPAIGN_STATE updated with negative gate. Brave/otherstudy untouched.

### 2026-11-28 — retained-kernel A-only comparison clarifies the negative result

Read-only check of1824input pins and all material output hashes, followed by
independent fsum on saved K1 rows and compact finite-T weights/D/Z. Complete
left AD-only row sums1/32/64:6.308508191519916/1.4204659137317137/
3.639464127532053; chosen B values272.46338330480893/205.75858845030228/
123.74123328866376. Current B worsens these tested row metrics. Identity B also
failsunit contraction on all three, so disabling the inverse is not an accepted
fix. No claim about full operator/spectral condition or physical response.
Exact reproducible recipe and comparison table added to
research/STREAMED_DEFECT_SECOND_PASS.md. Small-matrix amplification versus
input-subspace mismatch remains unproven; next inspect retained factors/directions
before spending another kernel pass. No new code/native job/budget charge.
Original318tests/291compiles/native fixtures/moment remain final source gate.

### 2026-11-28 — retained-row spectrum prospective diagnostic

Admit one90s retained-input analysis with no new kernel construction or inverse
adoption; details research/RETAINED_ROW_SPECTRUM.md and immutable1839-pin
research/defect_row_spectrum001_manifest.json. Source gate321testsPASS49.854s,
295Python compiles/native fixtures/moment/diffcheck PASS. Separate parent
replay/stage42.795815207995474s. Charged21982.79296254538s/25200 unchanged
until terminal actual. No additional kernel pass or expansion admitted.

### 2026-11-28 — sampled defect spectrum strongly concentrates outside Q

Diagnostic001 terminalPASS6.431358041707426s, peak281575424B (~268.53MiB).
1839staged/1856accepted closure pins and terminal receipt/watcher/output identities
checked. Complete64-row reconstruction matches prior norms; all64 A-only norms,
Gram/eigenpairs/actions and basis checks pass. Leading direction99.9534216%
squared sample Frobenius energy, Q projection squared1.3043278544934174e-6;
three directions99.998419995%. This motivates testing input-basis enrichment,
not an accepted inverse or full-space certificate. Enrich A's input basis with
orthogonalized D*v, since the measured defect acts on gap-domain v through D;
measured Q^T*v overlap does not establish Q^T*D*v overlap. No new kernels/adopted basis.
Details research/RETAINED_ROW_SPECTRUM.md; resultdefect_row_spectrum001_result.json.
Source5444ebf CI46146669175PASS. Charged21989.224320587087s/25200 leaves
3210.7756794129127s. All owners terminal. Next a prospective held-out enrichment
plan; no automatic new pass or expansion. Brave/other study untouched.

### 2026-11-28 — derivative-weighted enrichment preparation admitted

Previous goal turn yielded verified progress (accepted concentrated spectrum).
Now prepare three trial A-input columns from D*v, twice reorthogonalized against
old Q/earlier extras, with independent target reconstruction. No A actions/new
inverse adopted.1857pins,90s/quiet120/3GiB. Charged21989.224320587087s unchanged
until terminal actual. Source324testsPASS50.966s/297Python compiles/native
fixtures/moment/diffcheck PASS. Parent validation/stage2.669517290778458s separate.
See research/SENSITIVITY_ENRICHMENT.md and prospective001manifest.

### 2026-11-28 — mapped directions remain outside old interaction-input span

Preparation001 terminalPASS10.18311733333394s/97304576B (~92.80MiB),1857staged/
1864accepted closure pins and output/receipt/watcher checked. Mapped D*v squared
Q projections5.23e-6/9.63e-7/5.22e-6, orthogonality7.06e-18, target reconstruction
<=3.90e-16. Three trial inputs saved, no A actions/new inverse adopted. This
resolves the derivative-mapping uncertainty in favor of testing enrichment.
Source31bad38 CI46147295398PASS. Charged21999.40743792042s/25200 leaves
3200.592562079579s. All owners terminal; no new native pass admitted. Next path
and prospective held-out rows fixed in research/SENSITIVITY_ENRICHMENT.md.

### 2026-11-28 — joint A-action/extra-P native variant fixture-qualified

Previous turn verified mapped trial inputs, not an adopted inverse. New native
variant processes original two kernel orientations once, producing A*trial and
trial^T*D*A. Every fixture component matches independent dense nonsymmetric
operator for partial64/full65 including final short tile; saved samples and
stale controls/shape checked. Full327testsPASS53.213s,300Python compiles/native
fixture builds/moment/diffcheck PASS. Source/buildcode306lines, frozen producers
untouched. Admit only build001,571pins,60s/quiet120/3GiB; no material kernels.
Charged21999.40743792042s/25200 unchanged until terminal actual.
See research/ENRICHMENT_ACTION_PASS.md and enrichment_action_build001_manifest.json.

### 2026-11-28 — fresh joint-action source build accepted

Build001 terminalPASS3.7499855835922062s/133201920B (~127.03MiB),571staged/
614accepted closure pins,37outputs and terminal receipt/watcher checked.
19fresh compiles,2links,exact plan/console,902cache controls PASS.
Sourcec888baf CI46148038612PASS. No material kernels executed. Charged
22003.157423504013s/25200 leaves3196.8425764959866s. All owners terminal;
no material pass/retry/expansion admitted. Next independent material controls
and selected64-row pilot, preserving partial/full coverage distinction.
Details research/ENRICHMENT_ACTION_PASS.md; enrichment_action_build001_result.json.

### 2026-11-28 — selected joint-action material pilot admitted

Independent scalar saved-row and nine bilinear controls now fixture-qualified,
including altered action/P/kernel/metadata and owner stale/pin/console rejection.
328testsPASS53.222s,303Python compiles/native builds/moment/diffcheck PASS.
Admit only selected64row pilot001,1921pins,90s/quiet120/3GiB, native plus
readback inside charge. Parentstage2.815651709213853s separate. Current
charged22003.157423504013s/25200 unchanged until actual. No full pass/newinverse/
retry/expansion. Build06cccbc CI46148272267PASS. Method ENRICHMENT_ACTION_PASS.md.

### 2026-11-28 — selected joint A/P material path passes

Material001 terminalPASS33.78485658345744s/994099200B (~948.05MiB),1921staged/
1933accepted closure pins, six outputs and terminal receipt/watcher checked.
18saved-row action/9bilinear projection controls PASS, maxerror7.112366251504909e-17,
maxerror/bound7.064800253562975e-5. Ddifference4.44e-16; all finite and unvisited
regions zero. Exactly64rows: complete_A_and_P=false, no adopted inverse or
physical response. Sourcec080ec4 CI46148570348PASS. Charged22036.94228008747s/
25200 leaves3163.057719912529s. All owners terminal. Next separately admitted
full same-context pass, then fixed held-out augmented-inverse test; no full pass/
retry/budget expansion admitted here. See ENRICHMENT_ACTION_PASS.md and
research/enrichment_action_material001_result.json. Brave/other study untouched.

### 2026-11-28 — complete joint A/P pass prospectively admitted

Previous turn was verified material-pilot progress. New complete owner replays
accepted pilot controls, preserves same binary/trials/state, enforces66867rows
and no partial marker.1942pins,900s/quiet120/3GiB. Currentcharged22036.94228008747s/
25200; worst900 leaves2263.057719912529s, no expansion. Parentstage5.363193166907877s
separate.329testsPASS53.835s/305Python compiles/native builds/moment/diffcheck
PASS. Prior result8c1fd24 CI46148893255PASS. See FULL_ENRICHMENT_ADMISSION.md.
No new inverse or full defect sweep admitted.

### 2026-11-28 — complete new interaction actions and extra projection accepted

Full001 terminalPASS507.8289217497222s, individual peak1014677504B (~967.67MiB),
sampled group1022738432B.1942staged/1954accepted closure pins and six outputs/
exact receipt/watcher checked. All66867rows with66progress records/final19rows.
27saved-row/9bilinear controls PASS, maxerror2.5153490401663703e-16,
maxerror/bound0.00014590863190993718. Complete_A_and_P=true; no full defect norm,
new adopted inverse or physical response. Kernel/contraction451.513476/22.361699s
are sections. Sourceba807d7 CI46149069233PASS;329tests/305Python/native fixtures/
moment source gate remains valid. Charge22544.771201837193s/25200 leaves
2655.228798162807s. All owners terminal; no new compute/expansion admitted.
Fixed premeasurement enriched-inverse protocol now public; training and held-out
rows unchanged, any row>=1 rejects candidate for this contraction route.
See research/FULL_ENRICHMENT_ADMISSION.md and enrichment_action_complete001_result.json.

### 2026-11-28 — enriched inverse fixed-row diagnostic admitted

Previous turn accepted complete A/P. New standalone54-column M/W/C and nine
complete old/new row diagnostics match independent dense B/J fixture; reader
checks all M entries, two-sided inverse, six C columns and every saved row element.
331testsPASS53.854s/309Python compiles/native builds/moment/diffcheck PASS.
1958pins,240s/quiet120/3GiB; no new kernels/inverse adoption. Charge22544.771201837193s
unchanged until actual. Parentreplay/stage3.2256356249563396s separate. Anytested
row>=1 rejects this candidate for unweighted contraction; no threshold tuning.
Full-action result6a5ad60 CI46150039062PASS. See ENRICHED_INVERSE_PROTOCOL.md.

### 2026-11-28 — enriched inverse improves rows tenfold but fails held-out gate

Diagnostic001 terminalPASS30.27037683315575s/328024064B (~312.83MiB),1958staged/
1974accepted closure pins, ten outputs/receipt/watcher and all M/W/C/row checks
PASS. New complete row sums11.67–25.69 vsold123.74–272.46, allabove1. Perfixed
protocol this54-column candidate is rejected; no full sweep/inverse adoption.
SmallM singular ratio2328.14 is not full Jacobian condition. Sourceb93c140
CI46150551746PASS. Charge22575.04157867035s/25200 leaves2624.958421329651s.
All owners terminal. Separate saved-direction fsum postread0.27378129167482257s,
all27 Enew*v components<=3.88e-15. Repair annihilates its three selected directions;
remaining errors are material. Original training threshold resolves9directions,
only3used. Further candidate must use training-only selection/fresh heldouts;
no further kernel compute/expansion admitted. Table/recipe ENRICHED_INVERSE_PROTOCOL.md.

### 2026-11-28 — complete original resolved training span preparation admitted

Previous turn verified candidate rejection. Now assess six omitted directions
under original fixed1e-10 eigenvalue rule, using only original training E/eigenpairs
and accepted3trial preparation. No held-out residual input, no new kernels.
New complete holdouts fixed: left66/16717/50150,right2/16985/50955; oldholdouts
remain validation history.1865pins,120s/quiet120/3GiB, no newinverse/expansion.
333testsPASS54.039s/311Python compiles/native builds/moment/diffcheck PASS.
Parentstage4.685455750208348s separate. Charge22575.04157867035s unchangeduntil
actual. Source scope/algorithm in research/RESOLVED_SENSITIVITY_COMPLETION.md.
Rejected result5d51a2c CI46150971899PASS.

### 2026-11-28 — all original resolved trial inputs prepared

Preparation001 terminalPASS21.540965541731566s/119046144B (~113.53MiB),1865staged/
1872accepted closure pins/receipt/watcher/trial hash checked. Six omitted vectors
Gramerror2.58e-7/actionerror1.34e-10; mappedtargets outsideold54span. Orthogonality
<=1.60e-17/reconstruction<=4.08e-16. Nine combinedinputs with old3prefix bitwise
unchanged. No newAactions/inverse. Sourcec33d133 CI46151286367PASS. Charge
22596.58254421208s/25200 leaves2603.4174557879196s. All owners terminal. Next
source/fixture-qualify nine-input joint-action variant and selected material pilot;
no new kernel pass/retry/expansion admitted by this checkpoint. Fresh holdouts
fixed in RESOLVED_SENSITIVITY_COMPLETION.md; old validation history preserved.

### 2026-11-28 — nine-input joint-action variant fixture-qualified/build admitted

Native9-column A/P full/partial/final-short-tile outputs match independent dense
operator; fresh registered kernel indices/corruption and plan/cache/owner tests
PASS.336testsPASS56.762s/315Python compiles/native builds/moment/diffcheck PASS.
Admit sourcebuild001 only571pins,60s/quiet120/3GiB, no material kernels.
Charge22596.58254421208s unchanged untilactual; parentstage/plan0.3315680418163538s
separate. Trialcount9usesfrozenrank<=13core; original physics/contexts unchanged.
See RESOLVED_ACTION_PASS.md. Preparation1da2cb0 CI46151611559PASS.

### 2026-11-28 — nine-input source build accepted/selected pilot admitted

Build001 terminalPASS3.7302835416048765s/133152768B (~126.98MiB),571staged/
614closure pins/37outputs/exact receipt/watcher/plan/19compiles/902cache checks
PASS. Source2a065ba CI46151799590PASS. Charge22600.312827753685s/25200 leaves
2599.6871722463147s. Selectedpilot001 now1929pins,90s/quiet120/3GiB, no fullpass.
Expected54saved-row/81bilinear controls, no complete A/P or inverse acceptance.
337testsPASS54.941s/317Python compiles/native builds/moment/diffcheck PASS.
Parentstage2.1480775829404593s separate. See RESOLVED_ACTION_PASS.md.

### 2026-11-28 — nine-input pilot accepted; complete pass admitted

Pilot001 terminalPASS35.162074375431985s/1019789312B (~972.55MiB),1941closure
pins,54action/81bilinear checks PASS;64rows only, no complete A/P/inverse.
Sourcef2f9fac CI46152124120PASS. Charge22635.474902129117s/25200 leaves
2564.525097870883s. Fresh complete0011950pins/900s/quiet120/3GiB, exactsame
trial/state/binary; parentstage6.06026658276096s separate. No retry/expansion/
fullnorm/inverse admission. Method and stop rules in RESOLVED_ACTION_PASS.md.

Complete-owner final gate:338testsPASS56.945s including native fixture builds;
319Python sources compilePASS; moment_refinement exit0; git diff --check PASS.
No separate configured typecheck.

### 2026-11-28 — complete nine-input pass accepted; sixty-column diagnostic admitted

Complete001 terminalPASS507.71250912500545s/1045757952B (~997.31MiB),1962closure
pins/receipt/watcher/outputs checked. All66867left rows,81action/81bilinear checks
PASS,maxabsoluteerror1.98e-16,complete_A_and_P=true; no inverse/fullnorm/response.
Source449248e CI46152668968PASS. Charge23143.187411254123s/25200 leaves
2056.812588745877s. New standalone sixty-column diagnostic source follows
frozen algebra, fresh registered holdouts and old training-baseline agreement.
Native toy B*J and owner/stale3-column/header regressions PASS. Admit only
diagnostic0011966pins/240s/quiet120/3GiB, no retry/fullnorm/adoption/expansion.
Parentstage4.621996500063688s separate. See RESOLVED_INVERSE_PROTOCOL.md.

Source final gate:340testsPASS58.871s including native fixture builds;323Python
sources compilePASS; moment_refinement exit0; git diff --check PASS. No separate
configured typecheck.

### 2026-11-28 — sixty-column candidate rejected despite direction removal

Diagnostic001 terminalPASS34.69732995843515s/350666752B (~334.42MiB),1982closure
pins,3600Mentries/bothinverseproducts/360Ccomponents/all9rows independentPASS.
Sourcec383d27 CI46153768533PASS. Tested complete rowdefects11.19–25.49>1;
REJECTED for unweighted contraction, no fullsweep/adoption/response. Charge
23177.884741212558s/25200 leaves2022.1152587874418s. All owners terminal.
Separate read-only scalar postread4.84767625015229s/168493056B checks all81
E60*v components on original9rawtrainingdirections <=1.08e-14; no missing selected
direction explains the remaining error. Workflow time separate from nativeledger.
Next diagnose updated original64trainingrows from retained kernels/accepted60U/C,
without a new kernel sweep or automatic adaptive enrichment/budget expansion.
Full table, reproducible postread recipe and limits in RESOLVED_INVERSE_PROTOCOL.md.

### 2026-11-28 — updated training residual diagnosis staged

New separately pinned merged Q60/U60/C60 view leaves physical state bytes and
frozen producers unchanged. Reuse freshly compiled original64row spectrum
program; reader verifies three shared training rows against accepted diagnostic.
Native B*J fixture and stale reference/owner boundaries PASS. No heldout used
for selecting directions. Admit analysis001 only1990pins/90s/quiet120/3GiB,
no kernels/adoption/retry/enrichment/fullnorm/expansion. Charged23177.884741212558s
unchanged until terminal actual. Parent stage/copy2.983929959125817s separate.
Previous result75853d5 CI46154288853PASS. See UPDATED_TRAINING_SPECTRUM.md.

Final source gate342testsPASS58.675s including native fixture builds;326Python
sources compilePASS; moment_refinement exit0; git diff --check PASS. No separate
configured typecheck.

### 2026-11-28 — changed residual training spectrum accepted

Analysis001 terminalPASS6.8599914577789605s/310673408B (~296.28MiB),2007closure
pins and independent checks PASS; shared training row elements maxerror0. Three
updated training directions explain99.9977% energy and have Q60projection²~2e-6;
no global claim/adopted inverse. Sourcecd033f4 CI46154642603PASS. Charge
23184.744732670337s/25200 leaves2015.255267329663s. Admit only updated-trials001
frozen sensitivity preparation90s/quiet120/3GiB, no A actions or native context.
Register next validation left67/22289/55723,right3/22646/56616 before possible
new action/candidate results; fixed reject>=1. Merged analysis view lacks W,
future native context must bind accepted W60 explicitly. Full protocol/results
in UPDATED_TRAINING_SPECTRUM.md. No automatic material pass/retry/expansion.

Trial preparation2007pins, parentstage2.1375870001502335s separate workflow cost.

### 2026-11-28 — updated three-input preparation accepted

TerminalPASS11.727362958714366s/107184128B (~102.22MiB),2014closure pins and
exact receipt/watcher/output hash checked. Three mapped inputs retain>0.9999959
residualnorm outsideQ60; twice MGS ortho<=5.24e-18/reconstruction<=4.00e-16.
Source10d4a79 CI46154938245PASS. Charge23196.47209562905s/25200 leaves
2003.5279043709495s. All owners terminal. No A action/native context/inverse/
fullnorm/physical acceptance. Next distinct native Q60/U60/W60/state and bitwise
P60 composition, then source/fixture-qualify fresh-validation three-input action
variant; compute only three missing A/P actions, preserve old nine. No automatic
material pass/retry/budget expansion. Detailed path in UPDATED_TRAINING_SPECTRUM.md.

### 2026-11-28 — saved sixty-column native context preparation admitted

New bounded-copy/bitwise P51+P9 interleave producer binds updated trial ancestor
to exact accepted inverse60. Native compact reader roundtrip, final short-block/
signed-zero and stale owner/output/input/final-pin tests PASS. Admit preparation
001 only2015pins/90s/quiet120/3GiB, no kernels or adopted inverse. Charge
23196.47209562905s unchanged untilactual. Rootcause missingW in analysis-only
view addressed in a fresh context; original pinned files remain unchanged.
See UPDATED_NATIVE_CONTEXT.md. No automatic material pass/retry/expansion.

Staged preparation0012015pins; parentstage5.193609042093158s separate workflow
cost. Final345testsPASS58.535s including native fixture builds;328Python sources
compilePASS; moment_refinement exit0; git diff --check PASS. No separate configured
typecheck. Previous result04cae1f CI46155235791PASS.

### 2026-11-28 — saved native context accepted; missing-three-action build admitted

Context001 terminalPASS5.344683083705604s/31129600B (~29.69MiB),2029closure
pins and exact receipt/watcher/output checks; Q/U/state and134807P60records
bitwise PASS. Sourcea2b0f3f CI46155593473PASS. Charge23201.816778712757s/25200
leaves1998.1832212872434s. Distinct three-input action driver changes only saved
validation indices; dense native partial/full/final-short-tile A/P and owner/
plan/cache fixtures PASS. Admit sourcebuild001 only571pins/60s/quiet120/3GiB.
Parentstage/plan0.3326021251268685s separate; no material pass/retry/adoption/
fullnorm/expansion. Protocol ITERATIVE_ACTION_PASS.md.

Final source gate349testsPASS59.380s including native fixture builds;334Python
sources compilePASS; moment_refinement exit0; git diff --check PASS. No separate
configured typecheck.

### 2026-11-28 — fresh-validation source build accepted; selected pilot admitted

Build001 terminalPASS3.7617899579927325s/133136384B (~126.97MiB),614closure
pins/37outputs/receipt/watcher/exact19compile-plan/902cache checks PASS.
Source99da752 CI46155982982PASS. Charge23205.57856867075s/25200 leaves
1994.4214313292487s. Admit selectedpilot001 only2085pins/90s/quiet120/3GiB,
64left rows/3newinputs; no complete A/P/inverse/fullnorm/retry/expansion.
Parentstage2.443727749865502s separate. Future full-owner and63-column diagnostic
source/native denseB*J/refbaseline/stale-owner fixtures pass, but no material
admission for them. See ITERATIVE_ACTION_PASS.md/ITERATIVE_INVERSE_PROTOCOL.md.

Final source gate352testsPASS62.006s including native fixture builds;340Python
sources compilePASS; moment_refinement exit0; git diff --check PASS. No separate
configured typecheck.

### 2026-11-28 — fresh-validation pilot accepted; complete missing-action pass admitted

Pilot001 terminalPASS34.390211374964565s/1070481408B (~1020.89MiB),2097closure
pins/receipt/watcher/outputs checked.18action/9bilinear checks PASS,maxerror
2.65e-17,64rows only. Source89aa0ee CI46156382336PASS. Charge23239.968780045714s/25200
leaves1960.031219954286s. Admit complete001 only2106pins/900s/quiet120/3GiB,
samebinary/context/trials/full66867endpoint. Parentstage4.9658134169876575s
separate. No inverse/fullnorm/adoption/retry/expansion; fixed fresh validation
rule remains.352testsPASS62.006s/340Python/native fixtures/moment/diffcheckPASS.
README now includes rejected60candidate and updated training route, without
changing physical claims. Full protocol ITERATIVE_ACTION_PASS.md.

### 2026-11-28 — complete missing actions accepted; sixty-three-column diagnostic admitted

Complete001 terminalPASS503.8569662082009s/1068711936B (~1019.20MiB),2118closure
pins/receipt/watcher/outputs checked. All66867leftrows,27action/9bilinear checks
PASS,maxabsoluteerror1.11e-16; no inverse/fullnorm/response acceptance. Source
89aa0ee CI46156382336PASS; prospective91c9cf1 CI46156763776PASS. Charge
23743.825746253915s/25200 leaves1456.174253746085s. Admit diagnostic001 only2122pins/
240s/quiet120/3GiB, no kernel regeneration/retry/adoption/fullnorm/expansion.
Parentstage2.7602952499873936s separate.352testsPASS62.006s/340Python/native
fixtures/moment/diffcheck PASS; no source changes. Fixed fresh-row rejection
rule retained. Protocol ITERATIVE_INVERSE_PROTOCOL.md.

### 2026-11-28 — sixty-three-column candidate rejected; next no-kernel diagnosis

Inverse001 terminalPASS37.84685945836827s/376487936B (~359.05MiB),2138closure
pins/3969Mentries/bothinverseproducts/378Ccomponents/all9complete rows independent
PASS. But complete rowdefects2.17–5.99>1: REJECTED, no fullnorm/adoption. Source
89aa0ee CI46156382336PASS; prospective9a02395 CI46157793416PASS. Charge
23781.672605712283s/25200 leaves1418.3273942877167s. Separate scalar direction postread
0.4077197499573231s/157728768B finds all27E63*vcomponents<=3.99e-15.
Admit original64training-row E63spectrum001 only2145pins/90s/quiet120/3GiB.
Parentstage2.5737122921273112s separate. Fix top3energy>=0.999/independence gate
and next fresh validation rows before spectrum; no next action/adoption/retry/
fullnorm/expansion. Table and postread recipe ITERATIVE_INVERSE_PROTOCOL.md;
next source/decision ITERATED_TRAINING_SPECTRUM.md.

Final source gate354testsPASS62.722s including native fixture builds;342Python
sources compilePASS; moment_refinement exit0; git diff --check PASS. No separate
configured typecheck.

### 2026-11-28 — remaining training spectrum passes next-input gate

## Terminal diagnosis and next bounded preparation

Analysis001 PASS7.300137249752879s/320372736B (~305.53MiB),2162closurepins.
All64training rows/Gram/eigenpairs/actions independently checked; three shared
training rows reproduce E63 elementwise exactly. Top3energy0.9998948750124026
passes fixed0.999gate; trainingmax5.384062448613881 remains >1, not full norm.
No inverse adoption, outward certification or physical response verified.
Source d14ae9e CI46158429410 PASS. Charge23788.972742962036s/25200 leaves
1411.027257037964s. Saved kernels only; no new kernel computation.

Admit iterated-trials001 only:2162pins/90s/quiet120/3GiB, existing frozen
sensitivity_enrichment.py twice-reorthogonalized D*v against Q63, three inputs.
Previous analogous preparation11.73s/102MiB supports this bounded step.
Worst90s leaves1321.027257037964s. Parentstage2.36657766578719s separate
workflow cost. Require independent mapped inputs, reconstruction/orthogonality
checks; stop on guard/provenance/numeric failure. No material action/inverse/
fullnorm/retry/adoption/budget expansion admitted by this preparation.

### 2026-11-28 — next three independent inputs prepared

## Terminal three-input preparation

Iterated-trials001 terminalPASS12.83519429154694s/113295360B (~108.05MiB),
2169closurepins. Run used guard label analysis (receipt results/analysis),
not prepare; downstream lineage must validate the actual analysis receipt.
Three D*v inputs independent of Q63: residual fractions>=0.9999945818;
maxorthogonality6.426770933584713e-18, maxreconstruction4.0556783570318844e-16.
Charge23801.807937253583s/25200 leaves1398.192062746417s.
No action/inverse/fullnorm/adoption/physics claim. No source changes since
354tests/342Python/native/moment gate. Both low-memory saved-data steps PASS.

Next work is a separately tested context63 producer: preserve frozen context60
producer; use this analysis receipt, accepted iterative-inverse001, and saved
P60+P3 interleaved bitwise to P63. Baseline63 remains within native IOlimit64;
future standalone inverse66 needs an explicit tested bound. Fresh validation
registration above remains fixed. No new kernel pass yet admitted.

### 2026-11-28 — admit saved63 native context only

Traced old producer's nine-column/prepare-label mismatch; new independent
three-column/analysis-label producer preserves pinned history.2170pins,90s/
quiet120/3GiB; currentcharge23801.807937253583s leaves1398.192062746417s.
Stage5.721557749900967s separate. No kernels/fullnorm/inverseadoption admitted.
Protocol research/ITERATED_NATIVE_CONTEXT.md.

Final source gate358testsPASS64.285s including compiled native fixtures;
344Python sources compilePASS; moment_refinement exit0; diffcheck PASS.
No configured separate typecheck. Only saved native-context assembly admitted.

### 2026-11-28 — native context63 assembled with bounded memory

## Terminal context001

PASS5.823133166413754s/31440896B (~29.98MiB),2184closurepins. All134807
projection records replayed bitwise; Q/U/state identity and all file checks
PASS. No material runtime/inverse/physical qualification. Source0e3dd56
CI46159458787PASS. Charge23807.631070419997s/25200 leaves1392.368929580003s.
No new kernels. Next separate action sources retain three inputs and baseline63,
using already registered left68/26747/60181 and right4/27176/61146 validation.
No kernel action admitted merely by this assembly result.

### 2026-11-28 — qualify next three-input action sources; admit build only

Separate iterated_action variants preserve frozen previous producers and change
only preregistered validation rows/owners. Build001571pins/60s/quiet120/3GiB;
currentcharge23807.631070419997s leaves1392.368929580003s; parentstage
0.2006206251680851s separate. No kernel pilot/fullpass/inverse/fullnorm admitted.
Protocol research/ITERATED_ACTION_PASS.md.

Finalsourcegate363testsPASS63.765s including compiled native fixtures;352Python
sourcescompilePASS; moment_refinement exit0; diffcheckPASS. No configured
separate typecheck. Reviewed changed kernel sample indices and matching scalar
reader against dense native fixtures; existing arithmetic/state checks retained.

### 2026-11-28 — fresh third-action build passes; admit selected pilot

## Build001 terminal and selected pilot admission

BuildPASS3.7897315826267004s/133103616B (~126.94MiB),614closurepins/37outputs.
Exact19freshcompiles/plan-console identity/902cachecontrolsPASS. Source7554bbb
CI46159858861PASS. Charge23811.420802002624s/25200 leaves1388.579197997376s.

Admit iterated-action-material001 selected64leftrows only2240pins/90s/quiet120/
3GiB. Parentstage3.3168304581195116s separateworkflow. Previous equivalent
pilot34.39s/~1021MiB supports this bounded kernel test; no lowerpeak claim for
new pilot. Worst90 leaves1298.579197997376s. Require unchanged physicalstate,
native derivative, exact coverage, independent action/bilinear/savedkernel checks.
No fullpass/inverse/fullnorm/adoption/retry/expansion admitted by this pilot.

### 2026-11-28 — third-action pilot passes; complete action admitted

## Selected pilot terminal; complete pass admission

Material001 terminalPASS34.69813733268529s/1077035008Bindividualpeak,
1088716800Bsampledgroup (~1038.28MiB),2252closurepins. All18actions/9bilinear
controls PASS; maxabsoluteerror2.5153490401663703e-17, maxratio
1.2872880529531136e-5, derivative4.440892098500626e-16; unvisited outputs zero.
Source7554bbb CI46159858861PASS; prospective d188d38 CI46160126462PASS.
Charge23846.11893933531s/25200 leaves1353.88106066469s. No lower-memory
claim than previous analogous material runs; saved-file preparations stay small.

Admit iterated-action-complete001 only2261pins/900s/quiet120/3GiB, exactpilot
executable/context/trialidentity, ordered66867leftrows with final19rowtile.
Parentstage5.440120459068567s separateworkflow. Prior complete action503.86s/
~1GiB supports this bounded pass. Worst900 leaves453.88106066469s; further
inverse/fullnorm must use actual terminal charge and separate admission.
Require all27actions/9bilinear controls and complete finite/zero/state checks.
Stop on guard/provenance/numerical failure. No retry/inverse/fullnorm/adoption/
expansion admitted; no physical response claim. Brave/Docker/other study untouched.

### 2026-11-28 — complete third three-input action pass verified

## Complete action001 terminal

PASS559.9092055000365s/1075281920Bindividualpeak/1104265216Bsampledgroup
(~1053.11MiB),2273closurepins; all66867leftrows/final19tile and completefinite
outputs PASS. All27actions/9bilinearcontrols independently checked; maxabsolute
error5.377642775528102e-17/maxratio4.1862495345316915e-5; derivative4.44e-16.
Kernel/contractionCPU494.34948900000006/24.863074000001006s. Source7554bbb
CI46159858861PASS; prospective1dd8fc0 CI46160471321PASS.
Charge24406.028144835345s/25200 leaves793.971855164655s.
This establishes saved three-input actions, not an inverse/norm/physical result.
Next standalone inverse66 source/shape gate remains separate; no fullnorm or
budget expansion admitted. Brave/Docker/other study untouched.

### 2026-11-28 — qualify and admit saved66 inverse diagnostic only

2277pins/240s/quiet120/3GiB. Currentcharge24406.028144835345s leaves
793.971855164655s; worst240 leaves553.971855164655s. Parentstage
4.704810915980488s separateworkflow. Baseline63ancestry/fixed fresh rows,
explicit standalone<=66 bound; unchanged compactreader<=64. No new kernels,
retry/fullnorm/adoption/expansion. Protocol research/ITERATED_INVERSE_PROTOCOL.md.

Finalsourcegate367testsPASS70.628s including compiled native fixtures;
356Python sourcescompilePASS; moment_refinement exit0; diffcheckPASS.
Reviewed changed stage ancestry, fixed fresh indices, native/reader bounds and
baseline checks. No configured separate typecheck. Inverse001 admission above
is now sourcequalified; no further material/native fullnorm admission.

### 2026-11-28 — inverse deadline failed across sleep; saved-data diagnosis only

The original iterated-inverse001 guard is terminalFAIL, not accepted. Receipt
wall646.7322584167123s vs240s deadline, exit-15; no inverse-readback.json.
Native output files were written2026-11-28T16:04:31UTC. Local macOS power log
records maintenance sleep16:04:32UTC and darkwake16:14:44UTC,612seconds later;
receipt16:14:44UTC. The guard uses mach_continuous_time, deliberately including
sleep, and killed its own process group on resumption. This is a sleep-crossing
deadline failure, not evidence of sixhundredseconds of active inverse arithmetic.
The failure and full elapsed charge are preserved. No automatic rerun.

CI640f948 also failed independently because a new stage unit fixture queried
the Mac-only SDK path on Linux. Test-only SDK identity is now simulated for that
fixture; production SDK selection and all pinned numerical sources are unchanged.
That fixture tests provenance/shape rejection, not Linux material execution.

failed_inverse_diagnosis.py reads the existing files without executing or
modifying the native program. It rechecks qualified complete-action ancestry,
exact failed receipt/command/manifest boundary, every source pin, native output
identities, and reruns the independent M/inverse/Csample/everyrow checks. It
creates only a separate diagnosis. Original native_run_accepted staysfalse,
inverseadopted/fullnorm/outward/physics remainfalse. A failed parent is not
passed through accepted(); only the new bounded analysis can pass its own guard.
Viewed native norm values remain unaccepted until readback; no tuning or further
kernel/inverse/fullnorm admission follows automatically.

## Prospective diagnosis001 only

2292pins/90s/quiet120/3GiB; charge25052.760403252058s/25200 leaves
147.239596747942s, worst90 leaves57.239596747942s. Parentstage9.309507208876312s
separate workflow cost. Expected readback~40s/~300MiB based previous63inverse;
no native rerun/kernels. Stop on guard/provenance/numeric failure, no retry/
adoption/fullnorm/budget expansion. Brave/Docker/other study untouched.

Use /usr/bin/caffeinate -i around this single guarded command. The local macOS
caffeinate(8) manual specifies that the idle-sleep assertion lasts only for the
utility lifetime. It does not keep the display awake or change permanent power
settings, and cannot prevent forced/lid sleep. Original continuous deadline and
pressure checks remain unchanged. A separate180s/-w assertion was used only
while the already-running source test suite finished and has exited.

Focused2diagnosis testsPASS0.025s include unchanged original bytes, stale native/
receipt/owner/output/finalpin and nonfailedreceipt rejection. SDK-fixture repair
is included in final369testsPASS81.643s;358Python sourcescompilePASS;
moment_refinement exit0; diffcheckPASS. No configured separate typecheck.

### 2026-11-28 — independent failed-data diagnosis rejects candidate66

## Terminal diagnosis001: reject this candidate, do not run fullnorm

AnalysisPASS44.95085608307272s/135151616B (~128.89MiB),2298closurepins;
original native run staysFAIL/unaccepted. All4356Mentries, bothinverseproducts,
396Csamplecomponents and everyelement/norm of all9complete rows independently
PASS. Mmaxerror8.304468224196171e-14, inverseerror2.2538352134695596e-13,
Cerror2.1163626406917047e-16, rowerror3.0357660829594124e-18. Smallmatrix
singularratio2456.155861472238 is not a globalconditionbound.
Source9a5cf3e CI46195099838PASS including Linux SDKfixture repair.

| Globalrow | E63 rowL1 | E66 rowL1 |
|---|---:|---:|
| 1 | 4.83944673189 | 0.845060014354 |
| 32 | 3.65016262808 | 0.617461690804 |
| 64 | 2.16992207168 | 0.365450318311 |
| 68 | 4.57988383265 | 0.770520500949 |
| 26747 | 2.71765354583 | 2.24650548604 |
| 60181 | 3.71859075793 | 2.75601395159 |
| 66871 | 5.92749042994 | 3.80997637435 |
| 94043 | 5.15288929188 | 2.52925588222 |
| 128013 | 4.62390798151 | 2.13732666242 |

All3training rows<1, but5of6validation rows>=1; REJECT this66candidate for
unweighted infinity contraction. No fullnorm sweep/adoption/outwardcertificate/
physicalresponse. All9rows are now viewed history, never fresh again. This
negative result does not reject niobium physics or all possible norms/methods.

Charge25097.71125933513s/25200 leaves102.28874066487s. Caffeinate utility exited
with the diagnostic; its specific process is absent. Other jobs/assertions,
Brave and Docker untouched. No source changes since369test gate.

Verified pattern: training and nearby left68 shrink to~0.17 of baseline, while
farther left and right validations shrink to~0.46–0.83. Coverage of the first
64left training rows is therefore a plausible limitation, not a proven cause.
A read-only row-coordinate table binds exact state/result hashes and records
xi/dk/Z/D; side/index alone is not a causal explanation. Stop the first64-only
augmentation loop here. Next work must audit available saved-row coverage across
both grids and justify representative training plus separately registered fresh
validation before another costly action run. No new kernel/inverse/fullnorm or
budget expansion admitted. Preserve the actual physical-response objective.

### 2026-11-28 —88same-state kernel rows reusable without new kernels

The first64-left-only augmentation loop is stopped: the accepted read-only
failed-data diagnosis has all3training rows<1 but5of6validation rows>=1. No
fullnorm or new action pass is admitted. The original failed native receipt
staysfailed; no inverse adopted. Broader undercoverage is a hypothesis to test.

Read-only inventory saved_kernel_row_inventory001.json binds four complete
accepted action passes, their actual kernel outputs, metadata and physicalstate.
All four guard/source/output closures rechecked:1954/1962/2118/2273pins. The
four passes contain15unique left and12unique right complete kernelrows; all
repeated rows are bitwiseequal. The original two64training kernel tiles are
pinned by the current complete action closure, have exact32column/2kernel
sizes, preserve the same physicalstate and agree bitwise on overlaps1/32/64.
Combining those rows yields76left+12right=88complete reusable kernel rows.
This counts available data, not88new experiments or fresh validation outcomes.

Inventory extraction0.042733625043183565s, successful fullclosure verification
11.606357040815055s and original64tile inventory0.07355204224586487s are separate
read-only workflow costs; no new kernel calculations. An initial closure lookup
used the wrong original readback filename and was corrected to the owning
producer's enrichment-readback.json before allfour closures passed. No claim
that initial failed lookup constituted verification.

## Next scientific decision

Use the broader saved rows to test whether the remaining error has coherent
input directions across bothgrids, rather than continue fitting the first64.
Qualify a new small analysis producer/fixture if needed; do not silently raise
frozen rank64/row64 bounds. Native candidate66 files remain diagnostic data
bound by the separate independent readback, not an adopted material inverse.
Any derived inputs must pass independent reconstruction/orthogonality checks.

Before evaluating another candidate, register training and fresh validation
separately. All existing saved rows/previous validation are now viewed history
and may only be explicit training/diagnosis. Inspect input state coverage in
energy/quadrature weight and actual layout; index coverage alone cannot establish
representative physics. Include bothgrids, near-Fermi and farther states; choose
future validation using inputs alone and keep outcomes unused for direction
selection. No presumed significance from training energy fractions or sampled
norms, and no fullnorm for a rejected candidate.

No new numerical/native run or budget expansion is admitted by this inventory.
Charge25097.71125933513s/25200 leaves102.28874066487s. A new material run would
require a recorded value/resource decision; preserve the two-week objective,
conditioning, physical-functional and1% uncertainty gates. Source unchanged
since369testsPASS/358Python/nativefixtures/moment; documentation/data only here.

## Broader saved-row spectrum admission

See research/BOTH_GRID_SPECTRUM.md. All88 saved rows form training;12fresh
input-only validation rows registered prospectively. Same-state coverage misses
three right-side strata. New bounded rank66/88row producer and independent
reader qualified:375testsPASS81.280s,362Python compilePASS,moment_refinement
exit0. Small and88row native fixtures independently compare explicit I-BJ.
Only analysis001 admitted:2398pins/90s/quiet120/3GiB; charge unchanged
25097.71125933513s/25200. Estimated arrays below0.5GiB, actual RSS unmeasured.
Fixed next gate atmost6resolved directions retaining>=.999 weighted training
energy plus independent mapped-input reconstruction/orthogonality. No kernel,
inverse, fullnorm, adoption, retry or budget expansion admitted.

## Broader spectrum001 terminal: fixed six-direction gate fails

12.107899541966617s,323158016B individual peak,2398inputpins/2415acceptedclosurepins; independent
readback PASS. Top6 weighted training energy .8140865911933409<.999:
stop proposed augmentation, do not tune rank or launch kernels. Max sampled
row norms left4.55361459025543/right5.121713875012146 reject66candidate.
No fullnorm/conditioning/response accepted;12fresh validation outcomes untouched.
Source3889b87 CI46197098438PASS. Charge25109.819158877097s/25200,
remainder90.180841122903s. Readback/protocol publication only after final
375test/362Python/native/moment source gate; no code changed since gate.
Next source-level assessment: matrix-free residual/response route versus further
low-rank enrichment, requiring a cost and acceptance argument before compute.

## Solver-route audit and rank51 response replay admission

Previous turn is progress: broader saved-row measurement falsified fixed6gate.
Current source trace shows iterative solves regenerate costly kernels and do
not supply the missing full-space inverse/error bound. Four measured batch
passes503.86–559.91s inform conditional scenarios, not a convergence forecast.
No matrix-free pilot or budget expansion. See MATRIX_FREE_ROUTE_AUDIT.md.
Recertified all16full-residual segments and rank51seed before staging a60s
unchanged moment-cache replay,1807pins/quiet120/3GiB. Compare rank38same-support
response and grid discrepancy; no physical or conditioned-error acceptance.
Chargebefore25109.819158877097s; no source edits since final375test gate.

## Rank51 response replay terminalPASS

Unchanged cache/analysis,1807pins unchanged before/after; exact command/cwd/
manifest/guard/receipt/completedwatcher and rank51seed/fullresidual bindings
checked. Wall.8820430827327073s,individual182845440B; sampledgroup misses
short child peak. Sourcefd24f6c CI46197737586PASS. Response+4.15/+3.46ppm
fromrank38, gridspread2.736936%, averagingbound1.60/1.77ppm. No certified
gap radius, physicalresponse,1%totaluncertainty or fullconditioning accepted.
Charge25110.70120195983s/25200 leaves89.29879804017037s. No materialrun
or budgetexpansion. Next trace existing derivative/grid path for controls that
isolate stencil error without silently changing gap assignment or support.

## Same-support stencil replay staging and reader qualification

Previous turn progress: rank51 observable replay measured small basis change
and persistent2.737%gridspread. Input-only strict audits now show32second/
fourthcache compatible,48/64notcompatible. Originalsecond cache and public
capacity32 bitwiseequal. Fourth32 retains DOS/curvature/xi/weights/indices.
Frozen analyser hardcodes results/moment; fourthnative receipt is results/response.
Stage failed beforeoutputs. Add versioned125line explicitlabel reader, preserving
frozen source/numericalbody; actualfile regression covers bothlabels/legacy
equality/singlestate/staleinput/failedreceipt/invalidlabel. Focused10testsPASS
.066s;364Python compilePASS,moment_refinement exit0; finalfullsuite pending.
Only fourth00160s/1867pins/quiet120/3GiB admitted after finalsourcegate.
No new kernels/native executable/budget expansion;charge unchanged.

Full local376test run108.557s failed one unchanged native step fixture with
SIGKILL; narrow3test rerun6.207s failed a different subcase. Kernel/crash record
proves CODESIGNING/Taskgated Invalid Signature; inferred cause is overwrite of
previous fixture executable. No numerical assertion failure established.
No unrelated/pinned fixture edits or signing bypass. Full Linux CI plus focused
Mac reader regressions required for Python-only replay; local failure reported.

Final source gate: full Mac376testsPASS88.773s (secondfullrun, unchangedsource);
prior signature failures preserved, no signing intervention. Sourcef236073
CI46198561738PASS.364Python compilePASS,moment exit0, numericalbody comparison
PASS. Admit staged fourth001 saved-cache analysis only; no new material compute.

## Rank51 fourth-stencil replay001 terminalPASS

Guard1.985196916386485s/181895168B individual peak;1867pins unchanged, exact
owner/manifest/receipt/guard and completedwatcher checked. Fixedgap/support/
DOS/weights/energies/curvature/indices: stencil response+9.2763258/+9.1472471%,
pairedquadrature spread2.85510456%. Averagingbound1.60/1.78ppm remains small.
No1%accuracy/physicalresponse accepted; fourthorder not assumedtruth.
Charge25112.686398876216s/25200 leaves87.31360112378388s. No new material
run or budgetexpansion. Sourcef236073 CI46198561738PASS;final Mac376tests
PASS88.773s/364Python/moment/nativefixtures; no subsequent code edits.
Next trace nested derivatives from existing finerband data on original32nodes
without changing quadrature or gap assignment. Qualify same-grid derivative/
coordinate reproduction first; no p=4 extrapolation from nonmonotonic controls.

## Nested band-mesh mapping source and prospective control

Previous turn progress: fixed51gap stencil sensitivity9.15–9.28% falsifies1%
acceptance from current discretization. Trace native XML/irred expansion and
periodic ordering before using existing64band data at original32points.
New bounded index representation avoids a dense26band energy expansion; exact
coordinate/units/rotation and inversion domain checked. New standalone bridge
uses already brute-force-qualified mesh_equivalence; all indices must agree.
Threecases released32/regenerated32/finer64,1896pins/45s/quiet120/3GiB.
Only mapping admitted after finalsourcegate; no derivative/kernel/gaptransfer
or budgetexpansion. Focused7testsPASS.641s,368Python compilePASS,moment exit0;
fullsuite pending. Charge unchanged25112.686398876216s/25200.

Finalsourcegate383testsPASS83.270s includingnativebuilds;368Python compile
PASS,moment_refinement exit0. No configured separate typecheck. Publish source
and prospective map001 before launch; no code edits after this gate.

## map001 failure: released XML and dense bands are distinct data tables

FAIL2.6861802502535284s/41959424B individual;1896pins unchanged. No case
map created. Released XML1024bandpoints, native dense897; generated pairs
897/897 and6273/6273. Original XMLtable-as-dense assumption false; no tolerance
relaxation/truncation/interpolation. Source10c1f33 CI46199780930PASS.
Charge25115.37257912647s/25200 leaves84.62742087353035s.
Versioned native_dense context/owner explicitly reads native Rydberg data; XML
geometry separate, generatedXML verified independently. Regression differentiates
counts/energies/units;4focusedtestsPASS.005s,372Python/momentPASS; fullgatepending.
Newvalue decision admits only corrected native00145s/quiet120/3GiB aftergate,
not rerun of failed001; allnative indices and897shared bandcontrols required.
No kernel/derivative/gaptransfer/response or budgetexpansion admitted.

Corrected native001 finalsourcegate387testsPASS79.110s/372Python/moment
PASS/nativefixtures.1906pins staged,2.696966958232224s separate workflow.
Publish original failure and new explicit native-dense protocol before launch;
45s/quiet120/3GiB unchanged. No code edits after finalgate.

## Explicit native-dense mesh001 terminalPASS

5.587206999771297s/119046144B individual peak;1906inputpins/1929accepted
closurepins. All327680fullmap indices native/Python match; generated32/64
XMLserialization error0, all897shared sourcepoints pass1e-6Ry withoutshift.
Released XML1024rows remaingeometrymetadata; dense897native rows usedexplicitly.
Originalmap001 stillFAIL. Sourceef19c72 CI46200358343PASS;387tests79.110s/
372Python/nativefixtures/momentPASS; no code edits aftergate.
Charge25120.95978612624s/25200 leaves79.04021387375906s. No next run or
budgetexpansion. Compactmapping qualified, no derivatives/response/gaptransfer
or fullnativeSCTKreader. Next same-grid derivative/momentum reproduction before
finerstencils on originalgap/DOS/quadrature. Physicalgoal remainsincomplete.

Native derivative source trace: documented exact periodic indexing, second/fourth velocity factors, mixed curvature and fractional-to-Cartesian momentum conversion in research/NESTED_BAND_MESH.md. Evidence: retained pinned SCTK calc_d_xi_q, generated fourth-order routine, stdin lines212–213. No numerical job, code change or budget expansion; source preparation continues.

Lazy derivative fixture milestone: new nested_band_derivatives.py implements
native fractional-q second/fourth velocity and unchanged mixed curvature through
periodic lookup. No old pinned source changed. Independent discrete Fourier
symbols check all512points for both orders/mixed direction; wrapping, q scaling,
zero direction, unchanged curvature and stale grid/map controls PASS.
Focused3testsPASS0.044s. Final390testsPASS76.206s (native fixtures included),
374Python compilePASS, moment_refinement exit0, diffcheckPASS. No configured
separate typecheck. No material run or budget expansion;25120.95978612624s
charged/25200 unchanged. Analytic qualification does not prove native material
agreement, derivative convergence or physical response. Next native same-grid
comparison before finer derivative data on fixed gap/DOS/quadrature.

Pinned-native derivative synthetic comparison: generator rejects mismatched
upstream; verified24667byte source SHA2cc0458b...30b80 retrieved for revision
4bc883e5dfd8a2b38f47f2cb6efba26b773d5b33. Only calc_d_xi_q extracted;
substitute modules provide storage, actual arithmetic/finiteQ shift retained.
Reproducible fixture compares all1024states/order,2orders against lazy Python.
Max velocity errors2.22e-16/4.44e-16Ry; curvature4.44e-16, shifted-energy
8.88e-16Ry;1e-12thresholdPASS. Both native builds/runsPASS;2focusedtestsPASS.
Full392testsPASS72.804s;377PythoncompilePASS,moment_refinement exit0,
diffcheckPASS. Fixture costs separate/unmeasured wall/RSS; material ledger
25120.95978612624s unchanged. No scientific accuracy or material acceptance,
no budget expansion. Published source/command/output identities and result.

Prospective original32 sampled derivative control:1937pins staged2.624749s;512fixedpoints x26bands x2orders; native d_et,d2_et,shiftedenergy vs lazy lookup <=1e-10Ry. Forecast<20s/256MiB, hard60s/quiet120/3GiB. Value: material ordering/arithmetic control before finer derivatives; no newDFT/gap/kernel/response. Worstcase total25180.9598s below25200s cap; no expansion. Await finalsourcegate/publication.

Original32 derivative finalsourcegate393testsPASS76.260s;379PythoncompilePASS,moment_refinement exit0,diffcheckPASS; no separate configuredtypecheck. No source edits aftergate. Publish prospective protocol before guarded launch.

Original32 sampled derivative001 terminalPASS5.9222021251916885s,
93634560B individual/87343104Bsampledgroup,1937input/1971acceptedpins.
All13312fixedstates/order pass native-vs-lazy d_et,d2_et,shiftedenergy1e-10Ry;
velocitymax1.11e-16/2.22e-16Ry, curvature/shiftmax3.55e-15Ry. Source7437da5
CI46201599148PASS;393tests76.260s/379Pythoncompile/moment/nativefixtures/
diffcheckPASS. No source changes aftergate. Total25126.881988251433s/25200,
remaining73.11801174856737s. Sampled implementation agreement only, not all
states/derivativeconvergence/physicalresponse. No next run/expansion admitted.
Next finer64energy stencil at original32nodes with fixedgap/DOS/quadrature.

Shared velocity-only refinement source slice: trace directprobe->calc and
compute_dosk->calc plus store_d3k singlestate globald_et; override only after
calc OpenMPloop. Newgenerator+nativeinputloader preserve coarse energies,
curvature,DOS; read directly into d_et. Old pinned sources unchanged.
2focusedtestsPASS.483s includingcompiledinput/stalecontext/truncated/trailing/
NaNcontrols; final395testsPASS73.429s,381PythoncompilePASS,moment_refinement
exit0,diffcheckPASS. No separate typecheck. Not fullmateriallinked/run. No
numericalledgerchange/expansion. Next payloadgenerator, separatebuild,samegrid
cachereplay then finer64velocity with strictsupport/gap/DOS/curvature equality.
Original~39.619scachecost means2runs+setup may exceed73.118s admittedremainder;
prospective measuredvalue/resource decision required before that work.

Velocity payload/build source slice: direct fourthorder4neighbor velocityonly lookup, source-grid step at exact originalnodes, all26bands, one6.5MiBarray.3focusedpayloadtestsPASS.007s;2buildfixturetestsPASS.005s. Separatefullresponse relink prospectively20s/quiet120/3GiB only;2490pins staged3.402762s. Prior analogous1.654s/103MiB;forecast<5s/160MiB. No materialrun/expansion; await finalgate/publication.

Velocitypayload/build finalgate400testsPASS72.638s,385PythoncompilePASS,moment_refinement exit0,diffcheckPASS; no separate typecheck. No source edits aftergate. Publish source and20sbuildadmission beforelaunch.

Nestedvelocitybuild001 terminalPASS1.4526352500542998s/108199936Bindividual,
2490input/2507acceptedclosurepins.4freshcompiles/1link, allcompileflags/native
library/module/source identities and exactgeneratedgeometry/outputbindingsPASS.
Source7815134 CI46202401953PASS;400tests72.638s/385Pythoncompile/moment/
diffcheckPASS; no source edits aftergate. Reused-librarylink only, notcoldstart
or materialresponse. Charge25128.334623501487s/25200,remaining71.66537649851307s.
No next run/expansion admitted. Next same32payload+cache runtimecontrol, then
finer64velocity at original32nodes under unchangedgap/DOS/curvature.

Resource decision: admittedcap25200->26100s(7h15m), current25128.334623501487s.
Conditional expansion authorized by TWO_WEEK_GOAL_PROMPT; no full16hadmission.
Value:9%velocitystencil sensitivity vsppm gapbasis, nowqualifiednative/lazy
mapping/arithmetic+1.453srelink enables isolatedvelocitytest withfixedsupport.
Priorcache39.619s/189MiB. Admitone32payload/controlcache; onlyonPASSone64
payload/cache andreadbacks. Forecast~2minnative, hard30/payload90/cache20/readback
seconds (<5mincombined),3GiB/quiet120, noautorerun or otherstudy/expansion.
2509pins staged3.664222s for same32payload; sourcechecks/publicationpending.

Velocitypreparation finalgate401testsPASS105.884s;387PythoncompilePASS,moment_refinement exit0,diffcheckPASS; no separate typecheck. No source changes aftergate. Publish source/conditionalresource decision and same32payload protocol before launch.

prepare32_001 terminalPASS8.031893291510642s/49872896B (~47.56MiB),2509input/
2517acceptedclosurepins,851968finitevelocities/6815744bytes. Source468976d
CI46202906056PASS;401tests105.884s/387Pythoncompile/moment/diffcheckPASS.
Charge25136.366516792998s/26100. Freshsamegridcachecontrol2521pins staged
.037259s,90s/quiet120/3GiB;forecast<50s/230MiB from39.619s/189MiB prior.
Publish beforelaunch; no source changes aftergate. No64run untilreproduction.

Same32velocitycontrol_001 terminalPASS43.812401708215475s/132661248Bindividual,
123289600Bsampledgroup;2521input/2535acceptedclosurepins. Allraw/averagedcache
fields BITWISEbaselineequal; allassignmentarrays EXACTequal, symmetry/dimensions/
scales equal; nativeconsistency/directfineconservationPASS. Thusmandatoryshared
velocityinput reproduces baseline withzerodifferences, not merelyroundoffbound.
Source468976d CI46202906056PASS;401tests105.884s/387Pythoncompile/moment/
diffcheckPASS; protocol57e6e94 CI46203172164PASS. No source edits aftergate.
Charge25180.178918501213s/26100 leaves919.821081498787s. Conditionalfiner64
payload/cache noweligible, notyetstaged/running; nootherstudy/expansion.
Next isolate64velocity at original32nodes with originalgap/DOS/curvature and
strictsupport checks; physicalresponseuncertainty notyetdecreased.

Conditionalfiner64velocity preparation admitted after samegridbitwisePASS.2535pins,30s/quiet120/3GiB; measuredsame32payload8.032s/47.56MiB, forecast64map+XML<15s/160MiB. All851968order4velocities at original32nodes/all26bands/q=(1e-12,0,0); no newDFT/gap/response. Existing conditional26100scap unchanged,charge25180.178918501213s. No source edits;401testgate/CIvalid. Publish protocol beforelaunch.

prepare64_001 terminalPASS6.883621791377664s/96321536B,2535input/2543acceptedpins; all851968finite order4velocities at original32nodes. Charge25187.06254029259s/26100. Refine64cache2548pins staged.027628s;90s/quiet120/3GiB, forecast<60s/160MiB fromsamegrid43.812s/126.52MiB. Onlyvelocitychanges; requireDOS/curvature/energy/assignment supportexact+nativecontrols. Separate34ishfile(singlecache)inputmanifest for existingrank51reader, boundinfullguardmanifest; no sourcechange. Publishbeforelaunch.

Finer64velocity fixed32cache terminalPASS36.38840987533331s/207536128B individual,2548input/2562acceptedclosurepins. ExactunchangedDOS/curvature/xi/dx/weights/indices/symmetry, intendedvelocitychanges; nativeconsistency/directreferencecontrolsPASS. Charge25223.450950167924s/26100. Separate35filecachemanifest bound byfullmanifest. Stageexistingrank51reader20s/quiet120/3GiB, prior1.985s/173.47MiB, immutablegap303b.../originalsupport; publishbeforelaunch. No codechanged or1%accuracy acceptance.

Frozenrank51/finer64velocity replay terminalPASS1.0280572911724448s/
182665216B,2562pins. Strictsamegap/support/DOS/curvature/energy/quadrature/
assignment controlsPASS; no sourcechange after401testgate. Responses
[.00011102736416628257,.00010791669906579992], changesvs32fourth
[-.005005873205925382,-.004870629451537267]. Pairedgridspread.028415158233227107
stillfails1%target; computedaveragingbounds~1.60/1.78ppm conditional only.
No derivativeconvergence/physicalacceptance. ProtocolCI46203847449/replay
CI46204134154PASS. Charge25224.479007459096s/26100 leaves875.5209925409035s.
Finerchaincost6.883622+36.388410+1.028057s, plus separateworkflowcosts nothidden.
Conditional32/64experiment complete, no further numericalrun/expansion.
Next reconcilepairedresponse by commonenergy/band andthermal/curvatureterms,
includingnative singlestates, before another materialconvergence admission.

Paired-grid decomposition source/preparation: exact qualifiedthermal*rawsecond+curvature*rawcurvature, actualsinglebranch, groups byband/energy/sign/|beta*xi|windows.3focusedtestsPASS incl signedweights/independentstiffness/stalesupport. Value: localize2.84%pairedspread before morematerialcompute. Admitonly20sreadback/quiet120/3GiB aftersourcegate/publication;forecast<5s/256MiB from1.028sbasereplay. Cap26100/charge25224.479007459096 unchanged.

Paireddecomposition finalsourcegate404testsPASS74.996s;389PythoncompilePASS,moment_refinement exit0,diffcheckPASS; no separate typecheck.2570pins staged2.805079s separateworkflow. No source edits aftergate. Publish20sreadback protocol beforelaunch.

Paireddecomposition001 terminalPASS1.2301039998419583s/182140928B,2570pins.
378rows reproducebothqualifiedtotalsEXACTLY; paireddiff3.1106651004826527e-6.
Thermalvelocityterm100.000038% ofnetdiff; curvature-.000038%. Band7+106.2215%,
band6-6.2202%; >99.99% in|xi|<=10kBT; native-single-.001319%. Signedshares
are algebraic/cancelling, not errorprobabilities/causalproof. Sourcef013923
CI46204732651PASS;404tests74.996s/389Pythoncompile/moment/diffcheckPASS;
no sourcechangesaftergate. Charge25225.70911145894s/26100, remaining
874.2908885410616s. No next run/expansion. Next commonenergy/band centered
coefficient-moment split to distinguish meangapweight/angularcorrelation before
furthergap/angulargrid work. Physical/conditioning/1%acceptance stillopen.

DOScentered coefficient/moment source diagnostic: positive nativeDOSweightedmean coefficients, signedrawmoments, symmetricpairedproduct identity pluscenteredresidual, unmatchedbins andnative singlesseparate.3focusedtestsPASS incl zero-summoment/layout/staleinvalidweights. Admitonly20sreadback aftergate/publication,forecast<5s/256MiB from1.230s/173.7MiBprior. Cap26100/charge25225.70911145894 unchanged; no newmaterialsolve or errorbound.

Coefficientmoments finalsourcegate407testsPASS86.811s;391PythoncompilePASS,moment_refinement exit0,diffcheckPASS; no separate typecheck.2572pins staged3.346518s separateworkflow. No source edits aftergate. Publish20sreadback protocol beforelaunch.

Coefficientmoments001 terminalPASS1.4157124585472047s/181583872B,2572pins.
330energy/band/term rows andallproductidentitiesreconcile; BOTH fulltotalsEXACT.
Under preregisteredDOScentering, paireddifference73.69166%centeredproduct,
26.30653%meancoefficient,.0031337%momentmarginal,-.001319%native-single,0unmatched.
Band7thermalmomentmarginalnegligible; this localizes coefficient/angularweighting,
not physicalcause/errorprobabilities. Source1c1a3d0 CI46205365605PASS;
407tests86.811s/391Pythoncompile/moment/diffcheckPASS, no codeeditsaftergate.
Charge25227.124823917486s/26100 leaves872.8751760825144s. No nextrun/expansion.
Nexttraceangular gap/operator microscopicinput requirements andexactreuse before
refinement; response-onlyMOMENT_GRID doesnotqualify newequilibriumoperator.

### Angular input feasibility trace001 (read-only)

All26 releasedelph headers8^3/bands6–7/3modes; exact source identities recorded
in research/angular_input_trace001.json. Owning equilibrium/native slab path
ties angular gapstate and interaction grid. Response-only refinement doesnot
refine that operator; upstream _f interpolation is in another branch and not
a qualified two-sided equilibrium solver. Distinguish quadrature of a declared
interpolated8-grid model from microscopic input-grid convergence. Neither
newsolve nor upstream regeneration admitted. Next audit shifted/unshifted
interaction geometry/symmetry. No nativejob or densearrays; nativecharge
unchanged25227.124823917486s/26100. Workflow audit time unmetered and excluded
fromguardednativeledger. Sources unchanged; prior407test gate retained.

### Cross-grid geometry001 admission

Admit fresh compiled unchanged k_kplusq_sym vs exact doubled-integer geometry
on26releasedq/48rotations/all512cells, both explicit time-reversal settings.
Actualcell and Cartesian-q transform required; portablebody exactequal upstream.
All nativecounts/indices exact and all262144crosspairs covered percase orFAIL.
Forecast<30s/256MiB, hard60s/3GiB/120squiet. Within existing26100s cap;
no gap/interactionvalue/kernel/response run, no further expansion. Source/test
verification workflow cost separate from charged guarded native run. See
research/ANGULAR_INPUT_FEASIBILITY.md for preregistered scope and stopping rule.

### Cross-grid geometry001 terminalPASS

6.314735375344753s/68665344B(65.48MiB);425pins/441acceptedclosure.
BothTRsettings:all nativecounts/indices EXACT vs doubledintegerreference;
638976/1277952assignments,262144pairs covered, multiplicity1–8/2–16;
actualcell coordinateerror1.11e-16; portable/nativebody exact. Nointeraction
values/gap/kernel/response evaluated. Tested origin/sign/index mismatch ruledout.
410tests75.772s/394Pythoncompile/moment/diffcheckPASS. Source4da07ae
CI46206447001PASS;protocol8a4f0fa CI46206470400PASS. Source unchangedaftergate.
Charge25233.43955929283s/26100 leaves866.5604407071696s. Workflow outside
nativeguard ledger remains separate/unmetered. No nextrun/expansion admitted.
Next trace nativeinterpolation exactcoarsenodevalues before an off-grid
energydependent gap-equation extension pilot. Stockdeltaf zeroenergy/output
and frequencyinterpolation semantics are not a finer equilibrium certificate.

### Coarse interpolation coefficient001 admission

One fresh build+native normalized-coefficient replay, all512coarse targets,
512partners,512*26compactsource slots/pair, bothTRsettings. Exactinteger
A*sumB-B*sumA==0 atdyadicnodes; positive normalizers; weights0/1;
originalassignmenttotals mustequal geometry001. NoDFTpayload/Z/gap/response.
Forecast<120s/256MiB hard180s/3GiB/120squiet; within remaining866.5604407071696s,
no expansion. Pinned unchanged fournative routines plusstorage/driver only.
This is mathematical coefficientreproduction, not realpayload rounding or
microscopic convergence. See ANGULAR_INPUT_FEASIBILITY.md preregistration.

### Coarse interpolation coefficients001 terminalPASS

28.39271654142067s; native116.25MiB/group142.46875MiB.446pins/462closure.
All6979321856 normalizedinteger coefficientcrossproducts EXACTzero, bothTR,
all512targets/512partners/13312sourceslots; positive normalizers andweights0/1.
Original/interpolatedcontributions638976/30670848 and1277952/122683392.
Qualifies mathematical coarse-node linearcoefficients for arbitrarycompactinputs;
not floatingpayload/Z/map/offgrid/physicalresponse. NoDFTpayload orsolve.
412tests75.581s/397Pythoncompile/moment/freshFortranbuild/diffcheckPASS.
Source845f059CI46207164577PASS, protocol1cbc310CI46207187164PASS.
Nativecharge25261.83227583425s/26100 leaves838.167724165749s; outsideguard
workflowcost separate/unmetered. No nextpilot/expansion admitted. Nextsource
trace and preregistration for exactcoarsepoint NONZEROenergy interaction/Z/map
rowcontrol against fixedrank51/8.05K evidence before offgridfield interpretation.

### Energy-dependent field source trace and row registration001

Frozen metadata-only rowselection: left90/100/111 atcell1 and66810 atcell512,
band7, allnonzeroenergy/positiveweights/resolved. Saved fullmap/sourcecontext
hashes and exactstate fields checked; selected normalizedmap independently
reconciles to unnormalizedimage/(1+Z). No new native result/stationarity proof.
Source trace found real channel boundary: gap-only saved reader retains pairing
but new Z requiressecond transformedSFchannel. Proposedselectedband BOTHchannels
55,377,920B vs fullZ1,439,825,920B; arithmeticlayout projection, not measuredRSS.
Preserve whole-input transformedhash and allpartnerbands. No reader changed yet.
Next small source-only selectedbandreader/nativefield controls per
research/OFFGRID_FIELD_PILOT.md; no numericalrun/expansion admitted. Nativecharge
unchanged25261.83227583425s/26100; preparation/test workflow separate/unmetered.

Rowregistration/sourcepreparation finalgate:415tests74.175s/399Pythoncompile/
moment_refinement/diffcheckPASS. Existingnativefixtures included; no newFortran
code or nativejob. No executablechangesaftergate.

IndependentLinuxCI46208020938 forsource0669352 PASS; publiccheckoutclean
before this documentation receipt. No code or nativeledger changes.

### Selected-band two-channel reader001 admission

New narrow reader preserves oldrecord/hashinterfaces, transforms allbands,
retains BOTHchannels for targetband7/allpartnerbands. WholetransformedrealSHA
mustmatch7b304e91…; selected55,377,920B mustmatch independentPythonraw-slice
SHA andnativeselectedSHA. Nativefixtures testdataandallhashinputbytes; capture
backendNOTcryptoqualification. Testscoverlzbranches/stale/corrupt/truncated/
extra/nonfinite/wronghash/domain. Fixtureoffsets corrected beforematerialrun.
One fresh sourcebuild+READ, noZ/map/field/solve. Forecast<30s/256MiB,
hard60s/3GiB/120squiet; withinremaining838.167724165749s, noexpansion.
No oldreader/source changed. See OFFGRID_FIELD_PILOT.md admission.

### Reader001 failure: file-ID ordering boundary

Failed material read2.134633833076805s charged:25263.966909667328s/26100,
remaining836.033090332672s. No accepted output. Individual peak60,538,880B;
sampledgroup not sufficient for savings comparison. Native stderr lost by
owner; diagnosis from source and all26 headers establishes sufficient q2
failure: geometry lexicographic vs Coulomb numeric ordering. Header-only
explicit-ID correction maxerror1.1102230246251565e-16. Public failureJSON.
New versioned owner+completeunique-ID helper preserves all old sources and
numerical checks, also saves failure console. See OFFGRID_FIELD_PILOT.md for
separate reader002 admission after final gate, same60s/quiet120/3GiB.

Reader002 source finalgate:419tests81.602sPASS;404PythoncompilePASS;
moment_refinementPASS;diffcheckPASS. Native fixture tests included. Reviewed
versiondiff: only explicit q-column binding, dependency pin, failure-console
preservation; no arithmetic/record/hash changes. No source changes aftergate.

### Selected-band reader002 accepted

TerminalPASS4.122381958644837s, individualpeak113,164,288B(107.921875MiB).
Sparse2s group peak28,180,480B does not bound true grouppeak. Retained both
channels55,377,920B; independent raw-slice/native/payload SHA all exact
5b2e8d2f4fdff802e9c6498e0820a5c90e387b24dd98b64d2a8f1b14222a1b0b.
Whole transformedSHA unchanged7b304e91… PASS. Numeric-ID geometry fix qualified.
486input pins/accepted full parent closure checked with compact_tile_material.accepted.
Nativecharge25268.089291625973s/26100; remaining831.910708374027s.
Source2df461d CI46209312968PASS; protocol411d2e9 CI46209328875PASS.
419tests/404Python/moment/diffcheckPASS as recorded above. No source edits aftergate.
Input qualification ONLY; no Z/map/field/physics. No matchedfullreader benchmark,
so no whole-study RSS/speedup claim. Next smallest scientific step: reproduce
registered exactcoarsepoint nonzeroenergy Z/map rows with this selectedpayload,
keeping all67940partnerstates, numeric q IDs and both channels. Separate protocol
and reference tolerances required before that evaluation; no automatic launch.

### Native selected-field row contraction source

Previous turn classified progress: reader002 accepted/published with exact real
input/selected hashes and a measured107.92MiB individual peak. This turn adds
selected_field_row.f90, preserving native Z spin-first/phonon-order signed
contraction and pairing normalization against caller-supplied all-partner data.
No material row result yet. Minimal pinned-native-math storage recipe avoids
full QE initialization; original kernel/Gauss sources and quadrature sequence
are unchanged. Fresh real pinned math+row compilePASS. Analytic MOCK-kernel
native fixturesPASS signed/zero weights, phonon band boundary/cutoff equality,
channels/normalization/zeroenergy and incompatible-input rejection; these are
not real material or native special-function accuracy evidence.
Finalgate:421tests78.551sPASS;406PythoncompilePASS;moment_refinementPASS;
git diff --checkPASS. No separate typecheck configured. Adjacent invariants
reviewed: all26bands Coulomb/SF, phonons6–7, signed dk, numeric q ID boundary,
accepted freq_min=0 and unmodified channel arithmetic. No nativejob or additional
ledgercharge. Next implement bounded expansion/material owner with accepted
reader002 + exact registered right-state/gg/omega/occupation bindings, then
preregister comparisons before measuring four rows. Scientific goal unachieved.

### Selected-field material001 source and preregistration

Previous goal turn was progress: native contraction source/analytic tests
published941e7b4; GitHub CI46209842076PASS. New bounded material owner builds
separate compact-expansion and real-kernel contraction executables. Full
native gg/omega hashes required before targetband selection. Explicit numeric
elph paths must equal accepted geometry manifest file set. Accepted reader002
and regenerated registered exact state bind all used data. Both TR settings,
two targetcells, direct/interpolated floating payload checks then16total rows.
No old source changes. Sources348non-testlines plus narrow readback tests.
Fresh real pinned source builds for BOTH programsPASS. Frozen comparison bounds
and one hard120s/3GiB/quiet120 protocol in OFFGRID_FIELD_PILOT.md. Native cap
unchanged; do not launch until finalgate/public pinning. No material result yet.

Material001 final sourcegate:425tests82.570sPASS;409PythoncompilePASS;
moment_refinementPASS;diffcheckPASS; BOTH real source-only Fortran programs
freshly linkedPASS. No executable changes aftergate. Readback fixtures cover
coverage/stale/nonfinite/reference/normalization/bound failures; native analytic
contraction and prior native interpolation/record fixtures also passed.

### Selected native field rows001: material reproduction PASS

Guard terminalPASS5.665778333786875s; individualpeak138199040B(131.796875MiB),
sampledgroup117080064B. Full native compact gg/omega hashes match unchanged
references. Direct vs native interpolation: maxabsolute Vc7.149836278586008e-14,
gg4.716279450311944e-18, omega5.637851296924623e-17; all predeclared boundsPASS.
Both explicit TR settings/cells1and512/4registerednonzeroenergyrows (16results)
PASS fixed references/bounds. Direct maxerrors Z7.993605777301127e-15,
image1.6940658945086007e-19, normalizedmap6.098637220230962e-20Ry.
Interpolated maxerrors Z2.7542412794900883e-12, image1.2468324983583301e-18,
normalizedmap6.805062698241049e-18Ry. Native right occupation matches saved
checkpoint EXACTLY for all67940states. Expanded output17334272B exactexpected.
525pins/receipt/watch/rawreadback/outputidentities/parentclosure accepted;
independent parsing replayed from raw txt. Source639a5f3 CI46210275236PASS;
protocolbac7479 CI46210317173PASS. Finalgate425tests82.570s/409Python/
moment/diffcheck/bothfreshrealbuildsPASS; no executable edits aftergate.
Nativecharge25273.75506995976s/26100; remaining826.24493004024s.
No livejob/watcher. Brave/Docker untouched. Whole-study memory reduction and
matchedfullreader speedup unmeasured. This qualifies four-row coarsepoint
native evaluator reproduction, NOT general field convergence, offgrid accuracy,
a new equilibrium solution, conditioning or final1% response certification.
Next preregister a bounded energy-dependent offgrid field check using this
qualified evaluator, preserving fixedcoarsepartners; must target the observed
angular coefficient mismatch, not replace finalresponse acceptance with rows.

### Offgrid edge001 source/selection

Previous turn progress:16native material row reproductions accepted af8b401.
New directed diagnostic selects dominant saved band7 thermal energy and adjacent
coefficient-contrast/leverage edge412->476, axis0, beta*xi1.2237423098717977.
Saved endpoints and metadata selection frozen before offgrid evaluation. New
versioned drivers/owner use qualified fieldrows001/reader002, unchanged kernel,
allpartners/bothchannels, fractional native interpolation; no oldsource edits.
Eightpoints including3periodic copies x2TR. Fixed endpoint/periodic/TR/occupation
bounds plus EXACT periodic interactionbytes; local field-versus-linear gap and
thermal coefficient diagnostic has no fitted acceptance threshold. New tests
cover selection/ties/periodicboundary and stale/invalid/coverage/normalization/
bytepayload checks. Both real native programs freshly compilePASS. One120s
protocol in OFFGRID_FIELD_PILOT.md, cap unchanged. No material result yet.

Offgrid source finalgate:432tests107.543sPASS;414PythoncompilePASS;
moment_refinement/diffcheckPASS; BOTH fresh real Fortran programs compilePASS.
All10 recorded coefficient-diagnostic input hashes and exact field seed gap SHA
match; pin these identities in the launch manifest. No source edits aftergate.

### Offgrid edge001 material PASS: local interpolation effect

GuardPASS6.570045083295554s; individualpeak138002432B(131.609375MiB), sampled
group236421120B(225.46875MiB).571inputpins/receipt/watch/rawreadback/outputs/
qualifiedparentclosure accepted; independent raw text and periodicbytes replayPASS.
All16rows and normalized positive expansion controlsPASS. Both compact hashes
exact. Saved endpoint maxZerror1.7763568394002505e-15; periodic interaction
bytes EXACT and periodic rowvalues EXACT; TRmaxZdifference6.217248937900877e-15.
All67940 partner occupations match saved native checkpoint EXACTLY.

At directed diagnostic edge412->476, band7,beta*xi1.2237423098717977:
fractions.25/.5/.75 fieldgap exceeds straight endpoint-gap interpolation by
1.5059836869083918% /2.869855527054331% /3.0884637668751034%; corresponding
thermalcoefficient increases3.003921103525572% /5.76797232008424% /
6.220357869596237%. BothTRsettings agree within frozenbounds. This is local
model-reconstruction evidence, selected using priorresponse outcomes; it is NOT
an independent/global error estimate and does not prove the cause or resolution
of2.8415% pairedspread. Supports next controlled weighted angular reconstruction
comparison against same coarse partner quadrature, rather than assuming endpoint
gap interpolation is adequate. No new equilibrium/microscopic convergence.

Source27f85b5 CI46211113465PASS; protocol2da3203 CI46211145442PASS.
432tests107.543s/414Python/moment/diffcheck/bothrealbuildsPASS; no sourceedits
aftergate. Charge25280.325115043055s/26100; remaining819.674884956945s.
No livejob/watcher. Both individual and sampledgroup peaks reported; no matched
whole-study RAM/speedup claim. Conditioning/functional/2K/4K/1%/coldstart open.

### Fine-response single-energy weight extraction source

Previous goal turn progress: qualified offgrid effect published702596f. Source
trace found calc_dosk energy rows independent: same native tetrahedra/bands and
one original energy can reproduce full raw moment row without100-energy work.
New fine_response_slice driver/makefile freshly compile the unchanged qualified
nested velocity/current geometry path, dump32768 band7 fine DOS/v/h weights and
project each to512cells x2sides. New scale-specific comparator/rejection tests;
predeclared bounds and hard60s/quiet120/3GiB in OFFGRID_FIELD_PILOT.md.
No gap or weighted response result yet; no materialjob/admission expansion.

Fine-slice source finalgate:434tests78.458sPASS;416PythoncompilePASS;
moment_refinement/diffcheckPASS; fresh native sourcebuildPASS with517unchanged
link/source inputs. No executable edits aftergate. No separate typecheck.

### Fine response weights slice001 material PASS

GuardPASS30.300005541648716s, individualpeak127451136B(121.546875MiB), sampled
group106758144B(101.8125MiB). Forecast<20s missed; hard60s met. Do not infer
large runtime reduction merely from eliminating99energy rows; startup/other
native work was not separately timed. Exact dump sizes786432B/24576B.
All3projected DOS/velocity-squared/curvature arrays for512cells x2grids match
saved100energy raw cache row EXACTLY (maxerrors0). Exactenergy/dx/q/volume.
1139pins/receipt/watch/native marker/outputs/rawreadback/parentclosure accepted.
Signed fine thermal weight sum5.477608468739705e-8, absolute sum6.03788369175948e-8;
14430negative weights retained. No probability interpretation or clipping.

Metadata-only support audit: BOTHgrids have512resolved positive-weight gap
cells atthisexact energy. All26692nonzero-weight finepoints have every active
interpolation vertex supported; excluded absolute weight0. No gap evaluated or
missing values filled in this audit. Next weighted comparison can use COMPLETE
angular support atthisband/energy: compare interpolated thermalcoefficients
with thermalcoefficients of interpolated gaps, reusing frozen left/right fields
and actual signed fine weights. Must reproduce original coefficient projection
first and label this asoneenergy model comparison, not whole response/error bound.

Source6766ac5 CI46211780173PASS; protocol70fff4a CI46211826506PASS.
434tests78.458s/416Python/moment/diffcheck/freshnativebuildPASS; no sourceedits
aftergate. Nativecharge25310.625120584703s/26100; remaining789.374879415297s.
No livejob/watcher. Scientific goal unachieved; conditioning/functional/2K/4K/
1%/coldstart remainopen. Fine-weight extraction is input qualification only.


### Bounded phonon-weight cache source qualification001

Prior turn progress: exact metadata repetition audit published66d2753.
Separate serial native-value cache now implemented;2.75MiB array payload,
bitwise3argument keys, invalidation on beta/kernel/zero_kelvin, direct-mapped
replacement. No frozen source or production solver changed. Counted mechanism
fixturesPASS; unmodified SHA-qualified SCTK functions pass21,600cold/warm
bitwise comparisons across thresholds/temperature/modes, all outputs finite.
449tests75.630s/427Pythoncompile/moment/diffcheckPASS; native compile/checkPASS.
No material timing or speedup claim. No new guarded solver work: accepted
charge25366.210371793564s/26100 unchanged. No livejob/watcher. Next fresh
matched selected-row baseline/cache material admission, equality and timing;
conditioning/physical response/2K/4K/1%/coldstart gates stay open.


### Selected native cache ABBA001 accepted

All16rows x4passes Z/image/map bytes exactly equal; first baseline also equals
accepted prior parent row bytes.599closurepins/terminalguard/independentreadback
PASS.95.88544%hits, mean times0.850083/0.8109205s ratio1.04829388; second
cache pass0.848379s nearly equals baseline. Weak selected-row timing evidence,
NOT full-Z speedup. No production integration. Guard6.586027499753982s,
individual54,427,648B/group48,185,344B. Total25372.79639929332/26100s;
remaining727.2036007066818s. No livejob/watcher. Source50dab41 CI46215893930
and protocolc3f905f CI46215911574PASS.452tests74.635s/431Pythoncompile/
moment/diffcheck/freshnativebuildPASS. Next profile actual full-Z path with
its existing cached Coulomb basis; no more table tuning on these16rows.
Physical/conditioning/2K/4K/1%/coldstart gates remain open.


### Ordered Z path compact material profile001 accepted

Previous goal turn progress: exact row cache result4a661b2, limited1.04829ratio.
Now unchanged prefix_operator + existing zsf_workspace over4actual band7left
rows/all67940partners/two saved direct slabs. Both orientations and entire
left/right arrays checked bitwise across4combined ABBApasses; originalleft
row bytes exact;606closurepins/independent readback/terminalguardPASS.
Mean rowtimes.0433365/.037251s ratio1.16336474; phonon94.1096%hits.
Coulomb-only.018103s/phonon-only.024671s, branch-disabled diagnostics not
whole-sweep timefractions. No production integration or wholeZspeedclaim.
Guard3.7430925415828824s,55,607,296Bindividual/59,441,152Bsampledgroup.
Total25376.5394918349/26100s; remaining723.4605081650989s. No livejob/watcher.
454tests75.905s/434Pythoncompile/moment/diffcheck/freshnativebuildPASS.
Source d6554f0 CI46216667733/input8a170ae CI46216670988PASS.
Stop table tuning; next actual temperature-specific rebuild/solve cost and
conditional admission decision. Scientific goal not achieved: physical,
conditioning,2K/4K,isotropic,1%,whole public coldstart gates remain open.


### Temperature rebuild cost decision and new native source001

Prior turn progress777a365: compact ordered-Z exactness and modest1.16ratio.
Receipt-only audit now separates PASS/FAIL and repeated candidate costs. Z
subset2075.969141s includes630.615716failed; successful chain1445.353426s
(including76.078163qualification). Initial16vector imagechain768.885630PASS/
2.847260FAILs; enrichment7758.561861PASS/881.853813FAILs. Final candidate
residual segments688.877349s plus separate36.779333qualification. These
subsets are not cumulative campaign cost or new-temperature measurements.

New separate temperature_z_driver/control/makefile: original initialization
verification then registered2/4/8.05K beta, fresh context; direct vs cached
256rows plus split checkpoint bitwise qualification before continuation.
No phonon-cache integration. Reader digest-length truncation caught inreview
and fixed beforegate with overlong/nonhex/oldschema regressions.457tests
74.775s/437Pythoncompile/moment/diffcheck/finalfreshnativebuildPASS; audit
independent replayPASS. No separatetypecheck. No executable source edits
aftergate. Scientific 2K pilot not yet run.

Admit one2K rows1:256 qualification only: forecast<150s/1.7GiB,hard240s,
quiet120/3GiB/onejob. Fits723.4605081650989s remaining under26100cap; no
tranche expansion or fulltemperature admission. Next exact prospective
manifest/runner/readback and sourceCI. No livejob/watcher; guardedtotal
unchanged25376.5394918349s. Goal meter6,413,892tokens/94490elapsed seconds
Nov29 02:50:14UTC; cost/energy/billable breakdown unknown. Actual response,
conditioning,2K/4K gaps,isotropic,1% and whole public coldstart gates stay open.


### Fresh actual2K native Z pilot001 accepted

Prior turn progress0db44b6: measured cost separation, new temperature driver.
Now genuine2K beta78943.75620101669, native initial geometry reconstructed/
verified and coefficient hashes checked; no8.05K Z imported. First256leftrows
all67940partners: entire padded67940x2 arrays cached/direct BITWISE equal;
split128/128 checkpoint continuation BITWISE equal. Independent beta/context/
counts256/128/finite/padding/native markers and1054closurepinsPASS.
Right sums remain partial, not fullZ; no gap/response accepted.

Guard46.84494283283129s; fresh11objectbuild2.063996833s, native setup/all
qualification43.397356292s, cached256row traversal2.310337s (nested scopes).
Individual1,663,467,520B/group1,686,159,360B; forecasts/hardcaps met.
Total25423.384434667732/26100s; remaining676.6155653322676s. No livejob/watcher.
459tests75.934s/439Pythoncompile/moment/diffcheck/fresh11objectbuildPASS;
source8c4d841 CI46217950759/manifest339173e CI46217965676PASS.
No source edits aftergate. Next bounded exact-context contiguous2K continuation
then production/resource decision, no automatic retry or tranche expansion.
Conditioning/physicalresponse/2K4Kgaps/isotropic/1%/publiccoldstart stayopen.

## 2 K Z segment001 accepted; remaining sweep admission

8192new left rows257:8448 accepted,1071closurepinsPASS; first256left
bytes unchanged. Exact2K beta/context and finite/padding readbackPASS.
Guard106.35187833337113s, peak individual1.547974GiB/samplegroup1.570084GiB.
Latest cumulative25529.736313001104s; no livejob. Full Z/gap/response
not accepted. Source462tests77.108sPASS/441Pythoncompile/moment/diff/
fresh11objectbuildPASS; source/inputCIs46218832202/46218835802PASS.
Docs/results only since source freeze; source tests not repeated.
Prospective remaining2K Z admission raises cap26100→27900s under user's
conditional16h policy, +1800s only for Z and necessary qualification.
See research/TEMPERATURE_Z_SEGMENT_RESULT001.md and
research/TEMPERATURE_Z_REMAINING_ADMISSION001.md for evidence and stops.

## 2 K Z segment002 accepted

Completion16640/66867;8192new rows8449:16640; first8448left bytes
unchanged. Exact beta/context/finite/padding/guard/1086closurepinsPASS.
Wall106.27015758305788s;individual1659437056B/group1682702336B.
Cumulative25636.00647058416s/cap27900;remaining2263.9935294158386s;no livejob/watcher.
Frozen source/local gates/CI reused unchanged; no source edits. Prospective
manifestf13266a public before launch. Result research/TEMPERATURE_Z_SEGMENT_RESULT002.md.
No full Z/gap/response qualification. Next16641:24832 under existing admission.

## 2 K Z segment003 accepted

Completion24832/66867;8192new rows16641:24832; first16640left bytes
unchanged. Exact beta/context/finite/padding/guard/closurepinsPASS.
Wall106.8577795829624s;individual1679343616B/group1708523520B.
Cumulative25742.864250167124s/cap27900;remaining2157.135749832876s;no livejob/watcher.
Frozen source/local gates/CI reused unchanged; no source edits. Prospective
manifestb5efa35 public before launch. Result research/TEMPERATURE_Z_SEGMENT_RESULT003.md.
No full Z/gap/response qualification. Next bounded continuation under existing
admission; final oracle dependency traced separately without changing frozen
8.05K files. Docs/results-only diffcheckPASS; no redundant source tests.

## 2 K Z segment004 accepted

Completion33024/66867;8192new rows24833:33024; first24832left bytes
unchanged. Exact beta/context/finite/padding/guard/closurepinsPASS.
Wall108.05131129175425s;individual1613758464B/group1629339648B.
Cumulative25850.915561458878s/cap27900;remaining2049.084438541122s;no livejob/watcher.
Frozen source/local gates/CI reused unchanged; no source edits. Prospective
manifest503052c public before launch. Result research/TEMPERATURE_Z_SEGMENT_RESULT004.md.
No full Z/gap/response qualification. Next bounded continuation under existing
admission; final oracle dependency traced separately without changing frozen
8.05K files. Docs/results-only diffcheckPASS; no redundant source tests.

## Separate 2 K oracle native source prepared, not run

Traced old hardcoded8.05K beta and old receipt-schema incompatibility. New
explicit2K control/driver preserve pinned oldfiles and uncached native sums.
Complete checkpoint context/beta and full-array bit comparison added before
six-sum oracle; existing native Fermi-average readback retained. Source review
checks serial/two-channel/restore invariants. Narrow2tests0.662sPASS; full464tests
77.637sPASS;442PythoncompilePASS;momentPASS;diffcheckPASS;fresh10objectnative
build1.8861562912352383sPASS. No configured separate typecheck. Build/testprep
outside guarded wall ledger; no material runtime/qualification. Python owner,
sample readback/pins/terminal receipt and prospective admission remain open.
See research/TEMPERATURE_Z_ORACLE_SOURCE001.md and source_build001.json.

## 2 K Z segment005 accepted

Completion41216/66867;8192new rows33025:41216; first33024left bytes
unchanged. Exact beta/context/finite/padding/guard/closurepinsPASS.
Wall104.90529087465256s;individual1679458304B/group1708818432B.
Cumulative25955.82085233353s/cap27900;remaining1944.1791476664694s;no livejob/watcher.
Frozen source/local gates/CI reused unchanged; no source edits. Prospective
manifest38c3352 public before launch. Result research/TEMPERATURE_Z_SEGMENT_RESULT005.md.
No full Z/gap/response qualification. Next bounded continuation under existing
admission; final oracle dependency traced separately without changing frozen
8.05K files. Docs/results-only diffcheckPASS; no redundant source tests.

## 2 K oracle owner/readback prepared, not material run

Separate strict temperature-chain owner plus independent native-geometry sample
selection and exact output/metadata/context/pin checks. Old8.05K certificate
not reused. Three readback tests0.047sPASS; full467tests78.147sPASS;
444Pythoncompile/moment/diffcheck/fresh10objectbuild2.080755124799907sPASS.
Initial stale-beta fixture mutation was a no-op due to float spelling; fixed
fixture asserts actual changed bytes. No material failure/retry. Actual six
sample layouts/xi/dk bitwise match old native selection, not2K Z qualification.
Conditional protocol registered after observing old native oracle receipt
65.70440083323047s; forecast<150s/1.8GiB, hard240s/3GiB, cap27900 unchanged.
Do not launch until full accepted sweep and public new-source CI. Source tests/
build prep excluded from guarded native ledger, not claimed total workflow cost.
See research/TEMPERATURE_Z_ORACLE_OWNER001.md and owner_gate001.json.

## 2 K Z segment006 accepted

Completion49408/66867;8192new rows41217:49408; first41216left bytes
unchanged. Exact beta/context/finite/padding/guard/closurepinsPASS.
Wall104.54869562480599s;individual1659289600B/group1682931712B.
Cumulative26060.369547958337s/cap27900;remaining1839.6304520416634s;no livejob/watcher.
Frozen source/local gates/CI reused unchanged; no source edits. Prospective
manifest288f25e public before launch. Result research/TEMPERATURE_Z_SEGMENT_RESULT006.md.
No full Z/gap/response qualification. Next bounded continuation under existing
admission; final oracle dependency traced separately without changing frozen
8.05K files. Docs/results-only diffcheckPASS; no redundant source tests.

## 2 K Z segment007 accepted

Completion57600/66867;8192new rows49409:57600; first49408left bytes
unchanged. Exact beta/context/finite/padding/guard/closurepinsPASS.
Wall105.91939345793799s;individual1678114816B/group1704755200B.
Cumulative26166.288941416275s/cap27900;remaining1733.7110585837254s;no livejob/watcher.
Frozen source/local gates/CI reused unchanged; no source edits. Prospective
manifest2315fc4 public before launch. Result research/TEMPERATURE_Z_SEGMENT_RESULT007.md.
No full Z/gap/response qualification. Next bounded continuation under existing
admission; final oracle dependency traced separately without changing frozen
8.05K files. Docs/results-only diffcheckPASS; no redundant source tests.

## 2 K Z segment008 accepted

Completion65792/66867;8192new rows57601:65792; first57600left bytes
unchanged. Exact beta/context/finite/padding/guard/closurepinsPASS.
Wall125.7594233751297s;individual1614479360B/group1630322688B.
Cumulative26292.048364791404s/cap27900;remaining1607.9516352085957s;no livejob/watcher.
Frozen source/local gates/CI reused unchanged; no source edits. Prospective
manifest881831f public before launch. Result research/TEMPERATURE_Z_SEGMENT_RESULT008.md.
No full Z/gap/response qualification. Next bounded continuation under existing
admission; final oracle dependency traced separately without changing frozen
8.05K files. Docs/results-only diffcheckPASS; no redundant source tests.

## 2 K Z segment009 accepted

Completion66867/66867;1075new rows65793:66867; first65792left bytes
unchanged. Exact beta/context/finite/padding/guard/closurepinsPASS.
Wall64.85739491740242s;individual1672265728B/group1695399936B.
Cumulative26356.905759708807s/cap27900;remaining1543.0942402911933s;no livejob/watcher.
Frozen source/local gates/CI reused unchanged; no source edits. Prospective
manifest107cd31 public before launch. Result research/TEMPERATURE_Z_SEGMENT_RESULT009.md.
No full Z/gap/response qualification. Next bounded continuation under existing
admission; final oracle dependency traced separately without changing frozen
8.05K files. Docs/results-only diffcheckPASS; no redundant source tests.

Final segment009 completes all66867left rows and full-z export; binary equals
complete checkpoint, exact2K beta/context/metadata. This does not flip the raw
full_Z_qualified false flag. Next independent oracle under existing protocol;
no more ordered sweep rows remain. No scientific gap or response acceptance.

## Actual2K full-Z independent native checks accepted

Ordered final009 complete66867/67940, export/checkpoint byte equality and
exact beta/context. New oracle fresh10objectbuild, six uncached full sums
BITWISE equal, native Fermi averages and independent sample metadata/payload
readbackPASS;1209closurepins/terminalguardPASS. Guard71.91640133364126s;
individual1630814208B/group1652768768B. No retry/source edit. Source1835c44
CI46221414485PASS;467tests78.147s/444Pythoncompile/moment/diff/nativebuildPASS.

Eleven-job2K sequence guard1052.2826692075469s, quiet lower bound1320s;
all terminal closures independently rechecked. Total guarded26428.822161042448s/cap27900,
remaining1471.177838957552s;historical11357.646588s separate. No livejob/watcher.
No CPU/energy or whole accepted-response cost claim. Source prep/staging/model
and upstream excluded. Goal meter0056,715,942tokens/98,808s, not billable tokens.
Compact current restart state replaces historical detail preserved at954da23.
See research/TEMPERATURE_Z_ORACLE_RESULT001.md and temperature_z_2k_cost001.json.
No2Kgap/4Kproduction admission or physical1% response acceptance. Next proposed
fresh2K Q-only trial image pilot needs its own prospective scientific decision.

## Fresh2K Q-only partial image source gate

Root cause: historical image drivers hardcode8.05K/16columns and their basis
payload combines Q with old AQ. New separate51column partial driver reads only
Q, retains source temperature/provenance, rebuilds2Kweights/images from accepted
Z and original identical geometry, and checks every column against uncached
selected complete left sums/right increments. No historical source changed.
Q-only streaming avoids55439040B of unused old images; global/peak RAM savings
unmeasured. Retain pairing-only residency and bounded64row tiles.

Seven narrow regressions PASS; full474tests87.721sPASS;448PythoncompilePASS;
moment_refinement exit0; final fresh15objectbuild8.256280708sPASS. No separate
configured typecheck. Reviewed normalization, support/padding, both orientations,
serialization/control ordering and source/temperature identities. Gate record
research/temperature_trial_image_gate001.json. Prospective protocol001 admits
one240s partial pilot within existing27900s cap, not full image/gap production.
No runtime launch yet; public source CI and input manifest precede launch.
Guarded total unchanged26428.822161042448s; no live job/watcher.

## Fresh2K all51column partial image pilot accepted

Source70bf98b CI46223996801PASS;prospective inputs2450444 public before
launch. Actual guard91.0079838335514s,individual1131331584B,
sampled group1156546560B;quiet120passed. Qonly/nooldimages,
Gram/finite/padding/beta/context,all51column uncached sums/increments and
independent persisted partial readbackPASS;1985acceptedclosurepins. Error
3.6422416731934915e-20<=bound2.366250553200091e-13. No full image/gap/response accepted.
Four64row block times[1.517896, 1.345909, 1.288219, 1.525886]s; row-only full projection
1345.9–1594.2s excludes overhead/variability. New guarded total
26519.830144876s/cap27900;remaining1380.1698551240006s. No livejob/watcher.
Current cap insufficient for upper row projection plus overhead; do not run
a full sweep without new checkpointed source/prospective resource decision.
Q-only avoids~53MiBobsoleteAQ, not measured global RAM reduction.
Result research/TEMPERATURE_TRIAL_IMAGE_RESULT001.md. Docs/results-only
diffcheckPASS; prior source tests/build/CI unchanged, no redundant fullsuite.

## Ordered2K image source and prospective admission

Old production path fixes8.05K/16columns. New separate driver preserves
51Q-only2K weights,64row tiles and ordered unnormalized checkpoint arithmetic.
All51column selected complete left/right-increment uncached controls and
streamed old-left byte/support/control readback added; old sources unchanged.
Direct128 versus64+64 native qualification required before production.
Eight narrow tests2.273sPASS;482tests134.924sPASS;451PythoncompilePASS;
moment_refinement exit0;fresh17objectnativebuild5.467574708sPASS;diffcheckPASS;
no configured separate typecheck. Reviewed both orientations, normalization
boundary, checkpoint parent/temperature/context and persisted control ordering.

Measured row-only projection1345.9–1594.2s exceeds oldremaining allowance
after overhead. TEMPERATURE_IMAGE_ADMISSION001.md records useful next dependency,
no cheaper valid images, risks/stops and conditional policy. Localcap27900→30000s;
actual26519.830144876s unchanged;remaining3480.169855124s. Admit one300s
qualification then at most9x300s contiguous <=8192row segments, reforecast after
first; separately pinned <=180s fresh mode within cap. No new gap/residual/4K
production or basis enrichment admitted. No job/watcher live; public source CI
and exact input publication precede launch. All stages costed separately.

## Ordered2K direct/split runtime qualification accepted

Sourcee4bc185 CI46224994148PASS;prospective manifestf3d51d3 public before
launch. Guard194.2033952078782s;individual1148289024B;sampled
group1178877952B;quiet120passed. Direct128 versus64+64
checkpoint binary BITWISE equal,all51column native controls and independent
streamed complete finite/support/old-left/control readbackPASS;2023closurepins.
No source edit/retry. New guardedtotal26714.033540083878s/cap30000;remaining3285.9664599161224s;
historical11357.646588s separate;no livejob/watcher. Full images/gap unachieved.
Measured cold~57.7s/shared~17.4s overhead revises first8192row forecast from
<260s to<280s BEFORE production, hard300s unchanged. Decision/risk/costs in
research/TEMPERATURE_IMAGE_QUALIFICATION_RESULT001.md. First segment remains
unlaunched and must have public exact manifest. Reforecast before continuation.
Docs/results-only diffcheckPASS; existing482tests/build/CI reused unchanged.

## Ordered2K image segment001 accepted

Rows1:8192;completion8192/66867;all51column
uncached controls/streamed finite/support/preserved prior-left bytes/terminal
closurePASS. Error0.0<=bound2.3254567070503353e-13.
Guard233.83200341649354s;rows151.785189s;individual
1145552896B/group1173667840B.
Sourcee4bc185 CI46224994148 and local482tests/build gates reused unchanged.
Exact prospective manifest public before launch;no retries/source changes.
New guardedtotal26947.86554350037s/cap30000;remaining3052.134456499629s;no livejob/watcher.
Next contiguous rows8193:16384; same frozen source/context.
Measured guard233.83200341649354s remains below280s forecast; remaining
8segments at280s=2240s plus reserved180s mode <=remaining3052.134456499629s.
First-segment row cost151.785189s/8192, but keep conservative<280s per full
segment to allow row/cache/closure variability. Hard300s unchanged. Public exact
next manifest before launch; recheck forecast after each receipt. No automatic
retry or tolerance/deadline widening.
Result research/TEMPERATURE_IMAGE_SEGMENT_RESULT001.md.
Unnormalized images only; no mode/gap/response accepted. Docs-only diffcheckPASS.

## Ordered2K image segment002 accepted

Rows8193:16384;completion16384/66867;all51column
uncached controls/streamed finite/support/preserved prior-left bytes/terminal
closurePASS. Error1.7564075194265172e-17<=bound2.3553084638864536e-13.
Guard236.7277668332681s;rows151.30747s;individual
1145372672B/group1175617536B.
Sourcee4bc185 CI46224994148 and local482tests/build gates reused unchanged.
Exact prospective manifest public before launch;no retries/source changes.
New guardedtotal27184.59331033364s/cap30000;remaining2815.4066896663608s;no livejob/watcher.
Next contiguous rows16385:24576; same frozen source/context.
Measured guard236.7277668332681s remains below280s forecast; remaining
7segments at280s=1960s plus reserved180s mode <=remaining2815.4066896663608s.
First-segment row cost151.785189s/8192, but keep conservative<280s per full
segment to allow row/cache/closure variability. Hard300s unchanged. Public exact
next manifest before launch; recheck forecast after each receipt. No automatic
retry or tolerance/deadline widening.
Result research/TEMPERATURE_IMAGE_SEGMENT_RESULT002.md.
Unnormalized images only; no mode/gap/response accepted. Docs-only diffcheckPASS.

## Ordered2K image segment003 accepted

Rows16385:24576;completion24576/66867;all51column
uncached controls/streamed finite/support/preserved prior-left bytes/terminal
closurePASS. Error2.8189256484623115e-17<=bound2.3748019834927953e-13.
Guard240.35351199982688s;rows151.925642s;individual
1131888640B/group1158660096B.
Sourcee4bc185 CI46224994148 and local482tests/build gates reused unchanged.
Exact prospective manifest public before launch;no retries/source changes.
New guardedtotal27424.946822333466s/cap30000;remaining2575.053177666534s;no livejob/watcher.
Next contiguous rows24577:32768; same frozen source/context.
Measured guard240.35351199982688s remains below280s forecast; remaining
6segments at280s=1680s plus reserved180s mode <=remaining2575.053177666534s.
First-segment row cost151.785189s/8192, but keep conservative<280s per full
segment to allow row/cache/closure variability. Hard300s unchanged. Public exact
next manifest before launch; recheck forecast after each receipt. No automatic
retry or tolerance/deadline widening.
Result research/TEMPERATURE_IMAGE_SEGMENT_RESULT003.md.
Unnormalized images only; no mode/gap/response accepted. Docs-only diffcheckPASS.

## Ordered2K image segment004 accepted

Rows24577:32768;completion32768/66867;all51column
uncached controls/streamed finite/support/preserved prior-left bytes/terminal
closurePASS. Error4.206704429243757e-17<=bound2.374433976886097e-13.
Guard240.22656624997035s;rows154.131862s;individual
1137164288B/group1166540800B.
Sourcee4bc185 CI46224994148 and local482tests/build gates reused unchanged.
Exact prospective manifest public before launch;no retries/source changes.
New guardedtotal27665.173388583436s/cap30000;remaining2334.8266114165635s;no livejob/watcher.
Next contiguous rows32769:40960; same frozen source/context.
Measured guard240.22656624997035s remains below280s forecast; remaining
5segments at280s=1400s plus reserved180s mode <=remaining2334.8266114165635s.
First-segment row cost151.785189s/8192, but keep conservative<280s per full
segment to allow row/cache/closure variability. Hard300s unchanged. Public exact
next manifest before launch; recheck forecast after each receipt. No automatic
retry or tolerance/deadline widening.
Result research/TEMPERATURE_IMAGE_SEGMENT_RESULT004.md.
Unnormalized images only; no mode/gap/response accepted. Docs-only diffcheckPASS.

## Ordered2K image segment005 accepted

Rows32769:40960;completion40960/66867;all51column
uncached controls/streamed finite/support/preserved prior-left bytes/terminal
closurePASS. Error8.218252467440124e-17<=bound2.366323954858118e-13.
Guard238.48177954135463s;rows151.142336s;individual
1145323520B/group1174257664B.
Sourcee4bc185 CI46224994148 and local482tests/build gates reused unchanged.
Exact prospective manifest public before launch;no retries/source changes.
New guardedtotal27903.65516812479s/cap30000;remaining2096.344831875209s;no livejob/watcher.
Next contiguous rows40961:49152; same frozen source/context.
Measured guard238.48177954135463s remains below280s forecast; remaining
4segments at280s=1120s plus reserved180s mode <=remaining2096.344831875209s.
First-segment row cost151.785189s/8192, but keep conservative<280s per full
segment to allow row/cache/closure variability. Hard300s unchanged. Public exact
next manifest before launch; recheck forecast after each receipt. No automatic
retry or tolerance/deadline widening.
Result research/TEMPERATURE_IMAGE_SEGMENT_RESULT005.md.
Unnormalized images only; no mode/gap/response accepted. Docs-only diffcheckPASS.

## Ordered2K image segment006 accepted

Rows40961:49152;completion49152/66867;all51column
uncached controls/streamed finite/support/preserved prior-left bytes/terminal
closurePASS. Error9.69276742202041e-17<=bound2.2917236972229353e-13.
Guard239.34330837475136s;rows151.153259s;individual
1132806144B/group1158512640B.
Sourcee4bc185 CI46224994148 and local482tests/build gates reused unchanged.
Exact prospective manifest public before launch;no retries/source changes.
New guardedtotal28142.998476499542s/cap30000;remaining1857.0015235004576s;no livejob/watcher.
Next contiguous rows49153:57344; same frozen source/context.
Measured guard239.34330837475136s remains below280s forecast; remaining
3segments at280s=840s plus reserved180s mode <=remaining1857.0015235004576s.
First-segment row cost151.785189s/8192, but keep conservative<280s per full
segment to allow row/cache/closure variability. Hard300s unchanged. Public exact
next manifest before launch; recheck forecast after each receipt. No automatic
retry or tolerance/deadline widening.
Result research/TEMPERATURE_IMAGE_SEGMENT_RESULT006.md.
Unnormalized images only; no mode/gap/response accepted. Docs-only diffcheckPASS.

## Ordered2K image segment007 accepted

Rows49153:57344;completion57344/66867;all51column
uncached controls/streamed finite/support/preserved prior-left bytes/terminal
closurePASS. Error5.789639601072594e-17<=bound2.277880496656222e-13.
Guard239.6208026665263s;rows151.457937s;individual
1110163456B/group1123647488B.
Sourcee4bc185 CI46224994148 and local482tests/build gates reused unchanged.
Exact prospective manifest public before launch;no retries/source changes.
New guardedtotal28382.61927916607s/cap30000;remaining1617.3807208339313s;no livejob/watcher.
Next contiguous rows57345:65536; same frozen source/context.
Measured guard239.6208026665263s remains below280s forecast; remaining
2segments at280s=560s plus reserved180s mode <=remaining1617.3807208339313s.
First-segment row cost151.785189s/8192, but keep conservative<280s per full
segment to allow row/cache/closure variability. Hard300s unchanged. Public exact
next manifest before launch; recheck forecast after each receipt. No automatic
retry or tolerance/deadline widening.
Result research/TEMPERATURE_IMAGE_SEGMENT_RESULT007.md.
Unnormalized images only; no mode/gap/response accepted. Docs-only diffcheckPASS.

## Ordered2K image segment008 accepted

Rows57345:65536;completion65536/66867;all51column
uncached controls/streamed finite/support/preserved prior-left bytes/terminal
closurePASS. Error1.0364972768961422e-16<=bound2.3208732179914994e-13.
Guard238.4736789171584s;rows152.041127s;individual
1145323520B/group1174945792B.
Sourcee4bc185 CI46224994148 and local482tests/build gates reused unchanged.
Exact prospective manifest public before launch;no retries/source changes.
New guardedtotal28621.092958083227s/cap30000;remaining1378.9070419167729s;no livejob/watcher.
Next contiguous rows65537:66867; same frozen source/context.
Measured guard238.4736789171584s remains below280s forecast; remaining
1segments at280s=280s plus reserved180s mode <=remaining1378.9070419167729s.
First-segment row cost151.785189s/8192, but keep conservative<280s per full
segment to allow row/cache/closure variability. Hard300s unchanged. Public exact
next manifest before launch; recheck forecast after each receipt. No automatic
retry or tolerance/deadline widening.
Result research/TEMPERATURE_IMAGE_SEGMENT_RESULT008.md.
Unnormalized images only; no mode/gap/response accepted. Docs-only diffcheckPASS.

## Ordered2K image segment009 accepted

Rows65537:66867;completion66867/66867;all51column
uncached controls/streamed finite/support/preserved prior-left bytes/terminal
closurePASS. Error3.526367566009103e-17<=bound2.3146278329045787e-13.
Guard108.63128300011158s;rows24.516135s;individual
1145520128B/group1175322624B.
Sourcee4bc185 CI46224994148 and local482tests/build gates reused unchanged.
Exact prospective manifest public before launch;no retries/source changes.
New guardedtotal28729.72424108334s/cap30000;remaining1270.2757589166613s;no livejob/watcher.
All66867ordered left rows complete. No more image production admitted.
Next separately source-tested/pinned <=180s normalization/Ritz check within
existing30000s ceiling; no old mode certificate.
Result research/TEMPERATURE_IMAGE_SEGMENT_RESULT009.md.
Unnormalized images only; no mode/gap/response accepted. Docs-only diffcheckPASS.

## Complete2K images and prospective fresh-mode source gate

All nine ordered image segments accepted/public through66867/66867, no retries.
Production guard2015.6907009994611s, row-only1239.460957s, peak sampled group
1175617536B; quiet periods add at least1080s. Excludes qualification/pilot,
development/tests/source-build preparation, staging/model/publication/upstream.
New guarded total28729.72424108334s/30000;remaining1270.27575891666s.
No whole-workflow or matched memory-reduction claim. Complete unnormalized
images are not a new equilibrium gap or physical-response acceptance.

Separate source audits9971da5 record the current-functional identifiability
boundary and the spectral/infinity norm distinction; five source/raw-primary
hashes match inventory; raw third-party HTML remains excluded from publication.

Traced old reduced driver requires a same-context conventional eigenmode;
retain lambda>1 and residual<=1e-9. New separate fresh2K normalization/Ritz path
loads Q-only trial geometry, complete2K sums and qualified2K Z; normalizes once;
never imports old AQ/eigenvalues/certificates. Independent complete-image
normalization/selected-action recombination separates computation acceptance
from seed adequacy. No mode result, gap allocation or threshold relaxation yet.

Exact checks with Python3.13: research cwd unittest test_temperature_mode_readback
test_temperature_mode_run11PASS15.099s; repository cwd unittest discover -s
research -p 'test_*.py' -v493PASS154.473s; compile455maintained research/*.pyPASS;
moment_refinement exit0; fresh14objecttemperature-mode.x build5.500632666sPASS.
No separate configured typecheck. Initial owner tests needed the documented
research cwd and resolved macOS temporary-root fixture; no production guard
change. Final staged diff and source CI required before runtime. Existing
<=180s mode reservation,3GiB/quiet120/onejob/no retry unchanged; no new gap,
full residual,4K or enrichment admission. Preparation costs excluded from
guarded total, not represented as free work.

## Fresh2K Ritz result: accepted computation, rejected seed route

Exact manifest8b4655d public before launch; source701a9e5 CI46230202010PASS.
Mode001 guard83.39377904171124sPASS, individual1212940288B/group1240219648B;
quiet120/hard180/3GiB respected, no retry. FullQ bytes and once-normalized
complete2K images independently checked; no old AQ/eigenvalues/certificate.
Post-guard recheck2.0611392501741648s/40075264B separate;2194closurepinsPASS.
New guarded total28813.11802012505s/30000;remaining1186.88197987495s.
All owners terminal. Result research/TEMPERATURE_MODE_RESULT001.md.

Selected index0: no qualified conventional mode. The native projected spectrum
includes a3.056555 mode with opposite-sign averages/residual0.0168162; a1.536423
mode has same-sign averages but residual0.07263682/ambiguous channel. These
are projected diagnostics, not independently recomputed all-mode residuals or
physical eigenvalue certificates. Computation acceptance does not supply the
required lambda>1/residual<=1e-9/definite-channel seed. No gap solve launched.

Reject automatic promotion/relaxation/enrichment. Next trace nonlinear
temperature continuation as a distinct candidate generator from the saved8.05K
stationary gap, with current2K occupations/operator; compare its cost and
validation with enrichment before any source/protocol/resource admission.
No old certificate may transfer; full native residual/conditioning still needed.
All response/4K/1%/comparison/cold-start gates remain open. Records-only staged
diffcheck required; unchanged493test/build source gate reused.

## Separate nonlinear2K warm-start source checkpoint

Traced correct rejection in the existing reduced solver: it requires an
accepted same-context linear seed, absent in fresh mode001. New separate
candidate path uses old8.05K gap shape only as an initial iterate, fixed1/2meV
starting scales and current2K phi/U/Q. One current reduced-map action sets
coefficients; unchanged reduced Newton core solves both cases. Require the
same1e-13coefficient threshold, definite positive nonzero Fermi branch and
cross-start gap agreement<=1e-8; no retries/extra amplitudes/tolerance changes.
Independent streamed readback reconstructs both starting projections, final
nonlinear coefficients, Uc, Fermi metrics and agreement. No full native residual
or conditioning/physical acceptance follows. No old mode certificate imported.

New native/readback/owner controls11PASS1.726s;full offline504testsPASS154.067s;
459maintained PythoncompilePASS;moment_refinement exit0;fresh source-only
two-object buildPASS1.215492750s. No separate configured typecheck. Staged diff
and public source CI required before a separate runtime admission. Frozen old
drivers/core/source records unchanged. Preparation costs outside guarded total.
Candidate forecast<60s/<512MiBindividual/hard90s/3GiB/quiet120/onejob, versus
2015.69s for another51column image production sweep. No material candidate or
new runtime yet; guarded total28813.11802012505s/cap30000 unchanged.

## Prospective nonlinear candidate001 admission

Source2075f72 CI46231639951PASS;504test/source gate reused unchanged.
TEMPERATURE_CANDIDATE_ADMISSION001.md admits one fresh two-start job after
exact2212pin manifest publication. Forecast<60s/<512MiB;hard90s/3GiB/quiet120;
no retry, extra amplitude, tolerance or deadline changes. No cap expansion;
guarded before28813.11802012505s/30000 leaves1186.88197987495s. Worst-case90s
leaves1096.88197987495s; no subsequent full native residual run admitted.
Uses current2K U/Q and occupations; old8.05K gap shape only as initial iterate.
Both positive nonzero reduced roots and independent readback must agree.
Any failure charged and stopped. Leave Brave/Docker/other studies untouched.
Source/readback/current/old-gap closures verified during staging; no historical
custom objects used by the fresh two-object build. Records-only diffcheck.
Goal meter006 records7,216,616tokens/106,075elapsed seconds at06:03:20UTC;
not billable cost/CPU/energy; guarded native/historical totals separate.

## Candidate001 failed: real logical serialization rejected before Newton

Manifest/admissionbbf196b public before launch; source2075f72 CI PASS.
TerminalFAIL8.555155666545033s/exit1, individual113639424B/group138510336B;
watcher failed,2212inputs unchanged, no candidate or readback. Full charge:
28821.673175791595s/30000;remaining1178.326824208405s;historical separate.
No live material owner/watcher and no automatic retry. No full-candidate RAM
claim from this pre-solve peak. Failure record/diagnosis in
research/TEMPERATURE_CANDIDATE_FAILURE001.md and temperature_candidate001_failure.json.

Verified actual geometry line4=' T' from Fortran list-directed logical output;
new driver incorrectly compared the raw string with'T'. Error stop occurs
before old-gap loading/Newton. The fixture manually wrote'T' without padding;
Python independent reader already strips whitespace. This is a reader bug,
not evidence against the nonlinear candidate. Preserve failed frozen source.
Next: writer-reader whitespace regression, new source-versioned trim fix with
false-flag rejection and matching fresh build owner; adjacent invariants and
all source/CI gates; new explicit corrected-source resource decision/manifest
before any runtime. No tolerance/amplitude retuning or kernel allocation.
Records-only staged diff gate; original504tests describe failed source coverage,
not proof that the real serialization was accepted. Scientific goal incomplete.

## Candidate reader repair002 source gate

Preserved all failed v1 pinned files. Separate v2 numerical driver differs
only by trimming surrounding whitespace before comparing canonical'T'; make/
owner select v2 source/object closure. Frozen readback/core unchanged. Real
Fortran logical-writer regression reproduces v1 failure and proves v2 success
through independent nonlinear readback;false/malformed flags still rejected.
Adjacent stale state/branch/coefficients/provenance/fresh-root/terminal controls
retained. No new mathematical algorithm or post-failure tolerance change.

Python3.13 focused v2driver/owner12PASS2.257s;full516PASS97.409s;
462maintained PythoncompilePASS;moment replay exit0;fresh2objectbuild
PASS0.758815416s. No separate configured typecheck. Staged diff/source CI
required before any separately admitted corrected-source fresh-root attempt.
No material job/live watcher. Charged total28821.673175791595s/cap30000
unchanged;preparation/test/model/publication costs additional. Record:
research/TEMPERATURE_CANDIDATE_REPAIR002.md. Scientific goal incomplete.

## Corrected-source candidate002 prospective decision

Source0c3c34f CI46232470558PASS,516test/source gate reused unchanged.
Admission002 records a fresh attempt after the diagnosed pre-solve parser bug;
not an automatic algorithmic retry. Failed001 inputs/artifacts verified and
preserved in the2229pin new manifest;8.555155667s failure remains charged.
Before28821.673175791595s/cap30000;reserve<=90s, no cap increase;quiet120/3GiB,
one job;forecast<60s/<512MiBindividual;exact original1/2meV starts and all
thresholds unchanged. Public exact manifest/admission before launch. No full
native residual/4K/enrichment/current allocation. Records-only diff gate.

## Candidate002 reduced nonlinear result

Terminal PASS28.32618866721168s; independent reread2241closurepins PASS.
Both1/2meV starts converge, Fermi means1.114416710908/1.111996185632meV,
relative spread1.137682614379e-12. Coefficient residuals1.5613e-16/5.1799e-15.
No full-native residual, conditioning or physical response qualification.
Peak group209895424B; individual181665792B. Postread6.323082375s additional.
Charged28849.999364458807s/cap30000; remaining1150.000635541193s.
Source516tests/462compile/moment/fresh build and CI reused unchanged.
Records-only diff check. No live owned job. Next new2K full residual path
needs source gates and separate admission. See research/TEMPERATURE_CANDIDATE_RESULT002.md.

## Full2K residual handoff source slice1

Traced old full-map beta fixed8.05K and unnecessary four-vector derivative path.
Added separate104line candidate payload/finite-T occupation module; saved gaps
only, no Q/U. Reader rejects stale temperature/context/counts/summary/trailer,
nonfinite/truncated payloads, nonzero padding, changed Fermi metrics/starts.
Actual Fortran candidate writer feeds reader fixture; exponential and linear-
ratio occupation identities include zero energy/negative gaps/unequal sides.
Preserved frozen sources. No full-native residual claim or runtime admission.
Python3.13 focused11PASS5.229s;full527PASS194.194s;463PythoncompilePASS;
moment replay exit0;fresh module compile against pinned publicQE PASS1.145920375s;
no configured separate typecheck; git diff --check required. Native ledger
unchanged28849.999364458807s/cap30000. Next rank1 tiled checkpoint pass/owner
with separate measured resource decision. Source gate/trace stored in research.

## Explicit2K rank1 full residual source gate

Existing8.05K driver preserved. New native driver/apply/make and Python owner/
readback implement one temperature-correct nonlinear vector,64row native tiles,
8192row internal checkpoints and direct128vs64+64 qualification. Both native
orientations independently summed at selected states; complete residual and
numerical pass separate from computation completion. No conditioning/response
claim; unchanged1e-10Ry/1e-5ratio thresholds. No runtime admitted yet.
Focused33PASS8.113s;full549PASS165.069s;468Pythoncompile/momentPASS;
fresh16objectbuildPASS5.279408625s; actual executable rejects6stale/malformed
controls before init;2241parentpinsPASS6.046804834s. Earlier fixture compile
omitted production -ffp-contract=off, yielding a one-ULP bound discrepancy;
fixture flags corrected, bound unchanged. Adjacent checkpoint/lineage/terminal
failures covered. No configured separate typecheck. git diff --check gate.
New guarded ledger unchanged28849.999364458807s/cap30000; no material job.
Sourcegate001/detailedSOURCE001 in research; sourceCI next. Goal meter007
observed7428174tokens/108343elapsed seconds (not billable/CPU/energy).

## Native2K nonlinear qualification001 prospective decision

Exact source0012a69 publicCI46234627739PASS. Prior549tests/468compile/moment/
fresh16objectbuild source gate reused unchanged. One pilot, direct128vs64+64
in one initialization, admitted<=180s/3GiB after quiet120. Forecast<120s/
<1.6GiBindividual. Reduced candidate alone cannot establish full equilibrium;
this pilot qualifies nonlinear arithmetic/checkpoints and measures a full-pass
forecast.2288pin exact manifest/admission must be public before launch.
Charged before28849.999364458807s/cap30000; no cap increase/full-pass admission.
Failure charged/no automatic retry. Records-only diff gate.

## Nonlinear qualification001 early native failure

Terminal FAIL68.96745570842177s, child SIGSEGV before coefficients/grid; no
weights/action/checkpoints/readback.2288pins unchanged. Early new ANY(dxq/=0)
precedes allocation in upstream grid construction; old map checks after init.
Source/symbol/disassembly trace recorded; actual-driver lifecycle regression
next. Preserve failed source/root, version smallest placement fix and retain
Q0 rejection; all source/CI gates and new explicit decision before any attempt.
Peak individual133152768B/group142180352B is failed early residency, not an
improvement. Charged total28918.96682016723s/cap30000; remaining1081.0331798327716s.
No material job or automatic retry. Records-only diff gate.

## Versioned Q0 lifecycle repair002 source gate

Actual frozen driver fixture fails before grid allocates dxq; v2 with check
after verified initialization completes all3qualification actions; initialized
nonzero dxq rejected before action. Only check placement changes numerically;
v2make/owner objectpaths versioned, frozen001 preserved. Kernel/occupations/
readback/thresholds unchanged. Two lifecycle testsPASS1.424s;owner6PASS0.050s;
full557PASS166.522s;471Pythoncompile/momentPASS;fresh16objectbuildPASS
5.260382875s;no separate configured typecheck;staged diff gate.
Source gate002/repair002 records in research; public exact-sourceCI next.
No corrected job admitted/live. Charged total28918.96682016723s/cap30000;
remaining1081.0331798327716s;failed001 remains preserved and fully charged.

## Corrected-source nonlinear qualification002 prospective admission

Source78b804e CI46235601631PASS.557test/471compile/moment/fresh16object
source gate reused unchanged. Separate admission after reproduced/diagnosed
pre-grid failure, not algorithmic retry.2369pin exact manifest retains failed
001 artifacts/charge; new fresh002root, corrected lifecycle only. One init,
direct128vs64+64, unchanged native/readback/thresholds;hard180s/3GiB,quiet120,
forecast<130s/<1.6GiBindividual. Before28918.96682016723s/cap30000;
no full pass or cap increase. Publish exact manifest before launch.
Records-only diff gate; scientific goal incomplete.

## Actual2K nonlinear qualification002 accepted

GuardPASS85.6959944171831s; independent2391closurepinsPASS;direct128==64+64
BITWISE. Uncached maxerror5.293955920339377e-23; independent occupations
error4.235164736271502e-22. Group975618048B/individual959840256B; source557
tests/471compile/moment/build/CI reused unchanged. Postread0.092635375s
additional. No full nonlinear residual or physical response accepted.
Charged29004.66281458441s/cap30000;remaining995.337185415589s.
Measured maxrowrate projects946.573s rows +82.102s conservative guard overhead
=1028.676s;15%row margin1170.662s. Unsampled row mix unknown; hard stop needed.
No full pass admitted by pilot result. Records-only diff gate; no live job.

## Complete2K residual001 value/cap decision and prospective admission

Pilot002 qualified material arithmetic/occupations/ordered checkpoint and
sub1GiB group memory; two positive2K reduced roots plus8.05K anchor yield a
credible numerical equilibrium path. Full residual is the next decisive test;
coefficient or selected rows cannot substitute. Physical interpretation and
conditioning/grids remain separate. Forecast maxpilotrowrate1028.676s with all
nonrow overhead;15%row margin1170.662s. Unsampled row variability not bounded.
Explicit +300s ceiling change30000->30300 under conditional16h campaign
authority, for one initial complete action only. Hard1200s/3GiB;quiet120.
Before29004.66281458441s;worst30204.66281458441<=30300;historical11357.646588s
separate, even cap+history11.57h<16h. No use of full16h budget implied.
Source78b804e CI46235601631PASS;557test/source gates reused unchanged;2395pin
exact manifest/admission must be public BEFORE launch. Ordered8192row internal
checkpoints; no automatic retry/resume, deadline/tolerance change or second pass.
Original Rinf1e-10Ry/RMSratio1e-5, complete action/pass distinct. Next expensive
response allocation must revisit functional/conditioning/grids. Records-only
diff gate. No physical1%/response/scientific-goal completion claim.

## 2K full-left rejection witness001; full001 intentionally stopped

Candidate002 REJECTED: accepted2391pin qualification002 closure independently
rechecked; nine complete-left observations (six unique rows) fail original
1e-10Ry gate. Row1 residual-1.7151667703561575e-5Ry; comparison-allowance-adjusted
lower bound1.7151667508813806e-5Ry. Full norm/RMS not measured. Prior full admission
missed the distinction: selected rows cannot ACCEPT, but one can REJECT.
New saved-data witness check enforces that distinction; original frozen source,
input/results/admission preserved. No partial-right increment used.
Full001 deliberate scopedSIGTERM, guardFAIL/exit-15,45artifacts hashed;
307.53488983307034s charged, sampled group988839936B. Total29312.197704417482s
of30300s, remaining987.802295582518s; historical11357.646588s separate.
No full acceptance, retry or new native admission. No owned job remains.
Validation: offline full suite561testsPASS111.279s; final narrow witness5tests
PASS0.001s (adds stale/wrong-temperature case after full suite loaded module);
473maintainedPythonfilescompilePASS; moment_refinement replayexit0;
gitdiffcheckPASS. Existing native code unchanged, native fixture builds run in
full suite; no separate typecheck. Source-only rejection check needs no new
production executable. Full result/source/artifact hashes in
research/temperature_residual_witness001_result.json. Goal incomplete.

## Saved occupation diagnostic001 and bounded next alternative

Public rejection commitb930ded CI46237236052PASS. Streamed accepted2241pin
candidate/complete fresh-mode plus accepted residual-pilot provenance check:
occupation projection defect15.6065372351% in unweighted2norm; coefficient
residual1.56125e-16. Linearweights*phi vs nonlinearchi agrees4.23516e-22;
acceptedmode had already checked allonce-normalizedU entries bitwise. These
observations support a missing nonlinear direction, not a response-error bound
or exhaustive proof that no implementation error exists.
Stop-pinned checkpoint16384finite/padding/metadataPASS; first128LEFT rows match
acceptedpilotbitwise; first8192LEFT rows preservedbitwise. PartialRIGHT sums
remain incomplete, guardreceiptFAIL; seed NOT admitted for resume.
Complete diagnostic10.05095879221335s /45481984B(~43.4MiB), zero guardednative.
Next source work: separately validate interruptedprefix completion with uncached
imported/newLEFT and FULLRIGHT controls, then one rank51->52 occupation enrichment.
Planning only: remaining50483rows~714.64s+82.10soverhead~796.74s; hypothetical
hard900fits987.80sremaining. No actualnativeadmission/budgetchange here.
See research/TEMPERATURE_OCCUPATION_DIAGNOSIS001.md for source/test/receipt gates.
Final validation results follow; an older full_step_segment_analysis subtest
failed in one full run while precedinglocal561testset/CI and focused3test rerun
passed. Failure cause is under inspection; no newnativejob admitted meanwhile.

Final failure diagnosis: the562test run finished104.058s, one fixture child
SIGKILL(-9) before receipt mutation. OS reportverify-gap-seed.x-2026-11-28-231944.ips
explicitly CODESIGNING /Taskgated Invalid Signature, not evidence of OOM.
Frozenfixtureexecutes then overwrites samebinarypath; staleinode signingstate
is the supported mechanism. NewmacOSrunner uses scopedfreshinodeatomicreplace;
no scientificcode/historicaltest edited, no skippedtest/retry/tolerancechange.
Replacement2testsPASS0.003s; finalMacrunner564testsPASS122.469s including native
fixturebuilds and receiptcase. 476PythoncompilePASS; momentrefinementexit0;
gitdiffcheckPASS; no separatetypecheck/productionnativebuild applies.
Read-onlysystemqueryafterfailure:58%systemmemoryfree metric, swap7612MiB used;
that does not establish pressure atfailure. No unrelated app was modified.
Campaignusage008:goal-meter7639869tokens/110848elapsedseconds at observation;
not billabletoken/CPUenergy/dollar estimates. Native29312.197704417482s separate.

## Prospective2K occupation-image completion001

Sourceaa098ed CI46238496799PASS. Local589testsPASS100.477s plus stagingboundary
1testPASS0.001s;485Pythoncompile/moment/diffPASS; fresh17objectbuild3.259277875s.
Newsource checks complete uncached imported/newLEFT and FULLRIGHT sums;
interruptedprefix provenance2439pinsPASS. No frozen source/receipt changed.
Prospective2451pin manifest +admission staged; must be public BEFORE launch.
Purpose: completeAphi for one missing nonlinear occupation direction, not
accepting rejectedcandidate002. Hard900s, quiet120s/onejob/3GiB/singlethread.
Before29312.197704417482s; worst30212.197704417482<=30300, no capincrease.
Forecast796.7439s before newoverhead; uniform15%rowmargin903.9402s is NOT covered
by900hardbound. Timeout/failure charged, no automatic deadlineextension/retry.
Full residual/conditioning/current/grids/physical1%remain distinct. Goal incomplete.

Completion001 admissiona2b21b8 public remote verified before launch. Guard
exec95858 /watch35242; observed waiting normal pressure1, then running after
quiet120s with owned child37715. Hard900/no extension/no retry; charge terminal
receipt next. Streaming one-column enrichment implementation is light preparation
only and has not consumed an unaccepted action or launched a second native job.

## Accepted complete2K action001; candidate still rejected

GuardPASS461.5083309165202s; fresh17objects3.111556083s; native setup/action
444.577742125s, rowloop390.39472s for50483rows. Sampledgroup1009090560B
(~962.34MiB). Imported16384LEFT bytes preserved through all7checkpoints;
complete uncached imported/newLEFT and FULLRIGHT controls error0/bound2.00773e-13;
newpassincrementerror7.25e-19; independentoccupations4.24e-22; weightsbitwiseold.
Persisted independent recheck8.8491s/68780032B,2479closurepinsPASS.
FullRinf2.476625614e-5Ry; RMSratio0.1246299059: originalcandidate002 REJECTED.
Action accepted for occupation enrichment, not candidate/conditioning/physics.
Chargednative29773.706035334002s of30300;remaining526.293964665998s.
Historical11357.646588s separate; interrupted307.534889833s retained, total
interrupted+completion769.043220750s. No automaticnativefollowup admitted.
Watcher35242completed;scientificchildgone. No unrelated app/Docker touched.

## Streamed rank51->52 occupation preparation001

Accepted completeaction suppliesAphi for one measured nonlinear occupation.
Streamed three-pass matched direction/action subtraction, then oldQ/newq/oldU/newu
layout.49.02MiB processpeak /14.896068334s, no native seconds. Defectnorm
0.003533218858082321 (relative0.15606537235087287), newnorm1, oldQoverlap4.94e-18.
Independent persisted replay4.350107250s/54.23MiB: oldQ/U bytes preserved,
phi reconstructed2.52e-18 and completeimage1.87e-18Ry. This is pointwise action
reproduction, NOT a newly solved root/global norm/response certificate.
Core3testsPASS0.002s, preparation4PASS0.308s; fullMacrunner597PASS103.150s;
490Pythoncompile/moment/diffPASS; no changed native source/rebuild needed.
Public preparation manifest explicitly post-executionPythonprovenance, not a
native guard receipt. New52rankcandidate must be separately source/admitted.
Native still29773.706035334002s of30300;remaining526.293964666s; no heavy job.
Usage009 goalmeter7752089tokens/112418elapsedseconds, not billable/energy/dollars.
Goal remains incomplete; do not replace response/conditioning gates with this fit.

## Rank52 occupation candidate001

Source2efc486 CI46240441026 PASS; admission9c3ca80 and exact2496pin manifest
edfc01a public before launch. Watcher3418 completed after quiet120s; terminal
PASS27.795425875112414s, exit0. Peak group250265600B (~238.67MiB),
individual182763520B (~174.30MiB). Owner missing from subsequent `ps` check.
Fresh two-object build0.6051711249165237s; native candidate solve2.466744333971292s.
These inner timings exclude guard/provenance overhead and are not whole-workflow costs.
No unrelated app, Brave, Docker or other study was changed.

Both registered initial amplitudes1/2meV converged in5 Newton iterations.
Independent coefficient residuals2.255140518769849e-16 /
2.0771958372106658e-16 satisfy the unchanged1e-13 gate. Fermi gap averages
1.42238332639232 /1.4157090291616015meV; minimum positive-weight Fermi gap
1.1032017549227455meV. Cross-start relative gap difference
1.389513516518437e-14 meets1e-8. Independent Uc reconstruction is exact;
start-projection errors below2.603e-16. This candidate differs materially from
the rejected rank51 result (~1.11meV), but difference is not evidence of greater
full-space accuracy.

Fresh preparation ancestry/replay was checked within the guarded owner and
again independently after it. Public result preserves the raw guarded readback
and verifies2508 closure pins. Post-guard preparation+candidate recheck
20.48024958278984s /71827456B (~68.50MiB) is additional cost, excluded from
native ledger. Quiet waiting, staging, source tests and publication are also
additional. Source validation603tests PASS101.532s,494Python compile PASS,
moment replay exit0; unchanged native source/core/readback.

Guarded native total29801.501461209114s of30300s; remaining
498.498538790886s. Historical11357.646588s separate. No next native job is
admitted. Next: separately qualified native complete-row rejection screen of
this candidate, before considering any full action. A screened pass cannot
accept a candidate or bound the full residual.

The goal remains incomplete: accepted full-space gaps at2/4/8.05K, conditioning,
error transport, grids, physical current/units/vertex assumptions, matched
comparison,1% numerical qualification and public cold start remain required.

## Rank52 native screen001

Source8a5f4ce CI46241204271 PASS. Admission1c2a6df and exact2517pin manifest
ab29b0a were public before launch. Quiet120s completed; terminal PASS
57.00001724995673s, exit0. Group peak1040220160B (992.03MiB),
individual971948032B (926.92MiB). Watcher35629 and owned children
38666/38981 are absent from subsequent ps. No other app/study was changed.

The fresh16object build cost2.7735086670145392s; native initialization/action
31.92367291683331s. Direct128rows0.887930s, head64rows0.448358s and tail64rows
0.454941s; these inner timings are not whole-workflow costs. Direct/split
images agree bitwise. Uncached control maximum error2.6469779601696886e-23,
comparison bound at least2.0021907708600216e-13. Independent nonlinear occupation
error4.235164736271502e-22, bound5.0001649510917364e-15. Complete LEFT rows and
partial RIGHT increments remain distinct. Independent post-guard readback
0.045327166095376015s /58376192B is additional;2539closurepins accepted.

Frozen complete-row witness evaluation rejects the gap. Largest sampled lower
bound1.7302667394468608e-6Ry at LEFT1 exceeds1e-10Ry. All9 observations
(6unique rows) reject. LEFT1 is about9.91times smaller in absolute residual than
the rejected rank51 candidate's witness, but this is not a global convergence
rate or an upper bound. No full action, full residual norm or RMS was measured.
Do not launch a full sweep to decide whether this candidate passes: it fails.

Native total29858.50147845907s of30300s; remainder441.4985215409288s. Historical
11357.646588s separate. Source/tests/preparation/staging/quiet/post-guard/witness
costs are additional. No followup native job is admitted by this result.

Next: measure the new nonlinear occupation projection defect from saved arrays,
then decide whether another action for basis enrichment has sufficient value.
Any such action must explicitly target enrichment of this already-rejected
candidate, have its own source qualification/admission and prospective ledger.
A full enrichment action would likely exceed the current remainder and requires
a recorded budget decision under the campaign mandate. No automatic cap change.
Response, full-gap, conditioning, grid, physical current and1% gates remain open.

## Rank52 occupation diagnostic002

The complete-row native screen already rejects rank52. This diagnostic asks a
separate question: does the rejected root still have a resolved nonlinear
occupation component outside the current Q space, making another measured
operator action a plausible basis update? It does not test a new equilibrium.

`temperature_occupation_diagnostic002.py` independently replays accepted
preparation ancestry, streams the52 Q columns, checks the saved coefficient
equation and reconstructs the occupation. It also checks the identity between
linear-weight times occupation and the nonlinear native weights. The original
rank51 diagnostic and all pinned source/results are preserved. No native
operator evaluation, interpolation, new tolerance or physical assumption is used.

Measured2K occupation norm0.028129367416920615; discarded Euclidean norm
0.0005633415036469003; relative defect0.02002681024771408 (2.002681%). The prior
rank51 relative defect was15.606537%. Saved coefficient residual
2.255140518769849e-16; normalization identity error4.235164736271502e-22.
The exact result, source identity and2508input bindings are in the adjacent JSON.

Runtime21.94076916668564s, peak67420160B (~64.30MiB), native0s. This is additional
Python cost, not free workflow time. The calculation is bounded by a few state
vectors and one streamed column; it never loads the full113MB Q/U basis at once.
Full regression/compile/moment results are recorded in the source-gate JSON.
No separate typecheck is configured; no native source changed.

The two measured improvements support one more targeted action: the unresolved
occupation shrank15.6%->2.0%, and the complete LEFT1 residual fell roughly9.91x.
Neither is a global contraction factor, conditioning certificate or response
error bound. The rank52 gap remains rejected at1.73e-6Ry vs1e-10Ry. There is no
basis for extrapolating these two steps to convergence or claiming1% accuracy.

Decision: prepare a separately source-qualified complete action **for basis
enrichment only**, preserving this negative result. Do not buy a full image to
retest whether this candidate passes. With the previous full action costing
~769guarded seconds including interruption and completion, a prospective900s
single-action envelope is reasonable; the faster latest128row pilot is not a
reliable whole-sweep guarantee. Current441.4985215409288s remaining is too small
for that envelope. Any launch needs a new public expected-return/budget decision
under the conditional16hour campaign ceiling, explicit prospective cap and
manifest, source CI, normal-pressure window, unchanged3GiB resource limits and
terminal charge. This document does not raise the cap or admit a native job.

If that action is obtained, require full uncached/prefix controls and use it to
add exactly the unresolved occupation direction with its matched image. Then
run the same two-start solve and native rejection screen before allocating any
acceptance sweep. Reassess after each measured step; no automatic retries,
tolerance changes or large screening campaign. Current native total
29858.50147845907s of30300s; no owned heavy scientific job remains.

The full objective remains open: accepted full gaps, conditioning/error
transport, grids,2/4/8.05K response, physical current/units/vertex assumptions,
matched isotropic comparison,1% numerical qualification and public cold start.

## Complete rank52 enrichment action001

Source969f783 CI46242282647 PASS; prospective2550pin manifest753a40c public
before launch. Quiet120s completed. Terminal PASS519.1397679168731s, exit0;
sampled group1040891904B (992.67MiB), individual971931648B (926.91MiB).
Watcher66304/owner69520/native70170 all absent from subsequent ps. No unrelated
app, Brave, Docker or other study was changed.

Fresh16object build2.6684550419449806s; native setup/action486.64437049999833s;
full row loop447.4621s. Inner timings exclude preparation/rejection validation,
compiler/guard overhead and are not whole-workflow costs. All nine ordered
checkpoints through66867 validated. Previously completed LEFT bytes preserved.
First128 LEFT bytes exactly match accepted direct qualification; nonlinear
weights bitwise equal qualification. Complete uncached LEFT1/33434/66867 and
RIGHT1/33970/67940 agree exactly with stored action (error0, comparison bound
2.006727672992588e-13). Independent nonlinear occupations error
4.235164736271502e-22, bound5.0001649510917364e-15.

Independent persisted recheck2.229832500219345s /68419584B (65.25MiB) is
additional cost, excluded from native ledger;2580 accepted closure pins.
Preparation, tests, staging, quiet waiting, model/publication and other unguarded
work are also additional. No energy, billable tokens or dollar estimate inferred.

Full active Rinf2.8159993158353286e-6Ry vs1e-10Ry; RMSresidual/RMSgap
0.009150902786384163 vs1e-5. The candidate remains REJECTED, as the screen
already established. Compared with the rank51 complete action, Rinf is about
8.79x smaller and RMSratio about13.62x smaller. These two measurements are not
a convergence-rate certificate; a0.915% RMS gap residual does not establish
1% response error, conditioning, grid convergence or physical accuracy.

This image is accepted only as material for the next matched occupation/image
basis direction. No new equilibrium is accepted. Guarded native total
30377.641246375944s of31000s; remainder622.3587536240557s. Historical
11357.646588s remains separate. No next native job is admitted automatically.
Next locally qualify a streamed rank52->53 preparation, preserve all old Q/U
bytes, independently replay the measured occupation/image, then separately
qualify/admit any new two-start solve and native rejection screen.

Full campaign response/conditioning/grids/current/units/vertex/matched comparison,
1% numerical qualification and public cold-start gates remain open.

## Rank52->53 occupation preparation002

The accepted complete action of the rejected rank52 root supplies Aphi for its
2.002681% unresolved nonlinear occupation. A new native kernel evaluation is not
needed for this step. `prepare_temperature_occupation_v2.py` requires the accepted
full action, preserved qualification LEFT prefix, recorded rejection, accepted
candidate and independently replayed prior rank52 preparation. The frozen first
preparation accepts a rank51 Ritz-mode/completion parent and cannot represent
this ancestry. The new version changes that ownership boundary only; it preserves
the same streamed three-pass matched Gram-Schmidt and binary layout.

In plain terms, the new basis keeps everything already measured and adds the
missing direction with its measured response. Reusing a mode/completion label
would erase which calculation supplied that response; editing the first source
would invalidate old input bindings. A separate short version is the smallest
coherent change. No native arithmetic, physical inputs or tolerance changed.

Prepared dimension135880/rank53 basis115226240B: oldQ52, newq, oldU52, newu.
Old Q/U blocks are bitwise preserved. Defect norm0.0005633415036469003,
relative0.02002681024771408; new direction norm1, maximum old-Q overlap
7.949512292710379e-18. Preparation25.33014470897615s, peak73121792B (~69.73MiB).
Independent replay3.1683626668527722s /56590336B (~53.97MiB): occupation error
3.0357660829594124e-18 and measured image error1.870248747537495e-18Ry,
comparison limit2e-13. This reproduces one measured input/action, not a global
operator norm, a new equilibrium, conditioning or response certificate.

Public manifest is explicitly POST-EXECUTION Python provenance. Raw preparation
identity, full accepted ancestry and exact output identities are recorded. The
result is qualified for a new candidate trial, not a native guard receipt; do
not pass it to a generic guarded-run acceptance helper. No new native job is
admitted by this artifact. Future ownership must verify this generation's full
rank52 parent and preserved prior preparation, not relabel it as rank52 itself.

Four focused tests PASS0.224s cover bounded copying/truncation, reused output,
incomplete/unaccepted action or wrong basis, and full-sized serialization with
sentinels in both old blocks and both new columns. Full623tests PASS98.995s;
503Python sources compile PASS; moment replay exit0; diff check PASS. No separate
typecheck configured; native source unchanged and existing native fixtures run
in the full suite. Source identities and check results are in source-gate002.

All Python preparation/replay/test/publication costs are additional to native
ledger30377.641246375944s of31000s; remainder622.3587536240557s. Historical
11357.646588s separate. No heavy scientific job remains. Next separately qualify
and admit a rank53 two-start solve, then native rejection screening before any
full acceptance action. Response, conditioning, grids, current/units/vertex,
matched comparison,1% numerical qualification and public cold-start remain open.

## Rank53 candidate002

Source62ee76a CI46243984231 PASS; exact2594pin manifest8472f35 public before
launch. Quiet120s completed; terminal PASS39.79990416672081s, exit0. Sampled
group190414848B (181.59MiB), individual186023936B (177.41MiB). RSS group sampling
is every2s; it is not an instantaneous peak guarantee. Watcher8056 completed;
verify its live/terminal state before resuming, never duplicate the run.

Both fixed initial amplitudes1/2meV converged in5 Newton steps. Independent
coefficient residuals3.226585665316861e-16 /2.3592239273284576e-16 satisfy1e-13.
Fermi gap averages1.3977305605534731 /1.3911978843120136meV; minimum positive
weight Fermi gap1.0846233816480302meV. Cross-start relative gap difference
5.1698660203775335e-14 meets1e-8. Independent Uc reconstruction exact;
start-projection errors below2.603e-16. No full residual or physical response
is inferred from those reduced checks.

Fresh two-object build0.5255305408500135s, native candidate
2.377812084276229s; these are inner timings, not whole workflow.
Independent post-guard ancestry and candidate recheck32.99999937508255s /
77332480B (73.75MiB) is additional.2606 accepted closure pins. Preparation,
source tests, staging, quiet wait, model/publication and other unguarded work
are additional costs. Native ledger30417.441150542665s of31000s;
remaining582.5588494573349s. Historical11357.646588s separate.

Source snapshot passed629local tests/507Python compile/moment; the separately
prepared screen snapshot passed636tests/509compile/moment and public CI9057772.
The native driver/core/solver/readback and all numerical thresholds are unchanged.
No Brave, Docker or unrelated study changes; no paid service/outreach/subagents.

This is a new reduced root, not a newly accepted full-space equilibrium.
Next the separately admitted complete-row native rejection screen must consume
this exact public result and actual terminal ledger. A screened pass cannot
accept a full residual. No full action or automatic retry is admitted here.
Response, conditioning/error transport, grids, physical current/units/vertex,
matched comparison,1% numerical qualification and public cold start remain open.

## Rank53 native screen002

Source9057772 CI46244220737 PASS; conditional admission and exact2614pin
manifestf905ed1 public before launch. Accepted candidate002 public8237464.
Quiet120s completed; terminal PASS70.25297429133207s, exit0. Sampled group
1048444928B (999.88MiB), individual971964416B (926.94MiB). Watcher11880 completed
and absent from subsequent ps. No unrelated app/study was changed.

Fresh16object build2.648924082983285s; native setup/action31.661530625075102s.
Direct128rows0.897633s, head64rows0.452762s, tail64rows0.465285s. These inner
timings are not whole-workflow costs. Direct/split images agree bitwise;
uncached maximum error2.6469779601696886e-23, comparison bound at least
2.0021945400488517e-13. Independent nonlinear occupation error
8.470329472543003e-22 vs bound5.000162904180375e-15. Complete LEFT sums remain
distinct from partial RIGHT increments. Independent saved-array readback
0.04521187534555793s /58605568B is additional;2636 closure pins accepted.

Frozen witness evaluation rejects all9 observations (6unique LEFT rows).
Largest sampled residual lower bound7.017548234297085e-8Ry vs1e-10Ry atLEFT1.
The same row had1.7302667394468608e-6Ry at rank52: about24.66x larger. This is
sampled improvement, not a global norm, convergence-rate guarantee or response
error bound. No full rank53 action/RMS measured. Do not buy a full sweep just
to decide whether this candidate passes: it is already rejected.

Native total30487.694124833997s of31000s; remainder512.3058751660028s. Historical
11357.646588s separate. Preparation/tests/staging/quiet/model/publication,
post-guard and uninstrumented witness evaluation are additional costs.
No automatic followup native job or cap increase is admitted.

Next saved-array occupation defect measurement, then a recorded value/budget
decision for a complete action only if another basis enrichment is justified.
The prior full image cost519.140s; current remainder is smaller even than that
observation and cannot cover a conservative900s envelope. Response, full-gap,
conditioning/error transport, grids, physical current/units/vertex assumptions,
matched comparison,1% numerical qualification and public cold start remain open.

## Rank53 low-memory occupation diagnosis003


The accepted native arithmetic screen rejects the rank53 gap: complete LEFT1
residual lower bound7.017548234297085e-8Ry exceeds1e-10Ry. That same-row bound
is24.66x smaller than at rank52, but does not establish a full norm or response
error bound. This independent saved-array diagnostic asks whether another
matched occupation direction is resolved outside the current basis.

Execution path: accepted candidate002 -> generation2 preparation ancestry and
streamed replay ->53 Q columns -> saved coefficient equation -> reconstructed
occupation and independent linear-weight/nonlinear-weight identity. Existing
pinned source/results are preserved. The new diagnostic changes only lineage
and expected rank from diagnostic002; no native arithmetic or tolerance changes.

Measured2K occupation norm0.02774051054193067; discarded Euclidean norm
2.761275367367312e-5; relative defect0.000995394574008851 (0.0995394574%).
Rank52 defect was2.002681%; rank51 was15.606537%. This decrease is measured,
not an operator-norm bound or a guarantee of future convergence. Coefficient
residual3.226585665316861e-16; occupation normalization error
4.235164736271502e-22. Accepted ancestry replay and2606 input bindings pass.

Wall35.23585524968803s, process peak74317824B (~70.88MiB), native0s.
The calculation streams one basis column and a few state vectors rather than
loading the115MB Q/U basis. This retains low memory use without changing the
scientific calculation or constraining other processes. Source-gate JSON records
636 regression tests,510 Python compilations and moment replay passing. No
separate typecheck is configured; native source is unchanged.

Decision: prepare a separately qualified full rank53 action for one additional
matched enrichment only. The already-rejected candidate does not need a full
sweep to decide acceptance. The decreasing occupation defect and complete-row
residual provide evidence for another targeted update; neither justifies an
unbounded sequence. A measured full action is needed to construct its matched
image. Previous rank52 full action cost519.140 guarded seconds. Current
512.305875166003s remainder is below even that observation, so no launch fits
the existing31000s cap. A prospective900s envelope and explicit budget/source/
manifest/CI admission are required before another native launch. This document
neither raises the cap nor admits a native job.

Native total30487.694124833997s; historical11357.646588s separate. Python work,
tests, publication, model, quiet and post-guard costs are additional. No owned
heavy scientific job remains. Brave, Docker and unrelated studies are untouched.
Full2K gap, conditioning/error transport, grids,2/4/8.05K response, physical current/
units/vertex assumptions, matched reference,1% numerical qualification and public
cold start remain open. The scientific goal is not achieved.

## Rank53 full-action source qualification002

Versioned owner changes only expected rank53, generation2 preparation validator
and its required source binding. Native arithmetic/readback/rejection helper are
unchanged; prior pinned owners remain preserved. Eight focused tests PASS.048s,
full 644tests PASS97.014s;512 Python compile/moment/diff PASS. Actual accepted
ancestry/rejection replay PASS2637screen/2586preparation pins,39.957366458s/
77742080B, native0s. Source/admission002 describe exact path/invariants and
prospective expected return. Exact source CI/public manifest still required;
cap31000 active, no watcher/native launch. Conditional31700s activation is not
a new runtime or scientific acceptance. Full scientific goal remains open.

## Rank53 action002 prospective activation

**Rank53 full-action exact manifest PUBLIC; cap31700s ACTIVATED.**
Source49a8a0b CI46245582784 PASS. Exact2645pin manifest
`research/temperature_occupation_action002_manifest.json` admits one hard900s
fresh full action for matched enrichment only. Native before30487.694124833997s;
1212.305875166003s remainder. Activation follows admission002 expected return
under16hour mandate; no tolerance/resource change or automatic next job.
Next120s normal-pressure watcher. No watcher/native process started yet.
Existing gap rejected; response goal incomplete. Earlier entries historical.

Historical11357.646588s separate; other workflow costs additional.

## Rank53 action002 live watcher

**Rank53 full-action002 watcher LIVE.** Watcher43253 confirmed in ps,
normal pressure; launcherexec34178. Exact2645pin manifest1ef37b8 public before
launch; source49a8a0b CI46245582784 PASS. Root
`research/raw/temperature-occupation-action-2k-002`; quiet120 then hard900s/3GiB.
Before30487.694124833997s, cap31700; terminal charge pending. One complete action
for matched enrichment only; no automatic retry or subsequent job. Candidate
already rejected; scientific goal incomplete. Inspect existing owner/receipt
before any new native work. Earlier entries are historical.

## Rank53 full action002 terminal evidence


The fresh full action completed all66867 rows and nine ordered checkpoints.
Source49a8a0b0ae7080340f96c38cce42421a3916f956, public CI46245582784 PASS;
exact2645pin manifest1ef37b8 was public before launch. Watcher43253 and its
owned group terminated; launcher34178 exit0. No owned scientific job remains.

Terminal guard PASS537.4586354163475s within900s. Sampled group1049264128B
(~1000.66MiB), individual971898880B (~926.88MiB), normal pressure throughout
sampled guard checks. Resource sampling is not an instantaneous peak guarantee.
Fresh16object build2.625447791069746s, native setup/action491.7150831250474s,
inner row loop452.702908s. These inner times exclude other workflow costs.

All complete uncached LEFT/RIGHT controls agree exactly, with comparison bound
2.0066433202355021e-13. Ordered checkpoints preserve completed LEFT bytes.
First128LEFT bytes equal accepted screen002 bitwise, as do nonlinear weights.
Independent occupation error8.470329472543003e-22 vs5.000162904180375e-15.
The separate post-guard saved-array replay PASS2.2284724577330053s/68354048B;
all2675 closure bindings accepted. See the manifest/result JSON for exact pins,
source/CI and terminal evidence. Raw terminal_guard_pass=False is deliberately
retained; only the public result adds verified terminal acceptance.

Full residual infinity2.1780108019491028e-7Ry exceeds1e-10Ry. RMS residual/gap
0.00047580992325183636 exceeds1e-5. The rank53 gap remains rejected, as the
prior screen predicted. Versus rank52, these full metrics improve12.93x and
19.23x respectively. They are measured reductions, not future convergence or
physical response error bounds. This accepted action is material for one new
matched occupation direction, not a qualified equilibrium or response.

Charged native before30487.694124833997s -> after31025.152760250345s; active
cap31700s, remaining674.847239749655s. Historical11357.646588s separate. Python
preparation/replay/tests/staging/quiet/model/publication/post-guard work is
additional. No paid compute, unrelated app/study changes, outreach or subagents.
No retry or native followup is automatically admitted.

Next: prepare the single unresolved occupation direction and its matched image
using these exact arrays and the frozen streamed algorithm; independently replay
old Q/U byte preservation and new direction/image identities before any reduced
solve. Do not treat a reduced root as a full-space solution. Conditioning/error
transport, grids,2/4/8.05K response, physical current/units/vertex assumptions,
matched isotropic reference,1% numerical qualification and public cold start
remain open. The full campaign goal is not achieved.

## Rank54 matched occupation preparation003


The accepted full rank53 action supplies the image of the unresolved nonlinear
occupation. The previous preparation is pinned to rank52 and generation1
ancestry; it cannot admit this new parent. A versioned preparation changes only
that ownership boundary to rank53 and the generation2 validator, retaining the
same streamed three-pass matched Gram-Schmidt, binary layout and tolerances.
In simple terms, it keeps all previously measured directions and adds one new
direction with its measured image. Editing old source would invalidate old
bindings; generalizing all generations would broaden this single-purpose step.

Trace: accepted full action002 and its recorded rejection/preserved screen prefix
-> accepted candidate002 -> independently replayed preparation002 -> matched
geometry/operator/beta/rank -> occupation and full native image -> streamed
orthogonalization -> byte-preserving Q/U insertion -> unchanged parent pins.
The independent replay checks both old blocks bitwise and pointwise reconstructs
the measured occupation/image. Existing rejected roots and raw results remain.

Prepared n135880/rank54 basis117400320B, layout oldQ53/newq/oldU53/newu.
Occupation defect norm2.7612753673673142e-5, relative0.0009953945740088519;
new direction norm0.9999999999999999, maximum old-Q overlap2.1185324605979665e-18.
Preparation42.891969999764115s, peak80035840B (~76.33MiB), native0s.
Independent replay3.4889486245810986s/57163776B (~54.52MiB): oldQ/U bytes
preserved; occupation error2.9815559743351372e-18 and measured-image error
1.8973538018496328e-18Ry, versus2e-13 comparison limit.2676 input pins.
This reproduces one measured input/action, not a new equilibrium or operator norm.

Public manifest is POST-EXECUTION Python provenance, not native admission.
Result permits a separately qualified candidate trial only. Four focused tests
PASS.260s cover bounded copy/truncation, reused output, incomplete/old/unverified
parents and full117MB serialization sentinels. Full648tests PASS98.810s;
514 Python sources compile PASS, moment replay exit0, diff PASS. No separate
typecheck configured; native source unchanged. Source gate003 binds exact files.

Native ledger unchanged31025.152760250345s/cap31700;674.847239749655s remain;
historical11357.646588s separate. Python/test/replay/staging/quiet/model/publication
costs additional. No owned heavy job, no new native admission. Brave, Docker
and unrelated studies untouched. Next qualify/admit the rank54 two-start root,
then rejection screen before allocating any full acceptance action. Conditioning/
error transport, grids,2/4/8.05K response, physical current/units/vertex assumptions,
matched isotropic reference,1% numerical qualification and public cold start
remain open. The full campaign objective is not achieved.

## Rank54 trial source qualification003

**Rank54 trial source locally qualified; exact source CI pending.**
[Source](research/TEMPERATURE_OCCUPATION_CANDIDATE_SOURCE003.md):655tests/
518compile/moment PASS; actual generation3 preparation validation2681pins,
46.656s/76.02MiB, native0s. Preparatione4199e7 CI46247080576 PASS.
[Admission003](research/TEMPERATURE_OCCUPATION_CANDIDATE_ADMISSION003.md) is one
hard120s two-start trial only after exact source CI and public manifest.
No native launch. Native31025.152760250345s/cap31700;674.847239749655s remain.
No cap increase. Scientific goal incomplete; earlier entries historical.

Versioned generation3 validator/owner preserves native arithmetic, two-start
solve, tolerances and readback. Old schema/rank fail before pin replay. Seven
focused tests PASS.014s; full655tests PASS95.967s. Real2681pin ancestry validation
PASS46.656309875s/79708160B, additional Python cost. Conditional120s admission
follows measured preparation and cheap saved-array solve; no cap increase or
automatic screen. Exact source CI/manifest still required before launch.

## Rank54 screen source qualification003

**Rank54 screen source locally qualified; candidate trial staging.**
[Screen source](research/TEMPERATURE_OCCUPATION_SCREEN_SOURCE003.md):662tests/
520compile/moment PASS. Conditional screen requires accepted candidate003,
actual terminal ledger, exact source CI and public manifest; none launched.
Trial source1c7e98e CI46247335274 PASS; candidate003 exact manifest being staged.
Native31025.152760250345s/cap31700 unchanged. No owned heavy job.
Scientific goal incomplete; earlier entries historical.

Qualification-only owner changes generation/rank bindings; native arithmetic,
controls/readback unchanged. Seven focused PASS.029s, full662PASS102.647s;
520compile/moment/diff PASS. No native admission without accepted trial and
source CI/manifest; no full-action admission.

## Rank54 trial003 prospective manifest

**Rank54 candidate003 exact manifest staged for public launch.**
Source1c7e98e CI46247335274 PASS;2689pin prospective manifest
`research/temperature_occupation_candidate003_manifest.json`. Before
31025.152760250345s/cap31700; onehard120s trial, no cap increase. Next public
push then quiet120normal-pressure gate. No watcher/native process launched yet.
Screen sourcea9c3e32 locally qualified; its public CI pending. Scientific goal
incomplete; no full residual or response accepted. Earlier entries historical.

## Rank54 candidate003 live watcher

**Rank54 candidate003 watcher LIVE.** Watcher87489 confirmed in ps,
normal pressure; launcherexec66447. Exact2689pin manifest33007f2 public before
launch, source1c7e98e CI46247335274 PASS. Quiet120 then hard120s/3GiB; root
`research/raw/temperature-occupation-candidate-2k-003`. Before31025.152760250345s,
cap31700; terminal charge pending. No retry/duplicate or automatic followup.
Screen sourcea9c3e32 CI46247541274 still pending; no screen launched.
Scientific goal incomplete. Earlier entries historical; inspect live owner first.

## Rank54 candidate003 accepted reduced root


Source1c7e98ede2afff2566d05f6918b8fc9fbfda9d8e public CI46247335274 PASS;
exact2689pin manifest33007f2 public before launch. Preparation003 ancestry and
pointwise replay verified. Quiet120normal-pressure window completed; guarded
trial PASS53.97221749974415s, exit0. Watcher87489/group terminated; launcher66447
exit0. No owned heavy study job remains.

Sampled group273154048B (~260.50MiB), individual189251584B (~180.48MiB).
Two-second sampling is not an instantaneous peak guarantee. Fresh2object source
build0.5323925828561187s, native solve2.5680208751000464s; these inner timings
exclude ancestry and other workflow costs. Both1/2meV starts took5Newton steps.
Independent coefficient residuals2.5055912206140007e-16 and
2.0469737016526324e-16; cross-start relative gap difference6.982670641878077e-14
vs1e-8. Fermi means1.3971178052106443/1.3905050220133672meV; minimum positive-
weight Fermi gap1.0841472275621353meV. Uc reconstruction exact, maximum initial
projection error2.6020852139652106e-16. No failed linear certificate imported.

Independent post-guard ancestry and saved-array recheck PASS47.034301708918065s,
peak84852736B (~80.92MiB), additional cost.2701accepted closure bindings.
Raw terminal_guard_pass=False is preserved; public result adds verified terminal
receipt. See manifest/result for exact bindings and recorded acceptance.

Charge native31025.152760250345 ->31079.12497775009s; cap31700 unchanged,
remaining620.87502224991s. Historical11357.646588s separate. Preparation/replay/
tests/staging/quiet/model/publication/post-guard costs additional. No unrelated
app/study changes, paid compute, outreach or subagents. Brave/Docker untouched.

This is a reduced root, not a qualified full-space gap. Screen sourcea9c3e32
CI46247541274 PASS; conditional admission003 still requires exact manifest,
actual ledger and quiet/resource gates before launch. No screen or full action
has started. A screen may reject; non-rejection is inconclusive. Full residual,
conditioning/error transport, grids,2/4/8.05K response, physical current/units/
vertex assumptions, matched isotropic reference,1% numerical qualification and
public cold start remain open. Campaign objective is not achieved.

## Rank54 screen003 prospective manifest

**Rank54 screen003 exact2709pin manifest staged for public launch.**
Sourcea9c3e32 CI46247541274 PASS; candidate003 accepted public9e8da8e. Before
31079.12497775009s/cap31700; onehard180s qualification-only screen. No cap
increase/full-action admission. Next public push then quiet120normal-pressure
gate. No watcher/native process yet. Scientific goal incomplete; earlier entries
historical. Manifest `research/temperature_occupation_screen003_manifest.json`.

## Rank54 screen003 live watcher

**Rank54 screen003 watcher LIVE.** Watcher92820 verified in ps,
normal pressure; launcherexec27476. Exact2709pin manifestf5e8ae8 public before
launch; sourcea9c3e32 CI46247541274 PASS. Root
`research/raw/temperature-occupation-screen-2k-003`; quiet120 then hard180s/3GiB.
Before31079.12497775009s/cap31700; terminal charge pending. No duplicate/retry,
full action or response acceptance. Earlier entries historical; inspect live
owner/receipt before any new native work. Scientific goal incomplete.

## Rank54 native rejection screen003


Sourcea9c3e327be1115ab3add4d862447ab6a25daf4c9 public CI46247541274 PASS;
exact2709pin manifestf5e8ae8 public before launch; candidate003 accepted9e8da8e.
Quiet120normal-pressure seconds completed. Terminal guard PASS84.81814350001514s,
exit0; watcher92820/group and launcher27476 terminated. No owned heavy job.

Sampled group1056456704B (~1007.52MiB), individual971636736B (~926.62MiB),
2s sampling rather than an instantaneous peak guarantee. Fresh16object build
2.6474974169395864s, native setup/action32.24230179190636s. Direct128rows
0.999456s, head64rows0.454351s, tail64rows0.510893s. Inner timings are not
whole-workflow costs. Direct/split images bitwise equal; maximum uncached error
7.940933880509066e-23 with bound at least2.0021949224842484e-13. Independent
occupation error4.235164736271502e-22 vs5.000162825002909e-15. Post-guard
saved-array readback PASS0.047693457920104265s/58376192B, additional cost.
2731accepted closure pins; exact identities/receipt in manifest/result.

Frozen independent witness evaluation rejects all9observations/6unique LEFT
rows. Largest sampled infinity-norm lower bound3.469690036493428e-9Ry atLEFT96
exceeds1e-10Ry. Same LEFT1 lower bound3.157482645703486e-9Ry versus priorrank53
7.017548234297085e-8Ry (~22.23x reduction). This is sampled improvement, not a
global norm/RMS measurement, convergence guarantee or physical-response bound.
Partial RIGHT increments are not used as rejection witnesses. The gap is
rejected; no full sweep is needed to settle that. Witness invocation's wall/RSS
was not instrumented and remains additional Python cost.

Native before31079.12497775009 ->31163.943121250104s; cap31700 unchanged;
remaining536.056878749896s. Historical11357.646588s separate. Preparation/replay/
tests/staging/quiet/model/publication/post-guard costs additional. No automatic
retry, full action or cap increase admitted; Brave/Docker/unrelated studies
untouched; no paid service/outreach/subagents.

Next saved-array occupation-defect measurement, then a recorded value/budget
assessment if another complete action for matched enrichment is justified.
Existing536.057s cannot cover the previous537.459s observed action, much less
a conservative900s envelope. Full gaps, conditioning/error transport, grids,
2/4/8.05K response, physical current/units/vertex, matched reference,1% numerical
qualification and public cold start remain open. Scientific goal not achieved.

## Rank54 low-memory occupation diagnosis004


The complete-row native screen already rejects the rank54 root. This separate
saved-array diagnostic measures whether a resolved occupation direction remains
outside the current basis. It does not measure a new equilibrium or response.

Execution path: accepted candidate003 -> generation3 preparation ancestry/replay
-> streamed54 Q columns -> saved coefficient equation -> reconstructed occupation
and independent linear-weight/nonlinear-weight identity -> unchanged2701 pins.
Only rank and ancestry binding differ from the frozen diagnostic003. Existing
source/results and all arithmetic/thresholds remain preserved; no native action.

Occupation norm0.027728237617710903; discarded Euclidean norm
3.3307383904820184e-6, relative0.00012012081100872312 (0.0120120811%). Rank53
relative defect was0.0995394574%. Coefficient residual2.5055912206140007e-16;
normalization identity error4.235164736271502e-22. Wall50.771305167116225s,
peak83902464B (~80.02MiB), native0s. The basis is streamed by column; it is not
loaded wholesale. This Euclidean projection defect is not an operator norm,
conditioning bound, convergence guarantee or response uncertainty.

Final source checks:662tests PASS98.712s;521 Python compile PASS; moment replay
exit0, diff PASS. No separate typecheck configured; native source unchanged.
Exact source/result/validator identities are in source-gate004. The scientific
result,2701bindings and cost measurement are preserved in the adjacent JSON.

Decision: prepare a separately qualified complete rank54 action for one matched
enrichment only. Measured defect reduction0.0995%->0.0120% and sameLEFT1 native
residual improvement22.23x support another targeted measurement. No full sweep
is needed to decide current candidate acceptance: it is already rejected at a
sampled lower bound3.47e-9Ry vs1e-10Ry. Missing full image Aphi is needed to
construct the next matched direction;128rows cannot supply it.

Current native31163.943121250104s/cap31700 leaves536.056878749896s, below even
the prior537.459s observed action and insufficient for a conservative900s
single-action envelope. Any new launch requires an explicit prospective budget
assessment within the conditional16hour mandate, exact source CI and public
manifest plus normal-pressure/resource gates. This diagnosis neither raises
the cap nor admits a new native job. Reassess after each measured step; no
automatic retries, deadline/tolerance changes or unbounded enrichment sequence.

Historical11357.646588s separate; Python/tests/replay/staging/quiet/model/
publication/post-guard costs additional. No owned heavy job remains. Brave,
Docker and unrelated studies untouched. Full gaps, conditioning/error transport,
grids,2/4/8.05K response, physical current/units/vertex, matched isotropic reference,
1% numerical qualification and public cold start remain open. Goal not achieved.

## Rank54 full-action source qualification003

**Rank54 full-action003 source locally qualified; exact source CI pending.**
[Source](research/TEMPERATURE_OCCUPATION_ACTION_SOURCE003.md):670tests/523compile/
moment PASS; actual ancestry/rejection replay56.670s/80.17MiB, native0s.
[Conditional admission](research/TEMPERATURE_OCCUPATION_ACTION_ADMISSION003.md)
records one900s matched-enrichment action and prospective32400s cumulative cap,
effective only after source CI/public exact manifest. Cap31700 remains active;
native31163.943121250104s. No watcher/native job launched; goal incomplete.
Earlier entries historical.

Expected return: measured occupation defect0.0995%->0.0120% and sameLEFT1
residual lowerbound22.23x smaller support one matched direction. Current gap
already rejected; do not allocate a full image to retest acceptance. Owner
changes generation/rank/source bindings only, preserving native arithmetic and
old evidence. Eight focused tests PASS.050s; full670PASS95.899s;523compile/
moment/diff PASS. Actual2732screen/2681preparation bindings PASS56.669577250s/
84066304B, additional Python cost. Source CI and public manifest still required
for budget activation and launch; no new native runtime yet.

## Rank54 action003 prospective activation

**Rank54 full-action003 exact manifest PUBLIC; cap32400s ACTIVATED.**
Source8c97994 CI46248766499 PASS; exact2740pin manifest
`research/temperature_occupation_action003_manifest.json`. Admission003 expected
return activates onehard900s matched-enrichment action under16hour mandate.
Before31163.943121250104s; remainder1236.056878749896s. No tolerance/resource
change or automatic followup. Next quiet120normal-pressure gate; no watcher yet.
Local preparationv4 source/tests ready, not executed:674tests PASS99.486s,
525compile/moment PASS; original sources preserved. Goal incomplete; earlier
entries historical.

Historical11357.646588s separate; preparation/tests/staging/quiet/model/
publication/post-guard costs additional. No native action yet executed.

## Rank54 action003 live watcher

**Rank54 full-action003 watcher LIVE.** Watcher28580 verified in ps,
normal pressure; launcherexec49108. Exact2740pin manifestb05834a public before
launch; source8c97994 CI46248766499 PASS. Root
`research/raw/temperature-occupation-action-2k-003`; quiet120 then hard900s/3GiB.
Before31163.943121250104s/cap32400; terminal charge pending. One complete action
for matched enrichment only; no retry/duplicate or automatic subsequent job.
Preparationv4 is local/untracked and not executed, qualified674tests/525compile/
moment PASS. Inspect this existing owner/receipt before any native followup.
Scientific goal incomplete; earlier entries historical.

## Rank54 full action003 terminal evidence


Source8c97994475beb92e72a9ecb838557758320d3e9f public CI46248766499 PASS;
exact2740pin manifestb05834a public before launch. Quiet120normal-pressure
seconds completed. Guard PASS551.5888205836527s, exit0; watcher28580/group and
launcher49108 exited. No owned heavy job remains.

Sampled group1060667392B (~1011.53MiB), individual972242944B (~927.20MiB).
Two-second sampling is not an instantaneous peak guarantee. Fresh16object build
2.6855755830183625s; native setup/action491.50762087479234s; full row loop
452.124162s. These inner timings omit other workflow costs. All66867rows/nine
ordered checkpoints persisted. Complete uncached LEFT/RIGHT controls exactly
agree, with bound2.0066403297640225e-13. First128LEFT prefix and nonlinear
weights match accepted screen003 bitwise. Occupation error4.235164736271502e-22
vs5.000162825002909e-15. Independent post-guard saved-array check
PASS2.282762374728918s/68567040B;2770closure pins accepted. Raw terminal flag
remainsFalse; public result adds verified resource/terminal receipt.

Full infinity residual1.7568631651066662e-8Ry exceeds1e-10Ry. RMS residual/gap
2.617131281889517e-5 exceeds1e-5. Rank54 remains rejected; the full metrics
improve12.40x/18.18x versus rank53. This measured reduction is not a future
convergence guarantee, conditioning certificate or physical-response bound.
The accepted action is material for one matched occupation enrichment only.

Charge native31163.943121250104 ->31715.531941833757s; cap32400 unchanged,
remaining684.468058166243s. Historical11357.646588s separate. Preparation/replay/
tests/staging/quiet/model/publication/post-guard costs additional. No automatic
native followup or retry. Brave/Docker/unrelated studies untouched; no paid
compute/outreach/subagents.

Next use the separately tested streamed preparationv4 for this exact action,
then independently replay old Q/U preservation and matched occupation/image
reconstruction. A new basis is not a new root. Full-gap, conditioning/error
transport, grids,2/4/8.05K response, physical current/units/vertex assumptions,
matched isotropic reference,1% numerical qualification and public cold start
remain open. Scientific campaign objective not achieved.

## Rank55 matched occupation preparation004


Accepted full action003 supplies the image of the unresolved rank54 occupation.
The previous preparation admits rank53 only. A versioned preparation changes
that boundary to rank54 and generation3 ancestry, preserving the same streamed
three-pass matched Gram-Schmidt, binary layout and numerical thresholds. In
plain terms, it keeps every measured direction and adds the missing direction
with its measured image. Editing pinned historical source would invalidate old
bindings; generalizing all generations would broaden this single-purpose step.

Trace: accepted full action/rejection/preserved screen prefix -> accepted
candidate003 -> independently replayed preparation003 -> matched geometry/beta/
operator/rank -> reconstructed occupation and full native image -> streamed
orthogonalization -> byte-preserving insertion -> unchanged parent pins.
Independent replay checks old Q/U block hashes and pointwise reconstructions.

Prepared n135880/rank55 basis119574400B, oldQ54/newq/oldU54/newu. Defect norm
3.3307383904820344e-6, relative0.0001201208110087237; new direction norm1,
maximum old-Q overlap2.863102265272904e-18. Preparation53.329066458158195s,
peak86441984B (~82.44MiB), native0s. Independent replay3.3327749581076205s/
56868864B (~54.23MiB): oldQ/U bytes preserved; occupation error
2.9815559743351372e-18, measured image error1.9786689647860456e-18Ry versus
2e-13 comparison limit.2771parent pins unchanged. This reproduces one measured
input/action, not a new equilibrium, conditioning certificate or operator norm.

Public manifest explicitly POST-EXECUTION Python provenance. The result is
qualified for a separately admitted candidate trial, not a native guard receipt.
Four focused tests PASS.248s cover bounded copy/truncation, reused output,
incomplete/old/unverified parents and full119MB serialization sentinels. Full
674tests PASS99.486s;525 Python sources compile PASS; moment replay exit0 and
diff PASS. No separate typecheck configured; native source unchanged. The
source gate records exact identities. All checks used the source later run;
no preparation source changed after its output was written.

Native ledger unchanged31715.531941833757s/cap32400;684.468058166243s remain;
historical11357.646588s separate. Python/replay/tests/staging/quiet/model/
publication costs additional. No heavy study job remains and no native trial
is admitted by this artifact. Brave/Docker/unrelated studies untouched; no paid
service/outreach/subagents. Next qualify rank55 two-start solve, then native
rejection screen before allocating any full acceptance action. Full gaps,
conditioning/error transport, grids,2/4/8.05K response, physical current/units/
vertex assumptions, matched reference,1% numerical qualification and public
cold start remain open. Scientific objective not achieved.

## Rank55 trial and rejection-screen source qualification004

**Rank55 trial/screen source locally qualified; exact public CI pending.**
[Trial](research/TEMPERATURE_OCCUPATION_CANDIDATE_SOURCE004.md) and
[screen](research/TEMPERATURE_OCCUPATION_SCREEN_SOURCE004.md):688tests/531compile/
moment PASS; actual generation4 validation2776pins,61.461s/83.25MiB, native0s.
Preparation6c41b3c CI46250165549 PASS. Separate conditional admissions004 require
exact source CI/public manifest; screen additionally requires accepted candidate
and actual terminal charge. No runtime launched. Native31715.531941833757s/
cap32400;684.468s remain. No cap increase/full-action admission. Scientific goal
incomplete; earlier entries historical.

Versioned generation4 validator/owners preserve native driver/kernel/solver/
readback and thresholds. Trace and stale-generation/rank/lifecycle controls in
source documents. Trial focused7PASS.016s, screen7PASS.030s; full688PASS97.454s,
531compile/moment/diff PASS. Real2776pin validation61.460732875s/87293952B is
additional Python cost, not a native action. Trial120s/screen180s separately
conditional; exact CI and public manifest still required. No automatic launch.

## Rank55 candidate004 prospective manifest

**Rank55 trial004 exact manifest staged for public launch.**
Sourceaee60a1 CI46250490189 PASS;2784pin prospective manifest
`research/temperature_occupation_candidate004_manifest.json`. Before
31715.531941833757s/cap32400; onehard120s two-start reduced trial; no cap increase.
Next public push then quiet120normal-pressure gate. No watcher/native process
yet. Screen shares qualified source, but still requires accepted trial result
and actual terminal charge. Scientific goal incomplete; earlier entries historical.

## Rank55 trial004 live watcher

**Rank55 candidate004 watcher LIVE.** Watcher53463 verified in ps,
normal pressure; launcherexec85757. Exact2784pin manifest12fb529 public before
launch; sourceaee60a1 CI46250490189 PASS. Root
`research/raw/temperature-occupation-candidate-2k-004`; quiet120 then hard120s/3GiB.
Before31715.531941833757s/cap32400; terminal charge pending. No duplicate/retry
or automatic followup. Screen source passed CI but still requires accepted trial
and actual terminal charge. Goal incomplete; inspect existing owner/receipt first.
Earlier entries historical.

## Rank55 trial004 reduced root accepted


Sourceaee60a1b8382ef1e7199c0a9cd334eea3f916857 public CI46250490189 PASS;
exact2784pin manifest12fb529 public before launch. Quiet120normal-pressure
seconds completed. Guard PASS68.45707208337262s, exit0. Watcher53463/group and
launcher85757 exited. No owned heavy study process remains.

Sampled group280559616B (~267.56MiB), individual192561152B (~183.64MiB).
Two-second samples are not an instantaneous peak guarantee. Fresh2object build
0.5638305419124663s, native solve2.5281729171983898s. These inner timings exclude
ancestry and other workflow costs. Both1/2meV starts took5Newton steps;
coefficient residuals9.23198149871407e-17 and4.2327252813834093e-16. Relative
gap disagreement5.27220627945905e-14 vs1e-8. Fermi means
1.397097007341074/1.3904618639532604meV; minimum positive-weight Fermi gap
1.0841438353632258meV. Uc reconstruction exact, initial projection error at most
2.6020852139652106e-16. Original8.05K gap is a starting shape only; no failed
linear certificate imported.

Independent post-guard ancestry and saved-array recheck PASS61.254962749779224s,
peak89325568B (~85.19MiB), additional cost.2796closure bindings accepted. Public
result preserves raw terminal flagFalse and adds the verified guard receipt.
Native31715.531941833757 ->31783.98901391713s; cap32400 unchanged; remaining
616.01098608287s. Historical11357.646588s separate. Preparation/replay/tests/
staging/quiet/model/publication/post-guard costs additional. Brave/Docker and
unrelated studies untouched; no paid service/outreach/subagents.

This is a reduced root only, not an accepted full-space gap. Conditional
screen004 shares sourceaee60a1/CI46250490189 PASS; it still requires a public
exact manifest, actual ledger and quiet/resource gates before launch. No screen
or full action has launched. Screen non-rejection would remain inconclusive.
Full gaps, conditioning/error transport, grids,2/4/8.05K response, physical
current/units/vertex assumptions, matched isotropic reference,1% numerical
qualification and public cold start remain open. Objective not achieved.

## Rank55 screen004 prospective manifest

**Rank55 screen004 exact manifest staged for public launch.**
Sourceaee60a1 CI46250490189 PASS; candidate004 accepted publiceecfe11. Exact
2804pin manifest `research/temperature_occupation_screen004_manifest.json`;
before31783.98901391713s/cap32400, onehard180s qualification-only screen. No cap
increase/full-action admission. Next public push then quiet120normal-pressure
gate; no watcher yet. Scientific goal incomplete; earlier entries historical.

## Rank55 screen004 live watcher

**Rank55 screen004 watcher LIVE.** Watcher58364 verified in ps,
normal pressure; launcherexec79866. Exact2804pin manifestd6fbe55 public before
launch; sourceaee60a1 CI46250490189 PASS; candidate004 acceptedeecfe11.
Root `research/raw/temperature-occupation-screen-2k-004`; quiet120 then hard180s/
3GiB. Before31783.98901391713s/cap32400; terminal charge pending. No retry,
duplicate/full action or response acceptance. Inspect existing owner/receipt
before any new native work. Goal incomplete; earlier entries historical.

## Rank55 rejection screen004 terminal evidence


Sourceaee60a1b8382ef1e7199c0a9cd334eea3f916857 public CI46250490189 PASS;
exact2804pin manifestd6fbe55 public before launch; candidate004 acceptedeecfe11.
Quiet120normal-pressure seconds completed. Guard PASS98.97749537462369s, exit0;
watcher58364/group and launcher79866 exited. No owned heavy study job remains.

Sampled group1062748160B (~1013.52MiB), individual971669504B (~926.66MiB).
Two-second samples are not an instantaneous peak guarantee. Fresh16object build
2.6647702921181917s; native setup/action31.777976082637906s; direct128rows
0.886854s, head64rows0.445616s, tail64rows0.45604s. These inner times omit other
workflow costs. Direct/split images bitwise equal; uncached maximum error
2.6469779601696886e-23, comparison bound at least2.0021948831963899e-13.
Independent occupation error4.235164736271502e-22 vs5.0001628166625266e-15.
Post-guard saved-array readback PASS0.04482433386147022s/58540032B, additional.
2826accepted closure pins; exact outputs/receipt in manifest/result.

The frozen witness evaluator rejects7of9observations (5of6unique LEFT rows).
Largest sampled infinity-norm lower bound3.092400743879251e-10Ry atLEFT96
exceeds1e-10Ry. The same row had3.469690036493428e-9Ry at rank54 (~11.22x
reduction). LEFT1 now does not reject (~6.92e-11Ry lower bound), illustrating
why one selected row would be insufficient. Non-rejection is not acceptance;
other complete rows reject the candidate. Partial RIGHT increments are not used.
No full norm/RMS, convergence guarantee or physical-response error bound is
claimed. Witness wall/RSS was not instrumented and remains additional cost.

Native31783.98901391713 ->31882.966509291753s; cap32400 unchanged; remaining
517.033490708247s. Historical11357.646588s separate. Preparation/replay/tests/
staging/quiet/model/publication/post-guard costs additional. No automatic retry,
full action or cap increase. Brave/Docker/unrelated studies untouched; no paid
service/outreach/subagents.

Next saved-array occupation diagnosis, then a separate value/budget decision if
another full image for matched enrichment is justified. Current remainder is
below prior551.589s observed action and cannot cover a900s hard envelope. No
full sweep is needed to settle acceptance of this already-rejected gap. Full
gaps, conditioning/error transport, grids,2/4/8.05K response, physical current/
units/vertex, matched isotropic reference,1% numerical qualification and public
cold start remain open. Scientific objective not achieved.

## Rank55 occupation diagnosis005


The native screen rejects rank55 despite LEFT1 no longer rejecting. This
saved-array diagnostic asks whether a resolved nonlinear occupation component
remains outside the current basis; it does not test a new equilibrium.

Execution path: accepted candidate004 -> generation4 preparation ancestry/replay
-> streamed55 Q columns -> saved coefficient equation -> occupation projection
and independent linear-weight/nonlinear-weight identity -> unchanged2796pins.
Only expected rank and lineage differ from diagnostic004. Pinned historical
source/results and all numerical settings remain unchanged. No native action.

Occupation norm0.027727664887473497, discarded norm4.5828146379674054e-7,
relative1.652795017743373e-5 (0.0016527950%). Rank54 relative defect was0.012012%.
Coefficient residual9.23198149871407e-17, normalization error4.235164736271502e-22.
Wall66.25965537503362s, peak87670784B (~83.61MiB), native0s. The basis remains
streamed by column. This unweighted Euclidean projection defect is not an action
norm, conditioning certificate, convergence guarantee or response uncertainty.

Source gate005 records688tests PASS101.844s,532 Python compile PASS, moment
replay exit0 and diff PASS. No separate typecheck configured; native source is
unchanged. Exact scientific output,source identity and2796bindings are preserved
in result005. No diagnostic source changed after its output was written.

Decision: prepare one separately qualified complete rank55 action for matched
enrichment only. Occupation defect decreased0.0120%->0.00165%; the completeLEFT96
residual lower bound decreased11.22x. These measurements support another
targeted update, not an unbounded sequence or an extrapolated convergence rate.
The current gap already rejects at3.0924e-10Ry vs1e-10Ry; a full image is needed
to supply the next matched direction, not to settle present gap acceptance.

Native31882.966509291753s/cap32400 leaves517.033490708247s, below the prior
551.589s full-action observation and insufficient for a900s envelope. A new
launch requires a recorded prospective expected-return/budget decision under
the conditional16hour mandate, exact source CI/public manifest and normal-
pressure/resource gates. This document raises no cap and admits no native job.
No automatic retries, deadline/tolerance changes or subsequent measurement.

Historical11357.646588s separate; Python/replay/tests/staging/quiet/model/
publication/post-guard costs additional. No owned heavy study job. Brave/Docker
and unrelated studies untouched; no paid compute/outreach/subagents. Full gaps,
conditioning/error transport, grids,2/4/8.05K response, physical current/units/
vertex, matched isotropic comparison,1% numerical qualification and public cold
start remain open. Scientific campaign objective not achieved.

## Rank55 full-action004 source qualification

**Rank55 full-action004 source locally qualified; exact public CI pending.**
[Source](research/TEMPERATURE_OCCUPATION_ACTION_SOURCE004.md):696tests/534compile/
moment PASS; actual ancestry/rejection replay72.275s/87.08MiB, native0s.
[Admission004](research/TEMPERATURE_OCCUPATION_ACTION_ADMISSION004.md) records one
900s matched-enrichment action and prospective33100s cumulative cap, effective
only after exact source CI/public manifest. Existing cap32400 active; native
31882.966509291753s. No watcher/native job launched. Scientific goal incomplete;
earlier entries historical.

Expected return: occupation defect0.0120%->0.00165% and sameLEFT96 rejection
lowerbound11.22x smaller support one matched direction. Current root already
rejected; full image supplies enrichment material, not another acceptance test.
Versioned owner changes only rank/generation/source bindings, preserving native
arithmetic and pinned history. Eight focused PASS.051s; full696PASS95.272s;
534compile/moment/diff PASS. Real2827screen/2776preparation bindings verified
72.275323750s/91308032B, additional Python cost. No cap activation/native launch
before exact source CI and public manifest; no automatic retry or followup.

## Rank55 full-action004 exact prospective admission activated

**Rank55 full-action004 prospectively admitted; not yet launched.**
Exact source ea6588a271b8e60d886d7920cf2703306f02ece0 public CI
[46252077158](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46252077158)
completed SUCCESS. [Exact manifest](research/temperature_occupation_action004_manifest.json)
pins2835 inputs. Admission004 now activates cumulative cap32400→33100s:
before31882.966509291753s; remainder1217.033490708247s; one hard900s action
leaves317.033490708247s worst case. Within conditional16h campaign authority.
Fresh raw/temperature-occupation-action-2k-004; quiet120/3GiB/single thread;
no automatic retry/resume/deadline or tolerance change. Full image is enrichment
material for an already rejected root, not scientific acceptance. No owned
native job at publication. Earlier entries historical; goal incomplete.

## Rank55 full-action004 live owner

**Rank55 full-action004 watcher LIVE.** Watcher96116 verified in ps;
launcher exec52046. Exact manifest/admission b416bfd public before launch,
source ea6588a CI46252077158 SUCCESS. Normal pressure (sysctl1) at inspection.
Fresh root research/raw/temperature-occupation-action-2k-004; quiet120 then
hard900s/3GiB; single thread, sole owned watcher. Before31882.966509291753s,
cap33100; terminal actual charge pending. Poll existing session52046; no duplicate
or automatic retry. Post-guard accepter /tmp/sc-dft-accept-occupation-action004.py
only after terminal PASS. Goal incomplete; earlier entries historical.

## Rank56 preparation005 source qualified before execution

**Rank56 preparation005 source public; execution pending full action004.**
Source1229907 qualifies the narrow rank55 boundary and generation4 ancestry.
[Source gate](research/temperature_occupation_source_gate005.json):4focused tests
PASS0.252s; full700PASS99.645s;536Python compile/moment PASS. No native changes
or new native admission. Existing full-action watcher96116/session52046 remains
the sole owner; normal pressure at105seconds of the quiet gate observed live.
Do not run preparation until terminal PASS and independent action004 acceptance.
Goal incomplete; earlier entries historical.

## Rank55 complete action004 accepted material; gap rejected

**Rank55 full-action004 arithmetic ACCEPTED; gap REJECTED.**
[Result](research/TEMPERATURE_OCCUPATION_ACTION_RESULT004.md): full infinity
3.152345956914781e-9Ry>1e-10; RMS3.6109040486936136e-6<1e-5. Both required;
no equilibrium/response acceptance.2865closure pins, all66867rows/controls PASS;
first128LEFT/weights bitwise preserved. Guard570.682836833s/1015.22MiB sampled
group; watcher96116/session52046 terminal. Native32453.649346125163s/cap33100,
646.350653874837s remain. Next streamed preparation005/replay only; no native
followup admitted. Goal incomplete; earlier entries historical.

## Rank56 preparation005 accepted for trial

**Rank56 preparation005 prepared and independently replayed.**
[Result](research/TEMPERATURE_OCCUPATION_PREPARATION005.md):67.849s/86.75MiB,
replay3.395s; oldQ/U bytes preserved; occupation/image reconstruction <3e-18
versus2e-13. No new candidate or native admission. Native32453.649346125163s/
cap33100 unchanged. Rank56 trial/helper source has7focused tests PASS0.016s;
full final gate pending. No owned heavy job. Goal incomplete; earlier entries historical.

## Rank56 two-start source qualification

**Rank56 trial/helper source qualified; exact public CI pending.**
[Source](research/TEMPERATURE_OCCUPATION_CANDIDATE_SOURCE005.md):7focused PASS,
707tests PASS100.214s;540Python compile/moment/diff PASS. Actual preparation005
ancestry/replay2871pins PASS75.751s/91.31MiB. [Admission005](research/TEMPERATURE_OCCUPATION_CANDIDATE_ADMISSION005.md)
conditions one fresh120s reduced solve on exact passed CI/public manifest.
No native job launched; cap33100/native32453.649346125163s unchanged. Goal
incomplete; earlier entries historical.

## Rank56 conditional screen005 source qualification

**Rank56 rejection-screen005 source locally qualified; exact public CI pending.**
[Source](research/TEMPERATURE_OCCUPATION_SCREEN_SOURCE005.md):7focused PASS0.030s,
714tests PASS97.449s;542Python compile/moment/diff PASS. Only rank/generation/source
bindings change. [Admission005](research/TEMPERATURE_OCCUPATION_SCREEN_ADMISSION005.md)
requires accepted trial005,exact passed screen CI and public prospective manifest
with actual terminal charge. Trial source f51713c CI46254139835 still installing
native fixture dependencies at last live check. No watcher/native job. Cap33100/
used32453.649346125163s unchanged; goal incomplete; earlier entries historical.

## Rank56 candidate005 prospective exact admission

**Rank56 candidate005 exact manifest prospectively admitted; not yet launched.**
[Manifest](research/temperature_occupation_candidate005_manifest.json):2879pins,
source f51713c198c5597fed9a16568581e640c3f18568 exactCI46254139835 SUCCESS.
Source screen b8d51b96264e8126ec1bf779686f82333c66d93d CI46254367254 SUCCESS.
Fresh raw/temperature-occupation-candidate-2k-005; quiet120 then hard120s/3GiB,
single thread; native before32453.649346125163s/cap33100 unchanged. One trial
only; no retry/deadline/tolerance change or followup launch. No owned watcher/job
at publication. Reduced result will still need independent acceptance and separate
screen staging. Goal incomplete; earlier entries historical.

## Rank56 candidate005 live watcher

**Rank56 candidate005 watcher LIVE.** Watcher40739 verified in ps; launcher
exec61376; exact manifest/admission e6c6033 public before launch. Source f51713c
CI46254139835 SUCCESS. Root raw/temperature-occupation-candidate-2k-005; quiet120
normal pressure(sysctl1 observed) then hard120s/3GiB,single thread,sole owner.
Native before32453.649346125163s/cap33100; terminal actual charge pending. Poll
same session61376; no duplicate/retry. Post-guard accepter
/tmp/sc-dft-accept-occupation-candidate005.py only after terminal PASS.
No full/response acceptance. Goal incomplete; earlier entries historical.

## Rank56 candidate005 reduced root accepted

**Rank56 candidate005 reduced root ACCEPTED; full residual unqualified.**
[Result](research/TEMPERATURE_OCCUPATION_CANDIDATE_RESULT005.md):2891pins;
starts1/2meV each5Newton; coefficient residuals<3.5e-16; cross-start1.17e-14.
Guard83.259841542s/273.66MiB sampled group; independent replay76.233s/93.66MiB.
Watcher40739/session61376 terminal. Native32536.909187666923s/cap33100;
563.090812333077s remain. Screen source b8d51b9 CI46254367254 PASS; next exact
screen manifest with actual ledger, not full action. No owned heavy job. Goal
incomplete; earlier entries historical.

## Rank56 screen005 prospective exact admission

**Rank56 screen005 exact manifest admitted prospectively; not yet launched.**
[Manifest](research/temperature_occupation_screen005_manifest.json):2899pins,
source b8d51b96264e8126ec1bf779686f82333c66d93d exactCI46254367254 SUCCESS,
accepted candidate005 public987c6d3. Native before32536.909187666923s/cap33100;
hard180 worst leaves383.090812333077s. Fresh root raw/temperature-occupation-screen-2k-005,
qualification only,direct128/split64+64,same frozen witness. Quiet120/3GiB/single
thread/sole owner; no retry/full sweep/cap or tolerance change. No owned watcher
at publication. Goal incomplete; earlier entries historical.

## Rank56 screen005 live watcher

**Rank56 screen005 watcher LIVE.** Watcher46098 verified in ps; launcher
exec16305. Exact2899pin manifest2f3fc0b public before launch; source b8d51b9
CI46254367254 SUCCESS; candidate005 accepted987c6d3. Root
research/raw/temperature-occupation-screen-2k-005; quiet120 normal pressure
(sysctl1 observed),then hard180s/3GiB,single thread,sole owner. Native before
32536.909187666923s/cap33100; terminal charge pending. Poll same session16305;
post-guard accepter /tmp/sc-dft-accept-occupation-screen005.py only after PASS.
No duplicate,retry or full action. Goal incomplete; earlier entries historical.

## Rank56 screen005 accepted arithmetic; gap rejected

**Rank56 screen005 arithmetic ACCEPTED; gap REJECTED.**
[Result](research/TEMPERATURE_OCCUPATION_SCREEN_RESULT005.md):LEFT96 lowerbound
1.104160331591266e-10Ry>1e-10;LEFT32 also rejects (2of9observations/2of6unique).
Same96 improved2.8007x; other non-rejecting rows inconclusive.2921pins/directsplit/
uncached/occupations PASS. Guard113.747909542s/1025.36MiB sampled group;
watcher46098/session16305 terminal. Native32650.65709720863s/cap33100;
449.34290279137s remain. Next saved occupation diagnostic; no full action/cap
increase admitted. No owned heavy job. Goal incomplete; earlier entries historical.

## Rank56 diagnosis006 and conditional full-action005 source qualification

**Rank56 diagnosis006 PASS; full-action005 source qualified, exact CI pending.**
[Diagnosis](research/TEMPERATURE_OCCUPATION_DIAGNOSIS006.md): relative occupation
2.613479505865043e-6 (0.00026134795%),6.324x improvement;80.736s/95.36MiB,
native0s; not response bound. [Source](research/TEMPERATURE_OCCUPATION_ACTION_SOURCE005.md):
8focused/full722tests PASS99.313s;545Python compile/moment/diff PASS. Actual
rejection replay2922pins PASS. [Admission005](research/TEMPERATURE_OCCUPATION_ACTION_ADMISSION005.md)
proposes one900s full action for matched enrichment and cap33100->33800 ONLY
after exact passed CI/public manifest. Current cap33100/native32650.65709720863s
unchanged. No watcher/native job launched. Goal incomplete; earlier entries historical.

## Rank57 preparation006 source qualified before execution

**Rank57 preparation006 source qualified before execution.**
[Source](research/TEMPERATURE_OCCUPATION_PREPARATION_SOURCE006.md):4focused PASS0.251s;
726tests PASS97.235s;547Python compile/moment/diff PASS. Only rank56/generation5
bindings change; same streamed layout/orthogonalization. No output006 or native
admission. Full-action source2a2305e exactCI46256030224 still running; cap33100/
native32650.65709720863s unchanged. No owned heavy job. Goal incomplete;
earlier entries historical.

## Rank56 full-action005 exact prospective admission activated

**Rank56 full-action005 prospectively admitted; not yet launched.**
Exact source2a2305e698c1ea1597e674eb24dfb6d99592f7c1 publicCI46256030224
completed SUCCESS. [Manifest](research/temperature_occupation_action005_manifest.json)
pins2930inputs and accepted rank56 candidate/screen. Admission005 now activates
cap33100->33800s under conditional16h mandate: before32650.65709720863s,
new1149.34290279137s remainder; one hard900s action leaves249.34290279137s
worst case. Fresh raw/temperature-occupation-action-2k-005; quiet120/3GiB/single
thread; no retry/resume/deadline/tolerance change. Full image is enrichment
material for an already rejected root,not equilibrium/response acceptance.
No owned watcher/native job at publication. Goal incomplete; earlier entries historical.

## Rank56 full-action005 live watcher

**Rank56 full-action005 watcher LIVE.** Watcher77073 verified in ps; launcher
exec97007. Exact2930pin manifest/admission a73f840 public before launch; source
2a2305e CI46256030224 SUCCESS. Root research/raw/temperature-occupation-action-2k-005;
quiet120 normal pressure(sysctl1 observed),then hard900s/3GiB,single thread,
sole owner. Before32650.65709720863s/cap33800; terminal charge pending. Poll
same session97007; no duplicate/retry. Post-guard accepter
/tmp/sc-dft-accept-occupation-action005.py only after terminal PASS. Preparation006
source0b260f4 qualified726tests/547compile/moment; do not execute until accepted
full action005. Goal incomplete; earlier entries historical.

## All26original Coulomb body acquisition verified

**All26original Coulomb bodies acquired and independently rehashed.**
[Evidence](research/PUBLIC_GAP_COULOMB_ACQUISITION002.md):1,439,828,312bytes,
169.723848541s fresh original-host download; all26sizes/SHA256 PASS; independent
rehash0.588225s/27.16MB. Source unchanged,prospective manifest00f4323 public
before launch; raw bodies not rehosted. Full cold-start/rights/physics still open.
Native full-action watcher77073/session97007 remains sole heavy study job;
checkpoints through32768 saved,normal pressure,last native82806 live. Native
32650.65709720863s before/cap33800,terminal charge pending. No retry/new native
admission. Rank57 trial/helper/screen local sources14focused PASS; full gate
pending terminal current job. Goal incomplete; earlier entries historical.

## Rank56 full-action005 accepted material; gap rejected

**Rank56 full-action005 arithmetic ACCEPTED; gap REJECTED.**
[Result](research/TEMPERATURE_OCCUPATION_ACTION_RESULT005.md):full infinity
5.400323742604362e-10Ry>1e-10 (5.40x); RMS9.133430764339632e-7<1e-5.2960pins,
all66867rows/uncached controls PASS; first128LEFT/weights preserved bitwise.
Infinity improved5.8373x/RMS3.9535x vsrank55,not response bound. Guard585.425075708s/
1030.77MiB sampled group; watcher77073/session97007 terminal. Native
33236.08217291706s/cap33800;563.91782708294s remain. Next preparation006/replay
only; no native followup admitted. Goal incomplete; earlier entries historical.

## Rank57 preparation006 accepted for trial

**Rank57 preparation006 prepared and independently replayed.**
[Result](research/TEMPERATURE_OCCUPATION_PREPARATION006.md):82.373s/95.14MiB,
replay3.473s; oldQ/U bytes preserved; occupation/image errors<3.1e-18 vs2e-13.
New123922560B basis reproduces one measured action,not equilibrium/response.
Native33236.08217291706s/cap33800 unchanged. Trial/helper/screen local versions
14focused PASS0.043s; real preparation validation/full gate pending. No native
trial admitted or owned heavy study job. Goal incomplete; earlier entries historical.

## Rank57 trial and conditional screen006 source qualification

**Rank57 trial/helper/screen006 source locally qualified; exact public CI pending.**
[Trial](research/TEMPERATURE_OCCUPATION_CANDIDATE_SOURCE006.md) and
[screen](research/TEMPERATURE_OCCUPATION_SCREEN_SOURCE006.md):14focused PASS0.043s;
740tests PASS101.773s;553Python compile/moment/diff PASS. Actual preparation006
validation2966pins/replay PASS90.473s/97.62MiB. Admissions006 condition one fresh
120s reduced solve and separately180s screen on exact passed source CI/public
manifest and actual prior acceptance/charge. Cap33800/native33236.08217291706s
unchanged. No owned heavy study job or native launch. Goal incomplete;
earlier entries historical.

## Rank57 trial006 prospective launch

**Rank57 trial006 staged; exact source CI46257911873 PASS.**
Source6e74da7fad62092fb8bc69a119622dde70fc81e3; fresh prospective
research/temperature_occupation_candidate006_manifest.json binds2974pins.
Hard120s, quiet120s, group cap3GiB, single-thread; native before
33236.08217291706s/cap33800. Manifest published before launch; no result yet.
No other owned heavy job. Goal incomplete; older entries are historical.

## Sole rank57 trial006 watcher

Manifest public ac80bbd before launch. Guard watcher PID14044 / exec session33951
is waiting for120 continuous normal-pressure seconds; observed pressure1.
Fresh raw/temperature-occupation-candidate-2k-006; hard120s/3GiB after quiet
admission. Follow the same handle; do not launch a duplicate. Native ledger
33236.08217291706s/cap33800 before terminal charge. On terminal PASS run
/tmp/sc-dft-accept-occupation-candidate006.py once, publish actual receipt/readback
and charge; on failure preserve and charge without retry. No screen launched.

## Rank57 trial006 accepted reduced root

Independent ancestry/replay/readback PASS,2986 closure pins. Both starts five
Newton iterations; coefficient residuals<2.56e-16, cross-start3.1431e-14.
See research/TEMPERATURE_OCCUPATION_CANDIDATE_RESULT006.md. Guard98.580648666s,
sampled group272.875MiB; post-guard91.438005s/100.03MiB additional. Watcher14044 /
session33951 terminal. Native33334.662821583304s/cap33800;465.337178416696s
remain. No owned heavy job. Next separately stage/publicly bind screen006;
no full action admitted. Reduced root only; scientific goal incomplete.

## Rank57 residual screen006 prospective launch

Accepted candidate006 public08396b4; exact source6e74da7 / CI46257911873 PASS.
Fresh research/temperature_occupation_screen006_manifest.json binds2994pins.
Native before33334.662821583304s/cap33800; hard180s leaves285.337178416696s
in the worst case. Quiet120s,3GiB,single-thread, one owner, fresh root
raw/temperature-occupation-screen-2k-006. Manifest published before launch.
Arithmetic qualification and rejection-only witnesses; no full convergence
or full action admission. Goal incomplete; previous entries historical.

## Sole rank57 screen006 watcher

Exact manifest public7f63452 before launch. WatcherPID24827 / exec session21867
confirmed live, waiting for120 continuous normal-pressure seconds (pressure1).
Follow this handle only; fresh raw/temperature-occupation-screen-2k-006,
hard180s/3GiB. Before33334.662821583304s/cap33800; no other owned heavy job.
On terminal PASS run /tmp/sc-dft-accept-occupation-screen006.py once, then
frozen temperature_residual_witness.py with public screen006 manifest/result;
publish actual receipt/readback/witness and charge. Failure preserved/charged,
no automatic retry. Non-rejection cannot establish a full residual; existing
rejection-only full-action admission cannot be used if this screen does not reject.

## Rank57 screen006 arithmetic accepted; sampled witnesses do not reject

3016pins/readback/direct-split PASS; nine observations/six complete LEFT rows
have no rejection. Max lower bound2.3519347617396682e-11Ry<1e-10; full norms
unknown, NOT equilibrium acceptance. See research/TEMPERATURE_OCCUPATION_SCREEN_RESULT006.md.
Guard130.549072375s/~1030MiB sampled group; readback0.0462s and witness5.2714s
additional. Watcher24827/session21867 terminal; no owned heavy job.
Native33465.21189395836s/cap33800;334.78810604164s remain. Next qualify a
separate full-residual validation owner/admission; rejected-only enrichment
owner is inapplicable. No native followup/cap extension admitted. Goal incomplete.

## Rank57 full-residual validation001 source qualified locally

New validation owner/helper preserve frozen enrichment path; require rank57,
generation6 and independently replayed sampled non-rejection. Native calculation
and tolerances unchanged.10focused PASS0.059s;750tests PASS100.396s;557Python
compile/moment/diff PASS. Real ancestry/witness preflight3017screen/2966prep pins,
94.333362417s/103.25MiB,native0. See research/TEMPERATURE_OCCUPATION_VALIDATION_SOURCE001.md.
Conditional admission proposes one900s validation/cap34500 AFTER exact public
passed CI and exact public fresh manifest; neither cap increase nor job activated.
Current33465.21189395836s/cap33800 unchanged; no owned heavy job. Exact source
public CI next. Full residual/conditioning/physical response unaccepted; goal incomplete.

## Full rank57 validation001 prospective manifest and conditional budget activation

Exact source03bd529a3629f422367d01698036a20a32243780 / CI46259733192 PASS.
Fresh research/temperature_occupation_validation001_manifest.json binds3027pins;
one full rank57 residual at2K, no result yet. Activate conditional admission001
cap33800->34500s for this one hard900s job, only with this exact manifest public
before launch. Before33465.21189395836s; proposed1034.78810604164s remainder,
worst134.78810604164s. Historical11357.646588s separate; combined12.7383h<16h.
Measured previous585.425s full action plus generation6 ancestry/control overhead
supports900s envelope; current334.788s insufficient. No threshold/deadline change
or automatic later cap increase. Quiet120s,3GiB,single-thread,fresh root,
one owned watcher/job. No other owned heavy job. Full residual status unknown;
physical response/conditioning remain unaccepted. Goal incomplete.

## Sole complete rank57 validation001 watcher

Exact3027pin manifest and budget public00fc110 before launch. WatcherPID56659 /
exec session96895 confirmed live, waiting for120 continuous normal-pressure
seconds (observed1). Follow this handle only; fresh root
research/raw/temperature-occupation-validation-2k-001. Hard900s/3GiB,cap34500,
before33465.21189395836s. No other owned heavy job; no duplicate/retry/resume.
On terminal PASS run /tmp/sc-dft-accept-occupation-validation001.py once;
it recomputes full readback and permits either scientific pass or failure,
checks prefix and nonlinear weights, records actual guard charge. Publicly
report both full infinity/RMS thresholds without inferring conditioning or
response. On timeout/failure preserve/charge; no automatic extension.

## Complete rank57 validation001 accepted arithmetic; gap rejected narrowly

All66867rows/nine checkpoints/complete uncached controls PASS,3057pins.
Independent full infinity1.0240011044508092e-10Ry>1e-10 (2.4001% over);
RMS1.1971150769167947e-7<1e-5. Both required: gap REJECTED,not rounded to pass.
Infinity improved5.27375x vsrank56. See research/TEMPERATURE_OCCUPATION_VALIDATION_RESULT001.md.
Guard589.964457125s/~1023.50MiB sampled group; independent full readback2.5199s
additional. Watcher56659/session96895 terminal; no owned heavy job.
Native34055.1763510833s/cap34500;444.8236489167s remain. Next qualify one
streamed direction from this complete rejected validation, preserving historical
rejection-only sources. No further native run/cap increase admitted. Goal incomplete.

## Rank58 preparation007 source qualified locally

Version7 binds rank57/generation6 and complete rejected validation001 whose
screen did not reject; frozen earlier preparations unchanged. Same streamed
three-pass method and byte-preserving old Q/U copy.4focused PASS0.312s;
754tests PASS102.304s;559Python compile/moment/diff PASS. See
research/TEMPERATURE_OCCUPATION_PREPARATION_SOURCE007.md. Exact public source CI
required before one fresh Python preparation/replay; no new native run or cap
extension. Native34055.1763510833s/cap34500 unchanged; no owned heavy job.
Goal incomplete; full response/conditioning gates remain open.

## Rank58 preparation007 and independent replay accepted

Sourcef1c52b9 / exactCI46261325138 PASS before execution. New rank58 basis
126096640B; both old Q/U blocks preserved byte-for-byte. Reconstruction errors
<3.1e-18 versus2e-13. Unit direction/old-Q overlap2.344e-18; relative occupation
defect4.7111960079931474e-7,not a solved candidate. See
research/TEMPERATURE_OCCUPATION_PREPARATION007.md. Preparation98.6484s/101MiB,
replay3.5802s/54.73MiB additional Python work,native0. Processes terminal;
no owned heavy job. Native34055.1763510833s/cap34500 unchanged. Next separately
qualify parent/trial/screen; no native admission/cap extension. Goal incomplete.

## Rank58 trial/helper/screen007 source locally qualified

15focused PASS0.047s;769tests PASS100.725s;565Python compile/moment/diff PASS.
Actual preparation007 ancestry/replay3063pins PASS102.803104708s/106.22MiB.
New owners bind rank58/generation7 and complete rejected validation parent;
frozen native method/tolerances unchanged. Conditional admissions007 require
exact public passed CI and public fresh manifests;trial120s,screen180s with
actual accepted trial charge. Cap34500/native34055.1763510833s unchanged;
worst combined300s leaves144.8236489167s. No owned heavy job/native launch.
Exact public CI next; goal incomplete.

## Rank58 trial007 exact prospective manifest

Exact sourceb05761594872219093b25a30b590093c8b6e898a / CI46262247533 PASS.
Fresh research/temperature_occupation_candidate007_manifest.json binds3071pins;
root raw/temperature-occupation-candidate-2k-007. Publish before one guarded
trial launch. Hard120s/quiet120/3GiB/single-thread; native before34055.1763510833s,
cap34500 unchanged; worst trial leaves324.8236489167s. No result yet; no full
space/physical acceptance. No other owned heavy job. Goal incomplete.

## Sole rank58 trial007 watcher

Exact manifest public40c22c6 before launch. GuardPID13588 / exec session27902
confirmed waiting for120continuous normal-pressure seconds (observed1).
Fresh raw/temperature-occupation-candidate-2k-007;hard120s/3GiB;before
34055.1763510833s/cap34500. Follow this handle only; no duplicate/retry.
On terminal PASS run /tmp/sc-dft-accept-occupation-candidate007.py once;
independently replay/read back, publish actual charge/result before staging
screen007. On failure preserve/charge; no deadline extension. No full action
admitted. Scientific goal incomplete; no other owned heavy job.

## Rank58 reduced trial007 accepted

Independent ancestry/replay/readback PASS,3083pins. Both starts five iterations;
cross-start7.274626371237124e-14,coefficient residuals<3.23e-16. Reduced root
only; full residual/conditioning/response unverified. See
research/TEMPERATURE_OCCUPATION_CANDIDATE_RESULT007.md. Guard114.272427791s,
sampled group292.77MiB; post-guard106.962672083s/107.59MiB additional.
Watcher13588/session27902 terminal; no owned heavy job.
Native34169.44877887456s/cap34500;330.55122112544s remain. Next separately
stage/publicly bind screen007; no full validation admitted. Goal incomplete.

## Rank58 screen007 prospective manifest

Accepted candidate007 publicb80fcef; sourceb057615 / exactCI46262247533 PASS.
Fresh research/temperature_occupation_screen007_manifest.json binds3091pins;
raw/temperature-occupation-screen-2k-007. Publish before one qualification screen.
Hard180s/quiet120/3GiB/single-thread. Actual native before34169.44877887456s,
cap34500 unchanged; worst leaves150.55122112544s. No full validation admission;
non-rejection cannot establish full convergence. Goal incomplete.

## Sole rank58 screen007 watcher

Exact manifest public4d97cfa before launch. GuardPID22555 / exec session35015
confirmed waiting for120 continuous normal-pressure seconds (pressure1).
Fresh raw/temperature-occupation-screen-2k-007;hard180s/3GiB;before
34169.44877887456s/cap34500 unchanged. Follow same handle; no duplicate/retry.
On terminal PASS run /tmp/sc-dft-accept-occupation-screen007.py once; then frozen
temperature_residual_witness.py or evaluate() on public screen007 manifest/result,
bind3input identities, record actual witness cost, publish and charge. On failure
preserve/charge; no automatic deadline extension. No full validation admitted.
No other owned heavy job; scientific goal incomplete.

## Rank58 screen007 accepted arithmetic; sampled non-rejection only

3113pins/readback/direct-split PASS; no rejection in nine observations/six
complete LEFT rows. Max lower bound4.420335208974624e-12Ry<1e-10; NOT a full
norm/convergence claim. See research/TEMPERATURE_OCCUPATION_SCREEN_RESULT007.md.
Guard144.827344125s/~1031.13MiB sampled group; readback0.04597s and witness
5.38705s additional. Watcher22555/session35015 terminal; no owned heavy job.
Native34314.2761229997s/cap34500;185.7238770003s remain. Next qualify separate
rank58 full-residual validation/admission; frozen rank57 owner inapplicable.
No further native run/cap extension admitted. Goal incomplete.

## Complete rank58 validation002 source locally qualified

Version2 requires rank58/generation7; frozen native arithmetic/readback/thresholds
unchanged.10focused PASS0.063s;778tests PASS101.952s;567Python compile/moment/
diff PASS. Actual non-rejection preflight3114pins PASS8.3854s/59.70MiB; prior
actual prep007 lineage3063pins102.803s/106.22MiB separately published. See
research/TEMPERATURE_OCCUPATION_VALIDATION_SOURCE002.md. Admission002 proposes
one900s job/cap35300 after exact public passed CI and public exact fresh manifest;
current34314.2761229997s/cap34500 unchanged,no owned heavy job/native launch.
Exact public CI next. No full convergence/conditioning/response acceptance;
scientific goal incomplete.

## Complete rank58 validation002 exact manifest and conditional budget activation

Source d9e0f658eff20ca3a4a917c00b4eb769fc5bd91b / CI46264021447 PASS.
Exact research/temperature_occupation_validation002_manifest.json binds3122pins;
fresh raw/temperature-occupation-validation-2k-002. Public manifest before launch
activates admission002 cap34500->35300s for ONE hard900s complete validation.
Before34314.2761229997s;985.7238770003s remain,worst85.7238770003s. Existing
185.723877s cannot cover previous589.964s full job. Historical11357.646588s
separate; combined proposed cap12.9605h<16h. No automatic further extension.
Quiet120continuous normal-pressure seconds/3GiB/single-thread/one owner OR watcher.
Frozen native calculation/readback/thresholds; no result yet. Full residual,
conditioning and response unaccepted; no other owned heavy job. Goal incomplete.

## Sole full rank58 validation002 watcher

Exact3122pin manifest and one-job budget public5704e4c before launch.
GuardPID48059 / exec session40910 confirmed waiting for120continuous normal
pressure seconds (observed1). Follow same handle only; fresh
raw/temperature-occupation-validation-2k-002,hard900s/3GiB,cap35300;
before34314.2761229997s. No other owned heavy job,no duplicate/retry/resume.
On terminal PASS run /tmp/sc-dft-accept-occupation-validation002.py once;
independent full readback/prefix/weights and actual charge then publish. Accepter
permits either scientific pass or failure; both original residual thresholds
remain required. On failure/timeout preserve/charge; no automatic extension.
Full conditioned equilibrium/response gates remain open; goal incomplete.

## Complete rank58 validation002 passes BOTH original2K residual thresholds

All66867rows/nine checkpoints/complete uncached controls PASS,3152pins.
Independent infinity2.0806210947925743e-11Ry<1e-10 and RMS3.4245994864914527e-8
<1e-5. Residual test accepted without relaxation; NOT conditioned equilibrium or
response acceptance. See research/FRESH_STATIONARITY_2K.md and
research/TEMPERATURE_OCCUPATION_VALIDATION_RESULT002.md. Guard612.303539708s,
~1031.94MiB sampled group; post-guard2.57753s additional. Watcher48059/session40910
terminal. Native34926.579662707954s/cap35300;373.420337292046s remain.
No owned heavy job or followup native admission. Stop occupation enrichment;
next conditioning/error transport/current interpretation,with4K/grids/reference/
1% uncertainty/public cold start still open. Scientific goal incomplete.

## Matched inverse001 complete and independently checked

GuardPASS32.3570946669206s; peak process81920000B (78.125MiB), sampled group
79052800B. Full2K matched input replay, streamed M/correction and compact state
PASS;3172 accepted pins. Model correction infinity1.6824954557284406e-11Ry,
inverse action residual1.5550026163716585e-26. NOT full conditioning or response.
All compact Q/U/state bytes, two-sided W, selected M and derivative controls
independently replayed; postguard13.454008125s/81117184B additional.
Native34958.936757374875s/cap35300;341.063242625125s remain. Watcher12598,
owner15814,session3308 terminal; no owned heavy job or watcher.
See research/TEMPERATURE_INVERSE_RESULT001.md. Native derivative compatibility
needs a versioned regression: Python old-subtractive-form reproduction exceeds
the old driver's derivative tolerance at17 states; actual native failure not
yet demonstrated. No tolerance widening or historical mutation. Next qualify
matched native state/derivative then assess full-operator pilot. Goal incomplete.

## Matched2K P build001 accepted; no material pilot yet

GuardPASS11.3112160414s,20fresh custom source/object mappings, exact prospective/
actual plan+console,902cache controls and independent replay allPASS. Reference
BLAS/LAPACK pinned; Mach-Oarm64/dynamic links exclude Accelerate.3229accepted
pins; see research/TEMPERATURE_COMPACT_P_BUILD_RESULT001.md. Watcher86573/
session4647 terminal; no owned heavy job/watcher. Peak process133120000B,
sampledgroup127598592B. Postguard5.749524375s/30932992B parentpeak additional.
Native34970.24797341632s/cap35300;329.75202658367925s remain. Material runtime and
full-space conditioning NOT qualified. Next source-qualified matched2K P pilot
must bind controls/library/candidate/Z/compact state, independent coefficient
controls and restart readback before admission. No old8.05K acceptance imported.
Full conditioning/physical-response goal remains incomplete.

## P qualification control producer source qualified; material v3 build pending

Traced replay-only gap: v2 saves no kernel tiles for independent contraction
readback. New frozen v3 saves two already-computed tiles plus duplicate partial
P only during qualification; no additional kernel sweep or full-matrix RAM
allocation. Native fixtures preserve v2 P bitwise, check21 independent selected
coefficients and reject corruption; ordinary segments retain existing outputs.
Versioned reference build owner selects v3, keeps exact20-object/cache gates.
All808 tests PASS118.082s;580Python compiled,moment/diff PASS. See
research/TEMPERATURE_COMPACT_P_CONTROLS_V3.md. Actual material v3 build/RSS and
pilot remain unqualified; no owned job/watcher. Native34970.24797341632s/cap35300
unchanged,329.75202658367925s remain. Next exact-source CI then fresh prospective
build admission; no imported8.05K acceptance or tolerance change. Conditioning
and physical-response goal incomplete.

## Exact v3 matched2K P build002 staged; not launched

Source81674cc1c0bbdb97f1d32a375b84eb2482afbfd3/CI46270102573 PASS.
3184-pin manifest binds fresh raw/temperature-compact-P-build-002, exact20-source
prospective plan and reference libraries. Staging8.357566s/33439744B parent peak
additional. Publish before one hard60s build with quiet120s/3GiB/one-thread/
scoped caffeinate. No material pilot admitted. Native34970.24797341632s/cap35300,
329.75202658367925s remain. See research/TEMPERATURE_COMPACT_P_BUILD_ADMISSION002.md.
No owned job/watcher yet; full conditioning and response remain unverified.

## Sole v3 matched2K P build002 watcher live

Exact3184-pin manifest and one60s admission publicafadba8 before launch.
Watcher13726/launcher session93029 confirmed live, waiting at normal pressure1;
require120continuous normal seconds. Follow only this handle; no duplicate,
retry/resume or extension. Fresh raw/temperature-compact-P-build-002; source
81674cc/CI46270102573 PASS. Nativebefore34970.24797341632s/cap35300,
329.75202658367925s remain. Charge full terminal guard then independently check
actual/prospective plan,console,cache and output closure. No material action
admitted; full conditioning and physical response remain unqualified.

## Matched2K P control build002 accepted; material pilot owner next

GuardPASS11.2964882082s; exact20fresh objects/prospective+actual plan+console,
902cache controls and independent persisted replay PASS. Accepted3229pins,
source81674cc/CI46270102573 PASS. Actual v3 uses explicit2K startup/reference
libraries, no legacy launcher/Accelerate. Peakprocess133152768B,sampledgroup
127451136B; postguard4.95490425s/31064064B parentpeak additional. Watcher13726/
session93029 terminal, no owned heavy job/watcher. Native34981.54446162455s/cap35300,
318.45553837544867s remain. See research/TEMPERATURE_COMPACT_P_BUILD_RESULT002.md.
Next source-qualify matched pilot owner with complete controls/candidate/Z/
compact-state/library context and independent coefficient+restart readback.
No material kernel action or full-space norm/physical response accepted.

## Matched2K P material pilot owner source qualified

New temperature_compact_p_material.py binds accepted v3 build002/inverse001,
exact20-source/reference plan, candidate/Z/compact state and strict2K controls.
Independent21selected coefficient controls plus native continuous/split replay;
duplicate-P flag explicitly does not imply independent full-P evaluation.
Focused2tests PASS2.281s;810suite PASS120.892s;582Python compiled,moment/diff PASS.
Real read-only parent preflight3229pins PASS8.580796916s/37142528B parent peak,
additional preparation. See research/TEMPERATURE_COMPACT_P_PILOT_OWNER.md.
No material job/watcher or kernel action. Native34981.54446162455s/cap35300,
318.45553837544867s remain unchanged. Next exact public sourceCI, fresh pinned
manifest and one90s pilot admission; no retry/resume/extension. Full-space
conditioning/current/response and complete campaign goal remain unverified.

## Exact matched2K P pilot001 staged; not launched

Source432ff99905f3b308065ad42ef841dba29e11101e/CI46271210531 PASS.
Exact3238-pin manifest binds fresh raw/temperature-compact-P-pilot-001, v3build002/
inverse001, matched2K state/input/control/reference closure. Staging10.930337875s/
36995072B parentpeak additional. See research/TEMPERATURE_COMPACT_P_PILOT_ADMISSION001.md.
After publication admit exactlyone hard90s action,quiet120s/3GiB/one-thread/
scoped caffeinate,64continuous+32/32replay,21coefficient readback. Nativebefore
34981.54446162455s/cap35300;318.45553837544867s remain. No retry/resume/extension;
full pass not admitted. No owned job/watcher yet. Conditioning/response open.

## Sole matched2K P pilot001 watcher live

Exact3238-pin manifest/one90s admission public8c16be5 before launch.
Watcher35951/launcher session95809 confirmed live waiting atpressure1; require
120continuous normal seconds. Follow only same handle, no duplicate/retry/
resume/extension. Nativebefore34981.54446162455s/cap35300;318.45553837544867s
remain. Charge full terminal guard then independent matched controls/parents/
21coefficient/checkpoint readback. Full pass NOT admitted. Kernel material
qualification pending; full conditioning and physical response still open.

## Matched2K P pilot001 accepted; full pass not admitted

GuardPASS30.647532667s,peak process/group1107263488B(~1.031GiB); exact2K native
handoff/parent/control pins,21independent selected coefficients and all-bit
continuous/split native replay PASS. Max error9.71445e-17,error/bound0.000151156.
Source432ff99/CI46271210531 PASS. Watcher35951/session95809/postread85673 terminal;
no owned job. Postread14.510493709s/57819136B additional. Native35012.19199429112s/cap35300,
287.80800570888096s remain. See research/TEMPERATURE_COMPACT_P_PILOT_RESULT001.md.
First64 continuous kernelCPU0.457014s+contraction0.224318s; naive full-first-pass
CPU scaling711.85s exceeds remaining allowance and is not a timing guarantee.
Next inexpensive saved-complete-LEFT-column defect rejection diagnostic before
more kernels/cap decision. Partial P is not a full norm; no full pass admitted.
Conditioning/physical response and full campaign objective remain incomplete.

## Saved-column partial defect screen completed; inconclusive

New temperature_partial_defect.py replays accepted pilot/parents, consumes only
64complete LEFTcolumns, preserves same-side UC and A10orientation, and streams
U to select top8correction-envelope rows per side plus fixed rows.22unique rows,
max partial sum0.004204065632021645 atLEFT47248. Neither rejects inverse nor
certifies contraction; missing columns/rows and outward-error gates remain.
Result/source/costs in research/TEMPERATURE_PARTIAL_DEFECT001.md and
research/temperature_partial_defect001_result.json. Final read15.172608959s/
58671104B RSS; initial fixed-row exploration15.511544292s/58245120B additional.
No new kernels/native action. Focused3PASS2.321s;813suite PASS122.714s;584Python
compiled,moment/diff PASS. Native35012.19199429112s/cap35300 unchanged,
287.80800570888096s remain. No owned heavy job/watcher. Next measured scientific-
value/cost decision comparing complete first-pass evidence with another targeted
sample; do not auto-expand cap from non-rejection. Full campaign goal incomplete.

## Bounded complete2K P decision and completion owner source qualified

Choose complete first pass over another inconclusive sampled-column producer:
reuse material-qualified executable/64-row checkpoint, unlock complete C and
full-column defect plus independent action checks. See
research/TEMPERATURE_COMPLETE_P_VALUE_DECISION001.md. Conditional one1200s action
may raise cap35300->36500 only after sourceCI/exact published admission; no
second pass/retry/automatic extension. Ledger remains35012.19199429112s/cap35300,
287.80800570888096s remain until that admission. Combined historical+proposedcap
47857.646588s(~13.29h) below16native hours. No native job/watcher launched.
New temperature_compact_p_complete.py validates matched2K/rank58/cost predecessor,
copies exact current controls/binary, resumes64->66867 and checks final short
coverage/progress/old prefix. Native arithmetic unchanged. Parent preflight3254
pins PASS15.161386958s/57851904B additional. Focused2PASS2.367s;815suite PASS125.183s;
586Python compiled,moment/diff PASS. Complete-P acceptance stays provisional
until independent full-action checks; conditioning/physical response still open.

## Exact complete2K P admission001 staged; cap36500, not launched

Source9909ed50c6b3f46028ce74cbb593afed3437801b/CI46273272932 PASS.
3263-pin manifest binds fresh raw/temperature-compact-P-complete-001 and qualified
v3/checkpoint64/matched2K provenance. Staging16.964025208s/57982976B additional.
See research/TEMPERATURE_COMPLETE_P_ADMISSION001.md and recorded value decision.
Upon publication nativecap35300->36500 solely for one hard1200s completion;
native35012.19199429112s,1487.808005708881s available,worstafter36212.19199429112s.
Historical11357.646588s separate;combinedcap47857.646588s<16h. No automatic
retry/resume/extension/second pass. Quiet120s/3GiB/one-thread/scoped caffeinate.
Rows65:66867,unchanged executable; independent full-P action/norm/response still
open even if structure completes. No owned job/watcher yet; goal incomplete.

## Sole complete2K P attempt001 watcher live

Exact3263-pin manifest/one1200s admission public155f8d7 before launch.
Watcher77126/launcher session3373 confirmed live waiting atpressure1; require
120continuous normal seconds. Fresh raw/temperature-compact-P-complete-001;
source9909ed5/CI46273272932 PASS. Cap36500 per recorded conditional value decision,
nativebefore35012.19199429112s;1487.808005708881s available. Follow samehandle only;
no duplicate/retry/resume/extension. Charge whole terminal guard, then independent
prefix/progress/coverage/control readback. Completion remains provisional until
full-action checks; no second pass/norm/physical response accepted. Goal incomplete.

## Complete matched 2 K P pass finished; independent action check pending

The sole complete-P attempt001 terminated PASS, all 66,867 LEFT rows covered,
66 progress records, finite 62,550,448-byte checkpoint, and predecessor prefix
preserved. Frozen owner independently replayed the input closure and outputs.
Source9909ed5/CI46273272932 PASS. Native guard713.8353831251152s,
peak individual1128103936B (~1.051 GiB), sampled group1107427328B.
No native job/watcher remains. Native total35012.19199429112 ->
35726.027377416234s; cap36500, remaining773.972622583766s.
Historical11357.646588s remains separate; combined47083.67396541623s.
Post-read21.4387670843862s/61079552B additional, excluded from native total.
See research/TEMPERATURE_COMPLETE_P_RESULT001.md and public result JSON.
Complete P is structural acceptance only: independent full-action check,
full-space norm, conditioned error and physical response remain unaccepted.
Next: streamed saved-field action verification, without a new native sweep.
Goal incomplete; no second native pass/retry/extension admitted.


## Complete 2 K P saved-field action controls passed

Public source daa80beb1356435798f441f5a737e06525f02eb2 adds streamed
P phi=Q^T D(A phi), avoiding division by zero/tiny D and using the accepted
full native nonlinear checkpoint with sign/Z normalization exactly once.
Real parent-bound readback passed all58 rank coordinates on ONE checked field:
max error5.800481622797449e-18, max error/bound1.094225010781701e-6.
No held-out direction claimed; this is not a norm or all-entry certificate.
Postprocessing27.128643207717687s/89079808B (~85MiB), additional to native ledger.
Native total35726.027377416234s/cap36500 unchanged;773.972622583766s remain.
No owned native job or watcher. Pressure normal after real readback.
Local final gate819tests PASS129.558s,590Python compiled,moment/diff PASS;
source CI46275350701 pending at publication. Public result:
research/temperature_complete_P_action001_result.json. Goal incomplete.

Next root-cause boundary: frozen compact_defect_material.py requires the old
selected-seed parent/19-object build and Dv action keys. Current2K closure uses
explicit2K startup/20-object build and saved phi action. Do not bypass or rewrite
historical contracts. Add a distinct matched2K defect owner with exact current
parents and field-control replay. Reuse qualified compact_defect_native_pass_v2
arithmetic and exact both-orientation/same-side UC controls. One prospective
small full-row diagnostic could reject this sufficient norm without a full
second pass; source gate, exact public admission and resource decision must
precede any native build/run. No new native work is admitted by this note.
Physical current, conditioned error, 4K state, grids and public cold start remain open.


## Matched 2 K selected defect owner locally qualified; no material launch

New temperature_compact_defect.py replays the full-P saved-field action controls,
requires the same inverse in both20-object builds, exact prospective/actual
reference plans and explicit2K startup. Frozen native defect_v2 arithmetic and
independent saved-kernel row/C readback reused. Old19-object/seed/Dv contracts
remain frozen. Native thermal-tail fixture and stale/legacy parent/receipt/
limits/progress/C regression checks PASS. Focused3PASS3.461s;
full822tests PASS129.929s,592Python compiled,moment/diff PASS.
See research/TEMPERATURE_COMPACT_DEFECT_OWNER.md.
Previous saved-field source daa80be CI46275350701PASS; result b978dae
CI46275444028PASS. Current new owner public source CI required before material.
Value decision research/TEMPERATURE_DEFECT_VALUE_DECISION001.md proposes separate
one60s build and one90s selected-row diagnostic inside unchanged36500s cap;
native35726.027377416234s,773.972622583766s remain. No cap increase or full second
pass/retry admitted; exact separate public manifests required before launches.
No owned native job/watcher yet. Goal incomplete; no norm or physical response.


## Exact matched 2 K defect build001 staged; not launched

3182-pin manifest binds fresh raw/temperature-compact-defect-build-001,
matched inverse001, exact20-source reference-library prospective plan,
explicit2K startup and stable defect_v2 derivative. Frozen build source
81674cc1c0bbdb97f1d32a375b84eb2482afbfd3/CI46270102573PASS; every selected
build/make/guard/native source independently byte-compared with that commit.
Staging8.127228708006442s/33521664B additional. Current local822tests PASS129.929s.
Permit one hard60s build after this exact public admission, quiet120s/3GiB/
one-thread/scoped caffeinate. Native35726.027377416234s/cap36500;worst35786.027377416234s.
No material run, retry, cap increase or full second pass admitted here.
New material-owner source8d6d447 CI46276204730 pending; require PASS before
separate material admission. Goal incomplete; no owned native job/watcher yet.


## Sole matched defect build001 watcher live

Exact3182-pin manifest and one60s build admission public e20392f before launch.
Watcher27168/launcher session81461 authoritatively live, waiting at pressure1;
scoped caffeinate27488. Fresh raw/temperature-compact-defect-build-001;
require120continuous normal seconds. Follow this same owner; no duplicate/retry.
Native before35726.027377416234s/cap36500; charge whole terminal guard even on
failure. Expected post-reader /tmp/sc-dft-accept-temperature-defect-build001.py
is prepared but not run; require terminal PASS first. No material run admitted.
Build source81674cc/CI46270102573PASS; new matched owner8d6d447
CI46276204730 currently running, required before a later material admission.
Only this quiet watcher; Brave/Docker/OrbStack untouched. Goal incomplete.


## Matched defect build001 accepted; owner CI passed

Sole build guard PASS11.382214999757707s/hard60, peak individual133120000B,
sampled group130482176B. Twenty fresh objects, exact prospective/actual/console
plan,902bitwise cache checks and independent persisted replay PASS; arm64,
reference BLAS/LAPACK, no Accelerate. Accepted closure3227pins.
Postread4.957278666086495s/31096832B additional (child peak not measured).
Native35726.027377416234 ->35737.40959241599s;cap36500,
remaining762.5904075840084s. Historical11357.646588s remains separate.
Public temperature_compact_defect_build001_result.json owns build evidence;
material_runtime_qualified false. No owned native job/watcher remains.
New owner8d6d447964f9135feedc8cba8dcbcd5942e74999 CI46276204730PASS.
Next separately stage matched64/64 material diagnostic with exact public
manifest/admission before one90s run. No full second pass/norm/current accepted;
scientific goal incomplete.


## Exact matched 2 K selected defect material001 staged; not launched

Source8d6d447964f9135feedc8cba8dcbcd5942e74999/CI46276204730PASS,
822localtests/129.929s,592Python compiled,moment/diff PASS.
3331-pin manifest binds accepted defect build001, complete matchedP001 and
independently replayed saved-field action, same inverse, exact2K candidate/Z/
startup and reference libraries. Real preflight/staging37.32255241693929s,
peak88440832B additional; no kernel work. Fresh raw/temperature-compact-defect-material-001.
After exact publication admit one90s64/64 selected-row diagnostic only;
quiet120/3GiB/one-thread/scoped caffeinate. Native35737.40959241599s/cap36500,
remaining762.5904075840084s,worst35827.40959241599s. No cap increase/retry/full sweep.
Full-column LEFT1:64 and partial RIGHT sums, six independent saved-kernel rows
and all58coefficients at six columns; ordinary-float diagnostic, not outward
norm/radius/current. No owned job/watcher yet; goal incomplete.


## Sole matched defect material001 watcher live

Exact3331-pin manifest/one90s material admission public12b4cc7 before launch.
Watcher32548/launcher session8787 confirmed live waiting at pressure1;
scoped caffeinate32862; require120continuous normal seconds. Fresh root
raw/temperature-compact-defect-material-001. Source8d6d447/CI46276204730PASS.
Nativebefore35737.40959241599s/cap36500; charge whole terminal guard even iffailed.
Follow same owner only, no duplicate/retry/resume/extension/full second pass.
Post-reader /tmp/sc-dft-accept-temperature-defect-material001.py prepared,
not invoked; require terminal PASS then independently replay current parents,
state/control/receipts, six row and348C controls, coverage/progress/fingerprint.
Only this quiet watcher. Brave/Docker/OrbStack/unrelated workloads untouched.
No full-space norm/conditioned error/current accepted; scientific goal incomplete.


## Matched 2 K selected defect diagnostic accepted; unweighted norm route fails

One admitted64/64 run PASS29.93012133287266s/hard90, individual peak1240875008B
(~1.156GiB), sampled group1239252992B. Explicit2K state/startup, complete closure,
four progress records, native D and fingerprint checked. Independent saved-kernel
LEFT full-column row sums1/32/64 =3.6595248824778395/2.681131658069351/
3.8419157971878684, each >1; maximum native row sum8.705276158305628 atLEFTrow5.
RIGHT sample sums0.0042193827145692725/0.0025986261903290214/0.0036410880820156397
are partial-column only. Six row controls PASS (max error/bound1.4965423803327498e-5);
348C controls PASS (max error/bound4.293760860081607e-6).
Postread42.05088970810175s/91963392B additional. Native35737.40959241599 ->
35767.339713748865s/cap36500;732.6602862511354s remain. Historical11357.646588s
separate; combined47124.98630174887s. No owned job/watcher remains; pressure1.
See research/TEMPERATURE_COMPACT_DEFECT_MATERIAL_RESULT001.md and public result.

This rejects the CURRENT fixed inverse/unweighted-infinity sufficient numerical
criterion; not physical solution existence or general conditioning. Ordinary
binary64, not outward certified. Fullspace bound and conditioned error remain
unaccepted. Do NOT pay for a full second pass of this same failing norm.
Next use saved C/U/state/kernel evidence to separate same-side/cross-side terms
and assess a justified weighted norm or structured inverse before any new
native admission. No new native work/cap increase admitted by this result.
Physical current,4K/grids/1% response and public cold start remain open;
scientific goal incomplete. Source8d6d447 CI46276204730PASS;822localtests
PASS129.929s,592Python compiled,moment/diff PASS.


## Saved defect terms explain failure; fixed gap-scaled infinity norm also fails

New compact_defect_terms.py independently replays accepted matched defect001,
streams saved C/U/state/three completeLEFTkernels, separates same/cross absolute
terms and rechecks parent row sums/identities. Same-side abs(UCD) alone:
1.8325484571778876/1.0874997114213236/1.6001647149686653 forrows1/32/64;
cross-side abs((A+UC)D):1.8269764252999519/1.5936319466480273/2.2417510822192033.
Each total reproduces accepted independent row. Signed E*1 ~-/+0.04 reflects
one-direction cancellation, NOT a norm. Same-side term is legitimate B/J algebra;
do not delete it or assume a kernel sign flip can cancel disjoint absolute sums.
Fixed h_i=hypot(gap_i,2/beta), not fitted toE, weighted infinity sums
2.9590334664090467/2.697979664018644/6.1390690717808845: this criterion also fails.
See research/TEMPERATURE_DEFECT_TERMS001.md/temperature_defect_terms001_result.json.
Readback46.331935834139585s/90406912B and initial exploratory1.6117273750714958s/
34914304B additional. Native35767.339713748865s/cap36500 unchanged;remaining
732.6602862511354s;historical11357.646588s separate. Pressure1; no ownednativejob.
Focused2PASS0.004s; full824tests PASS129.974s,594Python compiled,moment/diff PASS.
Source/public result publishing together; new source CI pending.

Next lowest-cost discriminant: same-side block 2-norm from ALLsaved U/C/D via
thinQR/SVD/smallGram (rank<=58), fixed positive scaling, with rank-deficient/
nonsymmetric/exact fixture and independent eigenpair/product checks. This can
exclude the corresponding2-norm criterion without any new kernel or full denseE;
a small block norm cannot certify cross blocks/fullspace/nonlinear radius.
No native admission/cap increase from this note. Do not repeat full sweep of
either failing infinity criterion. Physical current,4K/grids/1% response and public
cold start remain open; goal incomplete.


## Saved same-side block spectrum source locally qualified; no native run

New block_factor_spectrum.f90 computes singular norms of F G for every saved
row of each same-side block, with F=diag(1/h)U and G=C diag(D*h). Two thin SVDs
avoid denseE and kernel work. Rank-deficient/zero factors supported without
truncation; top input witness reapplied through original factors.
Independent block_factor_readback checks factor orthogonality/nine originalGram
entries, unit witness, every original-factor output state and image norm.
Matched temperature_block_spectrum.py replays current defect001, binds reference
compiler/archives/currentstate and stages fixed unit/gapthermal/quadratureD
scalings; derived-input replay checks exactclosure/bitwiseD/h and controls.
Positive quadrature domain required, no clipping or fitting E. Full block2norm
can exclude correspondingfull2norm if>1; small blocks cannotcertify cross/radius.

Focused4PASS0.421s;full828tests PASS130.117s,598Python compiled,moment/diffPASS.
Real parentpreflight3346pins PASS47.39018112514168s/91734016B additional.
See research/TEMPERATURE_BLOCK_SPECTRUM_OWNER.md. Previous terms source320665b
CI46277825215PASS. New source/publicCI needed before exact prospectivemanifest
and one90s admission. Native35767.339713748865s/cap36500 unchanged;732.6602862511354s
remain;historical11357.646588s separate. No owned job/watcher/no new native run.
Goal still reliable physical response, not a small matrix diagnostic; incomplete.


## Exact matched saved-block spectrum001 staged; not launched

Sourceac3323d5eefce1c02adea1cfe9dd059d8fceac8c/CI46278619639PASS.
3357-pin manifest binds fresh raw/temperature-block-spectrum-001, accepted
matched defect001/C/U/D, exact derived unit/gapthermal/quadratureD h arrays,
reference compiler/archives, source/control/test identities. No new kernels.
Staging47.12352020898834s/92241920B additional. Local828tests PASS130.117s,
598Python compiled,moment/diff PASS. After exact public admission permit one
hard90s compile/run/readback of both full same-side blocks/all3fixedscalings;
quiet120/3GiB/one-thread/scopedcaffeinate. Nativebefore35767.339713748865s/cap36500,
remaining732.6602862511354s;worstafter35857.339713748865s. No cap increase/retry/
full kernel pass. Entire guard counts as native even though no kernels.
Require source/output/parent replay, matching receipt and independent original
factor Gram/action/witness checks. No fullspace/crossblock/radius/current accepted.
No owned native job/watcher yet; goal incomplete. See
research/TEMPERATURE_BLOCK_SPECTRUM_ADMISSION001.md and prospective manifest.


## Sole matched block-spectrum001 watcher live

Exact3357-pin manifest/one90s admission public45578db before launch.
Watcher73148/launcher session97722 confirmedlive waiting atpressure1;
scopedcaffeinate73459;require120continuousnormal seconds. Fresh
raw/temperature-block-spectrum-001. Sourceac3323d/CI46278619639PASS.
Follow samehandle only;no duplicate/retry/resume/extension. Nativebefore
35767.339713748865s/cap36500;charge wholeterminalguard even failure.
/tmp/sc-dft-accept-block-spectrum001.py prepared butnotrun; requireterminalPASS,
then parent/derivedD/h replay, independent originalfactor/SVD/witness checks,
source/output/receipt/architecture/library validation. Onlythisquietwatcher.
No newkernel/nofullspaceconditionederror/currentaccepted;goal incomplete.
Brave/Docker/OrbStack/unrelated workloads untouched.


## Complete saved same-side block spectra accepted; three fixed2norm criteria fail

Sole spectrum001 guard PASS13.951102333609015s/hard90, no SCTK kernels.
Individual peak256376832B (~244.50MiB), sampledgroup281657344B (~268.61MiB).
Every saved row used in bothsame-side blocks. Unit largestsingulars
1.7113453026549736/1.841111818268593;gapthermal2.5665049267093267/
2.6175143137109447;quadratureD1238.38439637879/3846.7743391170634.
Independent original-factor witnesses reproduce norms; allfactorGram,
orthogonality/inputnorm/everystateaction controls PASS. Maxaction error/bound
0.00010751515084636779. Complete acceptedclosure3395pins. No outwardcertificate.
Postguardparent/derivedD/h/SVD/output recheck56.52189795766026s/95682560B additional.
Native35767.339713748865 ->35781.29081608247s/cap36500;718.7091839175264s remain.
Historical11357.646588s separate;combined47138.93740408248s. No ownedjob/watcher;
pressure1. Sourceac3323d CI46278619639PASS;828localtests PASS130.117s,
598Python compiled,moment/diffPASS. Public temperature_block_spectrum001_result.json
and TEMPERATURE_BLOCK_SPECTRUM_RESULT001.md own evidence. Goal incomplete.

CurrentB fails all three tested2norm criteria alreadyon same-side blocks;
fullkernel sweep of these failing norms is unjustified. This is not physical
nonexistence or exclusionofall inverses/norms. Next reviewable split: (1) compute
small M_s=I-C_s D_s U_s fromsavedfactors, test invertibility/conditioning;
(2) onlyifqualified, assess candidate block correction
T_s=(I-U_s C_s D_s)^-1=I+U_s M_s^-1 C_s D_s and Bnew=diag(T_s) B;
(3) independently test exact same-side cancellation and transformed residual;
(4) newcross-block full-action/norm qualification remains required. OldP/C
cannot simply be relabeled as newcrossdefect. See source resultdocument.
This is a proposed algebraic route, not an adopted inverse or newnativeadmission.
No cap increase/retry/full sweep. Physical current/4K/grids/1%/coldstart gates open.


## Block-resolvent feasibility source gate

Saved same-side defects exceed one; targeted candidate T=(I-E_diag)^-1
cancels diagonal error exactly but still requires transformed cross-side
qualification. New standalone small-matrix diagnostic and independent streamed
controls; no kernel or inverse adoption. Focused4PASS0.600s/full832PASS130.616s;
602Python compile/moment/diffPASS. Preflight52.72381179081276s/95207424B additional.
Native unchanged35781.29081608247s/cap36500. Separate publication/CI/admission
before material. See research/TEMPERATURE_BLOCK_RESOLVENT_OWNER.md.

## Saved block correction feasibility accepted

Both small systems invertible;full3364-entry M replay/two-sided inverse/
every-state original-factor identity controls PASS. Native guard9.426924916449934s,
peak193740800B;no kernels/no inverse adoption. Corrected B R infinity
1.8485514741136326e-11 Ry,not a solution bound.3423accepted pins.
Native35790.71774099892s/cap36500;709.282259001076s remain. Independentterminal
recheck100.01644524978474s/99368960B additional. No ownedjob/watcher. See
research/TEMPERATURE_BLOCK_RESOLVENT_RESULT001.md; next trace saved U=AQ and
cross-side probes, no fresh kernel/cap increase admitted. Goal incomplete.

## Saved measured-field cross-probe source

Avoid unqualified inherited U=AQ by using independently checked fullnative
occupation field/image. Two side-supported lower-bound probes with exact
nonsymmetric controls; no fullnorm or inverse adoption. Focused2PASS0.035s;
full833PASS131.882s beforelastownertest,finalCI834;605Pythoncompile/moment/diffPASS.
No new nativecost; total35790.71774099892s/cap36500. SourceCI before real
saved-data readback. See TEMPERATURE_BLOCK_CROSS_PROBE_OWNER.md.

## Saved measured-field cross probes accepted, inconclusive for full norm

Ratios0.00035254487246592057/0.00046111613298032805;every-state controlsPASS.
Two side-supported directions fromONEfield;not a normupperbound or adopted
inverse. Readback10.530629750341177s/53329920B additional,no newnativekernel.
Nativeunchanged35790.71774099892s/cap36500;709.282259001076s remain.
Sourcee375e8b/CI46281646618PASS834tests110.808s+moment;localfocused2PASS0.035s,
605Pythoncompile/moment/diffPASS. No ownedjob/watcher;normalpressure.
Next derive transformedoperator/missingcontractions/value/cost before any
newnativepilot;noautomaticcapincrease. Physical gates remain open;goal incomplete.
See research/TEMPERATURE_BLOCK_CROSS_PROBE_RESULT001.md and result001.json.

## Exact missing transformed contraction established

H_st=C_sD_sA_st is required before Enew_st=(A_st+U_s M_s^-1(H_st+C_t))D_t.
OldP/U/C cannotidentifyH; exact rational4×4 counterexample passes withsame
Q/U/P/C/M butdifferentH. Separate kernelplanes prohibit assuming reciprocity.
New mathematical examplePASS;606Pythoncompile/moment/diffPASS. No production
executionpath changed or newnativecost. Next fixtures/saved-real-tile reference
contraction benchmark beforeprospectivepilot;no newadmission/cap increase.
See research/TEMPERATURE_TRANSFORMED_CROSS_OPERATOR001.md. Goal incomplete.

## Rank-major C D A layout source gate

Measured oldcontraction242s motivates testing layout with identical reference
BLAS and saved realkernels before newHwork. Core/benchmark/independentreadback/
matchedowneradded; no historicaledits. ExactFraction bothorientations allvalues
PASS, owner/stale/corruptioncontrolsPASS. Full838PASS132.152s;finalfocused4PASS
0.767s;610Pythoncompile/moment/diffPASS. Parentpreflight3.7456984161399305s/
31801344B thenfinalcontextrefinement3.15461662504822s/37814272B, bothadditional.
No material benchmark/no newnativecost yet. Native35790.71774099892s/cap36500.
ExactsourceCI/publicprospectiveadmission beforeone90s saved-kernelbenchmark.
See research/TEMPERATURE_CROSS_PROJECTION_OWNER.md. Goal incomplete.

## Rank-major saved-real-tile comparison accepted

Same referenceBLAS originalTT/TN1.806733s versus rank-majorNT/NN1.143184s
for8ordered repeats each;ratio1.5804393693403687. All7818806coefficients compared
(maxdifference3.2526065174565133e-19),18independent oriented controlsPASS
(maxerror/bound0.00011399410078484811),variantrepeatsbitwise. No newkernels,
fullH/norm/conditionedgap/inverseadoption/response accepted. GuardPASS
11.192699624691159s,peak347209728B/group378175488B;3445accepted closurepins.
Native35801.910440623615s/cap36500;698.089559376385s remain;historical11357.646588s
separate. Postrecheck9.76468245871365s/243630080B additional. No ownedjob/watcher,
normalpressure. Source533f391/CI46283075964PASS838tests110.523s+moment;local
838PASS132.152s/focused4PASS0.767s/610Pythoncompile/moment/diffPASS. Wholeoldpass
proxy625.03s/~1.14× illustrative only,not H forecast. Next exactcolumnblocking
hypothesis needsfixtures/onebounded savedtile test;no capincrease/fullpassadmission.
See research/TEMPERATURE_CROSS_PROJECTION_RESULT001.md. Goal incomplete.

## Four-column C D A source gate

New versioned blockedcore/benchmark/readback/owner only; historicalfilesfrozen.
ExactFractionallcoefficients for33/37,34/38,35/39 sides and allremaindersPASS;
nondyadic explicitascendingoracleBITWISE. GenericMac-lblas bitwise comparison
was an invalidpremise(SDKAccelerate); replacedoracle,not tolerance. Focused5PASS
3.001s/full843PASS253.935s/614Pythoncompile/moment/diffPASS. Parentpreflight
15.342077750246972s/35389440B additional. No realbenchmark/newnativecost yet;
35801.910440623615s/cap36500. ExactsourceCI/prospectiveadmission beforeone90s
savedtile test. See TEMPERATURE_BLOCKED_PROJECTION_OWNER.md. Goal incomplete.

## Blocked projection accepted; no owned job live

All7818806 coefficients and18 independent controls PASS;8 bitwise repeats each.
Saved contraction2.1522819239705107× in this run, not whole-path speedup.
Guard26.061188583262265s, group378519552B (~361MiB); no demonstrated peak
memory reduction versus preceding test. Native35827.97162920688s/cap36500,
headroom672.028370793123s. Postreadback27.97978933295235s/244662272B additional.
See research/TEMPERATURE_BLOCKED_PROJECTION_RESULT001.md for exact checks/cost.
Full H/norm/root/physical response unqualified. Goal incomplete; unrelated jobs untouched.

## Exact one-pass Frobenius algebra

Arbitrary U/C rank2 unequal-side exact dense reconstruction verifies both
ideal and deliberately imperfect block inverses; V C D cannot be omitted.
Signed cancellation and zero input weights covered. Focused4PASS0.007s,
full847PASS264.474s,616Pythoncompile/moment/diffPASS (additional cost).
No new native study cost:35827.97162920688s/cap36500. See
research/TEMPERATURE_ONE_PASS_BOUND_ALGEBRA001.md. Not an outward enclosure,
material result, new full-pass admission or completion of the campaign.

## Signed norm enclosure oracle and budget arithmetic correction

Added exact-rational endpoint reference, not a material runner. Final6focused
PASS0.005s/full852PASS258.906s (sixth test added after discovery),618Pythoncompile,
moment/diffPASS. Costs additional; native35827.97162920688s/cap36500 unchanged.
Correct headroom672.02837079312s; preceding algebra doc's632.02837079312s wrong.
No projected input-formation/old C/kernel errors supplied by this oracle. No
new native pass/adoption. See research/TEMPERATURE_PROJECTED_BOUND_ENCLOSURE001.md.

## Prospective shared-tile combined projection core

Two independent kernel orientations preserved; H/G reductions keep ascending
order, one scratch tile, no doubled factor pack or dense A. Both scalar sums
use input-side D. Exact Fraction all-coefficient/square controls and nondyadic
bitwise comparison against two accepted calls PASS. Focused3PASS2.271s/full856
PASS258.312s;619Pythoncompiled/moment/diffPASS. Costs additional. No material
kernel or combined saved-tile timing generated; native35827.97162920688s unchanged.
See research/TEMPERATURE_COMBINED_PROJECTION_CORE001.md for remaining cost,
rounding and ownership gates. Scientific goal incomplete.

## Combined saved-tile benchmark source gate

New benchmark/readback/owner preserve matched U storage and both independent
kernel normalizations. Full H/G comparisons plus independent36 coefficient and
4 square controls; exact fixtures and corruption/stale cases PASS. Focused
2benchmarkPASS2.536s/2ownerPASS0.012s,full860PASS256.983s,623Pythoncompiled,
moment/diffPASS. Parentpreflight19.104279125109315s/36421632B additional.
No new native run/cost/admission. Native35827.97162920688s/cap36500.
See research/TEMPERATURE_COMBINED_PROJECTION_OWNER.md. Goal incomplete.

## Combined comparison accepted; no owned job live

All15,637,612 H/G coefficients bitwise equal;36 independent coefficient and4
square controls PASS. Eight repeats each;1.0952821234626833x saved speedup
(8.699% less time), no whole-path claim. Guard32.01856058370322s/90,
individual535887872B/group563609600B537.5MiB, overlapping not additive.
Postverification39.3303052498959s/366804992B additional; accepted3494pins.
Native35859.99018979058s/cap36500,headroom640.0098102094198s. No full sweep admitted;
illustrative648.17sCPU is not a qualified forecast. See
research/TEMPERATURE_COMBINED_PROJECTION_RESULT001.md. Full norm/conditioned
root/physical response unqualified; goal incomplete. Brave/unrelated jobs untouched.

## Restricted saved cross-block screen source gate

Finite stored-small-system point formula retains I-WM residual; no exact-inverse
assumption, no clamping negative squares. Exact rank2 independent dense test,
parent/layout/cancellation/error cases PASS. Focused6PASS0.002s/full866PASS138.226s,
627Pythoncompiled/moment/diffPASS, all additional cost. Material screen not yet
run; no new native cost.35859.99018979058s/cap36500. Exact-source CI required.
See research/TEMPERATURE_RESTRICTED_CROSS_SCREEN001.md. Full bound/root/response
remain unqualified; goal incomplete.

## Restricted complete-orientation saved result

Source19cee47 CI46309812390 PASS866tests128.286s+moment. Point Frobenius
0.10630622026197152 on64 LEFT-input columns/all67940 RIGHT outputs;9 Gram
and3 original complete-column controls PASS. Does not reject full-Frobenius
route or establish any full norm. Includes stored-small-inverse residual;
formation/SVD/old C/physical errors not enclosed. No extrapolation.
Additional Pythonprocessing17.111676999833435s/179191808B;3496identities.
Native35859.99018979058s/cap36500 unchanged. No job/live watcher/new admission.
See research/TEMPERATURE_RESTRICTED_CROSS_RESULT001.md. Goal incomplete.

## Whole-path/resource review and conditional projected norm inequality

Original policy permits prospective value-based expansion; no cap changed.
All physical-response/4K/convergence/cold-start gates retained. Matched saved-U
singular ratios~1e14 make a full Gram inverse unsafe. Inspection0.004083249717950821s/
29523968B, two identities matched accepted manifest. New exact projected-output
bound uses same future H/G/raw, accounts for nonorthogonal basis through positive
Gram bounds and keeps omitted directions in full Frobenius remainder. No physics
approximation or extra kernel pass. Conditional input endpoints, no material
certificate. Focused4PASS0.001s/full870PASS167.433s,629Pythoncompile/moment/diffPASS.
Native35859.99018979058s/cap36500 unchanged; no job/admission. See
research/PROJECTED_ERROR_BOUND001.md and WHOLE_PATH_VALUE_REVIEW001.md.

## Direct original-factor Gram enclosure source gate

Direct saved-U dot recurrence, runtime nearest/gradual checks, exact max bounds,
explicit gamma2n+underflow radius and outward endpoints. Small native fixtures
all exact entries, corruption/stale inputs and JSON round-trip PASS; final3Gram
PASS0.343s/2ownerPASS0.005s/full875PASS156.726s,634Pythoncompile/moment/diffPASS.
Parentpreflight15.347714208066463s/39174144B,3499pins additional. No material
execution, kernel or Gram inverse. Native35859.99018979058s/cap36500 unchanged.
See research/ORIGINAL_U_GRAM_OWNER001.md. Exact-source CI/admission required.

## Original-U Gram admission001 stopped at final pressure check

The guard returned FAIL before Popen: host memory pressure was not normal.
Receipt exit=null, child peak=null/group0; no executable or readback exists.
Watcher terminal failed; no owned study/watcher remains. This is an environmental
launch rejection, not a numerical Gram failure. Whole guard 0.0036793751642107964s
charged: new native 35859.993869165744s; cap36500/headroom640.0061308342556s; historical
11357.646588s separate, combined47217.64045716575s. Quiet waiting and prior
staging/verification remain additional costs. No retry/admission or cap increase.
See research/original_u_gram001_failure.json and ORIGINAL_U_GRAM_FAILURE001.md.
All scientific gates remain open; goal incomplete. Continue low-memory source
analysis; Brave/Docker/unrelated jobs untouched.

## Projected Gram enclosure source verified

Added exact-endpoint S^T K S contraction with symmetric-interval intersection
and outward Gershgorin eigenvalue bounds. No full Gram inverse, material IO or
assumed SVD orthogonality. Nonpositive lower bounds reject inverse-based use;
omitted directions remain in the original full Frobenius remainder.
Independent exact transformed-factor/PSD2x2, uncertain-full/selected-subspace,
underflow/JSON and malformed-input controls: focused4PASS0.000s. Full
python3.13 research/macos_research_checks_v2.py PASS879tests164.960s (including
native build fixtures);636researchPythoncompiled, moment_refinement.py and
git diff --check PASS. No separate typecheck configured. Tests/preparation
additional; no new native study cost. Native35859.993869165744s/cap36500.
See research/PROJECTED_GRAM_ENCLOSURE001.md. No material certificate, accepted
root or response; actual Gram intervals still absent. Goal incomplete.

## Projected Gram exact-source CI passed

Sourcebda6abee3786a8ba168c6988a368bcceea47e14d public CI46313187849 PASS:
879tests134.410s plus moment replay. Local879tests164.960s and exact controls
recorded above. No native study launched or further admission; current
35859.993869165744s/cap36500 unchanged. All physical gates remain open.

## Original-factor Gram002 accepted

GuardPASS12.967500708065927s; peak individual150290432B/group82313216B
(overlapping measures, not summed). Independent persisted replay PASS:3516pins,
all3364intervals each side,18exact original-factor dot controls and all column
maxima. Largest radius upperLEFT3.34056114749561e-10/RIGHT3.0743502671547006e-10.
Binary64-nearest/gradual environment, exact build flags,arm64/noAccelerate and
JSON identities verified. Postrecheck32.47626662487164s/154861568B additional.
New native35872.96136987381s/cap36500/headroom627.0386301261897s; historical11357.646588s
separate, combined47230.60795787381s. Previous failed001 charged/preserved.
See research/ORIGINAL_U_GRAM_RESULT002.md and original_u_gram002_result.json.
Stored U exact only: physical-factor errors/fullnorm/root/current remain open.
No owned study/watcher. Goal incomplete; nextsmall projectedGram selection
uses saved scalar matrices only, not another native/kernel run.

## Actual stable projection subspaces established

Original-U intervals + matched saved SVD candidate transforms gave positive
Gershgorin bounds for widths1,2,4,8,16 on both sides. At16: LEFT
[0.9999997900336195,1.0000002099663825], RIGHT
[0.9999997652095893,1.0000002347904218]. No assumed SVD orthogonality/fullGram
inverse; exact stored transform and original-factor intervals. Full operator
unchanged: omitted directions remain in full Frobenius remainder. Processing
1.157012749928981s/34553856B additional, no kernels/native study. Native
35872.96136987381s/cap36500 unchanged. See research/PROJECTED_GRAM_SELECTION001.md
for exact recipe and projected_gram_selection001_result.json for all endpoints/
transforms/identities. Need enclosed Y/total/errors; no fullnorm/root/physical
response. No owned job or full-pass admission; goal incomplete.

## Projected covariance scalar inputs source verified

Traced H/G/raw ordinary accumulation has no formation enclosures. New
projected_covariance_bound combines qualified direct-dot roundoff with explicit
row-formation perturbation n*(m_i e_j+e_i m_j+e_i e_j), then exact endpoints/
Gershgorin spectral upper/PSD trace lower. Requires actual independently
justified maxima/errors; no default missing error or material certificate.
Small p-by-p summaries avoid needing full intervalY storage in future producer.
No producer/kernel/pass or measured memory-saving claim. See
research/PROJECTED_COVARIANCE_BOUND001.md. Focused5PASS0.004s; full
python3.13 research/macos_research_checks_v2.py PASS884tests150.627s including
native build fixtures;638Pythoncompiled, moment_refinement.py/diffPASS.
No separate typecheck configured. Tests/preparation additional. Native
35872.96136987381s/cap36500 unchanged. Nextactual producer and H/G/Y/raw
formation errors still required; full root/response goal incomplete.

## Projected covariance exact-source CI passed

Source47f549140b0aa4ad63977f09b61a377bbc718e49 CI46314617168 PASS884tests
102.917s plus moment replay. Local884PASS150.627s/focused5PASS0.004s and
638Pythoncompile/moment/diffPASS recorded above. No native study/admission;
35872.96136987381s/cap36500 unchanged. Need actual contraction/formation-error
producer, not just small-matrix arithmetic. Goal incomplete; no owned job.

## Streaming contraction maxima and endpoint source verified

New versioned cross_projection_summary records input-column A maxima and
orientation weighted-entry maxima inside existing normalization loops. Native
fixtures compare all H/G/raw int64 bits to frozen core and independently check
every extremum, unequal sides/tile tails/stale/nonfinite/shape cases. Focused
3PASS1.645s. Conditional dot/square-sum endpoints include mandatory factor
formation errors; posterior positive-square bound avoids n*maximum² magnitude
loss, with underflow/formation-corner controls3PASS0.001s. These are components,
not a complete producer/material certificate. Need driver/owner/readback and
actual normalization/old C/Y/input error accounting.
Final python3.13 research/macos_research_checks_v2.py PASS890tests167.921s,
native build fixtures included;641Pythoncompiled, moment_refinement.py/diffPASS.
No separate typecheck configured. See research/CONTRACTION_SUMMARY_ENCLOSURE001.md.
No study run/admission or cap change: native35872.96136987381s/cap36500.
Tests/preparation additional; physical response goal incomplete.

## Contraction summary exact-source CI passed

Source90c9619445171f31c76c02e474ae5c92395534b7 CI46315404622 PASS890tests
130.555s plus moment replay, including both compiled native cores and exact
summary controls. Local890PASS167.921s/641Pythoncompile/moment/diffPASS.
No native study run/admission;35872.96136987381s/cap36500 unchanged.
Need complete producer/formation-error accounting; actual physical goal open.

## Fresh native cross driver source verified

Connected matched2K state/stable derivative and ordered native build_tile to
summary core. No repeated baselines: releases unused Q/small and original U
after transpose. Fresh-only H/G/maxima/raw/CPU checkpoints, explicit partial
coverage, strict control/state/C shape/rounding checks; no resume/adoption.
Actual compiled synthetic full/partial/short-tail/state/rounding/stale tests
and explicit make plan4PASS7.114s. Final python3.13
research/macos_research_checks_v2.py PASS894tests156.414s, native builds included;
642Pythoncompiled, moment_refinement.py/diffPASS. No separate typecheck.
See research/NATIVE_CROSS_PROJECTION001.md. Real source build owner, admission,
pilot readback/formation errors and measured resource forecast still required.
No real SCTK build/runtime, material norm or memory-saving claim. Native study
35872.96136987381s/cap36500 unchanged; tests/preparation additional. Goal incomplete.

## Native cross driver exact-source CI passed

Source3cddcc3d64813a407d28471712d6a82c57a83a5e CI46316463661 PASS894tests
170.205s plus moment replay, including real compiled synthetic driver and
make-plan controls. Local894PASS156.414s/642Pythoncompile/moment/diffPASS.
No real source build/material pilot/admission; native35872.96136987381s/cap36500
unchanged. Build owner/readback/error accounting and scientific response open.

## Cross source build owner verified locally

Versioned temperature_cross_projection_build pins one19-object cross closure,
exact compile/link/reference archives, strict rounding flags and cache902;
rejects stale objects/changed pins/console/cache/limits before result acceptance.
Historical P/defect owners unchanged. Focused6PASS0.092s; final
python3.13 research/macos_research_checks_v2.py PASS900tests155.916s including
native builds;644Pythoncompiled, moment_refinement.py/diffPASS. No separate
typecheck configured. See research/CROSS_PROJECTION_BUILD_OWNER001.md.
No real cross build/study/admission yet. Native35872.96136987381s/cap36500
unchanged; tests/prep additional. ExactsourceCI then prospective one60s build
admission required. Full response goal remains incomplete.

## Real native cross source build accepted

Source7d336f65 CI46317271954 PASS900tests160.573s+moment. Fresh build guard
PASS12.417403583880514s/133185536B individual/93683712B group,19custom objects
and902cache controls. Independent persisted3227pins/plan/console/output/parent/
receipt checks PASS; actual executablearm64/noAccelerate. Postrecheck
8.937303083017468s/35078144B additional. No extra native cache replay.
See research/CROSS_PROJECTION_BUILD_RESULT001.md and build001manifest/result.
New native35885.37877345769s/cap36500/headroom614.6212265423092s; historical11357.646588s
separate, combined47243.025361457694s. No owned study/watcher or pilot/full-pass
admission. Real source-build prerequisite closed; material runtime,formation
enclosures/fullnorm/root/physical response remain open. Goal incomplete.

## Native cross pilot owner/readback source verified

Joins accepted cross build, combined64-row H/G reference and original2K startup
with exact inverse/U/C/state/kernel identities; new fingerprint/strict fresh
controls/one60s native receipt. Readback compares every H/G bit and both kernel
tiles; independently reconstructs all maxima/raw weighted squares with one
column streaming, validates checkpoint/progress/context/CPU. Partial only, no
restart or norm adoption. Compiled readback2PASS2.845s/owner3PASS0.012s.
Real parentpreflight3545pins35.75373679213226s/41353216B additional; final
metadata checks rerun at later staging. Full python3.13
research/macos_research_checks_v2.py PASS905tests163.666s;648Pythoncompiled,
moment_refinement.py/diffPASS. No separate typecheck configured.
See research/NATIVE_CROSS_PILOT_OWNER001.md. No pilot/admission yet; sourceCI
required. Native35885.37877345769s/cap36500 unchanged. Goal incomplete.

## Native cross pilot001 admitted prospectively

One fresh matched2K run, first64 LEFT rows only, hard60s, quiet120continuous
normal-pressure seconds,3GiB group/workspace, single thread, scoped caffeinate.
Public manifest native_cross_pilot001_manifest.json binds3556pins, accepted
cross build/current C/executable and combined reference. Source22d8a1eab50e2fce149f1a5e155b268469e1c005;
CI46318802941 PASS905tests177.973s+moment. Local905PASS163.666s,648Pythoncompiled,
moment/diffPASS; no separate typecheck configured. Staging32.439301958773285s,
44302336B peak additional. Normal pressure1; no owned study guard at admission.

Before35885.37877345769s/cap36500; worst35945.37877345769s leaves554.6212265423092s.
Historical11357.646588s separate. Provisional pilot estimate<30s/<1.5GiB,
not measured savings; hard60s/3GiB controls prevail. Charge whole guard on
failure, preserve attempt, no retry/resume/cap increase/full pass.

Acceptance: terminalPASS/exact source/input/receipt/coverage; all7818806 H and
7818806 G coefficients bitwise reference equality, both saved kernel controls,
all134807 input maxima and both weighted maxima independently reconstructed,
raw-bit/independent fsum/progress CPU checks. Saved-data readback is additional
cost and streams one kernel column, avoiding full Python tile/factor loads.
Only partial H/G; no full norm, outward formation errors, conditioned root or
physical response accepted. Goal incomplete. Whole-path value/budget review
required before any complete run. Brave/Docker/OrbStack/unrelated jobs untouched.

## Native cross pilot001 quiet watcher owned

Admission5d8ee57 public before launch. GuardPID89148/scoped caffeinate89465
verified live, launcher70554. Same fresh native-cross-pilot-001, one60s run
after120continuousnormal seconds/3GiB. Follow same handle, no duplicate/retry.
Nativebefore35885.37877345769s until terminal receipt. Goal incomplete.

## Native cross pilot001 accepted; low-memory readback measured

Sole fresh matched2K64LEFT-row guard PASS32.38228870788589s/hard60.
Individualpeak1169997824B (1.090GiB), sampledgroup897908736B (0.836GiB),
not additive. No peak reduction versus an equivalent baseline established.
Provisional<30s estimate was exceeded; hard60s limit respected. Both kernel
control tiles and every7818806 H +7818806 G coefficient bitwise match their
accepted references. All134807 input maxima and2weighted maxima independently
reconstructed; raw fsum control maxerror/bound0.013807460183550753. CPU kernel
0.512284s/contraction0.255318s for64rows. Opposite orientation incomplete.

Independent persisted acceptance3570pins PASS. Streamed readback35.682301375083625s,
69189632B (~65.98MiB) processpeak additional; staging32.439301958773285s/44302336B
additional; quiet120seconds/source checks/tests/publication also additional.
Small Python memory footprint measured, no claim of end-to-end savings or energy.
Public native_cross_pilot001_manifest/result.json and NATIVE_CROSS_PILOT_RESULT001.md.
Source22d8a1e/CI46318802941 PASS905tests177.973s+moment; local905PASS163.666s,
648Pythoncompiled/moment/diffPASS. No separate typecheck configured.

Native35885.37877345769 ->35917.76106216558s/cap36500; headroom582.2389378344225s.
Historical11357.646588s separate; combined47275.40765016558s. Terminal watcher
completed; no owned study process remains. Brave/Docker/OrbStack untouched.
No full norm, outward formation bound, conditioned root or response accepted.
Goal incomplete. No retry/resume/full run/cap increase admitted.

## Corrected cross interval algebra qualified locally

New corrected_cross_enclosure.py traces L=W(H+C)+(I-W M)C using mandatory
input intervals and exact rational small-matrix endpoint operations. Feeds
outward L to existing signed Frobenius oracle; includes imperfect W residual,
no missing-error defaults or negative-square clamping. Full same-side residual
blocks still require separate bounds. Dense exact rectangular control and2187
uncertainty combinations/invalid-stale inputs:4PASS0.017s. Full python3.13
research/macos_research_checks_v2.py PASS909tests154.467s including native build
fixtures;650Pythonfiles compiled(doraise=True), moment_refinement.py and
git diff --check PASS. No separate typecheck configured. SourceCI pending.
See research/CORRECTED_CROSS_ENCLOSURE001.md. No material norm certified.
Native35917.76106216558s/cap36500 unchanged; tests/preparation additional.
No owned study/watcher, no new admission/cap change. Goal incomplete.
Next actual saved-input H/G/raw and CD/A/M formation enclosures; cannot pass
point values as error-free intervals or extrapolate64columns to full space.

## Actual stored G contraction rounding intervals computed

All3712 RIGHT-output/first64LEFT-input rank58 G entries enclosed using accepted
full-RIGHT U maxima and native pilot A column maxima; largest radius upper
1.5405869294546778e-10. Exact storedbinary64 U/native-rounded A target only;
mathematical kernel/normalization formation errors remain open. 3592pins checked.
Saveddata15.085903292056173s/34439168B (~32.84MiB), no new native kernels.
See research/STORED_G_CONTRACTION_ENCLOSURE001.md recipe and resultJSON.
No full norm/root/physical response certified, no cap change. Goal incomplete.

## Thermal weight interval source qualified locally

New thermal_weight_enclosure gives outward w and-w/(1+Z) for exact stored
xi/dk/beta/Z, without assuming native libm tanh correctly rounded. Explicit
50-digit Decimal exp endpoint/adjacent-value bounds, exact rational arithmetic,
analytic tiny-argument/large-tail branches. Actual A uses input weight/outputZ;
no kernel or derivative uncertainty silently removed.4focusedPASS0.001s;full
python3.13 research/macos_research_checks_v2.py PASS913tests185.281s including
native build fixtures;652Pythonfiles compiled(doraise=True),moment_refinement.py
and git diff --check PASS. No separate typecheck configured.
See research/THERMAL_WEIGHT_ENCLOSURE001.md. No material application yet;sourceCI
pending. Native35917.76106216558s/cap36500 unchanged;tests/prep additional.
Goal incomplete; no study/admission/cap change.
Previous corrected-cross source8912b7b CI46320365472 PASS909tests160.510s+moment.

## Actual all-state thermal interval scan completed

All134807 matched2K stored-input thermal weights enclosed; maximum absolute
width6.938893903907228e-18, relativewidth2.2202556226126356e-16. Widths are not
native errors. Native weights not emitted/compared; kernel/D/CD errors remain
open.3570accepted pins rechecked. Additional14.097497584298253s/37830656B; no
new native kernels. See research/THERMAL_WEIGHT_INPUT_RESULT001.md recipe and
thermal_weight_input001_result.json/hash of local2156912B interval output.
Source08d0b0c,913localPASS185.281s/652compile/moment/diffPASS;CI46321017772 pending.
Native35917.76106216558s/cap36500 unchanged. No owned study/watcher/admission.
Goal incomplete; next native-weight comparison or bounded-weight input path,
then A normalization/kernel and D/CD/H/raw/M formation/complete-bound accounting.

## Native v2 weight capture/readback qualified locally

Traced gap: v1 computes and discards actual weights, so mathematical intervals
cannot measure native errors from reconstructed Python tanh. Versioned native
driver/make emit actual weights once before kernels, fresh-only/v2protocol,
~1.03MiB output/no new array or sweep. Historical sources/artifacts untouched.
Paired compiled baseline/v2 all H/G/maxima/kernel/raw bits equal;7native tests
PASS20.928s incl stale weights/v1 protocol/rounding/state/tails. Readback3PASS
0.003s bounds every native-to-interval discrepancy including outside points;
invalid payloads reject, zero lower prevents global relative claim.
Final python3.13 research/macos_research_checks_v2.py PASS923tests178.603s incl
native builds;655Pythonfiles compiled(doraise=True),moment_refinement.py and
git diff --check PASS. No separate typecheck configured. SourceCI pending.
See research/NATIVE_WEIGHT_CAPTURE001.md. No actual v2 material build/run or
native-error adoption. Next versioned build and material owners must bind actual
weights/source/state/order/beta/interval hashes/receipt and compare every entry
before A formation propagation. No old v1 owner reuse or silent cap increase.
Previous thermal source08d0b0c CI46321017772 PASS913tests123.806s+moment.
Native35917.76106216558s/cap36500 unchanged;tests/preparation additional.
No owned study/watcher, goal incomplete. Brave/Docker/OrbStack untouched.

## Weight-capturing v2 build owner locally qualified

Versioned temperature_cross_projection_build_v2 pins v2driver/Makefile and
explicitcross-v2 phase only; fresh19objects, reference archives/strict flags,
console=plan/cache902/input/source/output controls preserved.6focusedPASS0.095s.
Final python3.13 research/macos_research_checks_v2.py PASS929tests182.651s incl
native build fixtures;657Pythonfiles compiled(doraise=True),moment_refinement.py
and git diff --check PASS. No separate typecheck. SourceCI pending.
See research/CROSS_PROJECTION_BUILD_V2_OWNER001.md. No v2 source-stack build
or material adoption. SourceCI then prospective fresh60s build admission.
Native35917.76106216558s/cap36500 unchanged;tests/prep additional. Goal incomplete.
Previous driver830c527 CI46321680578 PASS923tests137.695s+moment.

## One fresh v2 weight-capturing source build admitted

Sourcef73aef4e93ecde38f490f334b977f54eb4082b19, CI46322093061 PASS929tests
138.938s+moment. Local929PASS182.651s,657Pythoncompiled/moment/diffPASS; no
separate typecheck configured. Fresh3184pin manifest cross_projection_build_v2_001
binds native-cross-build-v2-001, v2driver/Makefile/controller, matched2K inverse
and reference/compiler closure. Staging6.5426059160381556s/33325056B additional.

Admit ONE build hard60s, quiet120continuousnormal seconds,3GiB group/workspace,
one thread/scopedcaffeinate/existing disk-file-log limits. No owned guard now;
pressure1. Expected~12-20s/<256MiB based comparable accepted v1build12.4174s/
133185536B, not a guarantee. Before35917.76106216558s/cap36500; worst35977.76106216558s,
remaining522.2389378344233s. Charge entire guard even failure; preserve attempt,
no retry/resume/extension/cap increase. Historical11357.646588s separate.

Acceptance requires19fresh customobjects, exact source/object/link/console plan,
902cachebit controls, unchanged inputs/manifest, completed terminalPASS receipt,
arm64/reference libraries/noAccelerate and independent persisted replay. Public
QE/reference archives reused, not a new upstream build. No material run or
fullnorm/root/physical response admitted. Goal incomplete. Brave/Docker/OrbStack
and unrelated jobs untouched. A later material owner must bind native weights
and independent weight intervals before reporting their error.

## Sole native cross v2 build watcher owned

Publicb91ae38 admission preceded launch. Guard40749/scopedcaffeinate41061
verified live, launcher92789. Fresh native-cross-build-v2-001, one60s build,
quiet120normal/3GiB, pressure1 waitingtimer0. Follow same handle, no duplicate/
retry/resume/extension. Nativebefore35917.76106216558s/cap36500 until receipt.
No material run/adoption; goal incomplete.

## Fresh weight-capturing native source build accepted

Sole v2 build guard PASS14.373353249859065s/hard60; individualpeak131792896B
(~125.69MiB), sampledgroup81526784B (~77.75MiB), overlapping/not additive.
19freshcustomobjects, exact prospective/actual/console source/link plan and
902bitwise cache controls. Reused pinned public QE/refarchives, not fresh
upstream build. Executablearm64/libgfortran/libquadmath/libSystem, noAccelerate.
Independent persisted3227pins/parent/manifest/receipt/output checks PASS.
Postrecheck10.095628791023046s/32260096B additional; staging6.5426059160381556s/
33325056B additional;quiet120/source checks/tests/publication additional.
No extra native cache replay outside guard.

Public cross_projection_build_v2_001_manifest/result.json and
CROSS_PROJECTION_BUILD_V2_RESULT001.md. Sourcef73aef4/CI46322093061 PASS929tests
138.938s+moment; local929PASS182.651s/657compile/moment/diffPASS; no separate
typecheck configured. Native35917.76106216558 ->35932.134415415436s/cap36500;
headroom567.8655845845642s. Historical11357.646588s separate;combined47289.78100341544s.
Guard40749/caffeinate41061 terminal/gone, no owned study/watcher. Brave/Docker/
OrbStack/unrelated jobs untouched. No material weight error/full norm/root/
physical response accepted. Goal incomplete; no material admission/cap change.

Next versioned material owner/readback must bind this accepted v2build and
newprotocol, exact2K state/order/beta, accepted thermal interval output/source
and original H/G/kernel controls. Compare every native weight to mathematical
intervals; propagate actual error bounds through inputw/outputZ normalization.
Only then reassess complete-stream formation/error bounds and measured-value
budget. No automatic full pass or spending remaining headroom.

## V2 native weight material ownership/readback locally qualified

Versioned owner binds acceptedv2 build, exact matched2K C/U/state/startup and
combined H/G/kernel controls. Recomputes ALL thermal reference intervals from
exact state/beta/current evaluator and rejects changed source or wrong payload
even with updated hash. New v2 controls/fingerprint bind reference payload.
Reader uses actual native weights, checks all weight-error endpoints and
reconstructs every maxima/raw control; releases unused state storage.
Focusedowner4PASS0.014s/compiledreadback3PASS3.647s. Final python3.13
research/macos_research_checks_v2.py PASS936tests170.543s including native builds;
661Pythonfilescompiled(doraise=True),moment_refinement.py/diffPASS; no separate
typecheck. SourceCI pending. See research/NATIVE_CROSS_PILOT_V2_OWNER001.md.
No actual v2 material run/admission/native-weight error accepted. ExactsourceCI
then fresh prospectivemanifest and one60s64LEFT-row comparison.
Native35932.134415415436s/cap36500 unchanged;tests/preparation additional.
Goal incomplete; kernel/D/CD/fullnorm/root/current/4K/grid/reference/coldstart open.

## One v2 native-weight material pilot admitted prospectively

Sourceab40e32188bb47536b8969e1c0de43c0ff1f24f0/CI46323282267 PASS936tests
199.449s+moment; local936PASS170.543s/661Pythoncompile/moment/diffPASS. No
separate typecheck configured. Fresh3560-pin native_cross_pilot_v2_001 manifest
binds accepted freshv2build, same2K inverse/state/U/C/kernel/H/G ancestors and
independent thermal interval reference with ALL134807 endpoints replayed.
Staging36.045247457921505s/60047360B additional. Pressure1, no owned guard yet.

Admit ONE first64LEFT-row run, hard60s, quiet120continuousnormal seconds,3GiB
group/workspace, one thread/scopedcaffeinate/existing disk/file/log limits.
Forecast~32-40s/<1.5GiB based acceptedv1pilot32.3823s/1.09GiB; hard limits
prevail, no guaranteed savings. Before35932.134415415436s/cap36500; worst
35992.134415415436s leaves507.8655845845642s. Charge entire guard on failure,
preserve attempt/no retry/resume/extension/cap change/full pass. Historical
11357.646588s remains separate. Brave/Docker/OrbStack/unrelated jobs untouched.

Require exact terminalPASS command/cwd/receipt/coverage/source/input identities,
all7818806H +7818806G reference bits, both kernel controls, every134807maxima
and bothweightedmax/rawfsum/progressCPU controls. Compare ALL134807ACTUAL
nativeweights to independently replayed mathematical intervals; report every
outside-reference count and valid absolute/relative error bounds. Prospective
weight arithmetic allowance maxrelative<=1e-12, separate from overall1%response.
A valid larger error is retained as an observed failure of this allowance, not
forced into a certificate. No relative claim if reference lower zero. Native
weights/error outcomes are not yet known. Streamed readback/replay cost extra.

Only64LEFTrows, oppositeorientation incomplete. No full norm/nonlinear root/
physical response accepted, and kernel/D/C/M/input/model/grid uncertainty not
covered by native weight agreement. Goal incomplete. Next propagate qualified
weight and native arithmetic through INPUTw_j/OUTPUTZ_i normalization, account
for other formation errors, then whole-path value/budget review before full work.

## Sole v2 material weight watcher owned

Publica748c34 admission preceded launch. Guard82330/scopedcaffeinate82656
verified live, launcher4817, quiet120normal/3GiB, pressure1/timer0. Fresh
native-cross-pilot-v2-001, one60s64LEFT-row run. Follow same handle only; no
duplicate/retry/resume/extension. Nativebefore35932.134415415436s until terminal
receipt. Goal incomplete; no material/native-weight result accepted yet.

## Actual native weight comparison accepted

Sole v2 pilot guard PASS33.830442583188415s/hard60; individualpeak1170046976B
(~1.090GiB), sampledgroup1152630784B (~1.073GiB), overlapping/not additive.
All134807 actual nativeweights compared to independently replayed reference
intervals. Maximum absolute error upper6.938893903907228e-18, relativeupper
4.428254511642619e-16; all reference lower endpoints positive.3448nativepoints
outside narrow reference intervals, explicitly counted and covered, not exact
agreement. Registered<=1e-12 weight arithmetic allowance MET. This is weight
formation only, not kernel/derivative/physical-input uncertainty or totalresponse.

Both kernel controls and EVERY7818806H +7818806G coefficient bits match accepted
reference. All134807maxima/2weightedmaxima independently replayed with ACTUAL
weights; rawfsum maxerror/bound0.013807460183550753. KernelCPU0.529778s,
contractionCPU0.272655s for64LEFTrows; opposite orientation incomplete.
Independent persisted acceptance3575pins PASS. Postguard analysis/recheck
39.471136999782175s/72974336B (~69.59MiB) additional; staging36.045247457921505s/
60047360B additional. Final generic acceptance/hash publication not separately
timed; quiet120/tests/source checks/publication additional. No claim of whole
result cost fully measured or energy/runtime/memory savings.

Public native_cross_pilot_v2_001_manifest/result.json and
NATIVE_CROSS_PILOT_V2_RESULT001.md. Sourceab40e32/CI46323282267 PASS936tests
199.449s+moment; local936PASS170.543s/661compile/moment/diffPASS; no separate
typecheck. Native35932.134415415436 ->35965.964857998624s/cap36500; headroom
534.0351420013758s. Historical11357.646588s separate; combined47323.61144599863s.
Guard82330/caffeinate82656 terminalgone; no owned study/watcher. Brave/Docker/
OrbStack/unrelated jobs untouched. No fullnorm/root/physical response accepted;
goal incomplete. No retry/cap increase/fullpass admitted.

Next propagate actual weight error through INPUTw_j/OUTPUTZ_i normalization
with multiplication/division/denominator rounding, keeping frozen stored-kernel
and kernel-formation errors explicit. Then CD/H/raw/M/Y and complete-coverage
bounds/whole-path value review. Theoretical<=1%response/4K/current/reference/
public cold start remain separate open gates. Do not spend remaining budget
on an automatically launched full sweep.


### Normalization error transported through accepted pilot coverage

Published source445e169: mandatory stored-kernel A normalization error bound,
including actual thermal-weight error, multiply/divide/denominator rounding and
underflow. Four independent regression tests; full940tests PASS178.251s,
663compile/moment/diffPASS. No separate typecheck. Source CI46324981422 pending
at analysis time. No native launch.

Saved-data result NORMALIZED_G_RAW_RESULT001.md / normalized_g_raw001_result.json:
all3712G entries for RIGHT-output/first64LEFT-input enclosed for exact thermal
normalization of frozen stored kernels, storedU/Z/D exact. Partial raw square
intervals LEFT-output/RIGHT-input[.03051212441373795,.03051212447412734] and
RIGHT-output/first64LEFT-input[.01917512211800265,.019175122156336617], each4348160
visited pairs. All3597input identities checked. Kernel/true derivative errors,
fullnorm/root/physicalresponse NOT certified. No extrapolation to omitted rows.
11.384153707884252s/41304064B (~39.39MiB) analysis; serialization/publication and
checks additional. Zero new native calls; total35965.964857998624s/cap36500,
headroom534.0351420013758s unchanged. No owned study/watcher or unrelated changes.
Goal incomplete. Next CD/H/M/Y, kernel/derivative error, fullcoverage value review
and physical-current/4K/grids/reference/public-cold-start gates. No automatic
full sweep or budget increase.

Post-publication verification: source CI46324981422 and result CI46325064220
both completed SUCCESS (offline regression suite/native fixtures and committed
moment refinement). Verified remote runs; local worktree clean before recording.


### H normalization/rounded-CD transport checkpoint

Actual normalized_h001_result.json / NORMALIZED_H_RESULT001.md enclose3712H
entries over67940RIGHT outputs and first64LEFT inputs. Trace: stored C*storedD
rounded once, then ordered CD*A sums. Streamed accepted C columns, actual CD
row maxima, conservative multiplication radius plus mandatory normalization
formation error. All3597parent identities before/after;9selected multiplication
controls agree with independent exact rational rounding. Max CD formation
upper4.9297980681721997e-17; diagnostic max H width3.950019800830207e-09.
Kernel/true derivative/input errors and fullnorm/root/response NOT certified.
13.076302874833345s/40960000B (~39.06MiB), serialization/publication/checks extra;
zero native calls. Total35965.964857998624s/cap36500 unchanged. No new study,
watcher, cap increase or unrelated process changes. Existing source CI green;
no library source changes. Actual3712interval/3597pin/9control checks PASS.
Next M/L/Y and derivative/kernel error plus completecoverage value review;
physical-current/4K/grid/reference/publiccoldstart gates remain open.


### Conditional stored small-system / visited corrected cross bounds

CORRECTED_CROSS_PARTIAL_RESULT001.md, stored_m_right001_result.json and
corrected_cross_partial001_result.json published. RIGHT M all3364intervals,
maxerror3.941069360075715e-09; exact storedW residual infinity upper
2.2474903388163394e-07<1. Recorded refBLAS NN source/build traced; historical
runtime rounding mode NOT observed, so native arithmetic premises conditional.
StoredD all134807values exactly match current pilot; same C/U/counts/rank.
No true derivative/kernel/input uncertainty enclosure.
Corrected RIGHT-output/first64LEFT-input square interval
[.011300981771512742,.011301043161263034], Frobenius upper.10630636463195905;
imperfect I-WM included. Only4348160pairs; NOT fullnorm/root/physical response.
3597/3600input identities checked;9CD exact controls/8addition corners/3364M
interval-order/3712L shapes/prior point inclusion/exactsqrt checks PASS.
15.713890499901026s/46972928B and20.93686579214409s/51544064B analysis,
serialization/publication/checks additional. No native calls; total/cap/headroom
35965.964857998624/36500/534.0351420013758s unchanged. H result CI46325536507
SUCCESS; library source unchanged. No new study/watcher or unrelated actions.
Next projected remainder/completecoverage value review and derivative/kernel,
current-functional/4K/grids/reference/coldstart. Goal remains incomplete.


### Temperature-bound compact response source ready for CI

Read-only old-reader layout preflight: all134807active2K xi/dk exactly match
fresh-gap-init-001 native assignment; hashes/counts in
compact_response_layout_preflight001.json. No interpolation necessary; not full
parent recertification or accepted response. New compact_response_inputs.py
validates compact metadata/beta/lineage/shape/finite payload, exact native xi/dk,
and pads only inactive cells. anisotropic_moment_analysis_v3.py versions v2,
changing only candidate/context read to temperature-bound compact state. Old
sources/accepted manifests unchanged. Same cache controls, orbit/support and
single-state/thermal contractions; no physical or equilibrium certification.

COMPACT_RESPONSE_REPLAY001.md records root cause/scope/next admission. Focused4
input tests PASS0.006s plus actual file/cache fixture1PASS0.004s; full945tests
PASS169.567s using macos_research_checks_v2.py; all667Python compile/moment/diff
PASS. No separate typecheck. Source CI pending publication; do not launch before
exact-source green gate. Next separately prospective60s/3GiB/120normal replay
must recertify accepted2K residual/state and cache closures, pinnewsource/meta/
payload, freshroot/scopedcaffeinate, exactcommand/terminalacceptance. No material
response/native study/watcher launched. Native35965.964857998624s/cap36500,
headroom534.0351420013758s unchanged; preparation/tests/publication additional.
Brave/Docker/unrelated jobs unchanged. Goal remains incomplete.


### Admitted fixed-support2K response replay001 (not launched yet)

COMPACT_RESPONSE_2K_ADMISSION001.md and compact_response_2k001_manifest.json:
source93ff59a/CI46326431439 SUCCESS;3670pins, full2K residual/candidate/oracle
recertification plus539228gap/xi/dk/Z exact state comparisons. Cache runtime
hashes/receipt unchanged. Derived-series mismatch traced to rank38 extension
6f96589; originalbb3cf52 Git bytes match recordedhash, archived freshroot;
no runtime input bypass or historical rewrite. Successful secondpreflight
13.626842957921326s/86786048B; failedfirst/staging/checks/publication additional.
Freshraw/compact-response-2k-001,60s/3GiB/120normal/scopedcaffeinate, forecast
<20s/<256MiB; exact pinned v3 reader command. No native kernels planned; whole
replay guard conservatively charged. Native35965.964857998624s/cap36500,
headroom534.0351420013758s; no increase/retry. Await guarded launch and terminal
acceptance. No accepted response/conditioned equilibrium/physical length.

Replay001 watcher verified live: guard55949 and scopedcaffeinate55950,
launcher session87584. phase waiting/pressure1/normal0 at initial observation.
Public admission45deaf3 preceded launch. No response outcome yet.


### Actual fixed-support2K response replay001 accepted as diagnostic

COMPACT_RESPONSE_2K_RESULT001.md / compact_response_2k001_result.json public:
raw-second+native single-state branch[.008147144891834011,.008145565267962675]
codeunits; signed gridspread/mean.00019390560021550945 (0.01939056%). Not a
continuum bound. Averaging fractions[2.457796200790529e-10,2.1408850611864152e-10],
computed-coefficient/64eps model, not formal total-response interval. Negative
mean-velocity closure~-9.37e-8 differs qualitatively from second moments;
retain proper second moments. No physical penetration depth or normalized curve.

GuardPASS.9128098329529166s/169951232B (~162.08MiB) individual; sampledgroup
2555904B misses childpeak, notsimultaneousmaximum. Forecast<20s/<256MiB met.
No kernels; whole guard charged35965.964857998624 ->35966.87766783158s/cap36500,
remaining533.122332168422s. Historical11357.646588s separate; combined47324.52425583158s.
Postvalidation3.3434329996816814s/31326208B additional; secondpreflight13.62684s/
86786048B additional. Failedfirst/staging/tests/quiet/serialization/publication
additional notfullytimed. No totalcost/energy/speedup/memorysaving claim.

All3670pins/manifest/command/source/receipt/watch/JSON/finite/count/beta/
outputhash/control checks PASS; constantmaxerror3.5214886562329184e-16.
Source93ff59a/CI46326431439 SUCCESS;945localtests/667compile/moment/diffPASS.
Admission45deaf3 preceded launch, ownership1a3c1bb public duringwait. Launcher87584
terminal0; guard55949/caffeinate55950 gone; no owned study/watcher. Unrelated
processes untouched. Conditioned equilibrium/derivative/kernel/currentfunctional/
4K/grids/isotropicreference/coldstart remainopen. Goal incomplete. Next
observable-error transport and4K/grid value review; no new allocation admitted.


### Actual signed-moment global gap transport001

Published sourcea19a3d9: exact rational/outward global L for actual signed second
moments, preserving separate single-state branch and VQ² normalization. Old
mean-velocity-based helper is not substituted. Focused3PASS0.022s/240independent
Decimal perturbations; full948PASS170.255s/669compile/moment/diffPASS. Source
CI46327681445 pending at analysis; priorresponse CI46327222216 SUCCESS.

MOMENT_GAP_MATERIAL_RESULT001.md / moment_gap_material001_result.json: all3670
replay pins and54579/55652resolved+12288/12288single states checked. Exact
summary L upper[37349883.62937227,38856697.9534462]; sufficient gap∞ radii for
1%ofOBSERVED response[2.181303956038842e-12,2.096309181423957e-12]Ry; quarter%
[5.453259890097105e-13,5.240772953559892e-13]. Roundeddown sufficient radii,
not necessary accuracy, not actual gap/error/response certificate or tolerance
allocation. Global bound loses energy suppression; do not spend solver kernels
chasing it. Next rigorously energy-dependent sensitivity before newallocation.
8.838888291735202s/116490240B savedanalysis; serialization/checks/publication
additional; zero nativecalls, total35966.87766783158s/cap36500 unchanged.
No study/watcher or unrelated changes. All scientific/physical gates stayopen.


### Energy-aware finite-gap sensitivity: actual4.7-order bound improvement

Sourcec1c5899/ENERGY_MOMENT_GAP_TRANSPORT001.md retains native xi and proves
uniform-in-gap thermal/curvature bounds, rationalfloor/min/outward endpoints,
positive tails, signed moments and separate native single-state branch. No
state omission/localgap assumption. FourfocusedPASS0.022s/240independentDecimal
perturbations; full952PASS169.758s/671compile/moment/diffPASS. SourceCI46328245820
pending at analysis. Priorglobal source/result CI46327681445/46327794230 SUCCESS.

ENERGY_GAP_MATERIAL_RESULT001.md / energy_gap_material001_result.json: Lupper
[703.0538105328429,702.9913044044857], downfrom[37349883.62937227,38856697.9534462],
ratios53125.21327644164/55273.36925790609. Sufficient gap∞ radii1%ofOBSERVED
response[1.1588223788530935e-07,1.158700714635852e-07]Ry; quarter%
[2.8970559471327338e-08,2.89675178658963e-08]. Exactdownwardradius checks PASS.
These are sufficient, not necessary or actualgap/error certificates; illustrative
fractions do not adopt whole-responsebudgets.4.7orders BOUND tightening, not
measured compute saving/speedup or physical improvement. All3670pins and same
resolved/single support checked.10.47977504087612s/118882304B analysis; serialization/
checks/publication extra; zero kernels/native ledgerunchanged35966.87766783158s/
36500. No owned study/watcher or unrelated changes. Next quantify complete
conditioning/nonlinear error transport value against~2.90e-8Ry target before
admission; no automatic fullsweep/capincrease. Otherphysical/4K/grid/reference/
coldstart gates open; actual scientific goal incomplete.


### Conditioning target/value review001: no new native allocation

CONDITIONING_TARGET_REVIEW001.md / conditioning_target001_result.json:
134807stored corrected-BR entries norm2 interval[1.1907421022376034e-09,
1.1907421022376036e-09]Ry, target r=2.89675178658963e-08Ry. This is the exact
STORED-vector norm, NOT eta for the true preconditioned residual; its formation
errors remainopen. All3423resolventpins checked and target/state/count/D matched.
Planning q0 zero-K ceiling.9588938856359703; hypotheticalq0=.9,K=3e6 haspositive
selfmap/contraction margins; q0=.99,K0 failsradius. No actualeta/q0/K certificate.

Beforefullpass: qualify completecross/same-side/inverse/trueD/kernel AND oldP/C
formation closure (or freshcontrolledprojection), no U=AQ/exactinverse shortcuts.
Nonlinear K can use||BnewA diagell||F with separately provedphi''bound; existing
D-weighted raw squares do notdirectlymeasureit. Priceconservativefactors/maxima
first; ifloose collectell-weighted raw summaries in SAMEtilepass, not a second
kernel sweep. CorrectBnewA lowrankalgebra/provenance required. Nextproducer must
coverbothq0andK before source/CI/pilot/fulladmission; fullcoveragealoneinsufficient.
No capincrease/fullrun admitted; old~802sCPUproxy isnotfullwallforecast and
exceeds533.122sheadroom. Native35966.87766783158s/cap36500unchanged. Analysis
7.1916108331643045s/32931840B plus contextcheck.018841125071048737s/44515328B;
serialization/publication extra. Energy source CI46328245820 SUCCESS. No code
changes; prior952tests/671compile/moment/diff sourcegate applies. Goalincomplete;
no ownedstudy/watcher or unrelatedprocess changes. Physical/4K/grids/reference/
coldstart gates remainopen.


### Uniform nonlinear occupation-curvature inputs001

Sourcebac01e3: normalizedphi second-derivative bound ell=min(beta/2,3/(2|xi|)),
beta/2 atxi0, proved forALLrealgaps via positive Matsubara mixture; exactrational/
outward, no numericaltranscendental dependency. ThreefocusedPASS0.020s including
240independent80digitDecimal derivative changes and extremebinary64/invalid
contexts; full955PASS169.885s/673compile/moment/diffPASS. CI46329709436 pending
at saved analysis; future native use requiresgreen. Priorconditioning review
CI46328973359 SUCCESS.

OCCUPATION_CURVATURE_INPUT_RESULT001.md / occupation_curvature_input001_result.json:
all134807active2Kellweights,3575inputpins before/after and payloadroundtripPASS.
Minima.37548350356733295/.3756069239360379, commonmax39471.878100508344;
vector2normuppers4919834.811026568/4999893.4326245375. Positive storedD everywhere;
maxell/storedD203989044.7983496/500857197.3658347 arediagnosticONLY, nottrueDerror
orK. Fresh1.03MiBlocalbinary notpubliccoldstart. Analysis8.452317791059613s/
57065472B (~54.42MiB);0nativekernels. Native35966.87766783158s/cap36500 unchanged;
533.1223321684229s headroom, historical11357.646588s separate. No ownedheavyjob/
watcher or Brave/Docker/OrbStack changes. NextpriceconservativeK withsaved
factors/maxima, qualifyoldCformation, thenifneededjointq0/ell pass withfresh
controls beforeadmission. No capincrease/fullrun/root/physical acceptance;
4K/grids/current/reference/coldstart remainopen; actualgoal incomplete.


### Columnwise nonlinear bound and joint corrected-column algebra001

Previous turn was progress: actual all-state occupation curvature weights and
proof published. SourceCI46329709436 and resultCI46329832679 now SUCCESS.
New COLUMN_CURVATURE_BOUND001.md: for fixedM=BnewA and completecolumn bounds
s_j>=||M[:,j]||2², K<=max_j ell_j*sqrt(s_j) by triangle/Cauchy-Schwarz. This
avoids the Frobenius simultaneous-column overestimate; exact1024identicalcolumn
fixture32foldtightening is NOT measuredNb/runtime/physicalimprovement. Separate
column_curvature_bound.py takesexactbinary64 upperendpoints, rationalmax/
outwardsquare/sqrt;3focusedPASS0.002s, full958PASS169.983s/675compile/moment/diff.
No production solver/frozen sources changed; materialcompletecoverage/formation/
truekernel errors remain callerrequirements. This supersedes the earlier
proposal to use a global ell-weighted Frobenius sum as the first K estimate.

JOINT_COLUMN_ALGEBRA001.md / joint_column_algebra001_result.json: traced
compact_defect_state.actions and block_resolvent.f90; defineexplicitstored
B0=I+U V,V=W0 Q^T D0;T_s=I+U_s W_s C_s D0_s;Bnew=T B0. Fresh P=V A and
H_s=C_s D0_s A_s give N_s=I+W_s C_s D0_s U_s,L_s=W_sH_s+N_sP;
(BnewA)_s=A_s+U_sL_s. Correcteddefect=(A_s D)+U_s[L_s D-W_sCembed_sD0-N_sV].
StoredD0 neednot equal mathematicalD. NO inverse orU=AQ assumption. Explicit
storedC can defineT withoutclaiming oldprojectionformationexact; freshP needed
toavoid thathistoricalformationshortcut. IndependentexactFractionunequal2/3
block/rank2 signedasymmetricfixture passed directBnewA/defect and10columnnorm
identities despiteD0!=D/arbitrarynoninverseW. Cost.0014784159138798714s/17629184B;
notmaterial/floating-errorqualification. Fullrecipepublic.

Next coherentimplementation: samekernelpass rawCOLUMNsquares/G/H/freshQ^TD0A,
withfirst64controls preserved; frozenW0 multiplication/errorclosure then
completecorrectedcolumnintervals. Sumdefectcolumnsforq0/projectedqualification,
maxellweightedBnewAcolumnsforK. Priceaddedcontractions on savedtile FIRST; do
notdoublekernelpass, reuseoldP asfreshP, oradmitfullrunwithoutcompleteerrors/
CI/cost/value decision. Native35966.87766783158s/cap36500 unchanged;533.122332s
headroom. No ownedstudy/watcher, capincrease, or unrelatedprocesschanges.
Physicalcurrent/eta/q0/K/4K/grid/reference/coldstart stillopen; goalincomplete.


### Joint projection core001 and actual saved-input preflight

Prior turn was progress: sharper nonlinear bound/joint exact algebra published;
cd005bd CI46330313895 now SUCCESS. Executiontrace: frozen summarynormalizes
bothorientations and collectsH/G/weightedraw, but lacksfreshQ^TD0A and rawCOLUMN
squares needed forjointq0/K. Newseparatecross_projection_joint.f90 adds qd/p/
column_square tosameordered4columntilepath; preservesoldH/G/rawbits/index,
streamingmaxima and allfrozenfiles. p=Q^TD0A, NOT W0*p; caller mustenclose
qdformation/W0multiplication and all A/kernelerrors. No nativeowner/fullrun
implemented/admitted. SourceJOINT_PROJECTION_CORE001.md documentsboundaries,
coverage andnextcostgate. Existingfirst64pilotonlypartialRIGHTinputoutputs.

3focusedPASS1.580s: independentorderednewcoefficients/squares on1/3,33/37,34/38,
35/39 signedunequaltile/tails; frozenbits includingnondyadic;17stale/negative/
nonfinite/missing/truncatedcontextsreject. Full961PASS172.380s/676compile/
moment/diffPASS. No public/persistedformat/productionchange. Addedp output
62550448B (~59.65MiB),qd inputsame unlessseparatelyprovedreuse,columns1078456B;
no equivalentjobmemoryreduction/fullfitclaim beforemeasurement.

joint_projection_input_preflight001.json: accepted3575pilotparentpins checked
before/after, samecompactQ/W0/U/state shapes/hash, actualnativeweights andboth
first32/next32kernelcontroltilesmatchacceptedoutputs. Savedbenchmarkinputs
present; no thermalrecompute/kernelwork needed.8.012382166925818s/31326208B
(~29.88MiB) read-onlyanalysis;serialization/publication/checks extra. Exactrecipe
publicdoc. No physical/normqualification fromavailabilityalone. Next build
versionedsavedtileowner/driver/readback withstrictIEEEarithmetic,actualweights,
matchedQD/independentp/columnscontrols; sourcegreenCI/prospectivebounded
admission beforetiming/chargingnativeguard. Thenpricejointfullpass, notdouble
kernelsweep. Native35966.87766783158s/cap36500 unchanged;533.122332sheadroom.
No ownedstudy/watcher,capincrease,unrelatedprocesschanges. Goalnotachieved;
eta/q0/K/current/4K/grids/reference/coldstart remainopen.


### Joint saved-benchmark source001 qualified locally; no material launch

Previous goal turn was progress: joint collector/pinned-input preflight public.
Coreecb0a9b CI46330810750 now SUCCESS. Traced frozen benchmark recomputesweights
andlacksmatchedQ/newoutputs; separate temperature_joint_projection.py owner,
cross_projection_joint_benchmark.f90 andreadback implementactual-emittedweights
contract. Acceptednativev2parent pins C/U/Q/state/weights/kernelcontrols; exact
freshstage/replay,64rows/8repeats,90s/120normal/3GiB limits. Drivernearest/gradual/
binary64checks; strictflags; CD0/QD0products; oldcollectorversusjoint withbitwise
H/G/raw/maxima and independent onefactorp/scalarcolumns controls outside timing.
Timers resetcorrespondingsummaries+collectonly; copies/checks/setup/output excluded,
wholereceipt additional. No thermalreconstructionfallback or newkernelcall.

Pythonreadback streamsfinite/bitchecks; selectedsignedH/G/pdotfsum controls,
ALL134807visited-outputcolumnsquares, bothweightedraws, unusedinputzeros and
protocol/timingchecks. Matchingnativecorruptionneveracceptedwithoutindependent
controls. Actualownerparentsread-onlypreflight3579pins PASS5.079361834097654s/
30752768B; no stagednativejob. Fullrecipe/source JOINT_PROJECTION_BENCHMARK001.md.
Focused8PASS3.364s (core3/newdriver-readback3/owner2); full966PASS172.937s/
680compile/moment/diffPASS, includingnativebuildfixtures. NewbenchmarksourceCI
mustbegreenbeforeprospectivepublicadmission/launch; priorcoregreeninsufficient.
No historicalsource/persistedformat changed; scoped newsource non-test<700lines.

Next: confirmexactnewsourcegreenCI,stagefreshroot/publishmanifest andmeasured-
valueadmission,120continuousnormal-pressurequietgate,ONE90sbounded savedtile
benchmark withscopedcaffeinate; independentterminalrecheck andchargewholeguard
includingbuild/failure. Do notextendfullrun/retry/capautomatically. Native
35966.87766783158s/cap36500unchanged;533.122332sheadroom,historical11357.646588s
separate. No ownedstudy/watcher or Brave/Docker/OrbStack/unrelatedchanges.
Benchmarknotyetmeasured; actualeta/q0/K/root/current/4K/grids/reference/coldstart
remainopen; fullscientificgoal incomplete.


### Joint projection001 prospectively admitted, fresh staged root

Exactsource32f1f58 CI46331665335 SUCCESS; publicmanifestjoint_projection001,
admissionJOINT_PROJECTION_ADMISSION001.md.3586pins; staging7.82064541708678s/
31178752B extra. ONEsaved64row/8repeat benchmark, actualweights/Q/U/C/state/
kernels,90s/3GiB/120normal/scopedcaffeinate. Wholeforecast75s/1.5GiB/512MiB,
notmeasurements. Native35966.87766783158s/cap36500 unchanged;90sreservationfits.
Goal:value/cost ofjointq0/Kcollector, notfullnorm/root/physics. No retry/fullpass/
capincrease. Atpublication rootstaged, noownedguard/watcher yet; launchingnext.
OrbStack/unrelatedcaffeinatedrunobservedactive,pressure1/disk49GiB; untouched.

Joint001 ownership: guard88411/scopedcaffeinate88722/launcher64053 confirmedlive,
watcherwaiting/pressure1/normal0s in freshroot. Admission49531eb publicbefore
launch. No native receipt yet; follow samehandle, preserve/charge any failure.


### Joint collector001 accepted; observed added cost50.34%, no new kernels

JOINT_PROJECTION_RESULT001.md / joint_projection001_result.json. Exactsource
32f1f58 CI46331665335 SUCCESS; admission49531eb/ownershipe21c3f8 publicbefore
native. GuardPASS25.593430999666452s/90, individual789069824B (~752.52MiB),
sampledgroup818577408B (~780.66MiB).8ordered64-row repeats frozenwall1.919622/
CPU1.911192 versus jointwall2.885953/CPU2.882144;ratio1.5033965020196682.
50.34%ADDEDcollectorcost forfreshQD0*A/columns, NOTspeedup/fullnativeforecast.
Timers excludechecks/copies/setup/writes, wholereceiptcharged. Matchingactual
weights; no kernel calls. No isolatedCPU/statisticalCI/equivalentmemoryimprovement.

3612acceptedpins; independentpersistedrecheckPASS.18signed H/G/pdotcontrols
each; all134807visited-outputcolumnsquares+bothweightedraws/unusedzeros,
frozenbits andindependentonefactorp/scalars. maxerror/tol H.0001139941,
G.0001805509,p.0001311157,columns.0003922389. JointH/G/amax SHAalsoexactmatch
ORIGINALnativev2pilot, notmerelytwonewvariants. Buildstrict/nearestgradual/
arm64/noAccelerate, manifest/root/command/receipts/watch/outputhasheschecked.
2K/rank58/allRIGHToutputs/first64LEFTinputs;oppositeorientationincomplete.
No truekernel/derivative/fullnorm/K/root/physicalacceptance.

Native35966.87766783158->35992.47109883124s/cap36500;507.5289011687564sleft;
historical11357.646588s separate. Staging7.82064541708678s/31178752B andpostcheck
14.760536167304963s/290832384B extra;serialization/finalacceptedreplay/publication/
quiet/source/model additional. Guard88411/caffeinate88722 gone; launcher64053
terminal0/watchcompleted. No ownedstudy/watcher or unrelatedchanges. Source
966PASS172.937s/680compile/moment/diff;resultdoc-onlydiffcheck. Nextsavedinterval
qualificationofcorrectedBnewA first64columns withfreshP/W0/Ns/Gram andactual
formationerrors, thencompleteproducer/cost/valuebeforeadmission. No fullsweep/
retry/capincrease. Actualphysical/current/reference/4K/grid/coldstartgoalopen.


### Actual fresh projection/raw-column enclosures001; saved data only

Previous turn progress: acceptedjointbenchmark9bd254e, nowCI46332485431SUCCESS.
FRESH_PROJECTION_ENCLOSURE001.md and joint_projection_enclosure001_result.json:
all3712rawQD0*A and64completeRIGHT-output column-square intervals. Includes
accepted actualthermalweightrelerr4.428254511642619e-16, A multiply/add/divide
normalization, roundedQD0factor errors and ascendingdot/square arithmetic.
3612joint/nativepins checked before/after;9exactroundedQD0controls andallcenter/
ordered/nonnegative-square endpointsPASS. Diagnosticmaxwidthrawp6.836925560199311e-10,
rawcolumn1.2321914322210858e-13, NOTstandaloneoutwardwidthcertificate. Analysis
12.034963625017554s/52477952B,0nativecalls. Frozenstoredkernels/Z/Q/D0 target;
truekernel/state/derivative errors outside this conditional bound.

fresh_projection_enclosure001_result.json: FRESHP=W0*(QD0*A), fixedexactstored
chosenW0 fromsamecompactcontext; no exactinverse/U=AQ assumption. ExactFraction
signedaffineboxextrema/outward endpoint;3712allendpoints/18explicitcorner
controls/3612pins/rawreport+sources beforeafterPASS. Diagnosticmaxwidth
2.8360639323099512e-09. Transport13.69751691678539s/31981568B,0nativecalls;
serialization/checks/publication/model extra. Sourcegitdiff32f1f58->WORKTREE
no Python/Fortran changes; green32f1f58/966tests/680compile/moment/diff sourcegate
applies. Newreports/recipes only; diffcheckforpublication.

Next encloseNs=I+Ws Cs D0_s Us, thenLs=WsHs+NsP andbothoutputblock corrected
column squares withraw/G/Gram. UsefreshP, notoldprojection/Cformationidentity;
missingRIGHT-inputLEFToutputs cannotextrapolate. HistoricalM runtime-nearest
wasnotobserved: do not silentlyupgrade its conditionalroundoffpremise; assess
savedfactor bound or freshstrict-arithmetic smallcontraction beforeusingNs in
an unconditionalcertificate. No materialK/q0/eta/root/physicalqualification yet.
Native35992.47109883124s/cap36500 unchanged;507.5289011687564sheadroom;
historical11357.646588s separate. No ownedstudy/watcher/capincrease/fullrun or
Brave/Docker/OrbStack/unrelatedchanges. Goal/current/reference/4K/grid/coldstart
remainopen.


### All-rounding archived-M / both block-N enclosures001

Previous turn progress: freshP/rawcolumn intervals published7a9b8b4, CI46332914580
SUCCESS. Rootpremisegap: archivedM runtime-nearest neverobserved. Newseparate
all_rounding_matrix_enclosure.py covers ANYstandardIEEE direction and FTZ/DAZ
partial sums usingeps2^-52/absolute3*leastNORMAL, withALLnormal C/D/U inputs,
normalCD/CDU products and finiteintermediate checks. Strictarchived noFMA/
ascendingreferenceDGEMM/sourceflags stillrequired. No retrospective nearestclaim.
TwofocusedPASS0.004s/48independentFractiondirected/flush/cancellation/diagonal
paths plusinvaliddomain/intermediate-overflow (evenzeroU) rejections; full
968PASS170.337s/682compile/moment/diff. Source1d77f0c publicbeforeactualanalysis;
newsourceCIpending atanalysis, mustgreenbeforefuture nativeuse.

ALL_ROUNDING_N_RESULT001.md / all_rounding_N001_result.json: ALL6728M and6728N
intervals,Ns=I+Ws(I-Ms) exactsignedFractiontransport, storedWs exactchosen
notexactinverse/U=AQ.3423acceptedresolventpins +archivedproducer/refBLAS/build/
flags beforeafter match. CompleteC/U/D0 minmaxscans passednormal/finitepremises
forbothsides; fulloldmatrixreplay3364eachonlyprovenance, notnewerrorproof.
N1uppersLEFT5.211362464374939/RIGHT5.183597963762999;
Ninf11.493823003827979/11.163093620915609;
N2uppers7.739410686500513/7.606904058989693 (correctearlierLEFTapproxcomment).
DiagnosticMmaxwidth2.303315262824901e-08/1.5764290185737995e-08,
Nwidth4.661312602571854e-08/3.909132084700673e-08, notseparateoutwardmetrics.
Analysis10.967769000213593s/33669120B (~32.11MiB),0nativecalls;serialization/
checks/publication/model extra. Native35992.47109883124s/cap36500 unchanged;
507.5289011687564sheadroom,historical11357.646588s separate. No ownedstudy/
watcher/unrelatedchanges/capincrease. Nextbothoutputblock correctedfirst64
columnbounds usingfreshP/H/G/raw/Gram+Ns. Missinginputcoverage/truekernel/D/
residual/K/q0/root/current/4K/grids/reference/coldstart remainopen; goalincomplete.

### Corrected pilot columns001 — complete output, restricted input

First64LEFT columns of chosen Bnew*A enclosed across both output blocks.
Restricted nonlinear bound1450.7479409779855, not global K. Saved analysis
22.427686166018248s/51740672B; earlier serialization-failed attempt extra,
not separately measured.3634mergedpins checked, no native calls/cap change.
Source/result prerequisite CI46333695257/46333913982PASS. Exact recipe and
limits: research/CORRECTED_COLUMN_RESULT001.md. Goal incomplete.

### Mathematical occupation derivative source001

Added pure outward derivative enclosure; stored D0 not assumed equal to D.
Positive analytic formula/independently checked rational sqrt/thermal intervals.
3focusedtestsPASS including60highprecisioncomparisons;971fulltestsPASS173.508s;
684compile/moment/diffPASS. No material adoption/new native calls/cap increase.
Details research/OCCUPATION_DERIVATIVE_ENCLOSURE001.md.

### All-state mathematical derivative input001

134807derivativeintervals; stored-D0 evaluation error upper5.551115123125783e-16
LEFT/6.661338147750939e-16RIGHT.3575pins/11Decimalcontrols/fullreadbackPASS.
21.589614083059132s/46317568B, no native calls. Earlier duplicate-pin failure
extra/not separately timed; failed raw001 preserved, accepted fresh raw002.
Source2cbec9c published before application; local971testsPASS,CIpending.
No full q0/K/root/physical acceptance. Exact recipe/result limits in
research/OCCUPATION_DERIVATIVE_INPUT_RESULT001.md.

### Corrected pilot defect001, mathematical D distinct from D0

Complete output for64LEFTinputs, restricted Frobenius upper0.10630665663911741.
Fresh V/P/N/H transport includes same-side subtraction, both Grams, D intervals.
3634pins/9focusedtests/64persisted exactboundchecksPASS; sourceCI46335211219PASS.
30.88622700003907s/70713344B,0nativecalls/capchange. Full q0/root/physical
response not established. Exact recipe/limits in
research/CORRECTED_DEFECT_COLUMN_RESULT001.md.

### Native joint producer v3 source

Traced old driver discarded Q/omitted p/column squares and saved kernels only
for64pilot. Versioned v3 reuses joint collector/retains first64controls on full
sweep/emits missing outputs, strict arithmetic and staleartifactchecks.
978fulltestsPASS(including7v3tests/nativefixtures/makeplan);685compile/moment/
diffPASS. Prior defectCI46335716391PASS. No material adoption/nativecalls/
capincrease; launcher/readback/costadmission remain next.

### Fresh joint build owner v3 source

Corrected executable-version gap with immutable v3buildowner selecting v3driver/
jointcollector/exact19sourcecompiles, strictflags/referencepins/902cachechecks.
6focusedtestsPASS0.135s;984fulltestsPASS192.454s;687compile/moment/diffPASS.
No actual native build/material work/capincrease. SourceCI/admission and fresh
guardedbuild/persisted recheck are next. research/NATIVE_JOINT_BUILD_V3.md.

### Version4 control-coverage root fix before native build

Readback needs complete selected RIGHTinput columns; v3saved only64LEFToutputs
for that orientation. Added3fullRIGHTkernelcontrols/bothplanes (+3.06MiB),
v4protocol/freshness/buildselection; historical sources unchanged. No v3/v4
build root/admission/guard exists.997testsPASS207.645s/690compile/moment/diffPASS;
extra failed test-only attempts explicitly recorded. v3buildCI46336736035PASS.
Public receipt audit254newattempts35992.47109883139s/headroom507.5289011686109s;
no native work/cap increase. Next exactv4CI, publicfreshbuildadmission/guard/
persistedrecheck. research/NATIVE_JOINT_PRODUCER_V4.md.

### Fresh v4build admission001 before launch

Exactsource8bb29f4/CI46337970638SUCCESS;3184pins. Freshroot native-cross-build-
v4-001, one60sguard/120quiet/3GiB,19freshcompile/902cache/ref libraries.
Preflight7.005286625120789s/31408128B extra. Native35992.47109883139s/cap36500
unchanged; reserve60fits. No guardwatchstarted at publication. Exactrecipes in
research/NATIVE_JOINT_BUILD_V4_ADMISSION001.md. No full material/physics claim.

### v4build sole watcher started after public admission

Admission0dfb861 public before launch. Session50088/guard59067/caffeinate59379
verified live, phasewaiting/pressure1/normal0.120quiet then60s/3GiBbuild only.
Same handle to terminal; unrelated processes untouched; no retry/cap increase.

### v4build terminal guard and full charge, acceptance pending

Session50088 terminal0/watchcompleted;PASS11.97550266655162s/60. Individual
133169152B/group97730560B. Newnative36004.44660149794s/36500;
495.5533985020593sremain. Independentpersisted/source/902cache/link/plan recheck pending.

### v4joint native source build001 accepted

Guard11.97550266655162s/133169152Bindividual/97730560Bgroup, allchargedbefore
acceptance; native36004.44660149794s/36500.19freshcompiles/exactplan/console/
reference links/902cache/arm64/noAcceleratePASS.3227pins independently rechecked;
post8.33365858439356s/35160064Bextra. Session50088terminal, ownedPIDsgone.
No material kernels/runtime/fullnorm/physical adoption/capincrease.
research/NATIVE_JOINT_BUILD_V4_RESULT001.md. Next materialowner/readback/costgate.

### Full joint material readback001 source

Complete v4metadata/progress, allfinite arrays, complete LEFTpilotbits and
complete selected BOTHorientation H/G/p/square/max controls; weights/kernel
overlap/globalweightedmax/count-aware aggregate diagnostics. Not outwardnorm
or provenance/physicalcertificate.5focusedtestsPASS3.463s;1002fulltestsPASS
213.900s;692compile/moment/diffPASS. No material guard/capchange.
research/NATIVE_JOINT_FULL_READBACK001.md. Next owner and scalableproof/costgate.

### Complete joint material owner001 source; no material launch

Accepted v4build/nativepilot/joint closure3662pins actualpreflightPASS;
41.64817679207772s/68812800B extra saved-validation overhead. Whole1500s guard
reservation required before staging; actual495.5533985020593s headroom fails.
No capincrease/nativecharge/run. Focused3PASS0.014s; full1005PASS204.985s;
694compile/moment/diffPASS. PreviousreaderpublicCI46339964022SUCCESS.
research/NATIVE_JOINT_FULL_OWNER001.md. Outwardproofprocessing cost and fullpass
prospectivevalue/costgate remain next; scientificgoal incomplete.

### Native interval tile primitive001 — proof-cost feasibility, not material result

Outwardbinary64 boundedmatrixproduct, exactFractionoraclefixturesPASS.
Synthetic58x58by58x64: cold0.177872333s,7warm0.003936375..0.007516750s;
172608Bmatrixarrays; compilerincludedchildhighwater48971776B. Allvalidation
costextra;0newmaterialkernels/nativeledgerchange. Full1007PASS205.319s;
695compile/moment/diffPASS. PriorownerCI46341117757SUCCESS.
research/INTERVAL_TILE_PRODUCT001.md and interval_tile_fixture001_result.json.
Fullpipelinecost, intervaltightness, fullnorm/root/physicaltargetunproved;
next compare acceleratedtransport with exact acceptedpilot before fulladmission.

### Interval proof transport001 source — material comparison pending

Native intervalproductwrapper+signed Gram*L regrouping eliminates Python rank²
normloop; exactscalaroracle preserved.512corners/directdense/signed tests3PASS
0.206s; full1010PASS205.400s;698compile/moment/diffPASS. PrimitivepublicCI
46341721304SUCCESS. Prepared exactsavedpilotrecipe, not run or timed yet;
next exactsourceCI, freshcompile, pilotcomparison incltightness and totalcost.
research/INTERVAL_TILE_TRANSPORT001.md.0materialkernels/nativeledgerchange,
no fullpass admission/capincrease/physicalclaim; allvalidationcostextra.

### Saved interval transport pilot001 comparison accepted

Sourceb32CI46342266734SUCCESS; publicadmissiona01a150; freshroot/session22006
terminal0. Same64inputs/134807outputs,3634pins;21exactnativeendpointcontrols,
6signedoracleoverlaps/64frozenoverlaps+64persistedsum/FrobchecksPASS.
RestrictedFrob0.10630653867468697 vsold0.10630665663911741; maxintervalwidth
2.7302080097364387e-8 vs3.3022843154211987e-8. Actual14.255516625s/74563584B,
compile0.074937292s separate, post0.004486625s extra. Observedwallratio2.1666,
notisolatedspeedup; memory~3.67MiBhigher, no memoryreductionclaim.
research/INTERVAL_TRANSPORT_PILOT_RESULT001.md and interval_transport_defect_
pilot001_result/validation.json.0kernels/nativeledger/capchanges. Next separate
fixed/variable certificationcost; fullproof budgetfit and scientifictarget open.

### Saved proof profile001 — next cost decision refined

Sourceb32CIgreen/publicadmission62e96aa; derivedrecipeONLYexplicitoutputliteral
relocation/externalcProfile; originalacceptedinputs/source/executableunchanged.
15.404385250s/78020608B;128block+64combinedintervalsbinaryequal, post0.002698250s.
Identity13.01136418s/84.465%; nineproductwrappers0.456s, selectedoracle0.75836621s.
Instrumentednonidentity/nonselectedoracle1.63465s NOTfullforecast. Next avoid
per-tileparentadmission while preserving before/afterfullclosure; measure complete
fullsummary enclosures and transport. research/PROOF_PROFILE_RESULT001.md.
0materialkernels/nativeledger/capchange; allcostextra; scientificgoal incomplete.

### Bounded complete-summary enclosure001 source

Exactfactorizationofexistingdoterror, mandatoryfactorformationerrors; sameoracle
endpoints in3testsPASS0.006s. Full1013PASS288.004s;700compile/moment/diffPASS.
Syntheticrank58 H/G/rawP/rawformation:64cols0.226827209s,256cols0.890546916s,
37666816Bpeak. PurePythonarithmetic only; fixture dot_endpoints countsintervalpairs.
research/JOINT_SUMMARY_TILE_ENCLOSURE001.md. SourceCIafterpush, actualmaterial
endpointreplaypending.0kernels/nativeledger/capchanges, allvalidationcostextra.
Nextactualfrozenpilot then bothorientation proofowner/fullcostadmission.

### Bounded summary material replay001 accepted, actual endpoints preserved

Source9aa4CI46351803622green/publicadmissionc9b0d31. Actual64LEFTinputs/
67940RIGHToutputs; H/G/rawP11136intervalpairs+64squarepairs+64Aerrorvalues
binaryequal frozen scalarreports.3641pins/finalclosure/independentpostcheckPASS.
Arithmetic0.233150875s,total28.807696042s,53444608Bpeak; fixedvalidationdominates;
postcheck6.808818333s extra. Cachedfactorbounds reused/hashbound, no freshscan.
research/SUMMARY_TILE_MATERIAL_RESULT001.md includesexactrecipe and scope/cost;
summary_tile_material001_result/validation.json persistfullclosure/evidence.
0kernels/nativeledger/capchanges. Next bothorientation columnproof/densefixture,
then samepilot/fullstreamowner/costgate. Actualscientificgoal remains incomplete.

### Bounded both-orientation BA/E column proof001 source

ExplicitchosenBnew, correctsame/oppositesideterms, mathematicalD distinctD0,
signedblocksum beforefloor. Independentunequal2+3state/rank2 denseexactBA/E
norms verify BOTHorientations/arbitrarynoninversepreconditioners.2focusedPASS
0.373s; full1015PASS209.376s;702compile/moment/diffPASS. SourceCIafterpush;
actualsavedpilotpending. research/JOINT_COLUMN_TILE_PROOF001.md.0kernels/
nativeledger/capchanges, allchecksadditionaloverhead; scientificgoal incomplete.

### Material BA/E column proof001 and replicated batching accepted

Source195aCI46357326858green/publicadmission276b9fa; actual64LEFT/all134807outputs,
BA/E signedblocks+combinedintervalsoverlapqualifiedreports. RestrictedE_F
0.10630653867471297/maxBAcol0.06125394600309459/restrictedK1450.7475554104722.
Proof64cols0.741938083s,256replicatedrecords2.586236917s; quarteroutputsbyteequal,
UNIQUEinputs64. Total19.497999625s/77430784B;3653closurepins, independentpost
reconstruct/digest+128sum/Frob/Kchecks10.909913042s extra.0kernels/nativeledger/
capchanges. research/COLUMN_TILE_MATERIAL_RESULT001.md(exactrecipe), column_tile_
material001_result/validation.json. Next fullstreamowner/fullpasscostgate;
scientificgoal incomplete, notfullq0/K/physicalcertificate.

### Complete stored-kernel proof stream qualified locally

`research/joint_proof_stream.py` owns immutable parent validation, one-time C/Q
factor scans, both input orientations in tiles of at most 256, all-column BA/E
bounds, exact aggregate accumulation and final context recheck. It rejects
partial coverage, stale payloads, changed manifests and unqualified interval
executables. Curvature state/rank and both list/singular source records are
bound. Terminal analysis independently recomputes persisted-bound aggregates,
not the underlying kernels. Prospective payload 32 bytes/input; no measured
full-material peak or physical certificate.
Nine regressions PASS0.844s, final full1,024PASS226.234s,704py_compile/moment/
diffPASS. Pre-final full1,020/274.089s and1,022/239.201s are additional overhead.
Public exact-sourceCI pending publication; no material run admitted from it.
Details `research/JOINT_PROOF_STREAM001.md`. Native ledger unchanged
36004.44660149794s/cap36500; remaining495.5533985020593s cannot reserve native
1500s plus proof3000s. No guard, native sweep, cap increase or unrelated-process
change. All local test handles terminal; full scientific objective incomplete.
Next: confirm exact-source publicCI, publicly admit a saved64LEFTinput probe
of the new conservative factor maxima/error bounds and BA/E widening/cost.
Do not call the complete engine on partial native summaries. Then assess a
prospective combined native+proof value/cost reservation within campaign policy.

### Conservative-factor pilot001 stopped at N provenance; root cause corrected

Sourceaf7a70b CI46360889400SUCCESS; publicadmission4b5faa4 also has successful
CI46361184627. One saved attempt session61505terminal exit1, before complete
C/Q scan or proof. No scientific result/final closure; no kernels. Frozen N
report records chosen matrix/inverse identities inside each block's inputs,
not top-level inputs; new owner and recipe imposed the wrong flattened schema.
Failure root raw/coarse-factor-material-001/recipe.py and failure-console.log
preserved; public coarse_factor_material001_failure.json/COARSE_FACTOR_MATERIAL_
FAILURE001.md. Failed wall/RSS unknown (not serialized), overhead not zero.
No automatic retry.
Small root fix N_context verifies top-level U/C/D0 plus exact accepted resolvent
manifest/result, ordered block counts, nested matrix/inverse identities. Ten
focused testsPASS1.349s incl stale parent/inverse, wrong order, missing matrix;
actual frozen-schema provenance-only preflightPASS. Final1,025testsPASS249.817s,
704py_compile/moment/diffPASS. New corrected-sourceCI after publication.
All owned handles terminal; no guard/watch/cap increase/unrelated-process change.
Native36004.44660149794s/cap36500 unchanged; historical separate. Scientific
objective incomplete and factor widening/cost question still unanswered.
Next confirm new exact-source publicCI; publicly admit corrected002 recipe/new
root/result with N_context and outer time/RSS capture; only then run saved64LEFT
probe. Preserve failed001. Full native1500/proof3000 still cannot fit495.55s
headroom and require a prospective measured value/cost budget decision.

### Conservative-factor material pilot002 accepted; full norms still open

Correctedsource7c2996b/CI46362091409SUCCESS, publicadmission90551ff; fresh
raw/coarse-factor-material-002/session32166terminal0. BOTH-side C/Q/D0 factor
scan0.661378625s, SAME64LEFTinputs/all134807outputs. Summary0.147340708s and
BA/Eproof0.880893375s. All signed/combinedintervals overlap frozenreports.
E maximumwidth1.1022302757x prioraccelerated (~10.2% wider), restrictedE_F
0.10630655467700138/maxBAcol0.06125394940537898/restrictedK1450.7476293550367.
NOTglobalnorm/root/physical. Internal26.520892459s/64372736B; outer26.73s/
68337664B (~65.17MiB). Parentvalidation19.732602583s/finalclosure3.968716542s.
Independentpost reconstructs3666pins/sameclosure,128combinedsums,11328overlap/
widthpairs,3normchecks;19.251065625s internal,19.32s/43991040B outer/session17786
terminal0. Firstchecker omitted2payload merges and rejected count;15.63s/
43319296B/session38474terminal1 preserved, no materialrerun. Recordedoutertotal
61.68s extra; failedmaterial001 unknownwall/RSS remains separate, notzero.
Public result/execution/validation/postcheck_execution/postcheck_failure001JSON
and COARSE_FACTOR_MATERIAL_RESULT002.md exactsuccessfulpostcheck; admission002
contains materialrecipe. Numericalhelpers unchanged7c2996b1025gate/704compile/
moment/publicCIPASS; result-onlydiffcheck.0kernels/nativeledger/capchanges, no
ownedjob/watch/unrelatedprocesschanges. Native36004.44660149794s/cap36500;
historical11357.646588291973s separate; fullgoal incomplete.
Next prospective combined native1500/proof3000 scientific-value/cost/budget
decision. Include possible insufficient Frobenius contraction, saved-summary
projected refinement/eta/physical boundaries, cumulative BOTH ledgers and stop
plan. Do not infer fullpipeline runtime/completeRIGHTinputs from64LEFTpilot.

### Prospective complete-summary scientific-value budget decision001

Receipt audit native_joint_full001_budget_audit.json hashes all334 terminal
receipts:79historical11357.646588291973s +255new36004.44660149794s, exactledger
match inclfailures. NATIVE_JOINT_FULL_VALUE_DECISION001.md prospectively raises
NEWguardedcap36500->41000 under original measured-value policy; combinedcap
52357.64658829197s<57600(16h). Reserve ONE1500s fullnative and conditional ONE
3000s storedproof, worstcombined51862.09318978991s (~14.4061h). Guardwall charged
fully evenfailed; cleanup usesremainingmargin, noautomaticrun/retry/extension.
This decision is published BEFOREstaging/launch; separate exactsourceCI and
publicmanifest/admission stillrequired. No guard/watch/root created yet.
Value: completeinputnormdata missing, cachedpilot cannotanswer globalquestion;
newscan0.661s and boundedproof/widthmeasurements remove concreteobstacles.
CPUproxy~1206 is NOTfullwallforecast;1500native maytimeout; Frobenius q0 may
exceed1. Savedsummary refinementpossiblewithoutnewkernels, notautomaticbudget
permission. eta/current/physical/temperatures/grids/1%/coldstart stillopen.
Pressure1/disk~54GiB checked; unrelated caffeinatedtask remainsuntouched.
Next stage fresh native-joint-full-001, successfulsourceCI, publishmanifest/
admission thenONEquietwatcher/guard; existingruntime/resourcepolicy unchanged.
Numericalsource unchanged from1025gate/704compile/moment/CI7c2996bPASS.
Decision/audit extraunguardedoverhead; full scientificgoal incomplete.

### Complete native001 staged; publication precedes quiet watch

Freshraw/native-joint-full-001,3675pins; publicnative_joint_full001_manifest.json
byte-identical rootmanifest, owner/readback/guard exact7c2996b successfulCI46362091409.
Stagingsession14835terminal0, outer65.10s/70287360B, internal59.795273333s
additional. native_joint_full001_staging.json and NATIVE_JOINT_FULL_ADMISSION001.md
retain exactrecipe/limits/launch/acceptance instructions. No watcher/guard yet.
Budgetdecision320f833 publishedbeforestage; cap41000/newtotal36004.44660149794s,
1500native and conditional3000proof reserved; historical11357.646588291973s
separate. Full receipt charge before postchecks; independentowneranalyze twice
required before acceptedcompleteparent. No actualnorm/root/physics accepted.
Next verify publicadmission/manifest bytes thenONEscopedcaffeinate guard;120s
continuousnormalpressurewatch,1500deadline,existing3GiB/disk/log policy unchanged.
Follow exactsession/PID, neverrestartonpolltimeout. Unrelatedwork untouched.

### Complete native001 quiet watcher live — exact owned handles

Publishedadmission/manifest41e0e11 verified onpublicorigin beforeONElaunch.
Execsession89640 owns guardPID80452 and scopedcaffeinatePID80764 (both observed
live with exactcommands); launchsnapshot native_joint_full001_launch.json.
Watcher root raw/native-joint-full-001/campaign_launch_watch.json phasewaiting,
pressure1/normal15s at snapshot, no terminalreceipt/nativeacceptance yet.
Follow SAMEsession/PIDs; polltimeouts notterminal and neverrestart. Guard waits
120continuousnormalpressure seconds thenbounded1500native, existingcaps.
Do not edit pinnedfiles/sources or touch unrelatedcaffeinate/Brave/Docker/OrbStack.
Newledgerstill36004.44660149794s untilterminalreceipt, cap41000. Reserve3000proof
conditionalonacceptedcompleteparent later; no proofwatcher/jobstarted.
Next observe exactguard/watch/progress toterminal, chargefullreceipt first,
thenqualifiedownerreadback and independentpersistedrecheck beforeacceptance.
Scientificgoal remains incomplete.

### Complete native001 running after successful normal-pressure window

Exactsession89640/guard80452/scopedcaffeinate80764 remainlive; nativechild88172
observed with expectedcommand andparent80452. Watchphase running, pressure1.
Progress 5152/66867LEFT rows at snapshot; partial only, no terminalreceipt
or scientificacceptance. NativeRSS1298284544B below3GiB. Snapshot public
native_joint_full001_running_observation001.json. Source/pins untouched.
Keep followingSAMEhandles; neverrestart onobservationtimeout. Nativeledgerbefore
terminal36004.44660149794s/cap41000, historical11357.646588291973s separate.
Next terminalreceipt firstcharge, completequalifiedreadback, independentpersisted
recheck; onlyacceptedfullparent can admitreserved3000proof. Goal incomplete.

### Complete native001 live follow-up and prospective readback recipes

Verifiedsame session89640/guard80452/caffeinate80764/native88172 stilllive.
Progress 30752/66867LEFTrows, pressure1, observedRSS1170636800B,
no terminalreceipt/completecoverage/acceptance. Snapshot002 retains process and
progress evidence. No source/pinnedinput changes or extraheavyjob.
NATIVE_JOINT_FULL_READBACK_RECIPES001.md publishes three syntax-compiled, not
executed wrappers: chargeALLterminalguardwall FIRST inclFAIL; onlyonPASS run
qualifiedowneranalyze; separately rerunonpersistedoutputs/matchallcorefields
and standardacceptedparent interface before scientifically accepting summaries.
Eachsavedanalysis time-wrapped, costs extra; no norm/root/physics claim.
Follow sameguard toterminal, neverrestartonpolltimeout. Ledgerbeforeterminal
36004.44660149794s/cap41000; conditional3000proof stillnotlaunched. Goalactive.

### Complete native001 guard terminal PASS; charge before scientific readback

Session89640terminal0, guard80452/scopedcaffeinate80764/native88172 observedgone.
Rootwatchcompleted, nativecomplete marker66867/66867 andfinalprogress present.
GuardPASS991.4521369165741s, individual/grouppeak1298415616B (~1.209GiB),
noerror. Publicnative_joint_full001_guard_receipt.json duplicatesexactreceipt;
terminal_accounting.json hashchecksall335receipts inclold334, newtotal
36995.898738414515s/cap41000; remaining4004.101261585485s.
Historical11357.646588291973s, combined48353.54532670649s.3000proof
reservationfits, but noacceptedfullparent/prooflaunchyet. Guardcharge recorded
FIRST; accountingouter0.30s/31555584B additional, wrapper/console IDs preserved.
No norm/root/physicalacceptance fromPASS. Next published qualifiedreadback then
separatepersistedrecheck; timed savedanalyses after guardtermination only.
Unrelatedwork untouched. Fullscientificgoal remainsactive/incomplete.

### Complete native001 accepted numerical-data parent; proof still pending

Single full2K v4guard PASS991.4521369165741s,1.209GiB maxRSS; no retry/extension.
All66867LEFTrows complete; H/G/rawP23456418entries finite/fullshapes, all134807
inputstates now covered. Frozen64LEFT references/weights/retainedLEFTkernels
match;3completeRIGHTkernel controls/384overlaps,18coeffsperlabel and64LEFT+
3RIGHTsquarecontrols pass. These are diagnosticcontrols, notoutwardnormproof.
Firstreadbacksession22444terminal0 internal60.141377542s/297336832B, outer60.26s/
300400640B. Separate persistedrerun/acceptsession32677terminal0 internal
59.995450792s/310099968B, outer63.75s inclfinalstandardacceptedparent3693pins.
Corefields match; publicationrechecks12outputidentities263672471B (~251.46MiB),
raw/publicconsistency. Newkernelsinpostchecks0. Publicnative_joint_full001_result/
validation/readback_execution/acceptance_executionJSON and NATIVE_JOINT_FULL_
RESULT001.md; exactpublishedrecipes40218d9 executedunchanged. Source7c2996b
unchanged1025gate/704compile/moment/publicCIPASS, result-onlydiffcheck.
Receiptchargepublished3e2a4c2 BEFOREreadback: new36995.898738414515s/cap41000,
remaining4004.101261585485s; historical11357.646588291973s, combined48353.54532670649s.
Conditional3000proof stillfits, notyetstaged/launched. No ownedjob/watch/scoped
caffeinate remains; unrelatedwork untouched. READMEcurrententryupdated.
Next stage fresh completeproof from acceptedfullparent, matchedGram/N/D/curvature
andstrictintervalexecutable; rechecksourceCI, actualledger, publishmanifest/
admission beforeONEquietwatcher/3000guard. CompleteFo normcouldfailcontraction;
savedprojectedrefinementnotautomaticextraguard/sweep. eta/root/physicalcurrent/
functional/temperatures/grids/1%/coldstart stillopen; full scientificgoal incomplete.


## Complete stored-kernel proof001 prospective admission

Staging21959 terminal0;3739 pins,64.64918775018305s internal/69.95s outer,
64208896B peak. Numerical source7c2996b successfulCI46362091409 unchanged.
Publish JOINT_PROOF_STREAM_ADMISSION001.md and joint_proof_stream001_manifest.json
before one3000s guarded saved-summary proof. Zero new kernels. New ledger
36995.898738414515s/cap41000; historical11357.646588291973s separate.
Finite global bounds may not establish contraction; full goal incomplete.

Proof001 launch session81027, guard72846, scoped caffeinate72847, launcher72514;
public admission208d825 verified via GitHub exact bytes before guard. Quiet watcher
waiting normalpressure. Exact saved accounting/readback recipes published;
no numerical source/pinned-file changes. No scientific acceptance yet.


Proof001 running observation001: completed 5632/134807 columns,
last tile wall 76.71998374955729s; pressure1(normal). Proof79154 about94MiB
at first observed tile checkpoint; sampled RSS is not terminal peak. Sole owned
job session81027/guard72846/scopedcaff72847. No receipt/no acceptance;
ledger unchanged36995.898738414515s pending full terminal charge.
No new kernels; unrelated work untouched. Next follow SAME session to terminal,
charge first, then published saved readback recipes; no automatic retry.


Proof001 quarter checkpoint (verified wait): 35072/134807 complete,
last tile wall 465.0792812500149s; exact proof PID79154 confirmed live under
guard72846/session81027. Sampled proof RSS 84721664B; pressure1.
No terminal receipt, ledger remains provisional before36995.898738414515s/cap41000.
Follow SAME handle; no restart/extra run. Zero new kernels. Numerical/physical
acceptance remains false. See running_observation002.json.


Proof001 boundary/midpoint checkpoint (verified wait): 71219/134807
complete; all66867LEFT followed by RIGHT first66867 with exact ordered256-column
prefix including LEFT remainder. 279 completed tiles independently checked for
coverage/order/monotone progress time. Exact PID79154 remains live under72846,
session81027; current sampled RSS 68468736B, pressure1.
No terminal receipt or norm acceptance. New ledger36995.898738414515s/cap41000
pending full terminal charge. Follow same session; no retry/new kernels.
See joint_proof_stream001_running_observation003.json.


## Complete proof001 terminal charge, before saved acceptance

Exact session81027 terminal0; watcher completed, guard PASS/errornull/exit0,
1828.8030447084457s/3000. Individual peak98435072B; sampled group100302848B
(~95.66MiB). All134807 columns/528 tiles produced; final coverage is not yet
accepted. Guard72846/proof79154/scopedcaff72847/launcher72514 observed gone.
Published exact accounting recipe49a3ecb executed unchanged, terminal0; outer
0.19s/39976960B additional. All336 terminal receipts reconciled,334 archived
prior IDs rehashed. New36995.898738414515 ->38824.70178312296s/cap41000,
remaining2175.2982168770395s. Historical11357.646588291973s separate;
combined50182.34837141493s. No automatic extra run/retry/cap increase.
Public terminal_accounting/guard_receipt/accounting_execution JSON.
Next run qualified saved analyze then separate persisted rerun/acceptance;
zero new kernels. No numerical source/input edits. Goal remains incomplete.


## Complete stored-kernel proof001 accepted; Frobenius insufficient

Saved readback18663 terminal0, internal69.6056344169192s/78331904B,
outer69.66s. Separate persisted rerun38504 terminal0, internal65.9542258339934s/
74088448B, outer69.42s including standard accepted-parent3748pins. All134807
persisted column checks,528tiles, all aggregates and three output IDs agree.
Qualified source7c2996b/all12sourcebytes and exact successfulCI46362091409
rechecked. Public result/validation/execution records, JOINT_PROOF_STREAM_RESULT001.
q0 upper6.233281031966923 from E_F² interval[38.853020134927995,
38.85379242347863] is insufficient, not proof actual operator norm>1. Complete
K upper6576.877437640801. Stored-kernel model only; kernel construction, eta,
root and physical response still unqualified. Proof made zero new kernels.
Actual group peak100302848B (~95.66MiB), full guard1828.8030447084457s charged
publicf3a9909 before analyses. Ledger38824.70178312296s/cap41000 unchanged;
historical11357.646588291973s separate. Additional staging/account/readbacks
outer209.22s plus waiting/tests/model/publication. No owned job remains.
Next implement/test complete joint projected tile algebra; fresh measured saved
BOTH-orientation pilot admission only after exact public source-CI/budget gates.
No automatic sweep/retry/extra-run/cap increase. README/current state updated;
full scientific objective remains incomplete. Publication diffcheck required.


## Joint projected arithmetic001: exact dense/covariance controls pass

Traced limitation: frozen complete proof discards column correlations into a
Frobenius sum. New separate90-line joint_projected_tile.py retains BOTH output
signed Z projections and full stacked covariance, including cross-side entries;
no frozen helper/source/accepted result changed. Strict native interval products
respect≤64 inner dimension and≤256input tiles; exact Fraction piece sums and
existing symmetry/Gershgorin yield conditional Y norm inputs. No material owner,
coverage inference or physical/root/norm adoption added.
Six focusedtestsPASS0.316s; unequal2+3 dense E/Y with Q!=U,D!=D0,noninverseW,
nonorthogonal transforms; exact all-principal-minor PSD spectral check; signed
input64corners;137-column64+64+9covariance; maximum64rows/256columns; invalid
shape/point/symmetry/PSD upper controls; complete Frobenius>1/projected<1fixture.
Full gate63536terminal0:1031tests232.648s,outer232.96s/196853760B;706Python
compile doraise,moment,diffPASS. All additional to ledger38824.70178312296s/
cap41000 unchanged. New kernels/material jobs0; no owned job active.
JOINT_PROJECTED_TILE001.md/local_checksJSON retain scope and evidence. Public
exact source CI pending publication; next explicit small BOTH-orientation saved
pilot owner with provenance/coverage regression tests, measured-value/budget/
public admission. Actual material projected width/runtime/norm still unknown;
full scientific objective remains incomplete.


## Saved projected pilot owner001 and conditional180s value decision

New243-line owner binds accepted complete proof and independently reconstructed
selected basis/Gram; fixed first256 EACH input side, full selected covariance,
exact first-column entry controls and persisted binary/covariance recheck.
Review fixed report-self-admission: snapshot accepted pins BEFORE report merges;
valid identical replacement factor at an unaccepted path now rejects. Explicit
pre-fix negative control reproduced expected assertion failure; no material run.
Focused5tests0.739s, corrected5tests0.663s; full gate5674terminal0:1036tests
230.285s/outer230.53s/173752320B. Added independent nonzero rank-two C/Q layout
control afterward; final6focusedPASS0.800s, production source unchanged. Final
708Pythoncompile doraise/moment/diffPASS. Public driver CI pending publication;
core9daeef6/46373348205 completedSUCCESS and exact source bytes rechecked.
336terminal receipts audited: new38824.70178312296s/cap41000, historical
11357.646588291973s separate. Conditional ONE180s pilot leaves1995.2982168770395s
new budget after nominal maximum; combined50362.34837141493s<16h. No capincrease,
retry/full-pass admission. Audit itself untimed additional overhead, not zero;
checks/staging/readbacks/model/publication also additional. Public owner/local
checks/corequalification/budgetaudit/value decision/docs. No actual material
staging/launch/kernel calls; no owned material job. Next exact successful DRIVER
CI/source/ledger, fresh staging, then public manifest/admission before one guard.
Full scientific objective remains incomplete.


## Projected pilot001 staged and prospectively admitted

Exact c00737d publicCI46375400696 SUCCESS1037tests262.402s/moment. Staging session31677 terminal0:71.92s outer/67.44495670776814s internal,73842688B peak;3758pins. Ledger unchanged38824.70178312296s/cap41000,336receipts. Public admission/manifest required before ONE180s guard. No kernels or physical acceptance. Staging cost additional, not zero.


Projected pilot001 public admission/manifest bytes verified at1e8dbcd before launch. Session44196 owned launcher31400/guard31718/caffeinate31719; waiting for120normal-pressure seconds. Prospective accounting/readback/recheck recipes published separately. Guarded total remains unchanged until terminal charge. No physical acceptance.


## Projected pilot001 terminal charge before readback

Session44196 terminal0. Guard PASS73.50856400001794s/180, watcher completed; launcher31400/guard31718/caffeinate31719/child37711 gone.337 receipts rehashed/reconciled. New38898.21034712298s/cap41000, remaining2101.7896528770216s, historical11357.646588291973s separate; combined50255.85693541495s. Accounting0.16s/40058880B additional overhead. Numerical acceptance remains false pending both saved analyses.


## Projected pilot001 accepted; spectral tightness remains the next gate

Both saved analyses terminal0:72.27s/~92.13MiB then74.98s/~88.92MiB;512records/64exact controls/covariance/identities agree, standard accepted-parent check passes. Guard73.508564s/~102.20MiB charged earlier; ledger38898.21034712298/cap41000 unchanged. Selected Gershgorin upper0.42241791322743893 >trace lower0.39683400695966653, so selected improvement not shown. Next qualify tighter small saved-covariance spectral enclosure; no full run admitted. Full scientific objective incomplete.


## Exact symmetric spectral enclosure001 locally qualified

Traced loss of correlations to frozen Gershgorin absolute row sums. New separate helper uses exact midpoint, symmetric interval error row norm and exact shifted-positive-definiteness bisection via fraction-free Bareiss/Sylvester. No point eigensolver/PSD assumption/material adoption. Seven focused tests PASS0.047s, exact known8D Walsh spectrum and all3x3/2x2 symmetric corners via independent principal minors, singular/indefinite/underflow/permutation/64row/domain controls. First4D test premise was tight Gershgorin; corrected fixture to known loose8D Walsh without algorithm change. Full77599 terminal0:1044tests229.225s/outer229.49s/201310208B;711Pythoncompile doraise/moment/diff PASS, separate typecheck not configured. Additional unguarded costs; native ledger unchanged38898.21034712298/cap41000. No material evaluated with new helper, no owned study job. Next exact public source CI then prospective bounded saved-covariance validation. Goal incomplete.


## Saved projected spectral pilot001 prospectively admitted

Exactf1ee59f CI46378457543 SUCCESS1044tests182.734s/moment. Four wrapper fixture controls pass. Staging85458 terminal0:8.99s/44777472B outer,3776pins.337receipts rehashed; ledger38898.21034712298/cap41000 unchanged. ONE90s saved32x32 spectral enclosure only; no kernels/fullnorm/physical adoption/retry/fullpass. Exact executed/prospective recipes in admission. Verify public bytes before launch. Extra costs outside guarded ledger; goal incomplete.


Saved spectral pilot001 publica47171f bytes verified before launch; sole session72404, launcher84413/guard84740/caffeinate84741 waiting atpressure1. Whole-terminal accounting recipe published. Ledger unchanged until terminal charge; no new kernels/globalnorm/physical acceptance.


## Saved spectral pilot001 terminal charge before analysis

Session72404 terminal0; watcher84740 completed; launcher84413/guard84740/caffeinate84741 gone, no active owned native child. Guard PASS7.619329291395843s/90, peak33013760B.338receipts rehashed/reconciled; new38905.829676414374s/cap41000, remaining2094.1703235856257s, historical11357.646588291973s separate, combined50263.47626470635s. Accounting0.11s/31457280B additional. Public terminal charge precedes readback/recheck; no numerical/globalnorm/physical acceptance.


## Exact saved spectral pilot001 accepted; selected gap now demonstrated

Sharp selected spectral-square upper0.2787429152792885 <trace lower0.39683400695966653, old Gershgorin0.42241791322743893. Interval uncertainty norm upper1.0158370435087108e-5. Two saved analyses95950/44865 terminal0,4.95s/7.99s outer,33177600B/35274752B; standard3783-pin accepted-parent validation PASS. No complete norm/physical adoption;512partial columns only. Ledger unchanged38905.829676414374/cap41000 after prior fullcharge,2094.1703235856257s remain. Next complete-pass value/margin/source/coverage decision; no admission/retry/capincrease. Full scientific objective remains incomplete.


## Complete projected owner001 locally qualified; conditional one-run value decision

New166line driver retains complete BOTH-side input coverage and full cross-output covariance, reuses frozen qualified projection/arithmetic, sharp spectral/error bounds, streaming<=256saved-column recheck. Six focused testsPASS0.695s, exact dense all-principal-minor operator PSD, actual516columns/4tiles/remainders, stale context/output/progress/receipt/parent/source cases. Initial mocked-parent reuse corrected to fresh copies; production unchanged by fixture correction. Full7021terminal0:1050tests217.304s/outer217.51s/194117632B;713Pythoncompile doraise/moment/diffPASS, separate typecheck not configured.338receipts rehashed: new38905.829676414374/cap41000, historical11357.646588291973s. Conditional ONE1950s fullsaved projection, forecast1387.31s x1.30+100=1903.50s,144.17s remains after nominalmax; no capincrease/retry/extension. PublicCI required before fresh staging/publicmanifest/admission. No material run/new kernels/owned job; scientific objective incomplete. All checks/audit/model/publication extra cost outside guarded ledger.


## Complete projected pass001 staged; prospective admission

Exactbd427e7 CI46380941733 SUCCESS1050tests258.260s/moment;18source bytes unchanged. Stage21400 terminal0:83.32s outer/79.81204004213214s internal,66207744B outer peak/62914560B internal;3792pins bind accepted proof/projected/spectral/basis closure.338receipts rehashed, ledger38905.829676414374/cap41000 unchanged. Public manifest/admission and exact recipes precede ONE1950s guard. Expected134807columns/528tiles/32rows/16896exactcontrols; no kernels or physical adoption. Guard reserve leaves144.17s after nominalmaximum, no capincrease/retry/extension. Extra staging/readbacks/tests/CI/wait/model/publication costs not zero. Next verify public bytes before launch; no owned job yet. Goal incomplete.


Complete projected full001 public7c9be60 manifest/admission bytes verified before launch. Sole session1949, launcher30206/guard30525/caffeinate30526 live waiting atpressure1;120continuous quiet seconds required. Exact prospective accounting recipe published; track same handle only, no restart on timeout. Ledger unchanged38905.829676414374/cap41000 until full terminal charge. No new kernels/norm/physical acceptance.


Complete projected full001 quiet gate passed; same session1949/guard30525, actual child34918 verified live under guard (about40MiB initial RSS), beginning context verification. No completed tile at this observation. Source/pins unchanged; terminal charge and numerical acceptance still pending. Prospective accounting updated to require child34918 gone too.


Complete projected full001 live snapshot progress001: 25344/134807columns, 99/528tiles. Exact session1949/PIDs30206/30525/30526/34918 independently live; no receipt yet. Pressure1; main process about80MiB current RSS. Snapshot is not numerical/terminal acceptance. Source/pins unchanged; no extra job, restart or kernel. Ledger pending full terminal charge.


Complete projected full001 live progress002: 73011/134807columns, 286/528tiles; LEFT input side complete, RIGHT underway. Exact session1949 and four owned PIDs verified live, pressure1, no terminal receipt. This snapshot is not a norm/physical/numerical acceptance. Same guard, pinned inputs unchanged, ledger charge pending terminal.


## Complete projected full001 terminal charge before numerical acceptance

Session1949 terminal0; guard PASS1409.3939762921073s/1950; all134807columns/528tiles completed. Individual peak104660992B (~99.81MiB), sampled group106430464B (~101.50MiB); normal pressure throughout guard checks. Watcher30525 completed and PIDs30206/30525/30526/34918 gone.339receipt identities rehashed/reconciled. New38905.829676414374->40315.22365270648s/cap41000, remaining684.7763472935185s; historical11357.646588291973s separate; combined51672.870240998454s. Accounting0.23s/40583168B extra. Full terminal charge public BEFORE saved numerical readback/recheck. No numerical/root/physical acceptance yet; goal incomplete.


## Complete projected full001 accepted; fixed one-step Euclidean certificate ruled out

Both saved analyses1122/78571 terminal0, 266.02s/268.54s outer; all134807records/16896exact controls/covariance/spectral/error/identities agree, standard accepted-parent check3801pins PASS. Upper6.2333->4.62674991600159. Accepted covariance row18 lower3.723725932258308 divided by Gram upper1.0000002347904218 proves ||E||>1.9 via exact rational inequality. Stop this fixed one-step unweighted Euclidean certificate route; not physical nonexistence or solver divergence. No extra run/capincrease/retry admitted. Guard1409.393976s/~99.81MiB charged earlier; ledger40315.22365270648/cap41000 unchanged, remaining684.7763472935185s, historical11357.646588291973s separate. All staging/analyses/tests/wait/model/publication extra. Next justified alternative metric/inverse/error method plus physical current bridge, full objective incomplete.


## Saved Jacobian reciprocity audit001; symmetry shortcut excluded

Traced native thermal normalization and two oriented Kweight evaluations; no code fix presumed. Complete state has positive dk/D0 and1+Z, all accepted derivative endpoints positive. Two retained32-row tiles:4348160pairs/14856 opposite signs. Before/after hashes match accepted parent pins; independent scalar seeks and exact Fraction witness PASS atLEFT7/RIGHT10819. Hence no positive diagonal H makes this stored unpreconditioned Jacobian self-adjoint. Does not exclude nonsymmetric weighted norm, other inverses/multi-step methods or equilibrium. Exploratory1.19s/20086784B; recorded1.87s/24985600B outer, extra unguarded analysis, no kernels. Guard ledger40315.22365270648/cap41000 unchanged. No new allocation/extension. Report contains exact recipe/public witness and explicit adjoint remainder caveat; actual scientific goal remains incomplete.


## Exact Frobenius-fit alternative inverse001 locally qualified

New B=I+Z K Z^T family minimizes full squared Frobenius defect from exact R/H/C/T moments; H K S=-(C-T), S=C-T-T^T+H. Demonstrated need: previous fixed chosen inverse has ||E||>1.9; symmetry shortcut excluded. Exact dense nonsymmetric/nonorthogonal controls verify direct defect and global-minimum perturbation identity; singular/nonfinite/inconsistent cases reject without fallback. Four focused tests PASS0.001s; full1054tests PASS220.664s/outer220.95s/212140032B;715Pythoncompile doraise, moment/diff PASS, no separate typecheck. All checks/planning/publication extra, no kernels/material fit/guard budget change. Next qualify bounded complete-moment assembly, choose fixed candidate from points then evaluate it outward, measured saved pilot/value gate before any material allocation. New cap41000 ledger40315.22365270648 unchanged. Actual physical goal incomplete.

Exact inverse-fit source8f04eaf publicCI46389750396 SUCCESS1054tests257.614s/9platformskips; all4new tests ran/pass, momentPASS. Helper/test/report/qualification downloaded bytes match. Independent exact irreducible-floor control17/250 PASS; added prospective early stop for family Frobenius certificate, not spectral impossibility. No numeric source changed after localgate. No material fit/staging/budgetincrease admitted; next bounded moment-assembly pilot needs its own source/context/cost qualification.


## Bounded alternative-inverse moment source locally qualified

New bounded arithmetic/owner closure reuses frozen native G/raw-column enclosures, streams two selected views and C/T/R moments, evaluates fixed-K Frobenius polynomial without reciprocal kernels or assumed whitening. Nine focused tests PASS: exact dense unequal-side/nonsymmetric moments/fixed inverse, interval/remainder controls, G-only bitwise legacy enclosure equality, saved layout/replay, scope and source/receipt/input/guard hash mutations. Final1063tests235.176s/outer235.37s/178012160B/no skips,719Pythoncompile doraise, moment/diffPASS; no separate typecheck. Earlier1063tests230.408s and all planning/model/publication extra cost.339receipts rehashed: new40315.22365270648/cap41000, historical11357.646588291973 separate; audit0.1102s/27688960B extra. Conditional ONE180s/512partial columns pilot requires exact sourceCI and fresh public manifest/admission beforelaunch; no material run/capincrease yet. Full goal remains incomplete.


## Alternative-inverse moment pilot001 source-qualified and staged

Exact28c4dfd/CI46393159492SUCCESS precedes fresh stage.339receipts unchanged/rehashed, new40315.22365270648/cap41000, historical11357.646588291973 separate. One180s saved-data pilot/512partial columns/32rows/128exactcontrols, no kernels or globalfit/physicaladoption. Exact staged manifest/admission and all execution/account/readback/recheck recipes public beforelaunch; verify public bytes first. Stage cost inmanifest extra, sourcechecks/wait/model/readbacks/publication alsoextra. Whole terminal guard charged before numerical acceptance. No capincrease/retry/fullrunadmission; actual scientific goal incomplete.


## Moment pilot001 terminal charge before numerical readback

Exact publica4693e1 manifest/admission bytes matched before sole guarded launch.120s quiet gate passed, actual PIDs50114/50912/50917/55989 observed live then gone; session98522 terminal0. GuardPASS65.38082512514666s/180; individualpeak84426752B, sampledgroup83378176B.340terminal receipts reconciled. Whole charge40315.22365270648->40380.60447783163/cap41000; remaining619.3955221683718s, historical11357.646588291973 separate. Publish charge FIRST, before numerical readback/acceptance. Staging71.47s/74186752B and source/wait/model/publication/readbacks extra. No new kernels or scientific acceptance; full goal incomplete.


## Moment pilot001 accepted; measured full-pass decision

Both persisted analyses/standard parent closure PASS512columns/128exact controls. Guard65.38082512514666s/84426752B; readback69.36331233289093s/91471872B, separate recheck72.63451304240152s/89260032B extra. All340receipts already charged before acceptance:40380.60447783163/cap41000. Measured full-engine extrapolation357.199223113s;30%margin+100s allowance=564.358990047s fits619.3955221683718s remaining with55.036532121s headroom. No fullpass/retry/capincrease admitted. See research/INVERSE_MOMENT_PILOT_RESULT001.md and exact prospective recipes. Source/tests unchanged; documentation/data-only publication diff check required. Physical goal incomplete.


## Complete low-memory moment owner locally qualified

Traced pilot producer/analyzer retaining all tile matrices; new separate full owner streams one tile JSONL record and running outward C/T/R totals, preserves accepted pilot. Complete disjoint unequal-side ranges/remainders, all-column replay and exact per-tile controls; full coverage does not accept norm/physics. Three focused tests0.480sPASS;1066tests229.730s/no skips, outer229.94s/172589056B;721compile doraise/moment/diffPASS. No separate typecheck.528repeated-partial-tile aggregation/serialization control9.05s/33456128B, not full material data. Revised conservative forecast576.123990047s;600s guard reservation would fit current619.395522168s.340receipts rehashed; no ledger/cap change, no launch/retry admitted. Need exact public source CI, fresh staged manifest and public prospective admission. All analysis/tests/model/publication extra costs. Scientific goal incomplete.


## Complete moment pass001 staged after exact public CI

Source224efe0 CI46396679376 SUCCESS1066tests183.829s/9platform skips, all3new controls ranPASS and momentPASS. Stage92603 terminal0,69.65s outer/74792960B, extra unguarded cost; fresh complete root and public mirrored manifest. Concrete admission includes exact stage/launch/account/readback/accept recipes; ONE600s reservation fits current619.395522168s remaining, no cap increase/retry. Must download public manifest/admission bytes before launch, observe same actual session and4owned PIDs, charge whole terminal341streceipt before both readbacks. Full goal incomplete.


## Complete moment pass001 launched from public admission

Exact public manifest/admission bytes verified atc893ce1. Session23837 live,120continuous normal-pressure seconds passed; actual launcher10637/guard10954/scopedhelper10955/child15870 observed. Same run only,600s whole guard; no restart/retry. Input-chain verification then528streamed tiles. No numerical adoption, no ledger change until terminal receipt; whole charge must precede both persisted analyses. Public launch observation records processes, source/admission identity and evidence boundary.


## Complete moment pass001 terminal accounting before numerical readback

Same session23837 terminal0; observed launcher10637/guard10954/helper10955/child15870 all gone. GuardPASS413.85597495827824s/600, individual84492288B/sampledgroup84951040B (~81MiB), normal pressure passed. All341terminal receipts reconciled and whole charge:40380.60447783163->40794.46045278991/cap41000,remaining205.5395472100936; historical11357.646588291973 separate,combined52152.10704108188. Accounting0.20s/40288256B extra; no numerical adoption. Publish charge before both persisted readbacks. Separate early-floor helper has3focused exact-control testsPASS0.001s but no full qualification/material use yet; no running pinned source changed. Goal incomplete.


## Complete moment first persisted replay passed

Session51220 terminal0,134807columns/33792exact controls agree; rawreadback338513B SHA0a2f6cf8b0925dd663da274b62cef7d3d423c83378bb0ff7be6f989af31294ed. Internal400.01798012526706s/outer400.10s,85999616B RSS, extra unguarded. Separate persisted recheck/standard accepted-parent closure launched same prospective recipe in95399; no material adoption until terminal success. Independent small floor helper now4focused testsPASS0.001s, adds explicit Frobenius obstruction with operator norm0.75<1; not yet fullgate/publicCI/material-qualified. Full owned source/pins unchanged; guarded ledger40794.46045278991/cap41000 unchanged. Goal incomplete.


## Complete saved moments accepted after both persisted analyses

Second95399 terminal0 and standard parent closurePASS3779pins; all134807columns/528tiles/33792exact controls agree. Both views/all tile moments/totals checked. First replay400.10s/85999616B; second internal407.2030050000176s/88358912B plus final closure, extra unguarded. Whole terminal charge already public. R/C/T accepted only for declared stored model; no fit/norm/equilibrium/physics accepted. See research/INVERSE_MOMENT_FULL_RESULT001.md and exact prospective recipes. Guard ledger40794.46045278991/cap41000 unchanged. Next source-qualify early-floor helper before applying actual accepted Gram/moments. Goal incomplete.


## Early inverse-family Frobenius floor helper locally qualified

Conditional lower R-trace(C)/a from actual H>=aI>0, complete C>=0 and orthogonal complement; exact rational endpoints/outward output.4focused testsPASS0.001s, including nonorthogonal/nonsymmetric exact model, complement comparison, boundary/invalid domains and explicit operator norm0.75 despite excluded Frobenius certificate.1070tests232.598s/no skips,232.87s outer/203718656B;723compile doraise/moment/diffPASS, no separate typecheck. No material application yet; next exact publicCI then concrete public saved-analysis recipe. All checks/planning/model/publication extra; guard ledger40794.46045278991/cap41000 unchanged, no capincrease. Goal incomplete.


## Early inverse floor exact public CI passed; prospective saved audit

Source815af9c CI46402074973SUCCESS. Publish exact recipe/manifest before saved analysis of accepted full moments and actual reconstructed Gram. Recipe verifies qualified source, standard accepted parent, complete134807columns/33792controls, exact transforms/Gram, before/after input pins and independent rational scalar witness. No kernels, full producer rerun, new guard allocation or cap increase. This audit is additional unguarded cost and will record actual timing/RSS; guarded ledger40794.46045278991/cap41000 unchanged. Download public bytes before execution. No material result yet; goal incomplete.


## Fixed32-direction family Frobenius certificate excluded

Exact sourceCI46402074973SUCCESS1070tests162.965s/9platform skips, all4new tests ran/momentPASS. Public recipe/manifest/result bytes verified atb73587d before audit96053; terminal0,72.95s/81543168B. Standard full closure/actual selected Gram reconstructed, before/after pins match. Exact independent scalar replay0.0041991667822003365s/28344320B confirms lower18.152465316541278>1 from Rlo84.78013613140422, trace(C)upper66.62765517132476, actuala0.9999997652095893. Stop THIS fixed-family Frobenius-certificate fitting, not operator norm/equilibrium/other-basis work. No kernels, guard allocation/capincrease; all audit/replay/model/publication extra unguarded costs. Next cheap prerequisite: measure positive-Gram viability of additional selected directions with existing accepted original Gram intervals; no new moments or tighter-arithmetic run admitted. Physical goal incomplete.


## Larger certified basis screen:96directions feasible with existing Gram

Public prospective bytes verified atc0b830d; sourceunchanged/corequalifiedCI46402074973. Screen18879 terminal0,79.90s/85491712B extra saved analysis; standard parent/context and16direction controls match. Both sides widths24/32/48positive,48worstcondition1.0000549545498272.58uncertified, not rank-deficiency proof. Separate exact rounded-interval Gershgorin replay0.03783708391711116s/35717120B preserves all classifications/prefix16controls. No kernels/moments/newinverse/guard allocation. Existing Gram sufficient for96basis; next qualify sparse bipartite48x48moment blocks/48x58projections within native64protocol instead of dense96call. No new run or capincrease admitted; must measure pilot/sourceCI first. See research/BASIS_EXPANSION_SCREEN_RESULT001.md. Guard ledger40794.46045278991/cap41000 unchanged. Goal incomplete.


## Sparse96-direction pilot source locally qualified

Traced original16-per-side/32-row owner caps against native64 protocol; new separate owner binds/reconstructs actual48-per-side basis and all accepted parents. Compute only bipartite nonzero48x48C/T blocks; enforce forbidden zero blocks, use48x58projections/64inner chunks, persist both96-row views and sparse blocks. Frozen32path unchanged.8focused testsPASS including exact nonsymmetric dense model,96row/137column remainder fixture, real48basis prefix, stale source/guard/bytes/blocks/parent/screen/transforms/CI/bounds. Final1078tests234.75s/no skips, outer234.96s/198721536B;729compile doraise/moment/diffPASS, no separate typecheck; six source identities unchanged. Earlier1078tests221.912s and all checks/model/publication additional.341receipts rehashed0.12759s/27361280B,40794.46045278991/cap41000 unchanged. Need exact publicCI and fresh public manifest/admission before ONE180s pilot; no pilot/fullpass/retry/capincrease yet. Goal incomplete.


## Sparse96-direction exact CI and prospective bounded pilot

Admit exactly ONE180-second guarded saved-data pilot using source9646c9c242b8e1333f3c9d91d201eb7930f40683, qualified by [public CI46406763269](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46406763269). CI ran1078tests186.539s,9platform skips, all8new tests actually ran, moment replayPASS. Final local1078tests234.750s/no skips,729Python compilation/moment/diffPASS; no separate typecheck configured. Source bytes were checked against the exact qualified commit during staging.

Cover only first256columns per side,512total,96selected rows and384exact controls. The two-sided structure permits only48-by58projection calls and sparse48-by48moment blocks, within the unchanged native64row/inner,256column protocol. Store both96-row views and only nonzero C/T blocks. This pilot measures the correctness and cost of a larger certified basis after the old32-direction family was rigorously excluded for its Frobenius criterion. It cannot provide complete moments, fit a global inverse, prove a norm/equilibrium or qualify a physical response. No SCTK kernels are evaluated. No full pass, retry or cap increase is admitted.

Rehashed all341terminal receipts:40794.46045278991new guarded seconds/cap41000, historical11357.646588291973 separate; combined52152.10704108188. The180s nominal reservation leaves25.5395472100936s new guarded headroom. Charge the ENTIRE terminal342ndreceipt, including failure/cleanup, and publish it BEFORE numerical readback. Two independent persisted analyses plus standard parent closure are required for pilot acceptance. Any full-pass allocation requires a separate measured value and budget decision within campaign ceilings. Tests, CI, staging, readbacks, quiet waiting, planning/model and publication are additional costs beyond guarded time.

One owned group and quiet watcher only;120continuous normal-pressure seconds/20min quiet ceiling,3GiB group/individual/workspace,1.5GiB disk reserve, bounded files/16MiB console, single-thread BLAS/OpenMP and scoped caffeinate. Track actual launcher/guard/caffeinate/child PIDs and the SAME session to terminal. Observation timeout is not termination or permission to restart. Leave Brave, Docker, OrbStack and unrelated processes alone. Public admission/manifest must be downloaded and byte-equal before launching. No result accepted at staging.

Staging measured cost:{"additional_unguarded_cost": true, "process_peak_rss_bytes": 93011968, "wall_s": 75.40094274980947}. Additional unguarded saved analysis.

Scientific gates remain open: any new inverse requires actual full moments/Gram, explicit stored coefficients and outward evaluation, then its own residual/nonlinear neighborhood; current functional/mass/vertex assumptions, temperature/grid/reference/one-percent uncertainty and rights-cleared public cold start remain unresolved. Campaign goal incomplete.

## Sparse96 pilot terminal cost charged before numerical acceptance

Public admission/manifest downloaded-byte verified at07d8e4b before launch56502. GuardPASS78.7821614164859s/180,98713600B individual/97779712B sampled group. Launcher95276/guard95595/caffeinate95596/child99389 all observed, same session terminal0 and all gone. All342receipts reconciled:40873.24261420639new/cap41000, historical11357.646588291973, combined52230.889202498365; remaining126.75738579360768s. Whole terminal cost charged here before numerical readback; guardPASS is not numerical acceptance. Next two independent persisted analyses/standard closure, then measured full-pass value/budget decision. No fullpass/retry/capincrease admitted. All tests/stage/quiet/model/readbacks/publication additional; goal incomplete.

## Sparse96 pilot accepted, full-pass cost boundary identified

Both independent persisted checks and standard accepted-parent closure pass:512input columns,96selected rows,384exact entry controls,3805pins. The original48-per-side Gram bounds and exact first16prefixes are reconstructed; saved V/Z views, sparse C/T blocks and ordered totals match replays. This accepts a partial-data pilot, not full moments, an inverse, a norm, an equilibrium radius or a physical response.

Public source9646c9c /CI46406763269:1078tests186.539s,9platform skips/all8new tests ran, momentPASS. Public prospective bytes verified at07d8e4b; same launch56502 terminal0. All4owned PIDs gone. Whole terminal342ndreceipt was charged and published atc7b1fe8 BEFORE numerical readback:78.7821614164859s/180,98713600B individual/97779712B sampled group. Current new40873.24261420639/cap41000, historical11357.646588291973 separate, remaining126.75738579360768s.

Staging79.11s/93011968B; first saved replay82.68s/112967680B (internal82.57363762473688s); independent second84.30344629194587s/117194752B plus final standard closure, outer88.59s. These are additional unguarded costs, as are tests, CI, quiet waiting, planning/model and publication. The goal meter is recorded separately in campaign_agent_usage010.json; it is not a billable-token or energy measure.

The actual two-tile engine took1.9429556662216783s. Summing the measured input/projection/control/moment phases and extrapolating separately to262/266tiles gives 506.44345766026527seconds before serialization/aggregation overhead. Applying30%margin and100s context/cleanup allowance gives 758.3764949583449seconds. This does not fit the remaining126.76s current cap. No full pass, retry or cap increase is admitted by this report.

A complete dense96-row pair of views would be414127104B, exceeding the unchanged256MiB individual-file guard. The coherent full-path design is to save the two active48-row views only (207063552B), reconstruct exactly zero forbidden blocks on replay and stream sparse tile receipts rather than retaining all tiles. This halves the view file and respects both mathematical structure and existing resource boundaries; splitting dense zero-filled files would retain avoidable work/storage. Full owner/source qualification, serialization cost control and a separate measured scientific-value/budget decision are required next. Full moments would answer whether the largest currently Gram-certified basis escapes the old-family Frobenius obstruction, before any expensive coefficient fitting.

The physical campaign remains incomplete: conditioned error transport, current functional/mass/vertex assumptions,4K, response/grid/reference/one-percent uncertainty and rights-cleared public cold start are open.

## Complete sparse96 owner locally qualified; conditional value decision

Traced pilot partial coverage/two retained tiles, old32helper caps and dense414127104B file exceeding256MiB guard. New separate135line owner reuses qualified original-U/G/derivative/basis helpers, persists207063552B active halves and reconstructs exact zeros; streams sparse tile blocks/running totals. Full134807columns/528tiles/101376controls required; manifest/result bind new explicit layout. Three focused tests1.250s pass including actual96row native transport, unequal side/remainders, independent dense and disk scalars, modified/stale/dense/truncated/extra bytes/tiles/guard/source/coverage and reservation/freshness. Final1081tests245.641s/no skips,245.87s outer/189530112B;731compile doraise/moment/diffPASS; no separate typecheck. Source/test identities unchanged. Artificial repeated-pilot528tile control15.937508624978364s/37093376B,120664896B temporary file removed; not material moments. Conservative forecast779.0952561708167s. Fresh342receipt audit0.146418958902359s/28360704B confirms40873.24261420639new+11357.646588291973historical. Conditional1000s/cap42000 value decision remains contingent on exact publicCI/source-qualified stage/public admission/downloaded bytes. No fullrun/retry/capincrease activated yet; all checks/control/analyses/model/publication additional. Goal incomplete.

## Exact full sparse96 source CI, stage and concrete admission

Admit exactly ONE1000-second guarded saved-data pass after downloaded-byte verification of this exact public admission and manifest. Source393f7ae02333343cebbc0360005cada01863b35a passed [exact public CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46410192082); final local1081tests245.641s/no skips,731Python compile doraise/moment/diffPASS. No separate typecheck. All declared source bytes were verified against that qualified commit during staging. This concrete admission activates conditional guarded ceiling41000->42000 per EXPANDED_MOMENT_FULL_VALUE001.md. No retry, further cap increase, inverse/norm/equilibrium or physical-response acceptance is admitted.

Require ALL134807input columns/528disjoint tiles,96selected rows and101376exact entry controls. Persist only the two active48-row V/Z views per column (207063552B rather than414127104B), reconstruct forbidden blocks as exact zero, stream sparse48-by48C/T tile records and ordered totals. The source-qualified basis uses48directions per side with positive independently replayed Gram bounds. The unchanged native interval protocol is respected. No SCTK kernels are evaluated. Both independent saved analyses must compare every reconstructed original column, controls, streamed tiles/totals and all source/input/guard/layout identities, then standard parent closure before adoption. Truncated/extra/altered/stale/dense-layout data reject adoption.

Scientific value: the old32-direction family's Frobenius certificate is excluded, while the largest currently Gram-certified96-direction candidate remains untested globally. Full moments make its rigorous lower-floor test possible before any expensive fit. If the enlarged family's floor is>=1, stop that family/certificate fitting; this does not prove operator-norm failure or absence of equilibrium. Otherwise explicit stored coefficients and outward evaluation plus a new residual/nonlinear neighborhood remain necessary. Do not reuse the old inverse's K bound. Partial data or a successful guard cannot establish these results.

Measured engine extrapolation506.44345766026527s; artificial528tile repeated-pilot aggregation/serialization15.937508624978364s/37093376B,120664896B temporary file removed (not new material moments). Conservative30%margin on both plus100s context/cleanup gives779.0952561708167s<1000. Projection from first tiles is not a guarantee. All342terminal receipts rehashed:40873.24261420639new and11357.646588291973historical, combined52230.889202498365s. Whole1000reservation under42000 leaves126.75738579360768s; combined nominal53230.889202498365s and conditional caps53357.64658829197s remain below57600s. Charge the ENTIRE343rdterminal receipt, including failure/cleanup, and publish before numerical acceptance. Tests/build/CI/staging/quiet/readbacks/native replay/model/planning/publication remain additional actual costs beyond guarded receipts. Goal-meter usage is not billable tokens, money or energy.

Staging measured cost:{"additional_unguarded_cost": true, "process_peak_rss_bytes": 72744960, "wall_s": 83.04146633297205}. No numerical result is accepted at staging.

One owned heavy group/quiet watcher;120continuous normal-pressure seconds/20min quiet ceiling,3GiB group/individual/workspace,1.5GiB disk reserve,256MiB individual files/16MiB console, single-thread BLAS/OpenMP and scoped caffeinate. Observe actual launcher/guard/caffeinate/child PIDs and SAME live session through terminal. Observation timeout is not restart permission. Leave Brave/Docker/OrbStack/unrelated processes alone. No paid compute or outreach.

Current functional/mass/vertex assumptions, conditioned error transport,4K, response grids/reference/one-percent uncertainty and rights-cleared public cold start remain open. Accepted full moments alone are not a physical response; the campaign goal remains incomplete.

Full sourceCI46410192082 ran1081tests193.137s/9platform skips, all3new tests ran, momentPASS. Stage70949 terminal0, internal83.04146633297205s/outer87.11s,72744960B RSS,3799pins. Prospective concrete admission activates conditional42000 ceiling for the single1000s run after downloaded-byte verification; no run yet at this publication.

## Complete sparse96 pass terminal cost charged before numerical readback

Complete sparse96 pass terminal PASS, guard552.4178461665288s/1000, individual97107968B/group97107968B. Same launch83178 terminal; launcher66418/guard66734/caffeinate66735 and recorded child all gone. Whole343rdreceipt charged before numerical acceptance: new41425.66046037292/cap42000,remaining574.3395396270789s; historical11357.646588291973 separate. NEXT two independent persisted analyses and standard closure IF terminalPASS; otherwise inspect failure, no retry. Then exact full-data Frobenius lower-floor witness before any coefficient fit. No norm/equilibrium/physical response accepted; goal incomplete. All342prior receipts rehashed plus new343rdreceipt; entire terminal wall includes failures/cleanup. Public admission/manifest bytes verified atfab83cf before launch. Quiet waits/staging/tests/CI/model/publication/readbacks additional. No further cap increase or retry admitted.

## Complete sparse96 moments accepted after both saved checks

Both independent persisted analyses and standard parent closure pass ALL134807input columns/528tiles/96selected rows/101376exact entry controls;3809accepted pins. This accepts complete R/C/T enclosures for the declared stored model and qualified48-per-side basis. It does not fit an inverse or establish a norm, equilibrium radius or physical response.

Public source393f7ae02333343cebbc0360005cada01863b35a /CI46410192082 ran1081tests193.137s/9platform skips, all3new tests ran/momentPASS; final local1081tests245.641s/no skips,731compile doraise/moment/diffPASS, no separate typecheck. Public admission/manifest bytes verified atfab83cf; same launch83178 terminal0. Launcher66418/guard66734/caffeinate66735/child70713 all gone. Whole343rdreceipt published atbab321b BEFORE numerical readback:552.4178461665288s/1000,97107968B individual/sampled group (92.6MiB). Current new41425.66046037292/cap42000, historical11357.646588291973 separate, remaining574.3395396270789s.

Source-qualified staging87.11s/72744960B. First saved replay568.90s/109199360B (internal568.8266714168712s); independent second562.0305730840191s/114655232B plus final standard closure, outer566.02s. All staging/readbacks/native replay/tests/build/CI/quiet waiting/model/planning/publication are additional actual costs beyond guarded receipts. The prior779.0953s forecast was conservative for the552.4178s guard; first-tile extrapolation was not treated as a guarantee.

The first replay's CONSOLE summary incorrectly retained pilot literal labels512columns/384controls. Its actual assertions and saved result correctly record134807/101376/full coverage. The second independently checks all raw keys and prints the actual dynamic totals. Preserve the frozen recipe and historical log; correction is recorded in expanded_moment_full001_validation.json. These console labels are not acceptance inputs and no producer/replay was repeated to change them.

Save only the active48-row V and48-row Zt views per column, reconstruct all forbidden blocks as exact zero and compare complete views against original regenerated columns. Sparse view file207063552B rather than414127104B dense zero-filled views; streamed tile file120850653B. Current and saved C/T blocks and ordered totals match both replays. Native calls stay within the unchanged64row/inner,256column protocol. Full raw R interval[84.78013613140422, 84.7801361342188]exactly matches the previous32-direction complete pass, as expected from unchanged input/derivative context.

Next apply the dimension-independent projector inequality as an exact rational scalar lower-floor witness from all96actual C diagonal bounds and the actual positive Gram lower bound. No dense matrix, new producer or coefficient fit is needed for that early test. If floor>=1, stop that family's Frobenius-certificate fitting; it is not an operator-norm failure or absence-of-equilibrium proof. If floor<1, it only leaves the family eligible; explicit coefficient selection and outward verification plus the new inverse's own residual/nonlinear neighborhood remain necessary. No retry or cap increase admitted here.

The actual physical goal remains incomplete: conditioning/error transport, current functional/mass/vertex assumptions,4K, relevant grids/reference/one-percent uncertainty and rights-cleared public cold start remain open.

## Prospective exact96-direction lower-floor scalar witness

Prepare concrete manifest and copied recipe/independent validator in research/raw/expanded-floor-audit-001; no audit executed. Source/enclosure qualification393f7ae/CI46410192082 unchanged. Apply dimension-independent projector inequality to96actual diagonal upper bounds with exact Fraction endpoints and actual independently reconstructed positive Gram a. No dense matrix, misuse/extension of old32helper, producer or coefficient fit. Download public admission/manifest/full result, byte-compare and verify both fenced recipe texts against copied scripts before execution. Main audit requires accepted complete parent, source equality, actual context and before/after all input pins; independent scalar replay binds every endpoint to saved full data and checks rational numerator/denominator/outward/decision flags. Guard ledger41425.66046037292/cap42000 unchanged; saved audit/replay/model/publication additional. If floor>=1stop family Frobenius fitting only; otherwise eligibility, not inverse acceptance. Goal incomplete.

## Enlarged96-direction family Frobenius certificate excluded

The accepted complete96-direction moments and actual positive Gram bound give a rigorous squared Frobenius defect lower13.581917126336846>1 for EVERY B=I+ZKZ^T in this fixed48-per-side basis family. Stop coefficient fitting for this family's Frobenius certificate. This also excludes its nested leading prefixes. It does not exclude other bases or operator norms, prove an operator-norm failure, imply solver divergence or establish absence of an equilibrium.

Inputs cover all134807columns/528tiles/96rows/101376exact controls, accepted after both full saved replays and standard3809-pin closure. Source393f7ae/CI46410192082 qualified producer/enclosure helpers. Public admission/manifest/full result and both exact recipe texts downloaded-byte verified at72e124d7ab77d57b3c578661dc00d5f5b8e027a4 before audit41983, terminal0. Main audit reconstructs actual transforms/Gram, checks all source bytes and full input pins before/after. No new kernels, moment producer or coefficient fit.

For L=AD, actual H=Z^TZ>=aI>0 and C=(Z^TL)(Z^TL)^T>=0, the orthogonal projector P=ZH^-1Z^T satisfies (I-P)[I-(I+ZKZ^T)(I-L)]=(I-P)L for every K. Thus squared Frobenius defect>=R-tr(H^-1C)>=Rlo-tr(C)upper/a. Actual Rlo84.78013613140422, sum of96diagonal upper endpoints displayed outward as71.19626272575242, a0.9999725234796277. Exact rational lower witness269010192668034939839273378393/19806496400010739192057298944. The independent saved scalar replay binds all96diagonals/R/a to the full result and verifies numerator/denominator, outward display and exclusion flags. It does not run the old32-row helper outside its domain or manufacture a smaller matrix.

Audit85.04s/100368384B (internal84.976613082923s); independent scalar validation0.15s/43548672B (internal0.01753145782276988s). These are additional unguarded costs. Guarded ledger41425.66046037292new/cap42000, historical11357.646588291973 separate,343terminal receipts unchanged. Prior complete producer552.42s/92.6MiB; both full-data replays568.90/566.02s additional. Record tests/build/staging/quiet/model/publication costs separately; they are not zero.

The larger basis improves the early lower floor from18.1525 to13.5819 but cannot reach the required value below1. More coefficient optimization or tighter arithmetic cannot rescue THIS family's Frobenius criterion; its invariant orthogonal complement remains. Full58-per-side Gram eligibility is still uncertified, not proved rank-deficient; no speculative wider run is admitted. Before more compute, audit existing non-Frobenius conditioning/operator paths and the physical response gate, then choose one bounded next method with a measured value/cost decision. Do not repeat the failed family or treat a successful optimization benchmark as the scientific goal.

The physical campaign remains incomplete: no accepted operator-norm/error-radius or physical response. Current functional/mass/vertex assumptions,4K, response grids/reference/one-percent uncertainty and rights-cleared public cold start remain open.

## Bound the next metric shortcut using existing saved columns

Read conditioning target, randomized-feasibility/streamed norm routes, functional identifiability and compact-defect decomposition. Prior particular gap-thermal infinity weighting already failed selected rows; don't repeat it. Cheap0.04809s/41304064B point-only B=I column-max envelope130.652756 confirms no free certificate from that loose envelope, not actual norm failure. A more discriminating exact cross-block lower witness for the PRIOR fixed Bnew uses saved projected rows2/18 and opposite-side columns only; product of both norm-square lower bounds excludes all constant-two-side Euclidean scalings if>1, with no same-side upper-term omission. Public prospective manifest/admission and two copied independent stream recipes prepared, not executed; no kernels/guard allocation/capincrease. Download/byte-verify before execution. Actual physical goal incomplete.

## Constant two-side metric excluded; physical-path review002

BLOCK_BALANCE_RESULT001.md and block_balance001_result/validation.json publish
successful exact saved-column audit and independent rational replay. Prospective
admission/manifest/recipes/parent downloaded-byte verified atc83f70c00695a2bf1a2c8c813ada1b424e702c36.
Cross norm-square lowers3.713935623584228/3.723725058021176 imply every positive
constant two-side Euclidean scaling has norm>1.9. Main9.13s/40779776B external,
independent0.41s/39190528B additional; all handles terminal0. Zero kernels/new
receipts.343 receipts41425.66046037292/cap42000 unchanged, historical11357.646588291973 separate.
Stop this fixed-inverse scalar-metric shortcut only; other metrics/inverses and
physical equilibrium remain open. Data/docs only, no source changes after the
qualified393f7ae source gate. JSON result hashes and exact witness independently
validated; publication diff checks required.

RESPONSE_PATH_REVIEW002.md traces the current/curvature/selector paths and
cross-checks existing lattice,2K cache, relative-selector material, derivative,
coefficient and functional evidence. Next inventory corrected directional cache
compatibility with actual temperature-bound Q0 gap; differing state counts
require explicit symmetry/cell mapping, no energy-only transfer. Existing
synthetic controls need no repeat. No native allocation/cap increase or unrelated
process changes. Physical goal incomplete; review/model/publication costs extra.

## Follow-up source inventory: try raw reuse before another export

The hash-verified exporter velocity_moment_probe.f90 saves raw DOS/first/second/
curvature moments at line116 BEFORE symm_dosk at119–120. Its directional fields
come from calc_d_xi_q and the fine-grid loop; the selector is applied afterwards.
The existing2K reader already contracts these raw second moments on declared
resolved support. Thus a full48 cache label alone does NOT show that its raw
moments suffer the selector cancellation. A corrected native export is not yet
shown necessary. The earlier recommendation to map a corrected directional cache
must first test this cheaper existing-raw route, rather than infer failure from
its averaged layout. Physical qualification is still open.

The actual reader uses averaged DOS to select closed resolved support; outside
it, discarded support is not reconstructed. Its combined result adds the native
single-state branch unchanged. Those two boundaries prevent claiming that simply
choosing raw_second removes every selector dependence. Next bound the missing
raw-moment contribution independently of unknown gaps and compare the single-
state derivative path; only then decide whether another export is needed. Reuse
existing energy-aware coefficient bounds with absolute signed moment sums and
explicit beta/Q/volume. A tiny omitted contribution would qualify this support
operation only, not equilibrium conditioning, vertex physics or continuum error.

The read-only directional_cache_inventory001.json binds the qualified exporter/
geometry sources and four existing raw/averaged cache files to accepted hashes.
Corrected geometry root has assignments/scalar controls but no full cell-moment
pair. Inventory0.00765775004401803s/19628032B (~18.7MiB), no numerical contraction
or native job. All hashes matched. This avoids a speculative new export while
preserving the distinction between pre-selector data and selector-defined support.

## Uniform missing-support bound: source qualification001

Trace: raw moment exporter precedes symmetry averaging; old anisotropic reader
restricts response to resolved averaged-DOS support. New isolated helper
omitted_moment_support.py encloses missing raw second/curvature contributions
for ANY finite real gaps, without gap assignment. Thermal min(beta,4beta2^-n),
curvature4 (zero atxi0), exact absolute sums/normalization/outward endpoints.
No frozen reader/source modified. Proof and branch boundary in
research/OMITTED_MOMENT_SUPPORT_PROTOCOL001.md. Planning-only envelope suggests
<0.05%of observed2K scale; not accepted until sourceCI and independent actual
replay. No material audit/native run yet.

Focused3testsPASS.003s including60independent80digit coefficient comparisons,
native threshold/one-node cell/signed sum/shape/tails/domain cases. Final local
1084testsPASS242.042s/no skips, outer242.35s/216956928B;733py_compile doraise,
moment_refinement and diffPASS. No separate typecheck. Original3670parent pins
preflightPASS4.795243s/31162368B. Tests/build/preflight/model/publication cost
additional, not zero.343guarded receipts41425.66046037292/cap42000 unchanged.
Public exact-sourceCI required before prospective saved-data audit. Goal incomplete.

## Prospective omitted-support exact audit001

Sourcefdf992e1c90f650f6d36cfaeaadadddf2e4c134f /CI46420431136SUCCESS:1084tests192.002s/9platform skips; all3new tests ran, momentPASS.
Final local1084tests242.042s/no skips,733compile/moment/diffPASS. Stage4.518366375s/31326208B additional;3685pins include full3670accepted2K closure, all old result outputs/receipt/watch, native sources, newhelper and exactcopiedrecipes.
Public admission/manifest and source identities before execution; download-byte
verify before main/independent readback. No audit run yet. No kernels/native
allocation; guarded ledger41425.66046037292/cap42000 unchanged. Goal incomplete.

## Omitted raw support enclosure001 accepted

See research/OMITTED_SUPPORT_RESULT001.md and omitted_support001_result/validation/public_check.json.
Uniform exact-STORED-functional omitted complement bounds2.886578682046748e-6/
3.673585245610454e-6, <=0.035431/0.045100%of observed2K scale, arbitrary finite
missing gaps. No assigned missing gap, raw-moment construction/error or physical
accuracy claim. Cached bands have no single-state exceptions; other24bands use
selector-independent native interpolation at fixed underlying inputs. Raw dump
precedes symm_dosk. Avoid unnecessary export solely for missing support.

Prospective publicef608d98b27e8b8143eee9bca2e8963efd7515ac bytes/recipes verified
before audit66680 and independent67947, both terminal0. All3685pins (3670parent)
unchanged, source/receipt/watch/context/counts matched; distinct struct-reader
reconstructed all omitted labels/exact sums/outward endpoints. Main14.66s/
44449792B external, independent8.01s/31326208B; staging4.5184s/preflight4.7952s/
publicbytecheck0.6436s plus tests/CI/model/publication extra. Local1084tests
242.042s/no skips/733compile/moment/diffPASS; sourcefdf992e CI46420431136SUCCESS
1084tests192.002s/9platform skips/all3new ran/momentPASS. Newhelper61lines;
frozen readers untouched. Prospective EOF warning corrected before execution.
343guarded receipts41425.66046037292/cap42000 unchanged; historical11357.646588291973 separate.
Next qualify existing finer-velocity cache at actual2K state/beta before bounded
saved replay; do not import8.05K derivative percentages. No native allocation,
retry/cap increase or unrelated process changes. Physical goal incomplete.

## Prospective actual2K finer-velocity replay001

Preflight3670original2K/2548native-refinement/35scientific-cache pins PASS;
strict assignment and134807actual compact states/beta match. Initial temporary
preflight compared two active counts to three padded fields; corrected to
counts+[max(counts)] before any guard/output. Failed cost additional/not fully
timed; successful6.784084666s/128565248B. Stage4702pins7.900973459s/31506432B.
Native parent qualifies unchanged DOS/curvature/support/symmetries and changed
velocity only; use existing finer64fourth cache on original32nodes. No bands,
kernels or gap interpolation. Existing unchanged v3 reader/sourcefdf992e exact
CI46420431136SUCCESS and local1084/733compile/moment gates.

Public exact launch/account/accept recipes in VELOCITY_2K_ADMISSION001.md and
velocity_2k001_manifest.json beforeexecution; download-byte verify beforelaunch.
One20s guard/quiet120/3GiB/scopedcaffeinate-i, forecast<3s/<256MiB from existing
0.913/1.028s replays.41425.66046037292/cap42000 leaves574.3395396270789s;
no cap increase/retry. Reconcile all343prior receipts and account344th whole
receipt BEFORE numerical stdout, publish accounting first; independent full
saved rerun equals guardoutput then before/after4702pins/context/nativecontrols.
Compare actual2K response/spread and recompute omitted envelope; do not import
8.05K derivative percentages or claim continuum1%error from two stencils.
Goal incomplete; unrelated processes untouched. No replay launched atpublication.

## Live2K replay ownership qualification

Launch66875 remains live in normal-pressure quiet gate, actual launcher34084,
guard34428, scopedcaffeinate34429. macOScaffeinate execs guard inPopenPID and
forks assertion child, so original recipe's caffeinate label aliasesguard.
Liveps parent-chain/watch verified in velocity_2k001_owner_observation.json.
Preserve original labelled record; prospective concrete accounting substitute
VELOCITY_2K_OWNERSHIP001.md binds actualroles and allterminalPIDs/344receipts
before numerical stdout. No runtime source/input or guard changes, restart or
retry; whole receipt still charged before numerical acceptance.

## Actual2K velocity replay: whole344threceipt charged before readback

Same handle66875 terminal0. GuardPASS0.9132909583859146s/20, individual
170426368B (~162.53MiB); sampled1114112B misses shortchildpeak, not actualgroupmax.
Qualified actualPIDs launcher34084/guard34428/caffeinate34429/child38180 allgone.
Original launcher first matched caffeinate's commandline as a candidatechild,
then recorded actual numerical38180; preserve log/original role labels and
qualified liveps parent-chain snapshot. Publicdf9002e qualifiedaccount/owner
bytes and exactrecipe downloaded/verified before concreteaccount execution;
original uniqueness-rejecting account recipe not run. No runtimepins/source,
guard/wait/command/inputs changed or run repeated.

All344terminal receipts reconcile exactly with previous343 plus wholecurrent
receipt. New41426.57375133131/cap42000, historical11357.646588291973 separate,
combined52784.22033962328, remaining573.426248668693s. Account has
scientific_acceptance=false; no numericalstdout inspected yet. Publishthis
account first, THEN original public accept recipe independent savedrerun/context/
4702pin checks. All quiet/staging/readbacks/tests/model/publication additional.
No retry/cap increase; actual physical goal incomplete.

## Actual2K same-state velocity sensitivity001 accepted

VELOCITY_2K_RESULT001.md / velocity_2k001_result/validation.json: independent
full saved v3 replay equals guarded JSON,4702pins before/after,134807actual2K
states/beta unchanged, geometry/support/DOS/curvature acceptedparent unchanged.
Finer64fourth velocities on32nodes give0.008837701950816316/0.00883598518129944,
+8.476062/+8.476022%vsoriginal32second. Pairedspread still0.0194274%; this small
correlated spread cannot establish1%accuracy. Do not declare fine values true
or continuumerror bounded from mixed stencil/spacing comparison. Refined omitted
raw-support bounds2.8998126121753055e-6/3.687348684870716e-6 use accepted exact
uniform-gap helper; cachedband singleexceptions0. Nativeconstantcontrol2.98e-16.

Source unchanged fdf992e/CI46420431136/local1084+733compile/moment gates. Guard
66875 terminal0 .913290958s/170426368B, whole344threceipt published08ee764before
readback; new41426.57375133131/cap42000, historical11357.646588291973 separate.
Savedfullreplay+support9.548150209s internally/9.61externally/173752320B extra.
Metadata validation cost separately recorded. Successfulpreflight6.7841s/128565248B,
stage7.901s/31506432B; failedtemporary-shapeassertion cost extra/not fullytimed.
Quiet/tests/CI/source/model/publication additional; no kernels/retry/cap increase.

Original launcher labels execPID as caffeinate and first matches assertionchild's
arguments before actualnumerical38180. Liveps parent-chain qualifies actual
34084/34428/34429/38180, allgone; preserve original logs/records. Publicdf9002e
concreteaccount substitute byteverified BEFORE accounting, original rejected-role
recipe not run. Runtime source/4702pins unchanged. Future launcher should spawn
guarddirectly and scopedcaffeinate-i-w-knownPID, identify numerical child by
parent/session invariant rather than substring. No production refactor here.

Next qualify existing32fourth-order cache at actual2K state for one bounded
saved replay to separate order/spacing. No further run admitted yet. Derivative
convergence, gapconditioning,4K/current/independentreference/coldstart remainopen;
actualgoal incomplete. Unrelated apps/processes untouched.

## Guard ownership root-cause fix qualified locally

SCOPED_GUARD_LAUNCH001.md: Popen(caffeinate command) execs guard under samePID,
forking assertion child; substringmatching also matches assertion arguments.
Small13line scoped_guard_launch.py starts known guarddirectly then separate
caffeinate-i-w-guardPID. Assertion spawn failure terminates/reaps onlyownedguard
inquietgate. No numerical/guard policy changes or unrelated refactor. Three
regressions including REAL Mac PID/name/scoped-lifetime controlPASS.031s; fresh
file handoff avoids sleep timing. Final1087PASS247.239s/no skips,735compile/
moment/diffPASS; external247.52s/189497344B. Public exactCI needed beforeuse.
All source/tests costs extra, not nativeledger. Guarded41426.57375133131/cap42000
unchanged. No new material run yet.

32fourth-cache preflight: strict actual2K assignmentPASS.124728s/132759552B.
Bitwise raw/averaged xi0/dx0/DOS/curvature and assigned xi/dk/d2xq/band/cell
indices match original; onlyvelocity differs. Extra .099703s/130809856B.
This prepares order/spacing isolation, not a newresponse or continuumclaim.

## Prospective actual 2 K stencil isolation

Exact source 45b8d6d CI 46424379699 completed successfully before staging.
STENCIL_2K_ADMISSION001.md and stencil_2k001_manifest.json admit one 20 s
existing-cache replay, no new kernels or cap increase. 4,716 input identities;
staging 6.765731 s / 32,423,936 B additional. Public byte verification precedes
launch. Separate guard and scoped assertion; unrelated processes untouched.
Whole terminal receipt must be charged and published before numerical acceptance.

## Stencil 2 K terminal accounting before numerical acceptance

One replay PASS 1.0213474580086768 s; individual peak 171376640 B.
345 whole terminal receipts reconcile: new41427.595098789316/cap42000s,
historical11357.646588291973s, combined52785.24168708129s; remaining572.4049012106843s.
Launcher99758/guard179/assertion180/numerical7546 all gone; handle43526 terminal0.
Public prospective bytes/three recipe blocks verified at e53d04f before run.
No numerical stdout/readback accepted yet; publish accounting first.

## Actual 2 K stencil diagnostic accepted

STENCIL_2K_RESULT001.md/result/validation: 32fourth vs32second +8.979163/+8.979113%;
64fourth vs32fourth -0.461649/-0.461639%. Pairedspread0.0194373% cannot certify1%.
All4716pins stable; original guardedJSON equals complete independent saved replay;
constantcontrolmax2.9143e-16, sameactual2K context/support. Full audit10.77s/180125696B
additional, zero swaps; separate exact-endpoint/comparison validation0.001050s.
No continuum/conditioned-gap/physical acceptance. Both handles terminal0/allowned
PIDs gone; explicit scoped ownership works. 345receipts/41427.595098789316s, no
newkernels/capincrease/retry. Brave/Docker/OrbStack untouched. Next conditioning
and curvature/current uncertainty, no further run admitted. Goal incomplete.

## Prospective saved curvature leverage screen

CURVATURE_2K_ADMISSION001.md/manifest bind existing accepted actual2K32fourth
cache/state. Separate signed/absolute velocity-curvature terms with exact
rational sums of evaluated binary64 coefficients; reconstruct accepted total.
Conditional perturbation requirement only, no actual derivative-error claim.
No new kernels/guard/cap; publish and byteverify before execution.

Curvature saved audit001 stopped on unsupported raw-second nonnegativity;
exit1/5.79s/131039232B, no result. Signed tiny entries exist in native cache.
Correction002 removes only this assumption, preserves failed recipe and all
payloads. Whole exact signed decomposition versus accepted total is regression;
no clipping/newkernels/native receipt. Public prospective002 before execution.

## Curvature fixed-state leverage002 accepted

Complete exact signed decomposition reconstructs prior2K diagnostic; retained
and12288single/grid counts/context/pinsPASS. Absolutecurvature/total0.130925/
0.134108%; percoefficient relative perturbation1.86 fitsquarter-percent at
FIXEDgap/support/velocity. Not actualderivativeerror; uniformgap envelope93–95x
total too loose. Prioritize conditioning, no nativecurvature/stencil admitted.
Audit12.63s/129957888B/zero swaps, validation0.000416s/28262400B additional;
failed0015.79s/131039232B preserved. Correctedrecipe publicbytes verifiedaed0d4e
beforeexecution. Bothhandles terminal; no newkernels/receipts/cap/source edits.
Fullgoal incomplete; Brave/Docker/OrbStack untouched.

## Prospective state-dependent metric screen

STATE_METRIC_ADMISSION001.md tests one positive state weight for PRIOR Bnew,
using complete saved Y and exact selected original-U rows. General norm lower
witness, no reciprocal-kernel assumption. No new kernels; publish/download
verify before saved audit. Forecast180s/<128MiB; guardedledger unchanged.

## State-dependent metric001 excluded with independent exact replay

Natural positive stored H=(1+Z)*dk*D*w for priorBnew yields norm>7.8 (row2
squarelower61.51647). Full134807saved projected entries perselectedrow, exact
original-U row, outward quotient perterm and exactdyadicsums. Independent
structreader/integerdot fullreplay matches numerator/denominator/Gram exactly.
Main24.34s/44646400B, validation6.42s/80347136B, zero swaps; bothhandles terminal0.
No newkernel/receipt/cap/source edits. Stop this candidate only; othermetrics/
inverses/multistep/rootexistence open. Next needs crediblefullnormupper path,
no newnative action admitted. Goal incomplete. Public prospectivebytechecks
ff9efb7 main and0ab3c76 validator; reports/results public.

## Direct late-basis exact norms001 accepted

All10selected norms exactmain/inpendentFraction replay match. Direction58
squarednorms1.017934863/1.080341176, othersnear1; oldGram±1e18 doesnotprove
vector-scale/rankfailure. Directformation avoids prior intervalamplification;
not fullGram/orthogonality/inverse or effect on96familyfloor. Main22.52s/45350912B,
validator68.95s/50446336B, zero swaps/bothhandles terminal0. Prospective bytes
verifiedf1eb3af/57d4663 before execution; no newsource/nativekernel/receipt/cap.
Next directoutwardformation plus full58Gram arithmetic, sourcequalification and
prospectivevalue/budget gate beforematerialrun. Actualgoal incomplete.

## Direct transformed-basis arithmetic source slice

Root cause: contracting uncertain originalGram with ill-scaled S amplifies
intervalerror, though selected exact vectors have nearunitnorms. New pure
direct_basis_formation.transformed_tile forms exact stored U*S via integers
then rounds endpoints outward, feeding existing qualified covariance protocol.
No oldproducer/artifact change or materialrun. Five focused tests PASS.331s;
full1092tests PASS246.901s/no skips, outer247.20s/177848320B;737compile
doraise/moment/diffPASS, no separate typecheck. Real-domain limits, cancellation,
subnormal/overflow, dependence and stale dimensions covered. Public exactCI
required before material Gram admission. Ledger345receipts unchanged.

Exactsourceb7298cd CI46429703286 SUCCESS:1092tests190.774s/10platform skips,
all5newdirectformation casesran/PASS, momentPASS. PublicCI JSONrecord. Local
andCIhandles allterminal0. Sourcehelperqualified; materialfullGram stillunrun.
Onlydraft/tmp/sc-dft-direct-gram001-run.py syntaxchecked, futurefullcoverage/
formedintervals/61132exactcontrols/knownnorms path; needsprospective manifest,
independentreadback and budgetadmission. No further allocation/current capchange.

## Prospective full direct Gram001

DIRECT_GRAM_ADMISSION001.md/manifest: one420s guard fits572.404901s headroom,
no capincrease/newphysicalkernels. Forecast<360s/<128MiB from measured5direction
screen; all134807states/1054tiles/61132exactfirststatecontrols,125100896Bformed
payload. Independentpersistedcovariance/laststatecontrols planned beforeadoption.
3810pins; staging6.300881s/38748160B additional, all4recipescompile/diffPASS.
Public byteverification beforelaunch; whole346threceipt charged/public first.

## Full direct Gram terminal accounting before acceptance

Guard PASS189.22863312531263s; individual/samplegroup peak45875200B. All346
whole receipts reconcile: new41616.82373191463/cap42000s, historical11357.646588291973,
combined52974.4703202066, remaining383.1762680853717s. Actual launcher16441/
guard16767/assertion16768/numerical19074 allgone, handle90888terminal0.
Prospective publicbytes/fourrecipes verified4604b4a beforelaunch. Publish
this accounting BEFORE scientific numerical readback/acceptance. No newkernels.

## Full direct58Gram and exact positivity accepted

All134807states/1054tiles,61132first/61132last source controls,10exactnorms,
3810pins and persistedfullcovariance replay PASS. Gershgorin alone remains
inconclusive; exact midpoint/radius Bareiss plus independent rational LDL
certifies lower>1/8 and>1/16, conditionupper17.8203/39.1913. Full116blockbasis
qualified, not exactwhitening or contraction/inverse/physicalresponse.
Guard189.228633s/45875200B, covreplay102.83s/47251456B, spectral1.34s/32768000B,
LDL2.43s/33308672B; readbacks reportzero swaps, extraunguardedcosts. Allhandles
terminal0/PIDsgone. 346receipts/new41616.82373191463/cap42000, remaining383.176268s.
Publicprospectivebytechecks4604b4a(main),139f098(spectral),8e8759b(LDL); whole
accountinge8a337e BEFOREnumerics. Nativephysicalkernels unchanged/no capincrease.
Next screen existingcross-projection uncertainty under58S before anothermoment
pass; no newnativeaction admitted. Actualscientificgoal incomplete.


## Saved-projection screen001: low-memory uncertainty check

All 348 rows (six declared input columns, 58 opposite-side output directions each) passed an independent exact signed-endpoint replay, exact Cauchy square inequality, and intersection check. Shared source readers qualify the original G boxes; the replay independently checks their transformation, not the native entries themselves. Before/after pinned identities matched.

The full116-direction Gram is positive, but this does not preserve accuracy when transforming independently enclosed original projections. Late transform coefficients magnify marginal-box uncertainty; the cancellations available in the original stored factors are lost in these boxes. This is a numerical enclosure limitation, not evidence of a large true projection or physical instability.

| Input side/index | Direction58 box width | Cauchy absolute cap |
|---|---:|---:|
| L/0 | 3230 (rounded) | 0.0103 |
| L/33433 | 1.89 | 0.0000126 |
| L/66866 | 1260 (rounded) | 0.00439 |
| R/66867 | 4450 (rounded) | 0.00998 |
| R/100837 | 4460 (rounded) | 0.0100 |
| R/134806 | 2040 (rounded) | 0.00344 |

Exact values are in projection_screen001_result.json. Directions56–58 retain zero in every sampled intersection. Direction49 retains a nonzero sign in each of these six columns. Cauchy intersection is justified by the qualified direct Gram diagonal, matching column-square upper bound, and true derivative interval; it cannot recover a sign here. Six columns establish neither full-space norm bounds nor failure of every possible enclosure.

Decision: do not launch a blind full116 moment pass using these marginal boxes. First determine whether a complete bound can tolerate unsigned late projections or whether accurate direct transformed projections can be obtained within the remaining budget. The96-family obstruction remains unchanged. No new producer, model change, cap increase, root certificate, or physical response is admitted by this screen.

Costs: producer9.88s/54083584B peakRSS; independent replay9.25s/58966016B peakRSS; zero swaps in both timed processes. These are additional unguarded costs, not free work. No physical kernels or native helper calls. Guarded ledger remains346 receipts/41616.82373191463s of42000s;383.1762680853717s remain. Brave, Docker, OrbStack and unrelated work were untouched.

Validation:348 exact rows PASS; pin checks before/after PASS; public prospective recipe byte comparisons PASS before execution. No production source changed from qualified b7298cd/CI46429703286, so the1092-test source gate was not repeated for this data/report publication. git diff --check PASS. Scientific objective remains incomplete.


## Direct retained-kernel late projection001

Direct formation restores tight enclosures for the tested late direction58. Two retained native columns cover every output state individually: L0 has67940 outputs and R0 (global66867) has66867 outputs. This is two input columns, not complete operator coverage.

| Input | Qualified direct interval | Width upper |
|---|---|---:|
| L0 | [−0.003961879030498760, −0.003961879030497921] | 8.386862075061954e−16 |
| R0 | [+0.0032724874884883636, +0.0032724874884891347] | 7.708316471650387e−16 |

Both exclude zero and intersect the previous marginal-box enclosures. Those previous widths were3230.781852017565 and4448.862567403581 respectively. The enormous width reduction describes these two arithmetic enclosures; it is not a speedup, physical error estimate or full-space result.

Root cause: computing S^T times separately enclosed U^T A sums multiplies their independent uncertainties by large late transform coefficients. Forming the qualified stored U*S first preserves the cancellations inside each basis entry, then contracts it with A. In plain terms, cancel the large terms before assigning separate error bars. This reordering directly addresses the demonstrated source of uncertainty without changing the target stored-kernel operator or replacing the basis.

Primary algorithm streams the already qualified formed-basis intervals and retained correct kernel plane, reconstructs native A, encloses its exact stored-kernel normalization using the existing uniform entry_error premise, and sums exact rational four-corner products. Separate dyadic integer accumulation agrees. Native maximum equality and all3818 before/after input identities pass. The parent formation has its previously declared partial independent source-entry controls, not a fresh independent reconstruction of every basis entry.

Independent validation002 reconstructs A through exact rational -K*w/(1+Z), with true weight w bounded by what/(1+epsilon) and what/(1-epsilon). It rounds each entry outward and verifies containment in the primary normalization bounds; independent sign-based product endpoints and complete sums fit the primary final intervals. This shares the accepted formed-basis parent and weight-error premise. All36 signed/zero/crossing product regression cases pass.

Validation001 was rejected after review found a reversed upper endpoint for negative basis/negative A lower endpoint. Although its terminal assertions passed, that branch could underbound. The primary four-corner code was unaffected. The smallest fix corrects the branch and regression-checks every sign quadrant; no production library/refactor/fallback was needed. Preserve its output as direct_projection_control001_validation_rejected001.json; accept only validation_v2.json. The corrected upper endpoint differs in the R interval's last bits.

Costs (extra unguarded saved-data work): primary12.40s/63881216B peakRSS; rejected validation10.57s/63111168B; corrected validation10.89s/64536576B. Zero swaps in all three. No physical kernels or native helpers ran, and the346-receipt guarded total remains41616.82373191463s/cap42000, leaving383.1762680853717s. Public prospective recipe/manifest bytes matched before each execution. All own handles26057/23126/10460 terminal0. Brave/Docker/OrbStack untouched.

Feasibility boundary: native-joint-full-001's persisted summary reports524.911374s kernel CPU and415.174413s contraction CPU; its whole guard was991.452137s. Those are historical observations, not predictions or a lower bound for a different implementation. A full native rebuild using that unchanged route does not have a supported forecast inside the remaining383.176268s. Reusing retained columns proves the arithmetic remedy works locally; it does not authorize a full regeneration, budget increase, extrapolated timings or an operator certificate.

Next: investigate whether the full58 span can be assessed using existing complete data before any direct-projection regeneration. If accurate new contractions are necessary, propose a prospective cost/value decision with kernel regeneration, controls and acceptance costs included. Positive Gram and these two projections alone do not qualify an inverse, gap error radius or response. Actual current/functional/temperature/grid/reference/public reproduction gates remain open.

Checks: two complete-column exact sums and integer controls PASS; independent exact normalization/signed endpoint replay PASS;36 regressions PASS;3818 identity checks before/after PASS; git diff --check PASS. Production source unchanged from b7298cd/CI46429703286; full1092-test gate not repeated for data/docs. Scientific goal remains active/incomplete.


## Material normal-state band sum-rule001

The stored quadrature has a nonzero defect in the periodic normal-band integration-by-parts identity. Independent cache/assignment readers and a separately grouped thermal contraction reproduce all six measured defects within1.735e-18. This is evidence about the diagnostic, NOT a bound on stiffness error or a physical Ward-vertex violation.

For smooth periodic band xi(k), v=dxi/dkx and h=d²xi/dkx²,

    integral d/dkx[v*tanh(beta*xi/2)] = 0
    integral [beta*v²/4*sech²(beta*xi/2) + h/2*tanh(beta*xi/2)] = 0.

The code half-shift conventions a=v/2,b=h/8 give the corresponding normal reference N=integral[beta*a²*sech²+4*b*tanh]. This continuum identity requires a compatible full periodic measure/derivative. Finite-difference and mixed energy/cell quadratures need not obey the derivative product rule exactly.

## Complete declared discrete calculation

At2K,beta78943.75620101669Ry^-1, include ALL signed raw energy nodes for cached bands6/7, not only positive/assigned support. Add the other24bands through their actual singleton assignment xi/dk/dxq/d2xq on each shifted cell grid. Each singleton band has512states;12288states pergrid. This matches the declared hybrid response measure; it does not reconstruct missing continuum states. Raw cache integrals are identical across the two sides in these sums, while singleton sampling differs.

| Derivative case | N, side1 | N, side2 |
|---|---:|---:|
|32second|−0.0002962090912937482|−0.009544012552110803|
|32fourth|+0.0004359779348974807|−0.008811825525919572|
|64fourth|+0.0003949551094825204|−0.008852848351334533|

The normal paramagnetic component changes0.00815547115 ->0.00888765817 ->0.00884663535. The signed raw curvature component is−0.008622826411396056 for every case/side. Singleton contributions remain+0.0001711461725192527/−0.0090766572882978. Their side difference is about−0.0092478. The velocity refinement did not refine those singleton curvature contributions; this is consistent with the already declared support-only velocity replacement. Largest individual singleton band totals are recorded in validationJSON, so their cancellations remain inspectable.

## Owning execution path and interpretation

velocity_moment_probe.f90:80–98 bins fine-grid d_et² and d2_et with signed DOS/interpolation weights. It dumps raw moments at116 before symm_dosk at119–120. response_assignment_dump calls native store_d3k separately. In pinned sctk_ini_delta.f90:548–564, the singleton branch samples et,d_et,d2_et through interpol_indx at shifted coarse-cell coordinates and assigns dk=1/nqbz. calc_d_xi_q builds derivatives on the fine periodic grid. Thus this hybrid sum is not the exact full fine-grid periodic product-rule integral.

Verified facts are the stored sums, matching accepted cache identities, native branch/source path and repeated singleton totals. Inference: coarse sampling/interpolation, derivative/product-rule and energy quadrature deserve separation before using integration-by-parts as a material reference. This diagnostic alone does not isolate their individual contributions or diagnose a source bug. No normalization, state weight, derivative or code was changed.

The corrected response is a superconducting-minus-normal reference. It vanishes at zero gap algebraically, even when N above is nonzero. Deep-band terms can therefore cancel out of that difference. A large N cannot be assigned as an additive response error, used to renormalize stiffness, or compared to experiment as a prediction. Likewise, the small paired-grid spread of a subtracted response does not prove the full discrete normal sum rule. A velocity-only independent reference on this discrete measure must account for its quadrature/product-rule residual rather than assume the continuum identity is exact.

Decision: retain the corrected normal subtraction and qualified raw-moment route. Do not launch another gap-conditioning sweep to repair this diagnostic; it is independent of the gap. Before accepting a material conventional-reference comparison, distinguish same-measure reference subtraction from continuum integration-by-parts and explicitly check the singleton/fine-grid mapping or bound its effect on the subtracted observable. The prior small SINGLESTATE RESPONSE (superconducting minus normal) remains valid in its stated fixed-state scope; it is not contradicted by these much larger separate normal terms.

## Verification and costs

Primary12.09s/70385664B (~67.13MiB), independent8.60s/103006208B (~98.23MiB); zero swaps. The independent existing strict reader temporarily materializes assignment arrays; its128MiB forecast was met. Primary streamed raw fields. Every stored-term exact Fraction sum agrees with fsum within one ulp; independent combined-terms/cosh thermal and perband grouping replay agrees within64eps*absolute-term-sum (largest observed difference1.735e-18). These are floating diagnostics; transcendental error is not interval-enclosed.

All twelve cache/assignment SHA256 identities were matched to their existing accepted result maps before execution, then4721pins checked before/after. The initial prospective draft referenced an older32second root; corrected to accepted response-moment-cache-001 before any run. Public prospective recipe/manifest byte comparisons passed. git diff --check PASS. Production source unchanged from b7298cd/CI46429703286; no full1092-test rerun for this data/docs publication, no new bug fix to test. All handles20875/6044 terminal0; no live owned job.

No SCTK kernels/native helpers/new guard receipt/cap increase. Guard346total41616.82373191463s of42000 remains,383.1762680853717s headroom. Saved analyses, source review, model and publication costs are additional. Brave/Docker/OrbStack untouched. Scientific goal remains incomplete: conditioned equilibrium,4K, grids/derivative error, physical current approximation/matched reference and public cold start are still open.


## Conditional singleton response envelope001

The large separate normal-state singleton totals do not imply a large stored superconducting-minus-normal singleton response. Analytic thermal bounds and complete rational accumulation bound the latter uniformly in a declared gap neighborhood. This resolves a prioritization question, not gap existence, continuum error or physical validation.

All12288 singleton entries pergrid are outside cached bands6/7. Their minimum |xi| values are0.02746698894735289/0.03618931172011575Ry, comfortably nonzero for this theorem's domain. Their largest stored gap magnitudes are0.00017495974356890914/0.00015377993578702203Ry. Actual matched2K context, signed native weights/derivatives and assignments are pinned; no gap interpolation or changed temperature.

## Analytic result

For x=|xi|>0,E=sqrt(x²+g²),beta>0, the corrected thermal coefficients satisfy

    0<=T<=beta*min(1,4*exp(-beta*x)),
    |H|<=2*g²/x²+8*exp(-beta*x).

Proof: sech² decays for positive arguments. tanh(u)/u decreases because tanh(u)-u*sech²(u) starts at0 and has nonnegative derivative2u*sech²(u)*tanh(u). Therefore H has the sign of xi; tanh(beta*x/2)<=1 and tanh(beta*E/2)>=1-2exp(-beta*E) imply |H|<=4[1-x/E+2exp(-beta*x)]. Finally1-(1+y)^(-1/2)<=y/2 for y>=0. No evaluated transcendental function supplies the envelope.

If EVERY singleton obeys |g-g0|<=r, substitute |g|<=|g0|+r and apply the triangle inequality to its exact stored response weight/velocity/curvature. The full absolute response is bounded by A+B*r+C*r², with nonnegative outward coefficient endpoints:

| Coefficient | Grid1 | Grid2 |
|---|---:|---:|
|A|6.555404248748652e−9|8.531352516470338e−9|
|B|0.00013159638444692806|0.0001838544078144497|
|C|0.6927169111783725|1.0176329347564674|

Each term is computed as an exact rational, rounded UP individually, summed exactly as dyadic rationals, then the coefficient is rounded UP. For t>=0, exp(-t)<=2^-floor(t); clipping that exponent at1075 only weakens the positive upper bound, never drops a tail as zero. This prevents huge denominator growth while retaining outwardness.

## What the bounds say

| CONDITIONAL r,Ry | Absolute response upper, grid1 | Absolute response upper, grid2 |
|---|---:|---:|
|0 (stored gaps)|6.555404248748652e−9|8.531352516470338e−9|
|2.89675178658963e−8 (earlier illustrative solver target)|6.5592168506368065e−9|8.536679176226615e−9|
|0.0001|2.6642211805225187e−8|3.709312264547999e−8|
|0.001|8.308686998740493e−7|1.2100186950873876e−6|
|0.004|1.1616411520890422e−5|1.702607593987775e−5|

At r0 the envelopes are0.000073833%/0.000096107% of the fixed-state full diagnostic. Even the broad CONDITIONAL r0.004 witness is0.130835%/0.191801%, below the illustrative quarterpercent allocation on both grids. The signed stored singleton responses2.1657235863092122e−9/5.149697221363414e−9 and absolute term sums6.5554001120089866e−9/8.53133713904455e−9 fit their r0 bounds.

No root is certified in ANY of these neighborhoods. A small residual cannot supply r. This bounds the VALUE of the stored singleton functional inside a supplied neighborhood, not its change alone, unknown true/finer-grid curvature or interpolation error, omitted states, physical vertices or the rest of the observable. Bounding a discrete contribution does not prove an uncomputed continuum contribution is small.

Decision: do not regenerate singleton derivatives solely because their separate normal-state sums are large. Their stored subtracted contribution already has a strong analytic smallness envelope over a much looser gap neighborhood than the resolved-band response requires. Keep singleton terms in the calculation and preserve their uncertainties; focus next conditioning effort on resolved bands/the complete operator. A future independent material reference must still state its discrete-versus-continuum measure and derivative assumptions.

## Verification and cost

Primary streamed assignment arrays:10.16s/49119232B peakRSS (~46.84MiB),zero swaps. Independent strict existing assignment reader/factored coefficient replay:9.17s/105988096B (~101.08MiB),zero swaps. The independent reader temporarily materializes Python tuples; its128MiB forecast was met.4724identities check unchanged before/after. All six coefficient endpoints and every recorded scenario match exactly with an independent upward rounder; four directed-rounding boundary controls include half the minimum subnormal and an above-exact-integer value. The additional r0.004 exact polynomial inequalities pass. Primary fixed-state signed totals match accepted32fourth diagnostic within1e−14 absolute. Shared compact gap loader/context and analytic premises are explicit; no independent new gap solve is implied.

Public prospective recipe/manifest bytes matched before execution. Sourceunchanged from b7298cd/CI46429703286; no full1092-test source gate repeated for data/docs. git diff --check PASS. All handles46510/19704terminal0, no liveowned job. No native helper, physical kernel, guard receipt or cap increase:346guardedreceipts/41616.82373191463s/cap42000,383.1762680853717s remaining. All saved analysis/model/publication costs are extra. Brave/Docker/OrbStack untouched.

Reliable physical response/fullcampaign remains incomplete: actual equilibrium neighborhood,4K, resolved quadrature/derivative/kernel errors, current approximation/matched reference and public reproduction remain open.


## Direct basis to native points: formation-error boundary qualified

New pure arithmetic helper native_basis_points.point_tile retains outward row
formation errors when exact-formed intervals become native binary64 factors.
The existing coefficients function already propagates these errors. Root issue
is a future producer boundary, not an edit to an accepted physical model: midpoint
rounding alone cannot declare an interval exact. Half-subnormal/large-product
regression demonstrates why zero formation error would be invalid. Exact
original-factor contractions, finite extremes, subnormal and protocol/stale
controls pass. No IO/global aggregation/material adoption or native protocol
change. Single-purpose source diff104non-test lines including its documentation.

Exact sourcef1a7db055b2b7d1a9fc74657fb5df558f239305b CI46438834410SUCCESS,
1096tests215.047s/10platform skips/all4newPASS/momentPASS. Local1096PASS
226.498s/no skips/outer226.77s/190103552B/zero swaps;739compile doraisePASS
(.679158s),moment/diffPASS, no separatetypecheck. Focused4PASS.056s.
Handles82842/52609/52793terminal0. All test/build/CI/model costs additional.
No physical kernel/guard allocation/cap increase:346receipts41616.82373191463
of42000s,383.176268sremain. Sourcequalification is not a fulloperator/root/response
certificate. Next prospective saved-material conversion pilot -> full maxima/error
aggregation forecast -> separately priced/admitted native direct projection owner.
Brave/Docker/OrbStack untouched. Fullgoal active/incomplete.


## Complete native point-factor material preparation001

All134807states and58directions peractive side now have a verified point representation with explicit, complete global formation-error maxima. The58-per-side basis remains116block directions overall. This prepares accurate direct cross projections; it is not an operator, inverse, conditioned equilibrium or physical response certificate.

## Verified material artifact

| Quantity | Left | Right |
|---|---:|---:|
| States |66867|67940|
| Largest point magnitude over all58directions |0.0418840193982702|0.058868676933462274|
| Largest row formation-error upper |6.938893903907228e−18|6.938893903907228e−18|
| Direction58 point maximum |0.025665789783803947|0.01817071114668463|
| Direction58 formation-error upper |3.469446951953614e−18|3.469446951953614e−18|

All58individual maxima/error bounds per side are in basis_point_full001_result.json. Each error encloses every supplied interval value relative to its chosen point, not merely its midpoint. These now cover allstates rather than extrapolated pilot maxima. Original formed-basis qualification and its previously declared independent source-entry controls remain the parent; this replay did not independently repeat every original U*S dot.

Local native-basis-points.bin is62550448B (59.65MiB), SHA256
361b6ce4c0a551ef7f306902426e98242e0ffcf27128967b5b7978c584df5b09.
It contains7818806little-endian binary64 values, direction-fast within each state:
byte_offset(state,direction)=8*(state*58+direction), both indices zero-based.
Leftstates precede rightstates. A future Fortran reader would explicitly read
points(58,134807), with side offsets0/66867. **This is not the legacy compact-U
layout U(134807,58).** Both have the same file size; shape/size alone cannot
qualify a substitute. A new native protocol must bind the explicit layout,
artifact hash, counts, row maxima/errors and context. Do not replace frozen U.

The local binary remains under research/raw; public recipes, hashes and derived
bounds are published. This is not a newly rights-cleared downloadable complete
input distribution or public cold-start reproduction.

## Why this is needed

Late S coefficients amplified uncertainties in separately enclosed old U^T A
sums; selected direction58 widths reached thousands. Direct U*S formation
preserved cancellation and recovered tight selected native-kernel projections.
The source-qualified point_tile helper now permits a native point contraction
WITHOUT treating its rounded factor as the exact target: use the explicit row
formation errors in the existing coefficients error formula. The conversion
retains the intended stored-basis operator and keeps old data/protocols intact.
Changing the basis or dropping its interval widths would not fix the demonstrated
arithmetic issue. No native producer has yet consumed this new file.

## Complete independent checks

Producer uses128state tiles and handles unequal final51/100state tiles.
Independent replay uses71state chunks, does not call point_tile, and reopens
both persisted files. ALL7818806points equal independently rounded exact interval
midpoints, lie in their parent intervals, and fit the recorded global row errors.
All116pointmaxima match; all116error bounds are the smallest outward binary64
values enclosing their exact worst distances. Both file ends, exact point bytes,
all1054ordered progress records and complete state counts pass. Direct and3810
inherited parent pins match before/after; full result uses8direct pins.

Pilot first/middle/last128states on BOTHsides (768states/44544entries) passed an
independent every-entry serialization/midpoint/max/error check before full
admission. Its0.220333s conversion and slowest-tile linear projection39.942147s
were forecasts only; actual fullconversion39.697797s. Sourcef1a7db0 and exact
CI46438834410SUCCESS remain unchanged:1096local/publictests,739Pythoncompile,
moment replay and diffcheck passed. The full suite was not repeated for these
saved-data recipes/results. Public prospective manifest/recipe bytes matched
before every execution; final git diff --check PASS.

## Measured costs and next gate

| Stage | Whole wall,s | Peak RSS,B | Swaps |
|---|---:|---:|---:|
| Pilot |8.52|35635200|0|
| Independent pilot replay |0.34|30113792|0|
| Complete conversion |48.72|33079296|0|
| Independent complete replay |54.59|33521664|0|

Whole costs include hash/provenance scans; conversion timing alone excludes
them. All are extra unguarded saved-data work, not free computation. The full
forecast<70s/<64MiB and replay<90s/<64MiB were met. Complete outputfile59.65MiB
is additional local storage, not RAM. No physical kernels/native helper calls,
guard receipts or cap increase. Guard346total41616.82373191463/cap42000 leaves
383.1762680853717s; historical cost separate. All handles83267/65347/34085
terminal0; no liveownedjob. Brave/Docker/OrbStack untouched.

Next implement/review a dedicated direct cross-projection owner and its source
fixtures, using this exact file layout and nonzero formation errors. It must
regenerate or otherwise qualify the same kernel/state/normalization context,
track its own actual maxima and complete input coverage, and include independent
controls. Price the whole run and acceptance before any resource decision.
The historical unchanged full kernel pass991.452s has no supported forecast
inside383.176s; this conversion does not change that fact or admit a cap increase.
Even full116moments may rule out this family's Frobenius certificate. Actual
operator conditioning, nonlinear neighborhood,4K, grid/derivative/current/model
qualification, matched reference and public cold start remain open. Fullcampaign
objective is active/incomplete.


## Native direct point projection source qualification001

Added only direct_projection_v1.f90, independent fixture tests and explanation
DIRECT_PROJECTION_SOURCE001.md. Root problem: old U(n,rank) layout cannot consume
new points(rank,n), and legacy joint pass computes/retains unrelated factors and
H/P outputs. New separate G-only module retains both stored kernel orientations,
-K*w/(1+Z), increasing output-state reduction order, finite/shape/normalization/
initial-state/coverage invariants. No legacy changes or material IO. Protocol tag
is not authentication: future owner must hash-bind points/state/kernel and carry
nonzero formation errors, actual maxima, normalization error and complete coverage.

Exact source63a5b4fc869192fc02cd2c3c0c684c5f741037ac public CI46442579781PASS:
1098tests193.030s,10existingplatformskips; both new native fixtures ranPASS;
momentPASS. Local focused2PASS. Full macos_research_checks_v2.py1098PASS233.783s,
outer234.07s,211894272B maximumRSS (202.078MiB),zero swaps,session55686terminal0.
All740research Pythonfiles py_compile doraisePASS; moment_refinement.pyPASS;
git diff --cached --checkPASS. No separate configuredtypecheck. See local_checks/
public_ciJSON. Review traced both orientation indexing, tail coverage, reduction
order, finite checks, and layout boundary. No correctness/security/data migration
gaps identified within this source-only scope; no material authentication claim.

This is additional unguarded build/test/CI/publication cost, not zero compute.
No material physical kernel, new guard receipt, allocation or capincrease.
Guard346/new41616.82373191463/cap42000 leaves383.1762680853717s; historical
11357.646588291973s remains separate. No liveownedjob; unrelated processes and
Brave/Docker/OrbStack untouched. No fullmaterial memory/speedup claim.
Next implement strict dedicated point owner/reader, propagated errors/maxima and
independent controls; price whole material run before admission. Scientific goal
remains active/incomplete; no norm/root or reliable physical response accepted.


## Direct point input and native pass source qualification001

Problem traced from frozen v4 reader/pass: compact U has opposite storage order,
and Q/U plus H/P are unnecessary for direct transformed G. Added separate native
input reader, streaming authenticated Python input writer, direct native pass and
Makefile. Legacy qualified sources untouched. Non-test implementation385lines;
explanation DIRECT_PROJECTION_OWNER001.md, no unrelated refactors/fallbacks.
The native pass uses unchanged2Kstartup, directG arithmetic, both stored kernel
orientations, actual percolumn Amax/squares/rawDsummary, first64LEFT and3complete
RIGHTkernel controls. It matches all native state/derivative entries and checks
nearest/gradual arithmetic. Metadata-last carries all supplied maxima/errors;
partial coverage is explicitly incomplete and cannot imply norm acceptance.

First integration failures were useful: nonadvancing record reads followed by an
advancing EOF read yielded an empty record. A minimal Fortran program reproduced
this runtime behavior; consistent nonadvancing EOF checks correct it. A second
fixture showed same-size legacy-reordered bytes can preserve ALLnativepointmaxima
while changing G. Native checks do not authenticate layout. Python prepare now
requires the qualified point-result JSONidentity and streaming-verifies its point
file + explicit state identity BEFOREcreating outputs. It preserves nonzero
formationerror premises, all returnedpins and contextfingerprint. Scientific
qualification of parent/errors/context remains caller responsibility. External
run owner must pinbefore/after; hashes areidentity, notphysicalvalidity proof.

Independent tests check every ordered G/weight/Amax/square, rawsummary, selected
kernel controls,32+tail, full/partial coverage, stale outputs and bad native state/
derivatives/rounding. Exactrational perturbedfactor/normalization sums fit existing
coefficients/entry_error envelopes; these take STOREDnativeweightsasexact and do
not establish actualthermalweight/kernelconstructionerror. Pythonwriter-to-native
reader integration preservesallnonzeroerrors and exactprojectionbits. Missing
errors, partialparent, changed same-size state/point/parent bytes, staleprotocol,
malformed/truncated input, maxima/context changes are rejected. All10newtests ran.

Exactsource0ea97d0f8eb1b9631933b29dfa93327a1bfc70c8, publicCI46445792346SUCCESS:
1108tests188.751s/10existingplatformskips/momentPASS. Final localfocused3PASS.015s
and7PASS1.598s; full macos_research_checks_v2.py1108PASS257.857s, outer258.20s,
maxRSS202964992B (~193.56MiB),0swaps,session9378terminal0. All743researchPython
files py_compile doraisePASS .741205292s; moment_refinement.pyPASS;
git diff --cached --checkPASS. No separateconfiguredtypecheck. Exactchecks/source
hashes/CIsteps in direct_projection_owner001_local_checks/public_ciJSON.
Review traced input records/shape/hash boundary, both orientations, index bounds,
coverage, original summationorder, finite arithmetic, checkpoint and stale-data
behavior. No identified gap within this source-fixture scope; materialfile
formation and physicalvalidity remain explicitly unqualified here.

No material publicQEbuild/nativekernels, guardreceipt, capincrease or scientific
norm/root/response acceptance. Additional unguarded fixtures/builds/fullchecks/CI/
publication/modelcost, notfree. Guard346/new41616.82373191463/cap42000 remains,
383.1762680853717s available; historical11357.646588291973s separate. No liveowned
process; Brave/Docker/OrbStack/unrelatedprocesses untouched. The prior unchanged
991.452s fullpass doesnotfit this headroom. No whole-runmemory/speedup claimed.
Next fresh source-only publicQE build/stageowner with exact closure and cache
controls, then prospective materialpilot/wholecost/value/resource decision and
independent full readback/errorpropagation. Fullcampaigngoalactive/incomplete.


## Direct projection fresh build staged001

Frozenv4 owner expected oldcompact/joint sources; separate153line versionedowner
now checks exact19source/object/link closure for direct-v1 reader/contraction/pass,
strictcompilerflags, sourcebuiltpublicQE/staticreference libraries, unchanged
input/manifest, actualconsole and902cachecontrols. Legacyowners unchanged.
Review/tests cover staleobjects/phase/parent, duplicate/legacy/missing sources,
unsafe flags/Accelerate, missing libs, changedpins/console/cache andwidenedlimits.
No sourcefixture claims a materialbuild or response. Buildowner explanation
DIRECT_PROJECTION_BUILD_OWNER001.md; prospective admission contains reviewed
stage/wholecharge/independentacceptance recipes, all3syntaxPASS.

Exactsource3a6c7e8a95e68c73ed73acb0584237d566981862 publicCI46448001093SUCCESS:
1114tests271.979s/10existingplatformskips/all6newbuildertestsranPASS/momentPASS.
Localfocused6PASS.116s; fullmacos_research_checks_v2.py1114PASS257.592s, outer
257.92s/RSS186318848B (~177.69MiB)/0swaps/session19036terminal0. All745Python
files py_compile doraisePASS .810496416s; moment_refinement.pyPASS;
git diff --cached --checkPASS; no separateconfiguredtypecheck. Local/publicCI
records retain sourcehashes/commands/results. Source/admission/audit downloaded
frompublic exactcommit and byteverified before prospective recipe extraction.

Rehashed346terminalreceipts inclfailures: new41616.82373191463s +historical
11357.646588291973s, exactledger match. Budgetaudit .149123s/19677184B additional.
Existing42000scap383.176268sheadroom reservesONE60sbuild, worstnew41676.823732s,
combined53034.470320s<57600conditional ceiling. No increase or materialadmission.
Priorv4build11.9755s/~127MiB onlyforecastanchor; hard60s/3GiBresourcepolicyheld.

Executed exactpublishedstage recipe afterCI: fresh raw/native-direct-build-v1-001,
3184pins, public/rootmanifest byteidentical, phase direct-v1/sourceCIrecorded.
Session94422terminal0; preflight7.292360625s/31178752B, outer11.11s/44056576B,
0swaps, additionalunguarded. No watcher/compiler/materialkernel launched yet.
Pressure1/free~53GiB atpreflight. Newmanifest/staging/sourcechecks are published
BEFORE anyguard. Next publicbyteverify, activeprocess/pressurecheck,ONEguard/
scopedcaffeinate, followownedhandles toterminal; wholecharge/publication first,
then independentpersistedplan/output/architecture/library/cache/inputacceptance.
Reuse pinned sourcebuiltQE/reference libraries; freshlycompilecustomobjects,
notafullQE/coldstarttime claim. Fullscientificgoalactive/incomplete.
Brave/Docker/OrbStack/unrelatedprocesses untouched; no liveownedjob.


## Direct source-build quiet watcher live001

Public c0a3952 admission+manifest downloaded-byteverified, source3a6c7e8 pinned
unchanged, no active studyjobs andpressure1 beforeONElaunch. Exactsession56316
owns launcher9172/guard9486/scopedcaffeinate9487, allobservedlive withcommands;
watchwaitingnormalpressurewindow in snapshot direct_projection_build001_launch.json.
FollowSAMEhandles toterminal; neverrestartforpolltimeout. Existing60sbuild/120s
normalpressure/3GiB/disk/file/log policy unchanged; no materialkernel launched.
Ledger346/new41616.82373191463/cap42000 unchanged untilterminal. PublishWHOLE
347threceipt chargeBEFORE independentpersistedbuild acceptance. Source/inputpins
mustremainunchanged; Brave/Docker/OrbStack/unrelatedprocesses untouched.
Fullgoal active/incomplete; no norm/root/physicalacceptance.


## Direct native build terminal guard PASS; charge before acceptance001

Exactsession56316terminal0, watchcompleted; launcher9172/guard9486/scoped
caffeinate9487 and observedownedbuildchild13985 allabsent byps. WholeguardPASS
13.694317374844104s/60, individualpeak134692864B (~128.45MiB), sampledgroup
91406336B (~87.17MiB); guard/caffeinate exits0. Launcher140.127886709s includes
quietwindow/setup/guard and isnotadditionalnativeCPU. No restart/capincrease.

Executed exactpublishedcharge recipe BEFORE any numericalbuildacceptance:
rehashed346priorreceipts thenchargedfull347th includingcleanup. Newtotal
41630.51804928947s/cap42000,369.4819507105276sremaining. Historical
11357.646588291973s separate; combined52988.164637581445s. Publicaccounting/
guard_receipt/terminal_observationJSON. Accountingextraunguarded .14s/30539776B,
0swaps. No rawbuildreadback/architecture/cacheacceptanceclaimyet; next public
chargeverification then exactindependentpersisted acceptance fromadmission.
Source3a6c7e8 remainsunchanged/qualified1114suite/745compile/moment/CIPASS;
data-onlyupdates don'trepeatfullgate. No materialkernel/norm/root/response
accepted. Fullgoalactive/incomplete, unrelatedprocesses/Brave/Docker/OrbStack
untouched. No liveownedjob.


## Direct source-build accepted001, not material runtime

Whole347threceipt charge99187f0 downloaded-byteverified before executing exact
published independentacceptance recipe. Session94228terminal0;3184pins+qualified
parent/manifest/receipt/watch/strictplan/console/19freshobjects/alloutputidentities/
902cachecontrols/arm64/libraries/noAccelerate PASS. Finalstandardacceptedparent
3227mergedbindingsPASS. RawbuilderterminalFalse is preserved; publicaccepted
resultterminalTrue binds receipt/rawhash/sourceCI/actualrecheckcost. Exactrecipe
bytes matchpublicadmission; acceptanceJSON retains recipeSHA and chargeordering.

Guard13.694317374844104s/134692864Bindividual/91406336Bsampledgroup; no retry or
capincrease. Postcheckcore9.470341917s/31195136B, whole12.28s/33488896B/0swaps
inclfinalmergedcheck/serialization, additionalunguarded. Staging11.11s/44056576B,
accounting.14s/30539776B and120quietwindow/setup alsoexplicit, notzero costs.
New347receipt total41630.51804928947s/cap42000 leaves369.4819507105276s;
historical11357.646588291973s separate, combined52988.164637581445s. Allowned
processes gone, no livejob. Source3a6c7e8 unchangedfrom1114local/publictests,
745compile/moment/diff gates; no manualfullsuite repeatfordata-onlyupdates.

Report DIRECT_PROJECTION_BUILD_RESULT001.md statesexactreusedpublicQE/reference
library boundary, freshcustomsourcebuild and fullscientificlimitations. No native
materialkernel, runtime/norm/root orphysicalresponse accepted. NEXT dedicated
materialpilotowner/readback onacceptednewexe + exactcompletepointfile/nonzero
formationerrors +same2Kcontext, wholepilotcost/publicadmission/strictcontrols.
Historicalv2pilot64LEFT33.830442583s/1170046976B isplanningevidence, notnewdirect
performance; oldfull991.452sdoesnotfit369.482sheadroom. No pilot/sweep admitted.
Fullcampaigngoal remainsactive/incomplete. Brave/Docker/OrbStack untouched.


### Streaming direct pilot controls (2026-11-30)

Added `research/direct_projection_pilot_controls_v1.py`: independent ordered
summary reconstruction, retained-kernel overlap checks and chunked full-G scan
with selected fsum controls for the explicit partial64LEFT scope. Legacy joint
readback uses a different factor layout. This helper avoids full kernel/projection
copies without changing frozen native arithmetic. It does not authenticate
provenance or certify a norm; material owner remains next. Details and limits in
`research/DIRECT_PROJECTION_PILOT_CONTROLS001.md`. Two new tests compile the actual
native fixture and reject stale/corrupted outputs.

Checks: `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3.13
research/macos_research_checks_v2.py`:1116PASS242.904s, time243.19s, peak
RSS195264512B,0swaps. All747research Python files py_compile(doraise=True)PASS;
`python3.13 research/moment_refinement.py`PASS. No separate typecheck configured.
No new material calculation/guard receipt;347receipts/new41630.51804928947s/42000s
unchanged. Reader's actual material peak/time still unmeasured.


### Direct partial material pilot owner (2026-11-30)

Added `temperature_direct_projection_pilot_v1.py` to bind the accepted new build,
old full material comparison and complete point serialization lineage. Real
parent closure3874pins PASS13.773836417s/whole13.87s/RSS39337984B/0swaps. New
owner regenerates authenticated controls/bounds, enforces a prospective60s
reservation and partial64LEFT scope, checks terminal evidence/metadata/progress,
compares retained kernels/weights and uses streaming numerical/thermal checks.
Canonical paths fix the /var versus /private/var mismatch exposed by actual
writer/native fixtures; frozen producer/native arithmetic unchanged. Raw result
keeps terminal_guard_pass false until public whole-receipt accounting and
independent acceptance. No new material run or guard charge.

Checks:3focused owner tests PASS2.201s; macos_research_checks_v2.py1119PASS239.608s,
whole239.85s/RSS173883392B/0swaps; all749research Pythonfiles py_compile(doraise)
PASS; moment_refinement.pyPASS; no separate typecheck configured. Staged diff
whitespace check PASS. Owner exact-source public CI pending. Previous streaming
controls commit2d63c35 CI46452528984 SUCCESS:1116tests195.825s/10platformskips,
both new controls tests ran, momentPASS. Read DIRECT_PROJECTION_PILOT_OWNER001.md
for scope and limitations. Ledger347/new41630.51804928947s/cap42000 unchanged.


### Direct material pilot prospective staging (2026-11-30)

Owner2954092 exactsource CI46454226968SUCCESS:1119tests171.172s/10skips, allthree
newowner testsran/momentPASS. Public admission+347-receipt budgetaudit11c31f1
downloaded-byteverified. Ledger new41630.51804928947/42000s +historical
11357.646588291973s; one60s reservation fits, no capincrease/fullsweep/retry.
Stage exact published recipe session86283terminal0: preflight14.906999416s/
40452096B, whole18.79s/RSS43892736B/0swaps. Manifest3888pins, root
raw/native-direct-pilot-v1-001. Materialpilot notlaunched; manifestpublication
anddownloadbyteverification required first. No scientific adoption.


### Direct pilot terminal guard and whole charge before acceptance (2026-11-30)

Session27842terminal0, guardPASS30.885444208513945s/60s, maxindividual1035796480B
(~987.81MiB), sampledgroup906264576B. Launcher157.125992083s includes quiet/setup;
scopedcaffeinate exit0. Watchcompleted; launcher99371/guard99685/caff99686/
native4070 observed psabsent. Exact prospective accounting charges WHOLE receipt:
348receipts/new41661.403493497986s/cap42000, remaining338.59650650201365s; historical
11357.646588291973s separate; combined53019.05008178996s. No numericaloutput yet
read/accepted. Publish charge then separate readback/persisted qualification.


### Direct material partial pilot accepted after charge publication (2026-11-30)

Charge3b93ac9 public/download-byteverified BEFORE numericalreadback. Exact
prospective firstreadback81185terminal0:23.66s/RSS210223104B/0swaps; separate
persistedrecheck94676terminal0:27.35s/RSS210386944B/0swaps; standardaccepted
parent3904bindingsPASS. BothKtiles/allweights hashmatchfullparent; all ordered
Amax/squares/rawD, allGfinite/unusedzero,384thincontrols,18independentGcontrols,
checkpoint/progress/all116max-errorpairsPASS. Explicitthermalerrorbound retained.
PartialLEFT64complete, RIGHT64outputrowsonly; no fullnorm/root/response accepted.
KernelCPU.454156s/direct+summary.203630s versus30.8854442085s wholeguard warns
against extrapolating contraction speed to end-to-end speed. Nativepeak987.81MiB
lowerthan earlierpilot by128.03MiB, notcontrolledcomparison. Completeowner
readback~200.5MiB exceeded160MiBforecast. See DIRECT_PROJECTION_PILOT_RESULT001.md
and result/acceptanceJSON for exactcosts/limits. Ledger348/new41661.403493497986s/
42000,remaining338.59650650201365s; no newrun/capincrease/fullsweep admitted.
Next: scientifickernel-cost/certificate decision, not furtherwrapperproliferation.


### Kernel scratch allocation root cause and candidate (2026-11-30)

Traced actualdriver→32LEFTtile→orderedphonon/sharedCoulomb→cachedKel. Accepted
cached_kel.o hotfunctionallocates2automaticvectors perstatepair (actualmalloc
relocs0x130/0x164); historicalsamples corroborateallocatoractivitywithouttiming
fractionclaim. Newversion cached_kel_workspace_v1.f90 keepsfrozenv1unchanged,
reusesprivatecontextscratch preservingarithmetic/keys/table/MATMUL/DOT_PRODUCT.
1708bitwisecomparisons PASS acrosschangingdims/frequencies/weights/couplings,
reusedkeys/collisions/reset; exactextra16*nmfbytes accounted. Sameflag synthetic
assembly isolatedfunction old2malloc/2free/new0/0; no measuredmaterialspeedup.
Firstassemblyextraction includedcontext andwasdiscarded; correctedboundary in
kel_workspace001_assembly_check.json. Local1120PASS225.568s (whole225.89s/
RSS185303040B/0swaps),750py_compile(doraise)PASS,momentPASS,diffPASS; no separate
typecheck. PublicexactCIpending. See KERNEL_COST_WORKSPACE001.md. No newmaterial
build/run/budgetcharge. Ledger348/new41661.403493497986s/42000 unchanged.


### Direct LEFT projection locality candidate (2026-11-30)

Executionpathscans31,524,160B RIGHTpointfactors onceforeachLEFTinputcolumn(up32).
Versioned direct_projection_reuse_v1.f90 interchangesindependentLEFTcolumns and
RIGHTstates whilepreservingeachscalarreduction's ascendingRIGHTorder; zerosactive
LEFTcolumns first. No newallocation/normalization/tree change. Fullbytesmatchold
nativeandindependentPython acrossranks1/58/64,multitiles/tails/RIGHT257; sixstale
boundariesreject. Focused1PASS1.057s; full1121PASS221.172s (whole221.30s/
RSS180371456B/0swaps),751py_compile(doraise)PASS,momentPASS,diffPASS; no separate
typecheck. ExactsourceCIpending. Scratch42fdf8b CI46458236983SUCCESS1120tests
262.404s/10skips/newworkspacebitwisetest ran/momentPASS. No newmaterialrun or
charge; remaining338.59650650201365s. Next ONEfreshsourcebuild/controlledtiming
selectingbothcandidates afterCIandpricedadmission, no moreoptimizationround
beforemeasurement. Reliablephysicalresponse remainsunproved.


### Fresh paired-candidate owner qualification (2026-11-30)

Versioned builder/makefragments selectbothworkspace/localitysources under
direct-reuse-v1 andrequire19freshcompiles/902cachecontrols/exactplan-console-object
closure/reference libs. Versionedpilot bindsacceptedoldbaseline andcomparesALL
Gentries byhash, plusindependentexistingcontrols; freshfixture executesnewcore
againstoldbaseline anddetectsunsampledGcorruption. 9focusedPASS3.428s; full1130
PASS246.363s (whole246.51s/RSS180371456B/0swaps);755py_compile(doraise)PASS,
momentPASS,3prospectiverecipeblockscompilePASS,diffPASS; no separate typecheck.
ExactownerCIpending. f244c09CI46459919616SUCCESS1121tests263.261s/10skips/newtest
ran/momentPASS. Budgetaudit rehashes348receipts: new41661.403493497986/42000,
historical11357.646588291973s. ONE60sbuildfits338.59650650201365sremaining;
no materialpilot/capincrease/fullsweep/retryadmitted. Audit0.15s/RSS27131904B/0swaps
extraunguarded. See DIRECT_REUSE_BUILD_ADMISSION001.md. No native launch yet.


### Pairedcandidate fresh build staged after source CI (2026-11-30)

Owner0b8d9a2CI46461440391SUCCESS1130tests204.630s/10platformskips, allnine new
build/pilotowner testsran/momentPASS. Publicadmission/budgetaudit0b8d9a2 downloaded
byteverified. Exactstagingrecipe60658terminal0: preflight6.940873708s/34013184B,
whole10.99s/RSS44777472B/0swaps. Freshrootnative-direct-reuse-build-v1-001,
phase direct-reuse-v1,3187pins/publicmanifest. Notlaunched; publish/downloadverify
manifest first. Ledger348/new41661.403493497986s/42000 unchanged. Buildonly
admission; no materialpilot/fullrun/retry/capincrease.

## 2026-11-30 paired workspace/locality pilot

Fresh19-object/902-bitwise-check build accepted; paired64LEFT pilot guard32.8978s
PASS/~988MiB. All7818806 G entries matchbaselinebitwise plusindependentcontrols;
separate persisted3983bindings pass. Whole runtimehigher than30.8854s baseline;
no practical speedup established. Optimizationroundclosed. Full350threceipt
charge published/downloadverified BEFOREreadback; new41706.7020919146/42000s.
See research/DIRECT_REUSE_PILOT_RESULT001.md for exactcosts/scope/failedpreflight
correction. No fullrun/retry/capincrease admitted; scientificgoal incomplete.

## 2026-11-30 saved nonlinear-bound decision

Existing accepted K6576.8774 combined with storedeta planningproxy and earlier
radius requires sufficientq0<=.958798627728632; exactFractions/independent100digit
Decimal endpointsPASS. Notactualeta/root/newinverseK. Currentfixedinverse norm>1.9
is alreadyexcluded. Replacementinverse needs explicit fullspace/nonlineartransport
before more kernels. No newguard;350receipts/new41706.7020919146s unchanged.
See research/CONDITIONING_NEXT_GATE_RESULT001.md for exact costs and limitations.

## 2026-11-30 complete A nonlinear pricing and replacement inverse design

All134807columns yield C_A4598.870481885312 for K_B<=||B||2*C_A. Independent
all269614endpoints and everyell exactreplayPASS. No B norm/eta/root supplied.
Explicitnonorthogonal inverse/BA/defect formulas pass224exact column identities
and8Galerkin/8negativeGram controls. See A_CURVATURE_BUDGET_RESULT001.md and
PROJECTED_INVERSE_DESIGN001.md. No newnativeguard/build/cap increase;350ledger
unchanged. Nextsavedcolumn intervalprototype before fullpass. Goalincomplete.

## 2026-11-30 block inverse arithmetic qualified

Two-block interval helper source379bd7a passed local1135tests,757compile and
moment; exact public CI46468986770 passed1135tests199.486s/10platform skips,
all5newtests ran. Synthetic116direction arithmetic took.15575s for8columns
and2.15435s for256columns; peak60440576B,whole2.51s,zero swaps. Fixtureonly,
not material cost or accepted inverse. Scientificgoal incomplete;350receipt
ledger unchanged,remaining293.2979080853984s. Next prospectively admitted
savedcompleteLEFT-column material prototype with formation/error controls.

## 2026-11-30 streaming complete-column input preparation

Published/download-verified exact recipec9d9579 before execution. SelectedLEFT
columns0/63 each cover67940outputs, actual formedbasis/trueD/Gram/A-squares and
normalization/reduction bounds. 3907bindings; local429059Btile not redistributed.
Whole12.41s/38027264B/zero swaps; maximum projection width3.12991335e-10.
Structural recheck13456Gram entries/disjoint support/order and positiveGram
parent PASS; independent original-kernel column controls still pending. No
inverse/norm evaluated; no nativecalls/guard/build/cap increase;350ledger stays
41706.7020919146s. No physical acceptance. Next independent column controls and
separately registered guarded diagnosticK tile. Scientific objective incomplete.

## 2026-11-30 complete-column diagnostic inverse arithmetic pilot

Six exact original-kernel projection controls and two square controls PASS,
whole9.25s/73383936B/zero swaps. Guarded116direction sparseK arithmetic then
PASS:helper.121275s/23576576B,guard.261733s/23642112B,wholelauncher120.410095s.
Charge444042cf downloaded before four independent exact rational interval
readbacks; persisted repeat matches. Relative widths5.75e-10to4.22e-9 only
for twoLEFTcolumns and diagnosticK. No material inverse/fullnorm/response.
351receipts,new41706.9638246228s,historical11357.646588291973s,remaining
293.0361753772013s/cap42000. Source379bd7a exactCI remainsqualified; no source
changes/build. Guard/caffeinate gone. See PROJECTED_INVERSE_TILE_RESULT001.md.
Next fullbasis remainder/candidate/coverage value-and-cost gate before fullpass.

## 2026-11-30 full116 basis energy threshold

Qualified invertibleQ on actual58directionGrams, commonGram lower
.9999999999991688. Completeprefix96 energyupper71.19626272575324 gives strict
missingtail20 upperthreshold12.583873405581345 for familyFrobenius exclusion.
Tailnotcomputed; no newexclusion/operatornorm/root/physicalresult. Independent
exactcenter/radius116rows/12congruence entries/trace/witnessPASS. Primary12.04s/
55525376B; replay001 wrongroundedproofassertionfailed.61s/28901376B, corrected
publicreplay002 passes2.28s/31801344B;zeroswaps. No native/guard/cap/sourcechange,
351ledger unchanged. Next complete savedG tail20/errortransport, before fullpass.

## 2026-11-30 complete20tail saved-data bound

All134807columns/bothorientations,40exactcontrols and full persistedrepeatPASS.
First16newenergy<=1.77362113 yields112family squaredFrob floor11.81025227>1;
onlythatcertificate excluded. Full116inconclusive:final4directions amplify
savedGuncertainty,2.6356e12tailupper doesnotmeasureactualenergy. Needdirect4
energyupper<10.81025227 forfullfamily exclusion; no suchboundaccepted.
Primary22.80s/50757632B,replay27.18s/51904512B,zeroswaps. No native/guard/cap/
sourcechange,351ledgerunchanged. Wholepublicreplayfilebyteverificationpassed;
naiveinnerfence extractionfailed onliteralbackticks, correctedouterfence matched
sameexecuted85d68b7recipe. See FULL_BASIS_TAIL_RESULT001.md. Nextcost/value
choice direct4data vs sharpernorm route before fullpass. Scientificgoalopen.

## 2026-11-30 powered fixed-preconditioner feasibility

Prioritize bounded complete actions over anotherFrob-only4direction sweep.
ExactI-PkJ0=E^k withfrozenchosenBnew=T B0 (notstreamsolve_small). K2qproxyceiling
.701979; K3q=.8 needsowneta<=5.66633e-9Ry; owneta/q unknown. Proposed137sign
probes twofixedpowers delta<=8.84773e-13 assumesuniformindependent signs and
validactionerrors; no adoptedphysicalconfidence. IndependentDecimal/integer,
28momentfixtures/2032signs/16noncommutingidentitiesPASS. Primary5.43s/40714240B,
replay.03s/17629184B,zeroswaps. No source/native/capchange;351ledgerunchanged.
NextversionedboundedforwardA/Bnewsource+fixtures and partialtiming/errorpilot;
existing13RHSfrozen. See POWERED_INVERSE_GATE_RESULT001.md. Goalstillopen.

## 2026-11-30 bounded forward-action arithmetic

Separate56linebounded_forward_action_v1.f90,1..138RHS/1..32LEFTtiles/two
independentplanes,orderednormalization/reductions andexplicitcompletion. Old13RHS
sourcefrozen; noD/B/P semantics ormaterialerrorproof.5focusedPASS.610s, full1140
PASS290.352s/whole290.68s/RSS179666944B/zeroswaps;758compile/momentPASS. Tests
includeexactdenseunequal/tail andactual138boundarystale/coverage/overflow paths.
Next exactsourceCI thenfrozenBnewaction/error/owner qualification. No material
nativejob/guard/capincrease;351ledgerunchanged. Physicalgoalstillincomplete.

## 2026-11-30 forward action exact CI and bounded memory fixture

Exact39e81ff CI46477299413 SUCCESS:1140tests/10platformskips,5newnativefixtures
ran and momentPASS. Prospectively published89ba2d7 synthetic fullstate138RHS
partial64LEFT controlsPASS:336494592B peak/zero swaps,.64151CPU s accumulation,
1.34621s wholecompile/run. Two148826928B arrays plus34785280B kernel tile;
no material/kernel-generation/fullworkflow timing inferred. Savedsource/exactCI
record and fixture JSON public.351materialreceipts/41706.9638246228s unchanged.
Next frozenBnew action without full RHS copy, then error/owner qualification.
Scientificgoal remains incomplete; unrelatedapps/processes untouched.

## 2026-11-30 in-place chosen frozen preconditioner arithmetic

Traced compact_defect_state.actions/block_resolvent to explicitstoredBnew=T B0;
new84linebounded_frozen_inverse_v1 usesstoredWdirectly,rank64/RHS138bounded,
141312Bscratch/nofullRHS copy. D0distinctfromtrueD; no inverseidentityassumed.
5exactdense/boundary/identity/rejectionfixturesPASS1.309s. Full1145PASS403.070s,
whole403.40s/RSS180387840B/zeroswaps;759projectpy_compile/momentPASS. Initial
recursivecompilefailedonignoredvendorPython2, preserved/correctedprojectscope.
ExactsourceCIrequirednext. Arithmetic/sourceallocation only; noerrorenclosure,
materialowner,norm/root/physicalresponse orfullworkflowmemoryclaim. No native
material/guard/capincrease;351ledgerunchanged. Goalstillincomplete.

## 2026-11-30 saved-factor ordinary action rounding price

Exact6c8039e CI46479926420SUCCESS:1145tests204.089s/10platformskips,5newnative
fixturesran/momentPASS. Public5ab2481saved-factorrecipe and72a1bc1independent
replay byteverifiedbeforeexecution. Independent exactintegerALL23456418factor
entries validates6sideFrobintervals; expandedpropagation givesB-onlyrounding
<=8.991686207430943e-6||y||+2.222758749485078e-162,signvectorupper.00330139405.
Strictnearest/gradual/noFMA/finite/immutablefactorpremises remainowner gates.
Bfactor-onlynormupper177141.805 isconservative,notmeasuredconditioning.
Primarywhole6.19s/41992192B,independent4.51s/43761664B,zeroswaps;savedoverhead.
No A/trueD/input/repeatedEerrors yet;no q/eta/root/physicalresult. Nextcomplete
E-error/paddingpricebeforematerialchainadmission.351receiptledgerunchanged;
remaining293.0361753772013s/42000cap. No livejob/unrelatedapps touched.

## 2026-11-30 complete conditional E-action error and power padding

All134807columns include A-normalization/thermal error,trueDvsD0,multiplication,
orderedforward,Brounding andbothsubtractions. ConditionalEerroralpha
.00011639147484865709,signfirsterror.04273437860902608. OldM-only2steppadding
1.06551 cannotcertifyq<1,butobservedh1/h2 canpriceasharperfixedE3 transport
usingthefixedE2normtestevent. HYPOTHETICALh1=4,h2=.125 =>M2=.783682,
E3error.0364067,h3<.3635933 sufficesq3<=.8. No h/q/eta measured/adopted.
Exactinteger independentallcolumn5weightedtotals,15scalars/60planningfields/
paddingmatch and2noncommutingidentitycontrolsPASS; no tolerance. Primarypublic
79f9bd1 whole7.68s/42500096B; independentbb2fadf.51s/44875776B;zeroswaps.
Savedanalysis only;sourceunchanged6c8039e/qualifiedCI. NEXT versioned138RHS
strictimmutableD0*x/J/E driver+fixtures,partialmaterialtimingadmissionbefore
fullchain. No prematureBnormoptimization;no nativeguard/capincrease.351ledger
unchanged,293.0361753772013sleft. Physicalgoal active/incomplete;appsunmodified.

## 2026-11-30 streamed ordinary E driver qualification

New98linecallbackdrivercomposesqualifiedforward/B,D0*x/J/Esequence;partial
forwardonlydistinctfromfullE,1..138RHS/32tiles/strictarithmeticenvironment.
5focusedPASS1.635s;initial2testoraclefailuresreversedZdenominatorscorrected,
driverunchanged. Full1150PASS263.699s,whole264.05s/RSS184041472B/zeroswaps;
760projectcompile/momentPASS. Exactf15ae07 CI46483230020SUCCESS1150tests
232.741s/10skips,all5newnativefixtures/momentPASS. Sourcegateonly,no material
owner orrunadmission. Nextowneta residualreuseroutebeforeexpensivechain:stored
correctedresidualproxytracesto inverse-correction,notcertifiedBF0. UniformD0
driverdoesnotconstruct nonlinearF0; separatelyqualifiedresidualrequired. Then
immutableowner/build/partialpilotifpricefits.351ledgerunchanged/293.036sleft.
No livejob;scientificgoal active/incomplete;unrelatedappsunmodified.

## 2026-11-30 saved nonlinear occupation uncertainty and residual reuse limit

Roottracedrawnonlinearweights through originalDGEMV/checkpoints,inversecorrection
andblockT. New35lineexactinputweightenclosure4focusedPASS.003s;full1154PASS
248.278s/whole248.60/RSS188973056B/zeroswaps;762compile/momentPASS. Exact
63e43bd CI46484727509SUCCESS1154tests203.788s/10skips,all4new/momentPASS.
Public1c35735recipeboundsALL134807activeweights;8publicb69d1d1 independent
110digitactualcontrolsPASS,payloadhash/paddingverified. Phiinputerror4.92448e-18
small; originalreductioncoarseRerror7.23848e-12timesBfactor177141.805 gives
1.282237e-6Ry allowance,insufficienteta. Notactualerror/certifiedeta.
NEXT pricebalancedSINGLEresidualRHS sharingfirstprobeKtiles versustighterBnorm,
thenqualifyneededsource/owner;do notspendfullchainwiththisbound. ProposedBF0
sidechannel enableslater138thRHS without extraF0kernelsweep;unimplemented.
Savedscanwhole34.04s/49348608B,controls.09s/28491776B,zeroswaps;no nativecalls.
351ledgerunchanged/293.036sremaining,no capexpansion,allhandlesterminal.
Scientificgoalactive/incomplete;unrelatedappsunmodified.

- Balanced residual scalar price001: public prospective recipe31ce8f5 verified
  before execution; conditional B*input-error<=1.4139915918645125e-10Ry,
  about9068x tighter than old bound. Scratch estimate9783360B. Fraction/outward
  and independent120digit Decimal replay PASS; whole.05s/21004288B/zero swaps.
  See research/BALANCED_RESIDUAL_PRICE_RESULT001.md and result JSON. No actual
  eta, source implementation, kernel call, native budget increase or physical
  acceptance; complete residual transport remains open.


## 2026-11-30 bounded balanced product tree qualified

92line arithmetic-only tree component implements priced padded product/sum
order, preserving old probes/material behavior. Exact padded-tree/rounding
controls all1..65 and actual66867/67940; stale/incomplete/excess,nonfinite,
overflow,shape,nearest/gradual,subnormal/zero/restart controls PASS4focused1.260s.
Source ae102ea exactCI46487268923 SUCCESS1158tests203.848s/10skips/all4new
ran/momentPASS;local1158PASS258.170s/whole258.48/RSS184827904B/zero swaps,
763projectPython compile/moment/diffPASS. No separate appbuild/typecheck;
native strict compile/run included. See research/BALANCED_PRODUCT_TREE001.md
and local/public check JSON. Next qualify tile adapter and complete eta
transport before owner/cost admission. No actual eta/root/response accepted,
material ledger351unchanged293.036s remaining; no native job/cap increase,
unrelated apps untouched. Both local handles terminal, clean source review.


## 2026-11-30 feasibility-first reorientation: REVISE

User redirected from elaborate certification to an informative paired physical
feasibility test. See research/PROVISIONAL_FEASIBILITY001.md and three result/
check JSON. Existing2K/8.05K fields,3velocity stencils,explicit constant-RMS and
energy-preserving/per-shift RMS alternatives. Final5.36s/219201536B/zero swaps;
previous pilots4.54/4.99s additional, support audit.32s. Four independent prior
baseline totals reproduced;12focused tests/2Pythoncompile/diffPASS; no fullsuite.
Large14-18%near-Tc constant contrast becomes.37-3.27% when energy profile is
preserved; paired-grid spread~2.84% and1%gap rescale~2%response. No angular
anisotropy discovery/1%accuracy/physical length accepted. Cheapest next test:
explicit same-cell/band/side gap-energy transfer to already-present48/64 response
caches; strict old mapper fails changed support/single assignment. Full goal
ETA unsupported; new-material/cold-start/4K/current/microscopic angular issues
remain. Own prior local fullsuite interrupted139.99s, preserved terminal logs;
old adapterCI46488633112 succeeded independently, not newsource qualification.
No newnativejob/kernel/budgetchange.351material ledger unchanged; unrelatedapps
untouched. New public source uses focused checks/[skip ci] per user efficiency
instruction. Deferred scalar proof artifact preserved locally without adoption.


## 2026-11-30 actual finer-response-grid/interpolation control: signal survives

See research/FINER_GRID_FEASIBILITY001.md/result002/checks001. Existing electronic
32/48/64 fourth-order caches, both actual temperatures, linear/nearest signed
same-cell/band/shift gap transfer. Fixed transported energy-isotropic comparator;
refit/per-shift and unsupported-extension-zero controls explicit. Near-Tc contrast
~3.3%/.4% stable; interpolation sensitivity<.000039pp,extension<.000036pp.
2K tiny negative effect stable. Both-field coarse recovery and allhashes PASS;
3focusedtests/newfilescompile/diffPASS; no fullsuite/nativebuild. Final11.32s/
288915456B/zero swaps, prior10.92s/339116032B extra. Compact arrays reduce peak
14.8% with ALL numerical outputs bitwise identical.256MiBforecast missed honestly;
3GiBcap respected. No newnativekernel/guard/capchange.351ledgerunchanged.
Still need explain~2.9pp near-Tc shifted discrepancy and current/gap/grid physical
limits; fullgoal incomplete. Next existing coefficient-correlation decomposition,
not more indiscriminate response refinement or2K certification. Public summaries/
code only; rawthirdpartydata keptlocal; unrelatedappsuntouched,alljobs terminal.

## 2026-11-30 — authorized scientific pivot

User requested active direction documents be rewritten before execution. Updated the active mandate, specification, roadmap, prompt, state and acceptance gates; marked earlier findings historical without changing their measurements. Preserved pre-pivot active documents in research/archive/20261130_PRE_SRF_*. New question: low-T coupled Nb3Sn–insulator–clean-Nb stability including nonlocal substrate and finite-k modes. Prior art and bounded novelty claim are in research/SRF_RESEARCH_PLAN.md. Native budgets are retained, not reset. No physical stack result or completed stability solver is claimed.

### First execution under the new direction

Implemented isolated streaming periodic Riccati transport and independent clean nonlocal Fourier kernel. Five runs completed in 64.512069209 s including compile; finest same-quadrature transport discrepancy 2.55453e-5 relative. Resource receipts, limits and initial failed tail check are in research/srf/TRANSPORT_QUALIFICATION_001.md. Conservatively charged 70 s including focused native qualification: remaining 223.0361753772 s. Four focused tests passed, Python byte compilation passed, existing committed moment replay passed and git diff --check passed. Broader historical suite was not repeated locally for this isolated path; existing CI runs it on push. Decision: continue to bare-Nb self-consistency, not a coating sweep. No full stability cost estimate is justified yet.

## 2026-11-30 — solver reuse audit and nonlinear reproduction attempt 002

Inspected primary reference supplement/availability, pinned SuperConga build and usadel1 scope. No ready-to-run Mac clean-substrate stability implementation found in bounded audit. Implemented focused half-space Riccati→gap/current→Maxwell→Newton/LAPACK path. Twelve science cases completed in 124.453831583 s including three compiles; maximum numerical RSS 6864896 B; zero swaps. All eight focused tests passed, including independent free-energy normalization and preservation of stale receipts. Exact commands and receipts: research/srf/MEISSNER_002.md. No full local historical suite repeated; required CI follows public push.

Consequential convention check: Bc(T)/Bc(0)=0.9568001076 from real-energy free energy, matching the Matsubara sum. Refined fixed-Qs profile 1.3793363632 Bc(0)=1.4416139299 Bc(T), consistent with the plotted reference scale; headline approximation is not a precise Bc(0)-normalized target. Peak localization and finite-k qualification remain open. Conservatively charged 132 s including focused native checks; retained allowance now 91.0361753772 s. No reset, heavy sweep, installation, outreach or unrelated workload change. Decision: continue to shared linearized Riccati response; do not start coatings.

Final local gate: `OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 -m unittest research/test_srf_meissner.py research/test_srf_transport.py -v` — 8/8 passed (2.585 s); gfortran `-O2 -Wall -Wextra -Werror -fcheck=all` build/link passed through tests. `python3 -m py_compile research/srf/run_meissner_pilot.py research/srf/bcs_reference.py research/test_srf_meissner.py` and `git diff --check` passed. Charge includes prior focused native iterations; full historical suite is delegated to the already configured GitHub CI, with no local duplicate.

## 30 November — bounded stability/stack execution 003 started

User requested all five remaining steps after the legacy 91.0361753772-second allowance was disclosed. Current-turn interpretation, explicitly announced: at most 1,200 seconds additional numerical runtime, one scientific job at a time, inherited 3 GiB cap and unrelated-workload protections. Historical accounting is retained, not reset. This phase is separately charged; it does not grant further expansion. Preliminary bare scan 45.830229 s and coating scan 33.538048 s completed. Independent cell ODE test initially failed because its normal-momentum source divided by mu twice; correction of that test passed all six focused controls in 1.197 s. Full scientific validation remains open. NumPy/Accelerate warnings were independently reproduced without the Fortran library; explicit contractions and LAPACK signed determinants avoid that path without suppressing warnings. Final costs/results follow in STABILITY_003.md.

## 30 November — stability/stack checkpoint 003 terminal

Analytic k=0/finite-k transport, coupled screening and ideal-barrier operators, both bulk controls and three thicknesses executed. Candidate d=3 advantage remains provisional after joint refinement (roughly13–14% vs coating); independent near-Tc depth sensitivity prevents physical qualification. Two refined scans and deepest reference scan timed out; failures and completed traces retained. Warm local reference 33.195s narrows the tested near-Tc mode toward GL but does not close convergence. Recommendation: revise depth controls and resolve reference before more thickness work. No validated scientific goal or material prediction claimed.

Measured science961.991924s; conservative phasecharge1112s including150s development/test allowance; phasecap1200s,88s remaining. Original91.0361753772s consumed, cumulative43020.9638246228s,1020.9638246228s above original42000s under announced current-turn extension. No reset or double-counted legacy remainder. Maximum stageRSS197836800B; allzero swaps. Source/results/cost receipts and exact commands: research/srf/STABILITY_003.md and costs_003.json. Seventeen focused testsPASS; finalexpanded nine-test stability subsetPASS2.680s; bytecompile and diffcheckPASS. Fullhistorical suite runs through requiredCI afterpublicpush. No scientificjobleft; unrelatedworkloads unchanged.

## 30 November — reference checkpoint 004 terminal

Used retained inputs for surface mesh, frequency cutoff, GL-scaled temperature and local root controls; independent finite-element GL reference costs0.272s. Microscopicmode0.8521–0.8549Bc(T) overlapsGL0.8515–0.8535; agreement is not an accuracy bound. Initial discrepancy primarily reduced by mesh placement; previous13–14%lowT advantage remains untested on matched surface meshes. Prepared explicit layer-coordinate transport and seed path, symmetric film grading and substrate grading; defaults preserve published uniform background. A removed seed-node alias caused two test errors during editing; correctedself.nc; final15checksPASS3.351s. No full local suite duplicated.

Actualscience65.644773166s plus18s conservative development/test charge=>84s additional. Prior1112=>1196/1200s,4s remaining. Cumulative43104.9638246228s; originalcap/history retained. MaximumRSS194330624B,allzero swaps; no app/process changes. Newpublicreceipts/code/provenance: research/srf/REFERENCE_004.md and costs_004.json. Nextmatched lowTcontrolpair requires budget authorization; proposed600s ceiling with1–3min/control planning range, not a full-goal cost estimate.

## 30 November — matched-grid checkpoint 005

> **Checkpoint 005:** matched surface-grid and 1.5× depth controls retain an apparent **11.7–12.8%** stack advantage over bulk coating in the ideal clean model. Finer sampled brackets: stack 2.8224–2.8315 versus coating 2.5103–2.5274 Bc,Nb(0). Not a certified error bound or material prediction. [Results, limitations and next test](research/srf/MATCHED_GRID_005.md). New authorized phase charged **441/600 s**, **159 s remain**; no scientific job running.

Science 418.081354792s plus22s development/test allowance, rounded up to441s. New600s extension explicitly proposed and user approved by continue; prior4s not recycled. Cumulative43545.9638246228s. Three completed stages, no timeouts/failures; zero swaps, peak195674112B. Source kernel/defaults unchanged. See raw receipts, source hashes and costs_005.json.

Checkpoint005 final code gate: CI https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46523775924 PASS at86998be;1194tests196.104s, nativecompiler checks and momentreplay. Source/receipts unchanged by this verification note; clean terminal scientific state.

## 30 November — angular/local-wave checkpoint006

> **Checkpoint006:** angular16×16→24×24 and local-wave controls retain an apparent approximately11% separation, but reveal a missed coarse-grid k=2.5 coating mode. Small field shifts do not establish threshold convergence. [Corrected interpretation and next test](research/srf/ANGULAR_006.md). Phase **585/600s**, **15s remain**; no scientific job running.

Science121.258532667s plus22s development/check allowance =>144s charged; cumulative43689.9638246228s. Existing600s phase retained, not renewed. Two completed stages, zero swaps, no kernel/default change, no unrelated workload intervention.

Checkpoint006 final verification: CI https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46525344973 PASS at8fe4155;1194tests256.689s, nativecompiler checks and momentreplay; receipt source/input hashesPASS. No source or numerical receipt changed by this note.

## 30 November — finer angular/local-wave checkpoint007

> **Checkpoint007:** finer36/72-cell,24×24 angular control retains positive sampled signs at Qs7.5 (five waves) and7.5375 (four waves); final upper k=3 check timed out. The lower point remains11.26%above the selected crossed bulk-coating point. No new instability bracket or certified enhancement. [Results and failure](research/srf/FINE_ANGULAR_007.md). New180s phase fully charged; old15s remainder remains separate. No scientific job running.

Explicit user yes authorized180additional seconds. Science171.447041417s; process171.54s; target170s soft-timeout exceeded by1.447041417s during native work and counted. Fully charged180s including8.552958583s overhead allowance; cumulative43869.9638246228s. Peak194576384B,zero swaps. Two profiles,nine mode pairs saved; last mode interrupted. Source kernels unchanged; no unrelated process intervention.

Checkpoint007 final code verification: CI https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46527456902 PASS at e75b30a,1194tests303.108s, required native compilers and moment replay. Scientific timeout remains unresolved; no numerical receipt/source change in this verification note.

## 30 November — local crossing and frequency checkpoint 008

> **Checkpoint 008:** finer-grid 32-frequency local crossing: **2.82638–2.82753**. Doubling frequency cutoff changes a mode sign; a single coating-mode 64-frequency bracket is **2.82426–2.82890**, not a full threshold. Higher-cutoff bulk comparison remains incomplete. [Evidence, timeouts and next decision](research/srf/LOCAL_FREQUENCY_008.md). New phase **595/600 s**, **5 s remain**; prior 15-second remainder consumed separately. No scientific job running.

Explicit proposed ten-minute extension approved by continue: science 574.081755999s plus20s allowance, rounded to595s. Final coating-only retry announced before launch and charged separately to retained15s, closing previous600s phase at600s; no reset. Total additional charge610s; cumulative44479.9638246228s. Three timeout receipts retained, including native overruns; one successful retry. Zero swaps, no unrelated process intervention. See costs_008.json and source/input hashes.

Checkpoint 008 final verification: CI https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46532914392 PASS at b616f97; 1,194 tests in 209.621 s, native compiler checks and moment replay. Source/input hashes PASS for all six receipts. No source or numerical receipt changed by this verification note.

## 30 November — matched-cutoff and neighboring modes checkpoint 009

> **Checkpoint 009:** matched 64-frequency comparison and neighboring modes retain an **11.61–11.79% apparent separation**: sampled stack bracket 2.82426–2.82890 versus crossed bulk point 2.53048. Lower stack state retains positive signs at all tested layer waves and coupled k=0. Not a certified enhancement. [Results and limits](research/srf/MATCHED_MODES_009.md). New phase **402/1,200 s**, **798 s remain**; no scientific job running.

User continue approved explicit proposed20-minute extension, stopping early once informative. Science381.559332500s plus20s overhead allowance, rounded to402s. Cumulative44881.9638246228s; previous5s retained separately, no reset. Both stages completed, zero swaps; no kernel/default change or unrelated workload intervention. Source/input hashes and raw timers: costs_009.json.

Checkpoint 009 final verification: CI https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46535410947 PASS at 8d080a1; 1,194 tests in 257.844 s, native compiler checks and moment replay. Source/input hashes PASS for both new receipts. No source or numerical receipt changed in this verification note.

## 30 November — higher-cutoff and domain controls checkpoint010

> **Checkpoint 010:** matched128-frequency selected-point separation remains **11.60%**; coating signs stay positive and bulk sign negative. A separate 50% domain extension preserves those tested signs and changes fields by less than0.00002%. Observed controls, not a certified enhancement. [Evidence and next reference gate](research/srf/CUTOFF_DOMAIN_010.md). Phase **965/1,200s**, **235s remain**; no scientific job running.

Continuation within existing1200s phase, no renewal. Science542.182681292s plus20s allowance, rounded to563s; previous402s =>965s. Cumulative45444.9638246228s. Both stages successful, zero swaps; no kernel/default or unrelated workload changes. Older5s remains separate. Source/input identities, saved geometry and raw timers: costs_010.json.

Checkpoint 010 final verification: CI https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46538288072 PASS at c5cfb1b; 1,194 tests in 303.955 s, native compiler checks and moment replay. Source/input hashes PASS for both receipts. Kubo v3 reference normalization pointer rechecked; no new numerical reference qualification. No source or numerical receipt changed by this note.
