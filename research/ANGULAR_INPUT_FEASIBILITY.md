# Angular gap-grid feasibility: owning-source trace001

Status: read-only investigation, not an admitted numerical experiment. The
scientific goal remains open. Exact source identities and all26 released elph
headers are recorded in angular_input_trace001.json. No solver code changed.

## Verified execution path

* SCTK/src/sctk_main.f90:175–199 reads electron–phonon and Coulomb inputs,
  builds the energy grid and initial delta, then calls expand_g_v, make_Z and
  make_effint for the equilibrium scdft branch.
* sctk_read_file.f90:48–117 reads nq1/nq2/nq3 from elph1, sets
  nqbz=product(nq), allocates gg0 on that grid and checks every input header
  against it. All26 released elph headers inspected here specify8x8x8,
  bands6–7 and3 modes. This header audit does not revalidate payload values.
  read_Coulomb:177–204 also allocates Vc0 using nqbz and requires matching grid.
* sctk_ini_delta.f90:518–567 constructs band/cell/energy states using this
  angular grid. Resolved states receive DOS*dx0 weights; the other branch uses
  interpolated electronic energy and weight1/nqbz. Thus changing angular grid
  changes the state space, weights and discrete problem, not just output size.
* sctk_rotate_kernel.f90:16–159 expands compact interactions by symmetry on
  the same grid. make_effint in sctk_gapeq_rhs.f90:16–89 indexes these arrays
  through each state's kindx/bindx. The portable solver's slab_operator
  preserves that native expansion one slab at a time; tiled_operator uses the
  same cell indices. It does not introduce a refined interaction grid.
* velocity_moment_probe.f90:54–63 changes optional SCTK_MOMENT_GRID only
  AFTER read_elph. That diagnostic never constructs a finer equilibrium kernel.
  Reusing its finer response cache with the old gap does not solve this problem.
* expand_g_v_f/interpol_g_v exists upstream, but sctk_main:297–319 invokes
  it in the lambda_mu_k/qpdos/deltaf/ultrasonic branch; the latter cases read an
  existing gap. Its allocations retain an nqbz partner axis while evaluating
  electronic-grid points. Its presence is not evidence of a drop-in refined
  two-sided equilibrium SCDFT solver or a controlled microscopic interpolation.

## Consequence and bounded next decision

A finer32/64 electronic a2Fsave does not supply finer electron–phonon or
screened Coulomb matrix elements. The currently qualified equilibrium path
cannot obtain a genuinely finer angular interaction grid merely by changing a
namelist or response-grid environment variable. This is a limitation of the
verified path and these released inputs, not a proof that regeneration is the
only possible scientific method or that laptop studies are impossible.

Two scientifically different questions must remain explicit:

1. Refine quadrature of a DECLARED interpolated8-grid interaction model. This
   can potentially reuse the inputs, but first needs an explicit two-sided
   periodic interaction interpolation, coarse-node reproduction, native
   symmetry/shift controls, corresponding Z and new state construction. A
   new gap solve and residual certification are required. It tests discretization
   of that interpolated model; it cannot bound missing microscopic angular
   information. No implementation or solve is admitted by this trace.
2. Test microscopic interaction-grid convergence. This requires independent
   finer matrix elements or a separately validated reconstruction and comparison.
   New electronic bands alone are insufficient. Required production inputs,
   upstream generation recipe and measured pilot cost remain to be established.
   No full regeneration is admitted, and no runtime scaling is asserted here.

The observed2.8415% paired response spread is localized to gap-dependent
coefficient weighting. That does not prove finer angular inputs will remove it.
Before spending on either route, audit the existing shifted/unshifted kernel
geometry and native symmetry controls: establish whether the two sides sample
one declared periodic interaction model consistently. This is cheaper and more
specific than launching another gap solve. Then choose a controlled quadrature
experiment or upstream input pilot with a measured cost and explicit acceptance
criterion. Energy-grid refinement is independently possible but would not alone
certify angular convergence.

## Resource and verification record

No native solver, watcher or caffeinate was launched. Read only source text and
four header lines per elph file; no dense interaction array was materialized.
The guarded native ledger remains25227.124823917486s/26100s, with
872.8751760825144s remaining. This read-only audit's workflow time is outside
that guarded native ledger and is unmetered; it is not zero end-to-end cost.
Verification: all26 header dimensions/band ranges/mode counts agree; owning
source paths and SHA256 identities recorded; git diff whitespace check. Prior
407-test source gate remains applicable because executable sources are unchanged.
No physical normalization, conditioning, temperature or1% gate closes here.

## Preregistered cross-grid geometry control001

Admit one geometry-only native replay within the remaining872.8751760825144s
budget; no expansion. Forecast <30s and <256MiB, hard60s/3GiB, existing120s
normal-pressure prerequisite. No gap, Z, thermal kernels or interaction payload
values are evaluated. One fresh compiled executable; both time-reversal settings
are tested explicitly, rather than inferred from magnetic metadata.

Owning cause to check: native k_kplusq_sym rotates an unshifted source k and
k+q, then subtracts half a cell from the latter before integer indexing. An
origin, sign, cell transform or partner-axis error here would contaminate the
two-sided model before any nonlinear solve. No such error is established.
The portable routine is byte-identical to this upstream routine; source hashes
and full extracted-body equality are required in the replay.

Independent reference uses doubled integer cell coordinates: left endpoints
even, right endpoints odd; q from each of26 released headers must be odd on
that doubled8-grid. It rotates both endpoints, rejects operations off the
shifted grid, and records source/target partner indices with native loop order.
The compiled unmodified native routine receives the actual crystal cell and
Cartesian-transformed q vectors, not an identity-cell surrogate. Coordinate
roundtrip <=1e-12 is required. Every count and stored index, including unused
zero slots, must equal the independent integer arrays. Every8^3-by-8^3 pair
must have positive coverage in both settings. Native mismatches or uncovered
pairs reject the geometry control; no tolerance relaxation or rerun allowed.

Unit controls: literal2^3 identity/inversion partner assignments, periodic q
translations, time-reversal multiplicity doubling, a rotation off the shifted
grid, invalid parity/context, changed source, truncated payload and wrong
partner. These do not replace the material compiled comparison.

Passing establishes index/coverage consistency for these inputs only. It does
not establish interaction values, microscopic-grid convergence, reciprocity,
conditioning, response normalization or the source of the2.8415% spread. If it
passes, move to a precisely specified interpolation/quadrature or independent
input pilot, rather than spending on another copy of this geometry test.

## Cross-grid geometry001 result: PASS

Guarded replay6.314735375344753s; peak individual and sampled group RSS both
68665344B (65.484375MiB). All425 input identities unchanged; accepted closure441.
With time reversal false:638976 assignments, all262144pairs covered,
positive multiplicity1–8. With true:1277952assignments, same full coverage,
multiplicity2–16. EVERY stored count and index, including zero padding,
agrees exactly with the independent integer reference. Actual crystal
fractional/Cartesian roundtrip maximum error1.1102230246251565e-16.
Portable/native extracted geometry bodies are byte-identical. Build uses
-O2 -ffp-contract=off -fcheck=all with the pinned gfortran executable;
generated source independently reproduced at acceptance. Watch/receipt/build
command/log/output identities checked. See shifted_kernel_geometry001_result.json
and its manifest. This rules out the tested cross-grid origin/sign/index mismatch;
it does not validate interaction values or prove the cause of response spread.

Source4da07ae:410 tests PASS75.772s,394 Python sources compile PASS,
committed moment_refinement PASS, git diff --check PASS. Independent Linux
CI46206447001 PASS; pinned protocol8a4f0fa CI46206470400 PASS. No executable
source edits after this gate. Guarded native total25233.43955929283s/26100,
remaining866.5604407071696s. Source/test/staging/quiet wait/acceptance are separate
workflow costs, not included in that guarded ledger. No further run admitted.

## More specific next route after the geometry pass

Source inspection also identifies an existing off-grid extension mechanism:
main:316–349 reads a solved gap, computes make_Z_f and gapeq_rhs_f, and writes
deltaf. This evaluates the gap equation at new angular points against saved
coarse partner states; it does not solve a new finer-grid equilibrium equation.
This distinction offers a potentially cheaper response-quadrature control before
regenerating microscopic inputs. It is an investigation target, not qualification.

Do not run stock deltaf as a response certificate: gapeq_rhs_f:361–488 fixes
the target energy to zero, has optional high-energy extrapolation, returns meV,
and uses only the second coarse side as input. Our response requires explicit
energy dependence and an independently checked partner-side convention.
Moreover expand_g_v_f interpolates gg, Vc AND phonon frequencies separately,
then applies nonlinear thermal kernels. Interpolating final kernel rows or the
gap vector is a different model and is not automatically equivalent.

Next trace whether the existing interpolation reproduces the original expanded
interactions at exact coarse nodes, including multiplicity normalization and
both side conventions. A future bounded pilot must preregister node reproduction
of interaction values and Z/nonlinear map against qualified saved states before
any off-grid response interpretation. Specify target energy and interpolation
of frequencies explicitly. A successful extension would test response quadrature
for a declared coarse-input model; independent finer microscopic inputs and
full conditioning/normalization still remain necessary for a1% claim.

## Coarse interpolation coefficient001 admission

Admit one fresh source-only control within the remaining866.5604407071696s;
no budget expansion. Forecast<120s/<256MiB, hard180s/3GiB,120s normal-pressure
prerequisite. The guard covers compilation and both explicit time-reversal cases.
No interaction payload, Z, gap equation or response is evaluated in this control.
Build only the pinned unmodified k_kplusq_sym, k_kplusq_sym_f, interpol_g_v
and interpol_indx routines against storage declarations and the new driver.
Use the accepted geometry001 actual-cell/Cartesian-q input unchanged except tag.

Root question: expand_g_v_f applies a second symmetry/interpolation average
and then divides by a partner-dependent weight sum. Does that reproduce the
original expand_g_v normalized compact-source coefficients at coarse nodes?
A correct index map alone did not answer this normalization question.

For EACH512 coarse unshifted target and512 shifted partner, count every source
(k,irreducible-q) contribution in the original expansion as B, and every nonzero
interpolated contribution as A. All interpolation weights must be EXACT0 or1
at these dyadic nodes. Require positive normalizers b=sum(B), a=sum(A), then
check EVERY integer cross product A*b-B*a equals0. int64 arithmetic avoids a
floating tolerance. Each pair has512*26 source slots, including absent slots.
This proves equality of the linear coefficients for arbitrary compact-source
values, stronger than testing a few selected interaction payloads. It does NOT
assert floating accumulation order/bitwise equality for arbitrary real inputs.
Exact equality of normalized coefficients implies mathematical equality of
interpolated gg, Vc and phonon frequencies at these nodes; finite-precision
value replay and downstream Z/map remain separate before physics use.

All512 targets, both time-reversal settings, all partners/source slots must
pass. Direct assignment totals must equal accepted geometry001638976/1277952.
No tolerance relaxation or automatic rerun if the identity fails. Native output
records each target's cross-product error, assignment totals and normalizer range.
Tests reject changed source, duplicate/missing routine, stale/truncated/extra rows,
wrong coefficient error, zero normalizer and reordered targets. The compiled
material replay supplies the substantive native arithmetic test.

Memory uses two bounded integer coefficient counters for ONE target at a time,
the native geometry lookup and interpolation workspace. It never materializes a
full four-momentum interaction tensor. This check can qualify a native extension
mechanism for a declared coarse-input model, not missing microscopic angular data.

## Coarse interpolation coefficient001 result: PASS

Guarded build+both native cases28.39271654142067s. Peak native individual
121896960B(116.25MiB), sampled group149389312B(142.46875MiB).
All446 input pins unchanged,462 accepted closure identities. Unmodified
upstream routines, actual crystal/q controls from accepted geometry001.

All512 targets x512 partners x13312 compact-source coefficient slots in EACH
case reproduce exactly:6979321856 integer cross products checked across both,
maximum error0. WithoutTR original638976 vs interpolated30670848 nonzero
contributions; original normalizers1–8 vs interpolation48–384. WithTR
original1277952 vs interpolated122683392 contributions; normalizers2–16 vs
192–1536. Every partner normalizer positive, every coarse weight0 or1.
Both complete512-row native records re-read at acceptance; generated source,
command, control-file equality to parent, receipt/watch and output pins checked.

This proves mathematical coarse-node reproduction of normalized linear
interaction coefficients for arbitrary compact input values in this registered
context. It is not measured agreement of floating payload accumulation, Z,
gap-equation output, off-grid values, microscopic-grid convergence or response.
No interaction payload was loaded; no fitted tolerance or threshold changed.
The double symmetry average and its weight normalization pass this prerequisite.

Source845f059 CI46207164577PASS;412tests75.581s,397Pythoncompile,
moment_refinement, standalone Fortran compilation and diff check PASS.
Protocol1cbc310 CI46207187164PASS. No executable changes after this gate.
Native total25261.83227583425s/26100; remaining838.167724165749s.
Tests/build gate/staging/120s quiet wait/acceptance remain separate unmetered
workflow costs, not hidden in the guarded native total. No next run or expansion
admitted. The current physical response and acceptance gates remain open.

Next move from geometry to energy-dependent native field evaluation: trace the
portable state/compact-Coulomb loader and native_pair/prefix_Z arithmetic needed
to reproduce a few preregistered saved left rows at EXACT coarse points and
nonzero target energies. Read-only selection must precede examining new outputs.
Require the same8.05K beta, frozen rank51 gap, full partner weights, band/side
conventions, original Z and full-map normalization. At coarse nodes, compare
floating expanded interaction values and directly recomputed Z/map to qualified
saved evidence before interpreting any off-grid extension. This is a bounded
pilot, not a fresh finer-grid solve. Stock deltaf's zero-energy/meV/extrapolation
semantics must not enter silently. Any off-grid pilot must state its interpolated
phonon-frequency model and preserve the distinction from microscopic convergence.
