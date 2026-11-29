# 2K candidate rejected by complete-left-row witnesses

The rank51 candidate002 fails the original native residual gate. Accepted
qualification002 already contains nine uncached complete-left-partner sums
(six distinct states), and independently matched tiled values. At left state1,
`R = -Kχ/(1+Z) - Δ = -1.7151667703561575e-5 Ry`.
Subtracting the propagated sampled arithmetic comparison allowance gives
`Rinf >= 1.7151667508813806e-5 Ry`, over171,516 times the1e-10Ry limit.
All nine observations reject. This is a lower bound, not a measured full norm;
full RMS ratio, full-space conditioning and physical response remain unverified.
The control allowance is not an exhaustive kernel/physics uncertainty bound.

## Execution path and decision error

`temperature_residual_apply.f90` computes complete partner sums for each
selected LEFT row, even when the overall action covers only128rows. RIGHT
controls are partial increments and cannot supply this witness. The candidate
owner independently qualified `Δ=Uc` and `c=Qᵀphi(Δ)`; the residual owner qualified
nonlinear occupations, native/tiled controls and split checkpoints. Neither
reduced equation establishes full-space equilibrium.

The full admission correctly required all rows for acceptance, but wrongly
failed to use selected complete rows for early rejection. In plain terms, we
already had a failing example and started checking the rest unnecessarily.
The full run was deliberately stopped by SIGTERM to its verified owned process
group93569, preserving the original admission and all45produced artifacts.
The guard FAIL/exit-15 receipt is an intentional stop, not an accepted run.
No full-run acceptance helper was used. First attempted stop made no changes
because a process ownership assertion failed; corrected verified ownership
preceded the actual signal. No unrelated process was signaled.

The smallest fix is a new saved-data rejection check, without changing frozen
native sources or widening thresholds. It verifies the accepted2391pin pilot
closure and candidate/Z closures, replays persisted readback, uses only uncached
complete LEFT controls, and carries the comparison allowance through1+Z.
It cannot accept a partial action. This avoids another expensive kernel pass;
loosening the residual threshold would abandon the scientific requirement.
Future full-action admissions must run this check first and refuse a rejected
candidate. A non-rejected sample still requires the original complete action.

## Cost and next decision

Stopped full001 charged307.53488983307034s; sampled peak group988839936B
(943.03MiB). Native ledger29004.66281458441 ->29312.197704417482s;
987.802295582518s remain under30300s. Historical11357.646588s separate.
No automatic retry, continuation, basis enlargement or cap increase admitted.
No live owned kernel remains. Saved-data checks/preparation are additional costs,
not included in guarded-native totals.

Next investigate whether the rejected reduced root reflects discarded nonlinear
occupation directions or an implementation/normalization mismatch, using saved
Q/U/occupations and the existing witness rows before any new native work.
A better candidate still needs full residual, conditioning, grid and current
functional gates; the campaign goal is not achieved.

## Reproduction and validation

`python3 research/temperature_residual_witness.py research/temperature_residual_qualification002_manifest.json research/temperature_residual_qualification002_result.json`

Result: `temperature_residual_witness001_result.json`, including nine numerical
witnesses,45artifact hashes, stop receipt and source hashes. Raw material is
retained locally; public input provenance and source rebuild remain as in the
accepted parent manifests. No new upstream computation was performed.

New regression tests cover residual sign/renormalization, failing sample,
threshold/allowance boundary, invalid inputs and stale/wrong-temperature parent.
Final check results are recorded in the campaign ledger.
