# Native interval transport001 — source gate before material pilot

The native interval product alone did not accelerate the proof path: the
saved-data pilot still called Python Fraction matrix products and a rank-squared
signed Gram loop for every column. interval_tile_transport.py now wraps the
existing binary tile protocol, validates shapes/endpoints/deadline/output, and
regroups each signed column expression as

    raw_j + 2*L_j^T*G_j + L_j^T*(Gram*L)_j.

Gram*L uses the native outward product once per column tile. The remaining
signed accumulation uses the existing exact rational interval operations,
O(rank*columns) rather than O(rank²*columns). Both algebraic forms enclose the
same polynomial, but interval dependency may give different widths; neither
interval is assumed to contain the other. Negative squared-expression endpoints
are retained: no same-side cancellation is discarded. Only an owner combining
all output blocks may intersect the true squared norm with nonnegativity.

The wrapper requires an explicitly supplied executable and finite execution
deadline. It does not compile, infer provenance, load material data, infer
coverage or adopt a norm. This keeps the existing scientific loader and exact
oracle unchanged, and lets the material owner bind executable/source identities.
It is a small integration of the existing primitive, without a new BLAS model
or a second set of scalar interval rules.

Three tests execute the native source and compare independently evaluated exact
rational polynomials: all512 corners of a rank2 interval expression, a direct
dense per-column squared norm, and a negative signed result. Invalid dimensions,
endpoints/deadlines and stale/truncated binary output are rejected. Focused
3PASS0.206s. The first discovery accidentally imported the prior TestCase and
ran two duplicate tests; removing the unused import left the intended three.

interval_transport_pilot_recipe001.py is the explicit saved-data replay recipe.
After its exact-source CI succeeds, compile the pinned interval_tile_product.c
with the documented strict flags into a fresh root. Invoke the recipe with
that absolute executable path and the verified successful source-CI run ID.
The caller must record actual compilation provenance/CI before invocation;
a numeric run ID supplied to the recipe does not itself verify GitHub status.
It refuses to overwrite interval_transport_defect_pilot001_result.json.

The recipe reconstructs the SAME accepted resolvent/joint/Gram contexts and
six enclosure inputs as corrected_defect_column001_result.json; verifies all
parent/component identities and D0/state equality; uses the original chosen
W0/Ws/Ns and mathematical D; and processes the same64 LEFTinputs with complete
134807output states. Each native transport is checked against exact rational
endpoint dots at3 selected entries. Signed Gram expressions are also compared
with the unregrouped oracle at3columns per block, and all64 combined intervals
must overlap the frozen pilot intervals. Overlap is a diagnostic, not the proof
of containment; the scalar interval construction and independent exact tests
supply that proof. The result records widths/norms, timing, RSS and input hashes.
It does not extend64input coverage to all inputs or qualify kernel construction.

No actual material replay has yet run from this source. Full-pipeline timing,
interval tightness and full-pass admission remain open. Native ledger unchanged
at36004.44660149794s/cap36500s; prior primitiveCI is checked separately. No material
kernel calls, cap increase or Brave/Docker/OrbStack changes were made here.

Final local gate: macos_research_checks_v2.py1010testsPASS205.400s, including
native fixture builds/execution;698research Pythonfiles py_compile(doraise=True)
PASS; moment_refinement.py exit0; git diff --check PASS. No separate typecheck
configured. Prior native primitivepublicCI46341721304SUCCESS. This sourceCI
runs after publication; no saved scientific replay relies on pending CI. All
checks/model/publication costs are additional overhead outside native material
time, not hidden material-kernel work.
