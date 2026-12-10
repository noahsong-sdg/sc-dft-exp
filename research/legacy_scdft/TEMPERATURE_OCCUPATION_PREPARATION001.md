# One measured nonlinear direction added with bounded memory

Accepted completion001 provides the complete2K Aphi of rejected candidate002.
The rank51 basis misses15.6065372351% of its nonlinear occupation in unweighted
2norm. This is a specific demonstrated missing direction, not a response-error
bound. Append that direction and its matched measured linear action; do not
loosen residual thresholds or interpret an interpolated action as equilibrium.

## Root cause, method and memory choice

The existing generic occupation-enrichment path holds both entire Q/U blocks
and recomputes their full Gram matrix in Python. Here those exact old columns
already have native orthogonality/provenance qualification. The new2K preparer
uses those accepted parents and streams one column at a time. Three modified
Gram-Schmidt passes subtract identical coefficients from the occupation defect
and measured action defect. Normalize both by the same occupation-defect norm,
then verify the new direction's old-basis overlap and length. Copy old Q, append
q, copy old U, append u; original blocks remain untouched.

In plain terms, keep one extra correction and its physical-operator image in
memory instead of loading every old column at once. This removes the demonstrated
full-basis memory allocation while retaining the already qualified old basis.
No generic stale-data fallback, fitted mass or approximation change introduced.
It is the same linear enrichment identity as the earlier implementation, with
explicit2K accepted-action lineage and bounded column IO.

## Measured preparation and independent replay

First2K rank51->52 preparation14.896068334s; processpeak51396608B(~49.02MiB).
Occupation-defect norm0.003533218858082321, relative0.15606537235087287.
New direction norm1.0; maximum old-basis overlap4.936312893456121e-18.
Native seconds0; this Python cost is additional to the guarded-native ledger.

Separate persisted replay4.350107250s /56868864B(~54.23MiB) verifies old Q/U
blocks bitwise, recomputes Qnewᵀphi and reconstructs both occupation and image
from saved Qnew/Unew. Maximum errors2.520770051028798e-18 in phi and
1.870248747537495e-18Ry in the measured image, below2e-13 comparison limits.
These are reproduction errors at ONE measured nonlinear input, not global
operator-error bounds or the residual of a newly solved root.

The material preparation rejects reused output, incomplete/wrong-temperature
parents, unverified normalization and an already accepted candidate. It verifies
all accepted input/output pins after computation. Every old column is preserved;
new basis retains the2K operator context and registered64rank ceiling.

## Validation and next gate

Core3testsPASS0.002s: nonsymmetric dense action identity, nearly spanned direction,
unresolved/stale/nonfinite inputs. Preparation4testsPASS0.308s: parent boundaries,
fresh output, bounded/truncated copy and full-sized old-block/new-column layout.
FullMacrunner597testsPASS103.150s;490PythonfilescompilePASS; momentrefinementexit0;
gitdiffcheckPASS. No native source changed by this preparation, so no new
production executable rebuild applies; native fixture builds are in the suite.
No separate typecheck. Source/output/parent hashes and costs are public in
`temperature_occupation_preparation001_manifest.json` and its result; manifest
is explicitly post-execution Python provenance, not a prospective native receipt.

Next: a separate source-qualified52rank nonlinear solve with the same prescribed
starts and independent reduced-equation readback, then native complete-row
rejection screening. A non-rejected sample still cannot accept a candidate.
Before another native allocation, use the current526.293964666s remainder under
30300s, a fresh prospective manifest and measured resource gates. No automatic
solve/run loop or budget increase is admitted here. Conditioning/current/grids/
physical1% and all temperature-response gates remain open.

Reproduce after accepted completion:
`python3 research/prepare_temperature_occupation.py ACTION_MANIFEST ACTION_RESULT FRESH_ROOT`
`python3 research/replay_temperature_occupation.py FRESH_ROOT`
