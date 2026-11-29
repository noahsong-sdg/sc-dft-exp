# Diagnose the rejected2K candidate before further native work

## Verified saved-data findings

`temperature_occupation_diagnostic001.py` verifies the accepted candidate,
mode and residual-pilot closures, then streams one Q column at a time.
Candidate002 satisfies its reduced coefficient equation to1.56125e-16, but
`||phi(Δ)-Qc||2 / ||phi(Δ)||2 = 0.15606537235087287`.
This is unweighted Euclidean occupation-vector error, not a current, gap or
operator-error bound. It supports testing a missing nonlinear direction.

The identity between linear weights times phi and native nonlinear chi agrees
across all entries to4.235164736271502e-22. The accepted mode readback already
checked every U entry against `-AQ/(1+Z)` bitwise; its source path was retraced.
No sign or double-normalization error was found in those paths. This is evidence
against that particular implementation hypothesis, not proof of general kernel
correctness. The independent full-left witnesses still decisively reject Δ.

The diagnostic also checks the interrupted full001 artifacts against their
public stop-record hashes. Checkpoint16384's first128left rows equal the
accepted pilot bitwise; checkpoint8192's completed left rows are preserved
bitwise. Metadata, finite values, uncomputed left zeros and padding pass the
existing checkpoint reader. Partial RIGHT sums are not complete actions.
The interrupted prefix has no passing terminal receipt and is NOT admitted as
an accepted seed. It is retained as potentially reusable work.

Measured full diagnostic cost10.05095879221335s /45481984B process peak
(~43.4MiB); zero guarded native time. The earlier exploratory1.3s measurement
excluded closure validation; use the larger number for this complete diagnostic.
No global memory setting or unrelated application was changed.

## Specific next executable scientific step

Evaluate one adaptive nonlinear occupation direction, rather than another
accept/reject test of an already rejected root. With
`A=-diag(1+Z)^(-1) K diag(w)`, U=AQ and f=phi(Δ), define
`d=f-Q(Qᵀf)`. If a COMPLETE independently qualified image Af becomes available,
append q=d/||d|| and u=(Af-U(Qᵀf))/||d||. Reorthogonalize twice, applying the
same coefficient subtractions to direction and action. This is the existing
occupation-enrichment identity, now requiring explicit2K provenance. It is not
a convergence guarantee. Rank51->52 stays within the registered64rank ceiling.

To avoid discarding already computed work, first develop a separate fresh-root
completion owner/source that can import ONLY this deliberately stopped,
hash-pinned16384row prefix. It must independently check complete partner sums
on imported LEFT rows and newly computed LEFT rows, and complete RIGHT sums
across ALL rows. Preserve prefix bytes and validate all ordered checkpoints,
context, candidate, Z and source lineage. A normal failed/crashed/unidentified
prefix must not be silently admitted. Corrupt/stale metadata, changed prefix,
partial RIGHT sums, missing terminal controls, and mismatched candidate need
regression cases. The new complete action must have its own guard/receipt,
source CI and prospective manifest BEFORE execution. Do not relabel the old
FAIL receipt or change frozen source/admission/results.

Remaining50483rows at the pilot's conservative0.0141560625s/row are about714.64s;
adding82.10s prior non-row overhead gives about796.74s. A hypothetical900s bound
would fit current987.80s remaining, but unsampled row variability, new controls
and source behavior are unmeasured. These are planning estimates, NOT launch
admission. Require quiet120s, one owned job, single-thread settings and3GiB
cap; preserve sub1GiB observed baseline. No job or resume is admitted here.
A fresh-from-zero alternative is scientifically simpler but forecast1028.68s
exceeds the current remainder; do not hide that cost.

Only after full-action qualification may the streamed enrichment be constructed
and a separately admitted52rank nonlinear candidate solved. Re-run the complete
row rejection check first; a non-rejected sample still cannot accept a root.
Further full validation, conditioning, grids and current-functional work retain
original gates. If reuse validation is more costly than a clean pass, document
that tradeoff and make a separate budget decision under the existing campaign
ceiling. Do not expand the budget automatically.

## Reproduction

`python3 research/temperature_occupation_diagnostic001.py`

The public JSON records source/parent hashes and measurements. This read-only
experiment does not modify candidates, checkpoints, frozen sources, or budgets.
