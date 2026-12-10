# Sparse96-direction saved-moment pilot001

## Traced requirement and root cause

The fixed16-directions-per-side family cannot meet its Frobenius criterion: its rigorous squared-defect floor exceeds18.15. Existing Gram intervals nevertheless certify48directions per side with condition upper below1.000055. The missing path is therefore a96-direction candidate, not more coefficient fitting in the old32-direction family.

The frozen pilot helper explicitly limits each transform to16directions and each dense moment to32rows. The qualified native interval protocol instead supports64rows/inner entries and256columns: it already handles48-by58projections and48-by48moment blocks. Simply sending a96-row product would violate that real boundary. Simply keeping every96-by96tile would also store and multiply structurally zero blocks.

In plain terms, the model supplies two halves that interact only across the split. For input side i, V=ZᵀAD is nonzero only on output side1-i, while Zᵀ is nonzero only on input side i. Thus C=VVᵀ has only block(1-i,1-i) and T=VZ only block(1-i,i) for that tile. Compute those two48-by48blocks, enforce the zero-block invariant, and accumulate only the changed blocks. No reciprocity or symmetry of T is assumed.

## Implementation and layout

`expanded_moment_basis.parents` binds the standard accepted complete moment parent and its reconstructed original context to the public basis screen and independent rounded-interval replay. It recreates exact stored transforms from matched singular/vt payloads, verifies the old16-column prefixes, recomputes the actual48-column Gram intervals and independent conservative bounds, requires positive lower bounds and binds all screen inputs. It replaces the declared basis only in the new candidate, leaving frozen accepted sources/results unchanged.

`expanded_moment_tile.projections` produces both96-row views using only48-row native calls. `moments` rejects nonzero forbidden blocks, computes only the two nonzero blocks and retains raw R with outward D enclosures. Native inner products split at64, including remainders. `accumulate` indexes blocks by OUTPUT side s: projected_square_blocks[s] occupies C(s,s); projected_action_blocks[s] occupies T(s,1-s). Other blocks are exact zero. Raw R sums both input sides. Running totals retain four48-by48matrices, rather than two dense96-by96matrices or all full-space columns.

`expanded_moment_pilot` reuses frozen G-only enclosure/input readers, exact first-column controls and bounded ranges. It binds the expanded basis, sources, unchanged strict executable and fresh root; persists both full views in the same explicit column-major interval record; verifies all saved columns, exact controls, tile blocks and ordered totals. Stage/guard/receipt/console/source/coverage identities and explicit false full-coverage/norm/physics flags remain mandatory. The two-tile pilot retains only two small sparse tile receipts; no complete material moment pass is implemented or admitted by it.

This is the coherent choice because the original bipartite structure removes known zero work while respecting the existing executable's proven limits. Enlarging the native protocol would add unnecessary arithmetic qualification, and tightening the original Gram is unnecessary for the already certified48-direction candidate. The old32-direction producer and its genuine obstruction remain reproducible.

## Scientific and resource admission boundary

A future SINGLE180s pilot would cover first256columns on each side (512total),96selected rows and384exact scalar entry controls. It measures reconstruction correctness and full-pass cost; it cannot fit a global K, evaluate a global irreducible floor or certify a norm from partial data. No kernels are evaluated. A successful96-direction inverse would still need its own residual/nonlinear neighborhood and all original current/functional/temperature/grid/reference/one-percent/public-cold-start gates.

Current guarded total40794.46045278991/cap41000 leaves205.5395472100936s. The180s nominal reservation would leave25.5395472100936s; historical11357.646588291973s remains separate. No cap increase, full pass or retry is admitted here. Before ANY material pilot, require final local gate, exact public source CI, fresh source-qualified stage and reconciled341receipts, then a concrete public manifest/admission and byte verification. Charge the whole terminal342ndreceipt before numerical readback. Any later full-pass allocation needs a new measured scientific-value/budget decision within campaign ceilings.

One owned heavy job/quiet watcher,120continuous normal-pressure seconds/20min quiet ceiling,3GiB RSS/group/workspace,1.5GiB disk reserve, bounded files/16MiB console, one-thread BLAS/OpenMP and scoped caffeinate. Record actual owned PIDs and same session to terminal. Leave Brave/Docker/OrbStack and unrelated processes alone. Staging, analyses, quiet waits, tests/CI, planning/model and publication add costs beyond guarded receipts.

## Focused verification

Eight tests pass: exact nonsymmetric unequal-side dense R/C/T and column views; actual96-row/58-factor/137-column native fixture with64+64+9inner remainders and every native call within48rows/64inner/256columns; forbidden-zero/shape/accumulation boundaries; partial512-column sparse layout/freshness; saved replay and stale coverage/blocks/bytes/source/guard/command; actual48-column selected Gram extending a16-column prefix; and modified parent/screen/transforms/Gram/replay/input rejections. The strict interval executable is really compiled/run. No separate typecheck is configured. Full regression suite, all-Python compilation, moment replay and diff check are required before source publication and exact public CI before material staging.

Final exact local gate:1078tests234.75s/no skips, outer234.96s/198721536B RSS;729compile doraise, moment/diffPASS. Six new source/test identities unchanged across gate. Eight focused tests passed; final basis tests1.378s after explicit parent-CI-completion check. Earlier1078tests221.912s/222.16s outer/173916160B preceded that binding and is additional cost, not final qualification. Fresh341receipt audit0.12758954102173448s/27361280B confirms40794.46045278991/cap41000 unchanged. Exact public source CI, fresh stage and public admission remain required before material launch. No pilot has run.
