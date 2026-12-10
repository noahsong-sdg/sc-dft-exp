# Saved-moment pilot001 for a different inverse

This protocol qualifies the missing moment assembly for INVERSE_FROBENIUS_FIT001.md. It does not rerun the failed fixed inverse or accept a material norm. One prospective180-second saved-data pilot covers the first256 input columns of EACH side (512 total), with no new kernel calls. Full assembly, fitting K and physical response are not admitted here.

## Traced requirement and implementation

The accepted full native pass stores G=U_opposite^T A for every input column, native A column squares and maxima. The exact selected basis is Z=blockdiag(U_s S_s). The prior inverse-fit helper needs the complete R=||AD||F^2, C=(Z^T AD)(Z^T AD)^T and T=Z^T AD Z. Previous projected data belong to a different fixed inverse and cannot simply be renamed as these moments.

`inverse_moment_tile.enclose_g` reuses the frozen ordered-dot coefficients, A-normalization error model and squared-sum bound. It targets original stored U exactly, with zero factor-formation error, and is bitwise compared to the old three-summary enclosure in tests. This G-only path avoids loading or bounding unused C/Q/H/P factors for each tile. Context/provenance still comes from the accepted complete parent chain, including its restrictions on kernel-construction error.

`projections` computes V=Z^T AD and the input columns of Z^T. The same-output V block and opposite-output Z^T block are exact zero by the declared bipartite model, not by symmetry. Selected transforms are exact stored binary64 points, not assumed whitening. `moments` retains the full32-row order and outward C/T cross products, splitting the inner dimension at64 for the existing strict native interval executable. Raw R uses the enclosed D, not D0. `fixed_candidate` separately encloses the entire Frobenius polynomial for a fixed stored K, including the nonsymmetric T signs; it never certifies material coverage itself.

`inverse_moment_pilot` binds the accepted complete proof/selected basis and original U, checks shapes and counts, and streams only the selected input columns. It saves both projected views in an explicit column-major interval record. Independent exact first-column controls cover BOTH views at every tile (128 entries total for32 selected rows), plus persisted replay of ALL512 input columns and their C/T/R sums. Fresh roots, manifest/source/executable identity, guard/receipt, exact terminal marker, coverage and explicit false full-coverage/certificate flags are checked. No gap, inverse or historical producer is changed.

In plain terms, this reuses work already paid for to assemble the replacement inverse's inputs in small chunks. It avoids holding a dense state-square matrix or silently treating a partial sample as the material operator. It is the appropriate next test because the fixed-inverse certificate is disproved and a new family has exact algebra, but its data path and cost were not yet demonstrated.

## Resource and value decision

Retain the existing single-owned-job policy:180-second whole guard,120 continuous normal-pressure launch seconds,20-minute quiet ceiling,3GiB individual/group/workspace limits, bounded logs/files,1.5GiB disk reserve, one-thread BLAS/OpenMP and scoped caffeinate. Brave/Docker/OrbStack and unrelated work remain untouched. Byte shapes are checked before selected allocations; the pilot retains tile arrays and small32x32 matrices, not full G/U arrays.

Current new guarded total40315.22365270648s/cap41000 leaves684.7763472935185s. Reserving180 leaves504.7763472935185s after the nominal maximum. Historical11357.646588291973s is separate; no cap increase, retry or full-run reservation. Reconcile all339 terminal receipts and exact accepted pins before staging. Charge the ENTIRE terminal receipt before numerical readback, including failure/cleanup. Quiet waits, staging, saved readbacks, source tests/CI and model/publication are additional cost.

The pilot's scientific value is verification and a measured full-pass forecast. It cannot fit global K from these partial moments, establish a global irreducible floor, certify an equilibrium or accept a response. If data/provenance/arithmetic fail, no adoption or automatic retry. If the full forecast (including context validation, measured engine scaling and safety margin) exceeds remaining budget, do not launch it without a separately justified value/budget decision. A different inverse still needs its own eta/nonlinear bound, input-kernel uncertainty and physical/current/reference bridge even if a later norm passes.

## Controls and final gates

Nine focused tests pass: exact nonsymmetric unequal-side dense moments/fixed stored inverse, interval corners, inner-dimension remainder splitting, G-only equality with the frozen enclosure, exact binary layout, both-side coverage limits, original-U provenance, budget/shape rejection, and receipt/source/input/coverage/saved-data mutations. Native interval fixtures really compile/run. No separate typecheck is configured; final full regression suite, all-Python compilation, moment replay and diff check are required, as is exact public source CI before material staging.

This protocol alone is not launch permission. Publish a source-qualified exact manifest and concrete admission, verify their public bytes, and track the actual live handle through terminal accounting and persisted acceptance.

Final local gate:1063tests235.176s/outer235.37s/178012160B, no skips;719Python sources compiled with doraise=True, moment/diffPASS. Core4tests0.274s and owner5tests0.507s pass, including changed guard-source hash rejection. Earlier1063-test230.408s pass preceded the last receipt binding and is additional cost, not qualification of the final source.339receipt budget audit0.1102s/27688960B extra. No material pilot has launched; exact public CI is required before staging.
