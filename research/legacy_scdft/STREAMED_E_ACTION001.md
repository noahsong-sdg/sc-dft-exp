# Streamed ordinary E-action driver001

The old enrichment_action_native_pass.f90 hardcodes three trial vectors and
computes an extra P projection through the frozen13RHS enrichment core. It does
not apply the chosen Bnew=T B0 or implement the required138RHS J/E sequence.
In plain terms, it runs a smaller, different calculation. Widening that driver
would alter a frozen protocol and carry unnecessary projection work into each
powered test. Preserve it and its historical build/source qualification.

streamed_e_action_v1.f90 composes the separately qualified bounded_forward_
action_v1 and bounded_frozen_inverse_v1 modules. forward_pass computes
Ahat*fl(D0*x) over a declared ascending LEFT coverage using one width<=32 kernel
tile and the caller's direction-fast1..138RHS buffers. A tile-provider callback
is the direct integration boundary for the existing native build_tile; the
callback must supply both independent planes. The driver initializes the tile
to quiet NaN and passes it inout, so omitted entries remain defined and fail
finite checks. No uninitialized intent(out) sentinel assumption is made.

forward_pass deliberately supports partial complete-tile coverage for bounded
cost/controls. Its output is partial A D0 x ONLY, with uncomputed LEFT suffix
zero and RIGHT sums over the visited LEFT inputs. It never applies B or claims
an E action. apply_e always requests the ENTIRE LEFT coverage, then performs
Jhat=x-Aaction, the exact chosen stored-factor Bnew application to Jhat, and
Ehat=x-Baction, in that order. It exposes no partial-E branch. A final short
tile is allowed only at full coverage. True mathematical D is distinct from
fixed D0; the former's uncertainty is covered by the separately derived complete
E-action error price, not erased by this driver's ordinary arithmetic.

No extra full vector copy is allocated: the caller retains x and provides
weighted and actions arrays; the driver owns one kernel tile and the B module
uses its existing141312B scratch. Three full planned138-by-134807 vector arrays
occupy446480784B (~425.80MiB), excluding factors/state/native caches, controls,
compiler temporaries and readback. This is array accounting, not measured whole
workflow peak memory or an adopted material admission.

At entry, IEEE radix/precision/exponent/storage, nearest mode and gradual
underflow are checked; the routine rejects a non-nearest environment rather
than changing the caller's rounding mode. Dimensions/normalizations/finiteness,
weighted-product overflow, coverage and final output are checked. Strict no-FMA/
reassociation compiler flags, immutable input identities, nonaliasing of x/
weighted/actions/factors, cache lifecycle, acquisition/state compatibility and
pinned runtime ownership remain the material owner's obligations. No loader,
file/checkpoint protocol, norm readback, random sign generation, power loop,
eta calculation, scientific enclosure or material acceptance is supplied here.
The callback is needed to join the existing tile generator without coupling
this arithmetic driver to a new input protocol or silently editing frozen code.

Five focused tests compile all three actual native modules with gfortran -O2
-ffp-contract=off -fcheck=all. Independent exact dense A/Bnew/J/E products use
unequal3/4blocks, unequal Z values, nonsymmetric planes/factors and explicit
noninverse stored W factors; an absolute-path majorant bounds fixture roundoff.
Actual138RHS and1RHS pass; zero-A and zero-D limits are checked. The35/37state
fixture checks partial32LEFT actions independently, uncomputed suffix zeros,
and full32+3tail provider coverage. Non-nearest mode, negative/NaN D0, missing
provider plane, invalid/split coverage,0/139RHS and overflow reject before any
success payload. Focused5PASS1.635s.

Initial focused run had2comparison failures because the independent test oracle
used the input Z denominator instead of the OUTPUT Z denominator in both planes.
The owning normalization in bounded_forward_action_v1 and previous dense controls
was traced; correcting those two test expressions resolved the discrepancy.
The driver arithmetic was unchanged. The subsequent larger partial control
independently exercises both output denominators. No tolerance was widened.

Next exact local full-suite/compile/moment and public-source CI gates, then an
immutable native owner/build slice and bounded partial timing/controls decision.
No new material study/guard/build/cap increase is admitted by these fixtures.
351receiptledger unchanged41706.9638246228/42000s,remaining293.0361753772013s.
The actual superconducting-response objective remains incomplete.

Final gates PASS: full local1150tests263.699s (whole264.05s),184041472B peak
(~175.52MiB),zero swaps; all5newnativefixtures ran.760projectPython files
py_compile(doraise=True)PASS; moment_refinement.py exit0; native strict compile/
run included. No separate application build/typecheck configured. Exact-source
f15ae07 public CI46483230020 PASS:1150tests232.741s/10platform skips,all5new
fixtures ran,momentPASS. Publication whitespace PASS. No material use admitted.

Before any expensive chain, independently close its own corrected-residual
error route. The saved corrected-residual.bin norm is only a stored-value proxy;
temperature_block_resolvent.parents traces it to the earlier inverse-correction
vector, not a certified exact B F. apply_e applies D0 uniformly to its trial
RHS and does NOT compute a nonlinear F0. The last138th RHS may carry a separately
qualified B F0 vector for powered transport; no implicit phi/residual slot is
supplied. Reusing a saved F0 requires original occupation/forward/B error bounds
and matching state/weights/kernel. Cheaply price that route before material
build/pilot/full-run spending; tighten factor bounds only if that price proves
necessary. Source-only runtime/owner and physical gates remain incomplete.
