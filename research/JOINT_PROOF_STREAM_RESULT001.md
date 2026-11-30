# Complete low-memory stored-kernel bounds: accepted, contraction unresolved

All134807 input columns at2K are covered exactly once:66867 LEFT then67940
RIGHT,528 ordered tiles. The qualified saved analysis and a separate persisted
rerun agree on every aggregate, all output identities and134807 persisted
column checks. The standard accepted-parent check passes with3748 pinned
identities. These checks establish consistency/coverage of the complete bound;
they do not independently recalculate every kernel element.

For the explicit chosen Bnew and mathematical occupation derivative D:

| Stored-kernel quantity | Enclosure or upper bound |
|---|---:|
| squared Frobenius norm of Bnew A |[156.2179863256049,156.21919403286935]|
| squared Frobenius norm of E=I-Bnew(I-A D) |[38.853020134927995,38.85379242347863]|
| operator norm upper from full Frobenius, q0 |6.233281031966923|
| complete nonlinear curvature bound K |6576.877437640801|

The Frobenius upper bound exceeds one and therefore DOES NOT certify
contraction. It also DOES NOT prove the actual operator norm exceeds one,
that the candidate is wrong, or that a superconducting solution is absent.
It loses correlations among input columns. The full result retains same-side
and cross-side signed corrections, imperfect chosen inverse terms, original-U
Gram/N intervals, mathematical D different from stored D0, summary formation,
normalization/weight errors and exact outward aggregate arithmetic. Its scope
is the declared stored-kernel/input/arithmetic model. Kernel-construction error,
qualified application-error eta, root radius and physical response remain open.

## Execution, cost and verification

One proof guard PASS/exit0/errornull in1828.8030447084457s/3000 (30.48min).
Individual peak98435072B (~93.88MiB), sampled group100302848B (~95.66MiB).
Different resource measures are not additive. No new kernel calls, retry or
extension. All owned guard/proof/scoped-caffeinate/launcher processes exited.
Normal-pressure launch/final checks and monitored resource limits passed;
Brave/Docker/OrbStack and unrelated work remained untouched. This is a measured
low-memory calculation, not a paired workload speedup or a permanent system fix.

Terminal charge was public at f3a9909 BEFORE either saved readback. New guarded
ledger38824.70178312296s/cap41000; remaining2175.2982168770395s. Historical
11357.646588291973s separate; combined50182.34837141493s (~13.94h).
No remaining-budget number is automatic permission for another material run.

Staging69.95s/64208896B; accounting0.19s/39976960B; saved readback69.66s/
78331904B (internal69.6056344169192s); independent acceptance69.42s/74088448B
(internal65.9542258339934s, outer includes standard accepted-parent check).
These209.22s are additional to the guarded ledger, as are quiet waiting,
observation, tests, model and publication. Model/cost/energy are unmetered.
Exact executed readback recipes were published49a3ecb and matched before use.
No kernel calls in either readback. Output payload/coverage/result identities
and raw/public consistency were rechecked for publication.

Numerical source7c2996bf19d8034f9232c880a00405900d127394 and all12 current
source bytes rechecked against successful
[CI46362091409](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46362091409).
Its local gate:1025testsPASS249.817s,704Python compiled,moment replayPASS;
separate typecheck not configured. No numerical sources changed for this result;
publication verification is identity/consistency checks and git diff --check.
Public manifest/result/validation and readback/acceptance execution JSON retain
exact hashes, acceptance flags and measured costs. Frozen inputs/results intact.

## Next evidence that would change the scientific decision

The [complete joint projection derivation](JOINT_PROJECTED_BOUND_DESIGN001.md)
shows how saved H/G/rawP and the accepted stable selected-Gram bases can retain
column correlations while keeping the complete Frobenius remainder. It includes
both output sides, both input orientations and cross-side covariance, without
assuming U=AQ, a perfect inverse or truncating the original operator.

Next implement/independently test that bounded projected tile algebra, then
qualify a small BOTH-orientation material pilot for interval width/runtime/memory.
Only a measured-value decision, exact successful source CI, reconciled budget
and prospective public admission can authorize that pilot or a later complete
projected pass. No new kernel sweep is required by this route. It may still
fail to establish contraction; no unmeasured success/runtime is claimed.

Even a future q0<1 still needs qualified eta/nonlinear radius transport,
physical functional/current assumptions,4K, the other temperature/reference,
justified≤1% uncertainty and a rights-cleared full public cold start. The
campaign's scientific goal remains incomplete.
