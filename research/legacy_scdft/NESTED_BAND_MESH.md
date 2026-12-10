# Qualify finer band data without changing gap support

The same rank51gap responds9.15–9.28% differently to the saved32-grid velocity
stencils. Direct48/64cache reuse fails state-layout matching. The next route is
to use finer energies for derivatives at original32coordinates, retaining the
original gap, DOS and quadrature. This page registers only its necessary mesh
mapping control; no derivative or response result is presumed.

## Execution path and bounded implementation

The pinned native `sctk_read_file.read_a2fsave` reads irreducible energies,
coordinates and mesh; `fermisurfer_common.rotate_k_fs` uses crystal rotations to
expand them. `current_geometry.calc_d_xi_q` subsequently indexes periodic
neighbors using i3+n*i2+n*n*i1, and includes the native half-momentum factor.
Input coordinates are Cartesian in2pi/alat; the native fractional conversion is
the dot product with each direct primitive vector divided byalat. XML energies
are Hartree; the serialized SCTK arrays are Rydberg. Confusing either convention
would invalidate a derivative comparison even when the array shapes agree.

`nested_band_mesh.py` reconstructs this index association using only the saved
XML and explicit integer crystal rotations. XML rotations are column-major,
confirmed against the native exported matrices. Only nonmagnetic scalar26-band,
one-atom32/64contexts with explicit inversion are admitted; no time-reversal
symmetry is inferred. Integer mesh matching uses a fixed1e-8scaled tolerance;
overlapping irreducible orbits and incomplete coverage fail. Positive lattice
scale, finite data, nonsingular primitive cell and bounded sizes are enforced.

The representation stores one int32 source index per full-grid point and the
irreducible energies. A64-grid index payload is1MiB; the dense26-band binary64
energy payload it avoids is54,525,952bytes. These are allocations, not measured
RSS. Periodic energy lookup remains by source index and band, with no energy
interpolation, fitted shift or gap mapping.

`nested_band_mesh_bridge.f90` invokes the unchanged, independently brute-force-
qualified `mesh_equivalence.f90`. Its zero-origin grid ordering, coordinate and
rotation stream formats are explicit. The bridge is freshly compiled from
source, checks shapes/trailing controls, writes one-based source indices, and
has no QE/SCDFT runtime or historical-object dependency. Every index must agree
with the separate Python construction; a native failure stops the experiment.
This cross-check does not execute the full SCTK band reader or its tetrahedra.

## Prospective map001, before material outcomes

Three frozen sources: released32, regenerated32 and finer64. The latter two are
bound to the already accepted owning QE serialization results, preserving all
parent XML coordinates/energies/weights. Original failed band-output protocols
remain failed; the separate serializer is the accepted path. The owner compares
all26bands at every irreducible point with the corresponding a2Fsave, tolerance
1e-12Ry, and requires coordinate agreement1e-12 and native rotation-set identity.
No new band calculation, electronic density, kernel, gap or derivative is run.

1896pins/45s/quiet120/3GiB, fresh root and job-only idle-sleep prevention.
Initial staging3.4665678748860955s is separate workflow cost. Chargebefore
25112.686398876216s/25200 leaves87.31360112378388s; worst45 leaves42.3136s.
Estimated below256MiB, unmeasured. No retry, new native material study or budget
expansion. All three exact maps and serialization controls must pass before
using this representation for a future derivative experiment.

## Verification and remaining gates

Focused7testsPASS.641s: independent inversion-orbit enumeration, all four band
edges/active indices, periodic wrapping, nonorthogonal lattice conversion,
column-major rotations, Hartree/Ry conversion, stale/malformed XML/mesh/inputs,
wrong owner/output, and compiled native agreement at every small-fixture point.
Native controls also reject trailing binary/control data before output.368Python
sources compilePASS; moment_refinement exit0. Final full source gate383testsPASS83.270s, including native fixture builds.
No separate configured typecheck;368source compilations and moment replay PASS.

This change is deliberately limited to a demonstrated mapping requirement;
no general interpolation or solver framework is added. The owner retains
explicit false flags for derivatives, gap transfer, conditioning and physical
response. After material mapping qualification, reproduce the native same-grid
velocity/curvature expressions and momentum convention before a nested-mesh
stencil comparison. Finer derivatives alone cannot qualify original DOS,
quadrature, stationary gap error, response functional,2K/4K or1%total uncertainty.

## map001 terminal failure and traced data boundary

Original map001 FAIL2.6861802502535284s/41959424B individual peak. All1896pins
unchanged. The owner stopped at `XML/native point counts differ` for released32,
before any case directory, accepted map, derivative or response was produced.
The source10c1f33 CI46199780930PASS does not make this material protocol pass.
Preserve nested_mesh001_failure.json and all original bytes.

The released XML is a band calculation with1024points; its accompanying native
32-grid a2Fsave has897irreducible points. They are distinct point sets. This is
not failed native serialization and neither dataset is discarded. The generated
32pair has897/897points; generated64has6273/6273. Existing band and serializer
receipts/whole-shared-point controls establish that latter relationship.

Technical root cause: context() treated XML band rows as the dense data for all
three cases. That assumption is false for the released input bundle. In simple
terms, it read energies from the wrong table. Do not truncate, interpolate,
relax count checks or pretend the1024rows serialized to897rows.

## Explicit native-dense source variant and prospective native001

native_dense_band_mesh.context explicitly reads energies and coordinates from
native a2Fsave in Rydberg; the XML validates the lattice/nonmagnetic26-band
symmetry metadata. Its old XML band rows remain a separate reference. The new
nested_mesh_native_run owner checks the generated32/64XML against serialization
at every point, while recording that the released XML is geometry metadata only.
This is an explicit source role by named case, not a fallback on failed matching.
Original mapper/owner remain frozen. The regression supplies different XML and
dense row counts and energies to prove the correct data source and units.

For the released case, require all897native dense coordinates to match the
regenerated32control and all897regenerated32points to match64, each within the
already registered1e-6Ry absolute energy criterion without a fitted offset.
These are shared-input consistency checks, not accuracy at new64points. All
three full index maps still must match the independent native bridge exactly.
Native full SCTK initialization, derivatives and physical response are not run.

New scientific-value/resource decision: qualify the corrected, explicit input
path because same-gap stencil sensitivity9.15–9.28% remains unresolved and the
new mapping avoids unqualified gap transfer. Prior failure identified an input
selection error at2.686s/40.016MiB, not excessive kernel cost. Admit only a new
fresh-root native00145s/quiet120/3GiB control after final source verification;
no automatic rerun of failed map001, no kernel study or budget expansion.
Charge25115.37257912647s/25200 leaves84.62742087353035s; worst45 leaves39.6274s.
Inputs remain prospectively pinned; actual count and terminal costs follow.

Corrected native001 staging:1906pins,2.696966958232224s separate workflow.
Finalsourcegate387testsPASS79.110s, including native bridge/fixtures;372Python
compilePASS,moment_refinement exit0,diffcheckPASS. No source changed aftergate.
Publish explicit-source protocol and originalfailure before launching native001.

## native001 terminal mapping qualification

TerminalPASS5.587206999771297s,119046144B individual peak (113.53125MiB),
sampled group110215168B.1906inputpins/1929accepted closurepins, owner/cwd/
manifest/guard/receipt/readback/output bindings PASS. Sourceef19c72 public
CI46200358343PASS;387localtestsPASS79.110s/372Python/nativefixtures/moment.
No source changed after finalgate. Original map001 remains failed.

| Source | Irreducible points | Expanded points | Native/Python indices |
| --- | ---: | ---: | --- |
| Released32 native dense data | 897 | 32768 | All match |
| Regenerated32 native dense data | 897 | 32768 | All match |
| Finer64 native dense data | 6273 | 262144 | All match |

All327680indices match. Generated32/64XML-to-serialization energy errors are
exactly0 for all26bands at every supplied point, with strict coordinate checks.
The released1024point XML was used only for lattice/symmetry metadata; its band
rows were not substituted or compared as if they were the897dense rows.

All897released/regenerated32shared points agree within4.151893149284547e-7Ry;
all897regenerated32/64shared points within7.366036669509413e-10Ry, both beneath
the pre-existing1e-6Ry criterion, without a shift. These are data-consistency
checks, not independently bounded band-energy or derivative errors. Division
by a stencil step can amplify energy differences; carry that issue into the
next control rather than interpreting energy agreement as response accuracy.

The64map payload is1MiB and energies remain irreducible. Measured113.53MiB
includes Python/native workflow; it is not a same-workload speedup or memory
comparison with another study. No dense26band expansion, new DFT calculation,
QE tetrahedron runtime, kernel, gap transfer, derivative or response ran.

Charge25120.95978612624s/25200 leaves79.04021387375906s. No further numerical
run or budget expansion admitted by this result. Next qualify exact same-grid
native velocity/curvature and momentum factors against this representation;
only then register finer-band derivative stencils at original32coordinates.
The physical response goal and1% uncertainty requirements remain open.

## Native derivative trace before the next admission

Verified the retained pinned native `SCTK/src/sctk_ini_delta.f90`
`calc_d_xi_q`, the generated fourth-order `current_geometry.f90`, and
`SCTK/src/sctk_stdin.f90` lines 212–213. These establish conventions,
not a new material derivative result:

- Full-grid indexing is zero-origin `(i1,i2,i3)` with i3 contiguous and
  periodic modulo in every stencil. Native band energies are Ry.
- With fractional reciprocal-coordinate q, the second-order directional
  output is sum_i n_i (E(k+e_i)-E(k-e_i)) q_i / 4.
  The fourth-order diagnostic replaces only the first derivative, yielding
  sum_i n_i (-E(k+2e_i)+8E(k+e_i)-8E(k-e_i)+E(k-2e_i)) q_i / 24.
- Curvature is unchanged between those variants. Its diagonal is
  n_i^2 (E(k+e_i)+E(k-e_i)-2E(k)). Its off-diagonal for i,j is
  n_i n_j [(E(k+e_i+e_j)+E(k-e_i-e_j))/2
  -(E(k+e_i)+E(k-e_i))/2-(E(k+e_j)+E(k-e_j))/2+E(k)].
  Native `d2_et` is q^T C q / 8. The unshifted response variant preserves
  the original energies while the finite-Q routine adds that shift.
- stdin converts to Cartesian inverse Angstrom separately:
  `qvec = matmul(bg,q_fflo)*tpiba/BOHR_RADIUS_ANGS` and
  `qnorm = sqrt(dot_product(qvec,qvec))`. Raw fractional q components
  therefore cannot be substituted for Cartesian normalization.

Next implementation should compare an independently written lazy lookup
against the extracted native routine on the SAME grid first, including mixed
q directions, periodic boundaries and nonorthogonal lattice conversion.
Compare every output, not just aggregate response. Use a small analytic
periodic fixture to expose axis/factor errors independently of native code;
include stale-grid rejection. The material pilot should use the original32
mapping before testing64 energies at the original32 nodes. Retain immutable
gap/DOS/quadrature support. This is a proposed verification sequence, not an
admission or a claim that the response error has decreased. No derivative
job ran during this trace; numerical ledger and remaining79.0402s unchanged.

## Lazy derivative evaluator: analytic fixture qualification

`nested_band_derivatives.directional` evaluates the two native velocity
stencils and unchanged mixed/diagonal curvature through the already qualified
periodic lookup. It returns native-convention directional energy and quadratic
shift in Ry, not Cartesian velocity or physical response. The reason for this
separate helper is to change derivative data without changing the gap support
or allocating full dense multiband energies. Existing pinned helpers stay intact.

Three focused tests pass. A sum of independent periodic Fourier modes supplies
closed-form **discrete stencil symbols**, checking both orders at all512points
with a mixed-sign direction and translated periodic coordinates. Modes couple
multiple axes to exercise mixed curvature. Separate controls check linear and
quadratic momentum scaling, zero direction, exactly unchanged curvature between
orders, changed mesh dimensions, incomplete/stale maps and invalid controls.
This establishes analytic fixture agreement only. Full material native output
comparison remains required before using finer-band stencils in the response.
No native material run or budget expansion is admitted by these tests.

## Compiled pinned-native synthetic derivative control

New `native_derivative_bridge.py` extracts only `calc_d_xi_q` from the exact
pinned SCTK revision4bc883e5dfd8a2b38f47f2cb6efba26b773d5b33, SHA256
2cc0458b5c98016567919d8d0c6d60cc2438f5a4e07c5e1ed43f8021e2305d80.
An attempted older retained-tree source was correctly rejected by that hash;
the exact24667byte source was retrieved and verified instead. Its license
notice is retained in generated ignored source. No unlicensed source copied
into the public tree. Native arithmetic and finite-Q energy shift are retained;
the fourth-order variant changes velocity only using the frozen transformer.
Tiny substitute modules provide only arrays/dimensions; this is not fullSCTK.

Reproduction after obtaining the pinned file:

```
python3 research/native_derivative_fixture.py PATH_TO_PINNED_SOURCE FRESH_ROOT
```

Both variants compiled with gfortran16.2 `-O2 -ffp-contract=off -fcheck=all`.
At every8^3point and both bands (1024states/order), mixed-direction velocity,
quadratic shift and shifted energy match independent lazy lookup. Order2 max
errors respectively2.22e-16/4.44e-16/8.88e-16Ry; order4
4.44e-16/4.44e-16/8.88e-16Ry, all below1e-12Ry. Public
`native_derivative_fixture001_result.json` records output/source identities.
This is synthetic fixture work, charged separately from material native ledger;
no material derivative, gap, kernel or response ran and no budget expansion.
The prior analytic Fourier-symbol check is independent of this native agreement.
Next register and bound the original32 material comparison before finer data.

## Original32 sampled material derivative admission

Scientific-value decision: before finer energies affect the fixed-gap response,
verify that native/lazy arithmetic agrees on the released32 material bands.
Synthetic controls cannot expose actual mesh/data ordering mistakes. Existing
all-index material map agreement and analytic/native fixture checks make a
fixed sampled arithmetic comparison sufficient for this implementation control;
it is not an all-state material comparison or derivative convergence bound.
No new DFT/kernel/gap work is needed. This is cheaper than response rebuilding.

Register512points `(i,j,k)` with each coordinate0,4,...,28, all26bands, mixed
fractional direction(.31,-.7,.23), bothorders. Check d_et,d2_et and shifted
energy against separately compiled pinned native arithmetic, maxabsolute error
<=1e-10Ry peroutput/order. Tolerance covers operation-order roundoff only;
it is not a scientific accuracy bound. State dimensions/indexing/pins unchanged.
The native reference has a6,815,744byte dense energy array; the lazy evaluator
does not. Expected workflow below256MiB/<20s, hard60s. Use normalpressure120s,
3GiBguard, freshroot native-band-derivative-001;1937pins. Staging2.624749s is
separate workflow cost. Nativebuild/output source stays ignored.

This registers at most60s against remaining79.04021387375906s, with worst-case
19.0402s left and no admitted total expansion. Any mismatch/inputchange/pressure/
cap/deadline stops own group; no automatic rerun. Launch only after final source
checks and public prospective publication. No physical/1%/gap acceptance follows.

## Original32 sampled derivative001 terminal result

GuardPASS5.9222021251916885s; individualpeak93634560B(89.296875MiB), sampled
group87343104B.1937inputs and1971acceptedclosurepins; source7437da5 public
CI46201599148PASS. Final393testsPASS76.260s/379Pythoncompile/moment/native
fixtures/diffcheckPASS. No source changes aftergate. Manifest/command/cwd/
guard/receipt/watch/readback/output identities and all inputpins certified.

For bothorders, all26bands at512registered points were compared (13312states
perorder out of851968). Velocity maxerror1.1102230246251565e-16Ry(order2),
2.220446049250313e-16Ry(order4); curvature and shiftedenergy errors each
3.552713678800501e-15Ry. Every registered1e-10Ry control passes. This does
not cover every material state or establish a derivative error bound. Native
reference alone expands6.5MiB energies; lazy evaluator does not require it.

The synthetic Fourier controls, compiled pinned-native synthetic comparison,
all-index material map agreement and this material sampled comparison now
support using the lazy stencil representation for the next refinement test.
They do not explain away the9%stencil response sensitivity. Next change only
energy lookup spacing using finer64bands at original32nodes, with existing
gap/DOS/quadrature heldfixed. Register validity checks/error interpretation
before the run; do not transfer the gap into an incompatible finer cache.

Charge25126.881988251433s/25200 leaves73.11801174856737s; no next numerical
run or budget expansion admitted. No newDFT/kernel/gap/response was run.

## Velocity-only refinement execution path prepared

Traced `velocity_moment_probe.f90`: direct calc_d_xi_q feeds fine DOS-weighted
first/second velocity moments; later compute_dosk independently calls the same
calc_d_xi_q. Native store_d3k also interpolates global d_et in its single-state
branch (retained source lines560–561). Therefore changing only the top-level
probe arrays would leave its consistency check and single-state behavior
inconsistent. This is the root requirement for a shared replacement point.

`nested_velocity_geometry.generate` now injects a mandatory velocity input at
the END of the pinned native calc_d_xi_q, after its OpenMP loop. It retains
unshifted coarse energies and original coarse curvature exactly; both direct
and compute_dosk callers see the same new d_et. Old source remains immutable.
The loader reads directly into d_et: no second dense velocity allocation.
Cubic-grid shape, source/coarse mesh relationship, order4, exact fractional q,
payload size/finiteness and no trailing controls are enforced. Changed data
provenance must additionally be rejected by the eventual pinned run owner;
these file controls alone do not certify where velocity values came from.

Two focused tests pass, including a compiled loader: exact Fortran array order,
same-grid and nested-grid schemas, stale version/grid/direction/order, extra/
missing bytes, trailing controls and NaN rejection. Generator tests prove its
only changes are the import, cubic-domain check and velocity call; et/d2_et are
preserved. It has not yet been linked against the full response libraries or
run on material inputs. Native same-grid replay must reproduce the old moments,
DOS/curvature/state layout before accepting a finer-velocity replay.

Next source/build slice: generate all26band velocities at original32nodes
from qualified native32 energies (control) or native64 energies (refinement),
with correct fractional step32/64 and original q=(1e-12,0,0). Pin generated
payload, lattice/bands/q and source parent. Build a separate executable using
this geometry plus the loader; reuse qualified public libraries. First compare
same-grid cache/support bitwise where unchanged and moments within roundoff;
then admit finer-data cache runtime, holding original gap/DOS/curvature fixed.
The reference original32 native cache run took39.619s/~189MiB. Current73.118s
remaining cannot silently promise both new full cache runs plus setup. Record
actual forecast/value and any justified cap expansion before launching them.
No numerical run or budget expansion is admitted by this source preparation.

## Payload writer and separate build admission

`nested_velocity_payload` evaluates order4 velocities directly from the qualified
irreducible-energy lookup. At original node p it samples source node p*fine/coarse
with stencil steps +/-1,+/-2 on the SOURCE grid and prefactor fine. It retains
all26bands, including the native single-state branch outside the two Fermi bands.
For the actual q=(1e-12,0,0), only four x-neighbor lookups per state are needed;
no curvature is computed unnecessarily. Output is one6.5MiB original32velocity
array, not a dense64energy expansion. This is a structural memory description,
not measured workflow RSS. Exact provenance belongs to a future pinned run.
Tests compare same-grid values with the qualified general stencil and nested
values with independent Fourier symbols; output order/freshness/stale grids pass.

New `build_nested_velocity_response` and dedicated makefile generate geometry
from the pinned local source and compile the loader BEFORE its dependent module.
The old builds remain unchanged. Parent executable/capacity and all source/
archive/module identities are checked. Mocked build tests cover freshness,
unchanged parent and wrong source rejection; actual full link remains pending.

Scientific-value decision admits ONLY a fresh source relink in
nested-velocity-build-001 after final checks/publication. Needed to enable a
controlled same-grid replay; synthetic loader tests cannot establish actual
QE module compatibility. Reuse qualified source-built public libraries; no new
DFT/kernel/gap/runtime response. Prior analogous relink1.654s/~103MiB suggests
<5s/160MiB; cap20s/3GiB,120continuousnormalpressure.2490pins staged3.402762s
separate workflow. Charge remains25126.881988251433s/25200; worstcase20s leaves
53.118s. No budget expansion or material cache run admitted. A successful link
still requires same-grid reproduction before finer-velocity interpretation.

## Nestedvelocitybuild001 terminal source-link qualification

GuardPASS1.4526352500542998s, individualpeak108199936B(~103.19MiB), sampled
processgroup1392640B (shortcompiles undersampled; not simultaneouspeak bound).
2490inputpins/2507acceptedclosurepins. Fourfreshcompile commands and one link
match the four expected sourceobjects; each compile uses ffp-contract=off and
fcheck=all. Generatedgeometry exactly matches pinned source generator; every
library/module/source identity, exe/buildlog hash, owner/manifest/receipt/watch/
readback/output binding checked. ExecutableSHA
7db926bb046ce6d9e44530524129da0b0c7d3650b18afd01cbafc4547384ca7c.

Source7815134 CI46202401953PASS;400localtestsPASS72.638s,385PythoncompilePASS,
moment_refinement exit0,diffcheckPASS; no separate configuredtypecheck. No source
edits aftergate. Public `nested_velocity_build001_result.json` binds outputs.
This qualifies source-link compatibility only. Runtime payload compatibility,
same-grid cache reproduction and finer-grid derivative sensitivity remain open.

Charge25128.334623501487s/25200 leaves71.66537649851307s. No next run admitted.
Next pin samegrid velocity payload and run original32cache; compare all unchanged
DOS/curvature/energy/assignment fields exactly and velocity moments to roundoff.
Only then use64energies at original32nodes. This preserves originalgap support;
it does not import incompatible64gap/cache layouts or fit a response factor.

## Bounded resource decision: velocity isolation controls

Per TWO_WEEK_GOAL_PROMPT.md resource policy (four-hour pilot expandable toward
sixteen cumulative hours on a credible measured path), expand the admitted cap
from25200s to26100s (7h15m), not to the full16h allowance. Current charged
25128.334623501487s leaves971.6653764985131s under this narrower cap.

Evidence supporting return: source-only full stationary8.05K gap exists; gap
basis38->51 changes response only3–4ppm, but holding that gap/support fixed while
changing native velocity stencil changes response9.15–9.28%. All mesh indices,
analytic stencil symbols, pinned-native synthetic and sampled material arithmetic
are now checked. A velocity-only full response-cache relink is built at1.453s/
103MiB. Prior original32cache runtime39.619s/~189MiB provides an actual baseline.
Thus the next experiment isolates a dominant numerical uncertainty with existing
bands; it does not require another DFT/kernel/gap run or incompatible gap mapping.
Existing full-grid refinement results mixed quadrature and velocity changes and
cannot answer this narrower causal question. Further synthetic tests cannot.

Authorize only one same32payload/controlcache and, conditional on reproduction,
one64payload/fixed32supportcache plus strict readback/candidate contraction.
Forecast two~40scaches, two<15spayloads and shortreadbacks:~2min measurednative
work expectation, with bounded uncertainty; ceilings30s/payload,90s/cache and
20s/readback (<5min combined worstcase). Stop on stalecontext/mapping/unchanged
field failure, numericalmismatch, pressure/memory/disk caps or deadline. No
automaticrerun, temperature/kernel study or further expansion admitted. No claim
that two spacings establish1%convergence: a result may instead reject this path.

First admission: nested-velocity-prepare32-001,2509pins,30s/quiet120/3GiB,
all851968finite velocities at original32nodes,source32/order4/q=(1e-12,0,0),
6.5MiBpayload. Staging3.664222s separateworkflow. Then pin payload into a fresh
samegrid nativecache run. Nativecache must reproduce DOS/curvature/xi0/dx0/
assignment indices and weights exactly; velocity moments and assigned dxq may
differ by at most512eps times the global maxabs of each compared field. This
absolute field-scale bound admits arithmeticorder roundoff, not a changed
support/response. Require original native consistency and second-moment/direct
reference conservation controls too. Only a passed samegridcontrol permits64.

## Same32 payload terminal and cache runtime admission

prepare32_001 guardPASS8.031893291510642s,49872896B individual/samplegroup
(~47.56MiB),2509input/2517acceptedclosurepins. All851968velocities finite;
6,815,744byte array,32->32,order4,q=(1e-12,0,0). Source468976d public
CI46202906056PASS;401localtestsPASS105.884s/387Pythoncompile/moment/diffcheck
PASS; no source changes aftergate. Charge25136.366516792998s/26100.

Fresh control32_001 staged with2521pins; staging0.037259s separate workflow.
Consumes this exact payload and separate source-built executable, originalpublic
inputs/native32bands, no finer data or candidate changes. Prior39.619s/189MiB
cache gives <50s/230MiB forecast, hard90s/3GiB/quiet120. Registered samegrid
unchangedfield/roundoff/nativecontrols above must all pass; preserve baseline.
No64payload/cache yet admitted operationally until this control readback passes.

## Same32 velocity-input cache terminal: exact reproduction

control32_001 guardPASS43.812401708215475s; individualpeak132661248B
(~126.52MiB),sampledgroup123289600B.2521input/2535acceptedclosurepins;
owner/manifest/pins/receipt/watch/readback/output identities all checked.

Every raw AND averaged cache field is BITWISE identical to the retained
public-fourth-response32-001 baseline: xi0,dx0,DOS,firstmoment,secondmoment,
curvature. Every assignment array is exactly equal too: xi0,dx0,xi,dk,dxq,
d2xq,kindx,bindx, including padding. Dimensions/physicalscales/symmetry match.
All registered velocityroundoff bounds therefore pass with ZERO differences.
Native consistency and second-moment/direct fine-reference conservation controls
pass via the unchanged reader. This establishes baseline reproduction through
the shared velocity-input path, including single-state assignment behavior.
No gap changed and no finergrid data entered this control.

Source468976d CI46202906056PASS;401localtestsPASS105.884s/387Pythoncompile/
moment/diffcheckPASS; prospectiveprotocol57e6e94 CI46203172164PASS. No source
changes aftergate. Public `nested_velocity_control32_001_result.json` binds all
compared fields and output identities. Peakmeasurements describe this execution;
they do not establish a controlled wholeworkflow memory improvement.

Charge25180.178918501213s/26100 leaves919.821081498787s. Conditional64route
is now eligible under the recorded resource decision: generate64energy velocity
stencils at original32nodes, originaltinyq/all26bands, then freshsame32cache.
Require unchanged DOS,coarsecurvature,energy/assignment support exactly; velocity
changes are the intended experimental variable. Replay the unchangedrank51gap
only after strictsupport checks. The9%stencil discrepancy/1%physical goal remain
unresolved until refinement results and justified error analysis are available.

## Isolated finer64 velocity result on the frozen rank51 gap

The preparation/runtime/replay chain is terminal and passed. No new source was
written for these runs; previous401testsPASS105.884s/387Pythoncompile/moment/
diffcheckPASS remains the source gate. ProtocolCI46203847449 and replay
CI46204134154PASS; earlier sourceCI46202906056PASS.

| Stage | Guarded time | Individual peak RSS | Input/accepted closure pins |
| --- | ---: | ---: | ---: |
| 64band velocity preparation | 6.883621791s | 96321536B | 2535/2543 |
| Fixed32support cache | 36.388409875s | 207536128B | 2548/2562 |
| Same rank51gap replay | 1.028057291s | 182665216B | 2562verified |

All original DOS,curvature,xi0,dx0,assignedxi,dk,kindx,bindx and symmetry stayed
exactly unchanged. Only first/secondvelocitymoments and assigneddxq changed.
Native consistency and secondmoment/direct fine-reference conservation passed.
The separate **35file** scientific-cache manifest is pinned within fullprovenance;
it ensures the existing reader selects exactly this cache's executable. Strict
gap/cache assignment, resolvedlabels/weights and orbitclosure passed. The native
single-state branch also uses the refinedall26band velocity; it was not frozen
artificially to its previous numbers. The gap file itself stayed unchanged.

| Conditional response | Paired quadrature0 | Paired quadrature1 |
| --- | ---: | ---: |
| Original32 second-order velocity | 0.000102113562535 | 0.000099356508636 |
| Original32 fourth-order velocity | 0.000111585949280 | 0.000108444893960 |
| Finer64 fourth-order velocity at32nodes | 0.000111027364166 | 0.000107916699066 |
| 64fourth vs32fourth | -0.500587321% | -0.487062945% |
| 64fourth vs32second | +8.729302367% | +8.615631273% |

Thus halving the fourth-order velocity spacing changes these fixed-support
responses by about0.5%, much less than the previous~9%second-to-fourth stencil
change. This is evidence about velocity sensitivity, **not** an upper bound on
remaining derivative error or a demonstration of fourth-order asymptotic scaling.
No fittedoffset, massfactor, gaptransport or response normalization was applied.
The values are conditional discrete response diagnostics, not certified physical
stiffnesses/penetration depths. Shared-input refinement is not independent
experimental agreement.

The two native pairedquadratures still differ by2.841515823% of theirmean,
versus2.855104560% before. Computed averaging-bound fractions are
1.599509207e-6/1.776485328e-6 (~1.60/1.78ppm), conditional on the frozen computed
gap/coefficients and not intervalcertificates. These smaller diagnostics do not
explain the2.84%pairedspread or meet the registered1%uncertainty requirement.
Do not average the pair and call it converged, extrapolate from two spacings,
or continue costly finerDFT solely because the oldersecond-order result differed.

Current guarded/nativecharge25224.479007459096s/26100 leaves875.5209925409035s.
Preparation/pinvalidation/readback/staging/quietwait/sourcechecks have additional
workflow costs; this ledger is not end-to-end accepted physical-result cost.
The conditional32/64velocity experiment is now complete. No further numerical
run or cap expansion is admitted. Next source-only diagnostic should reconcile
the paired-grid discrepancy into commonenergy/band, thermalvelocity-squared and
curvature contributions, including the native single-state branch, and reproduce
both existing totals. That decomposition can locate what a further convergence
control would need to resolve before admitting another material calculation.

## Paired-grid decomposition admission

Trace: qualified reader uses thermal*rawsecond + curvaturecoefficient*rawcurvature
on resolvedstates, plus actual assignedvelocity/curvature/weight for native single
states. The new decomposition preserves exactly those terms and gaps, grouped by
side,band,xi label and fixed |beta*xi| windows <=1,(1,10],>10 with energy sign.
Native single-state rows aggregate by window/band, not an invented common xi.
Signed quadrature terms remain signed; these are not probabilities/errorbars.

The existing reader first requalifies receipt/state mapping/labels/weights/orbits.
New output must reconcile both saved combinedrawsecond totals within
64eps*sumabsolute individualthermal/curvatureterms. It does not fit or alter a gap.
Synthetic tests exercise resolvednodes, negative single-state weight, asymmetric
gap, two termtypes and changed/missing support; separate stiffnessstate-sum check.
Old pinned source stays unchanged. No causal explanation is accepted just because
a grouped contribution is large: this is localization for the next control.

Value decision admits only this algebraic readback after sourcechecks/publication:
the2.84%pairedspread remains above1% while velocitystep effect is~0.5% and gapbasis
change ppm. Cheaper than another DFT/kernel/response run, and saved totals alone
do not identify energy/band/term localization. Priorbase replay1.028s/174.2MiB;
forecast<5s/256MiB,hard20s/3GiB/quiet120. Cap26100unchanged,charge25224.479007459096s.
No other material/convergence run or budgetexpansion admitted. Sourcegate pending.

## Paireddecomposition001 terminal result

GuardPASS1.2301039998419583s, individualpeak182140928B(~173.70MiB),sampled
1245184B(shortjob undersampled).2570pins unchanged, exactowner/command/cwd/
manifest/receipt/watch/readback identities verified.378groupedrows cover all
native states including signed singlebranch terms. BOTH totals reconcile
**exactly** with the previous qualified replay:0.00011102736416628257 and
0.00010791669906579992. Registered64eps absolute-termsum bounds were
1.579397810e-18/1.534994860e-18; actual reconciliation difference0.

Sourcef013923 CI46204732651PASS;404localtestsPASS74.996s/389Pythoncompile/
moment/diffcheckPASS, nativefixtures included. No source changes aftergate.
Public `paired_response_decomposition001_result.json` includes all378rows and
band/branch/energy/term summaries with receipt/input/rawoutput bindings.

Signed paired difference:3.1106651004826527e-6. Its decomposition:

| Component | Signed difference | Fraction of net difference |
| --- | ---: | ---: |
| Thermal velocity-squared term | 3.110666286619467e-6 | 100.000038% |
| Curvature term | -1.186136813674889e-12 | -0.000038% |
| Band7 (all terms) | 3.304194965682454e-6 | 106.221495% |
| Band6 (all terms) | -1.934888345495277e-7 | -6.220176% |
| Native single-state branch (all bands) | -4.103065027760333e-11 | -0.001319% |

Over99.99% of the signed difference lies in |xi|<=10kBT. Both energy signs
contribute similarly; this is not a far-energy-tail or curvature-dominated
discrepancy. Percentages above100 and negative offsets are cancellations in
signed sums, not probabilities. No confidence/error attribution is implied.
The result is algebraic localization on this fixedgap/cache, not proof of the
physical cause of nonconvergence. The pairedspread remains2.8415%, uncertified.

Inference for next control: concentrate on band7's near-Fermi gap/thermal
coefficient weighting and angular moment correlations before another denseband
calculation. A useful exact follow-up can group commonenergy/band and compute
per-side DOSweightedmean coefficients, momentmarginals and centered-product
residuals. The paired product difference splits symmetrically into commonmean
coefficient times momentdifference, commonmean moment times coefficientdifference,
and centered-product difference. Preserve signedrawmoments, do not divide by
a possibly cancelling velocitymoment sum, and reconcile the whole response.
That control can locate whether mean gapweight or angularcorrelation dominates;
it still cannot certify a refinedgap solution or physical response.

Charge25225.70911145894s/26100 leaves874.2908885410616s. No further numerical
run or budgetexpansion admitted. Wholeworkflowcost includes additionalstaging/
readback/tests/quietwait beyond guarded ledger. Full scientificgoal remainsopen.

## DOS-centered coefficient/moment split admission

For each resolved energy/band/side, define mu as the coefficient's mean under
positive native DOS quadrature weights (averagedDOS*dx0). Keep response moments
M signed: normalized rawsecond for thermal, rawcurvature for curvature. Then
R=mu*sum(M)+sum((coefficient-mu)*M). No division by sum(M) is used. For a bin
present on both sides, the paired product difference splits exactly as
mean(mu)*(sum(M0)-sum(M1)) + mean(sum(M))*(mu0-mu1) + centered0-centered1.
The first two means are symmetric arithmetic means of the two side quantities.
Unmatched energy bins retain their full signedresponse separately, with no
invented zero mean. Native single-state contributions are carried independently.

This centering convention is fixed before reading material outcomes. It measures
mean THERMAL COEFFICIENT differences, not simply mean gap (coefficient is nonlinear
in gap). Shares depend on the declared DOS centering; they are not causal error
probabilities or an isotropic selfconsistent gap. The frozen gap and data stay
unchanged. Existing reader requalifies mapping and both response totals first.
New per-bin product identities and overall totals/difference must reconcile.

Three focusedtestsPASS: signed/cancelling moment sums, side reversal, DOSweight
rescaling, isolatedmean/moment effects, unmatched bins, invalidpositiveweights,
and actual nativeenergy/band/side layout/singlebranch exclusion. Nextonly20s
readback/quiet120/3GiB admitted afterfinalsourcegate/publication; priorcomplete
decomposition1.230s/173.7MiB, forecast<5s/256MiB. This can distinguish marginal
moment changes from mean gapweight/centeredproduct differences without another
material solve. Cap26100unchanged,charge25225.70911145894s. No other numerical
run or expansion admitted; this algebraic diagnostic cannot establish1%accuracy.

## Coefficientmoments001 terminal: discrepancy follows gap weighting

GuardPASS1.4157124585472047s, individualpeak181583872B(~173.17MiB),sampled
1441792B (shortjob undersampled).2572pins unchanged; exactmanifest/owner/
command/cwd/receipt/watch/rawoutput binding checked.330commonenergy/band/term
rows reproduce BOTH qualifiedtotals **exactly**. Each pairedproduct identity
and the summedcomponents reconcile within their registered roundoff bounds.
No unmatchedenergy contribution occurred. Source1c1a3d0 CI46205365605PASS;
407localtestsPASS86.811s/391Pythoncompile/moment/diffcheckPASS, nativefixtures
included. No source changes aftergate. Publicpaired_coefficient_moments001_result
contains allmeans,moments,centeredterms, identitybounds, sourcepins andreceipt.

| DOS-centered component | Signed difference | Fraction of net difference |
| --- | ---: | ---: |
| Centered coefficient–moment product | 2.292300739394474e-6 | 73.691660% |
| Mean coefficient | 8.183079139512264e-7 | 26.306526% |
| Raw moment marginal | 9.747778722446290e-11 | 0.003134% |
| Native single-state branch | -4.103065027760333e-11 | -0.001319% |
| Unmatched energy bins | 0 | 0% |

Band7's thermal momentmarginal difference is-3.51e-21, negligible here. Its
mean-coefficient and centered-product contributions are respectively7.11283e-7
and2.59291e-6 (22.866%/83.355% of total netdifference); band6 partially offsets
those contributions. Thus the alreadyqualified momenttotals agree while the gap
coefficient weighting across angularstates differs. This does NOT prove which
quadrature is accurate or that the underlyingkernel/gap discretization is valid.
The coefficient means are nonlinear gap-dependent thermal means, not mean gap.
Shares depend on the stated DOScentering and may cancel; not causalprobabilities.

Decision: stop chasing finer electronicbands as the immediate explanation for
this pairedspread. Next inspect the actual angular gapstate/operator/input
construction and whether released electron–phonon/Coulomb data support a finer
angular grid. Moment-only responsecell refinement is not automatically a valid
refinedequilibriumkernel: trace read_elph, nq/k grids and state/kernel allocation
before proposing a run. Establish exactreuse boundaries, missinginput requirements
and boundedcost. This is a next investigation, not an assertion that expensive
upstream regeneration is required or that an interpolated gap is qualified.

Charge25227.124823917486s/26100 leaves872.8751760825144s. No next numerical
run/budgetexpansion admitted. Conditioning, physicalfunctional, temperatures,
convergence and publiccoldstart acceptance remain incomplete; goal staysactive.
