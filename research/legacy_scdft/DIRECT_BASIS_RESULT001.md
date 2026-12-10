# Direct late-basis norms resolve a scale ambiguity

The selected late transformed vectors have squared norms near one, despite the
old all58-direction Gram bounds extending to about±1e18. Exact direct arithmetic
and an independent complete replay agree on all ten selected norms. This is
positive evidence for trying direct transformed-Gram arithmetic before declaring
missing rank or discarding the full basis. It is not a full Gram certificate.

| Direction, one-based | Side1 squared norm | Side2 squared norm |
|---|---:|---:|
|16, accepted control|1.0000000000000007|1.0000000000000058|
|49|1.0000000000000082|1.000000000000008|
|56|0.999999985805708|1.0000000008982226|
|57|0.9999986735586784|0.9999941601051859|
|58|1.0179348630603695|1.0803411762396582|

Why the distinction matters: the old route first encloses U^T U, then computes
S^T[U^T U]S. Large entries of the last whitening columns of S amplify the
original Gram uncertainty before cancellation. The new screen instead forms
each exact stored vector U*S and sums its squared entries exactly. The selected
norms therefore do not inherit that interval amplification. Plainly, the old
bound lost useful precision while combining nearly cancelling quantities; it
was not evidence that these vectors themselves had an enormous scale.

The last norms depart from one by1.8% and8.0%, so the stored S must not simply
be called an exact whitening matrix. Finite nonzero vector norms do not prove
linear independence, orthogonality or a positive smallest Gram eigenvalue.
Untested directions and all off-diagonal entries remain open. The old positive
48-per-side Gram result and96-family Frobenius obstruction remain unchanged;
this does not show that adding directions will remove that obstruction.

## Execution and verification

[Result](direct_basis001_result.json) contains exact rational squared norms.
It reconstructs original column-major U with the exact stored full58 transform
from the accepted basis screen, restricted to each side's own state range.
The16-column transform prefix equals the accepted projected parent exactly;
both direction16 norms lie inside its qualified Gram eigenvalue bounds.
All frozen source/data/parent identities are checked before and after.

Main uses a struct-based tiled reader and exact integer superaccumulation for
every transformed entry. [Independent validation](direct_basis001_validation.json)
uses array tiles and Fraction-per-product arithmetic; ALL10squared norm sums
match exactly, not merely to printed precision. This is two complete saved-data
reconstructions of the selected vectors; neither is a full Gram/rank proof.
No native kernel, inverse, equilibrium, derivative or physical response adopted.

Prospective main admission/manifest/recipe bytes downloaded and verified at
f1eb3af before execution. Main handle48326 terminal0:22.52s/45350912B (~43.25MiB),
zero swaps; internal22.293099s. Prospective independent recipe/manifest/result
bytes verified at57d4663 before execution. Validator handle36695 terminal0:
68.95s/50446336B (~48.11MiB), zero swaps; internal68.864612s. These are additional
unguarded saved-analysis costs. No production source edits or new build;
final git diff --check passes. Existing source-qualified readers and frozen
producer closures are pinned. No separate configured typecheck/repeated suite.

345guarded receipts remain41427.595098789316/cap42000s;572.4049012106843s headroom,
historical11357.646588291973s separate. No native action, retry or cap increase.
No live owned study/watch, persistent worker or unrelated process change;
Brave/Docker/OrbStack untouched. Model/setup/publication costs are additional.

## Concrete next requirement

A useful next source slice would form all58transformed columns directly with
outward point-entry rounding enclosures, then accumulate their full Gram by
bounded tiles using the already qualified interval product (58rows fits its64
row limit). Formation error must be included; a point BLAS Gram alone is not a
certificate. Exact selected norms above provide held-out regression controls.
Test cancellation, nearly dependent columns, stale shape/provenance, subnormal
rounding and both side layouts before use. Inspect the complete Gram spectrum
with a justified bound; positive diagonal norms alone are insufficient.

Only after a positive full Gram and a scientific-value/budget review should
another conditioning-moment pass be considered. This report admits neither.
A better Gram alone is not a contraction bound or accepted equilibrium.
Current functional, gap conditioning,4K, grids/derivatives, matched reference
and rights-cleared public cold start remain open. Scientific goal incomplete.
