# Streamed compressed inverse matrix

The passing full 2 K residual still needs error transport. The legacy native
inverse driver consumes a four-vector full-map record, including a native
Jacobian action. The accepted 2 K nonlinear-action record contains no such
action. Repackaging it as that legacy record would fabricate evidence.

`stream_inverse_matrix.build` instead constructs only
`M = I - Q^T diag(D) U`, with the stored nonsymmetric Q/U orientations intact.
It streams columns from the existing little-endian binary64 basis and retains
O(n + rank^2) storage. It rejects wrong file length, nonfinite columns,
nonfinite derivatives/products/contractions and invalid dimensions. A stale
derivative changes M; the regression test also verifies that applying the
stale M fails the independent model inverse-action check.

This is a reusable algebraic primitive, not an admitted 2 K calculation.
Temperature, derivative convention, padding, candidate identity, operator
identity and input hashes must be enforced by a separate run owner before
using real data. No historical driver or artifact was changed. No new kernel
sweep was launched or charged to the native ledger.

The memory tradeoff is repeated reading: each U column requires a complete Q
scan. At n=135880 and rank=58 this reads about 3.66 GB of Q payload plus 63.05 MB
of U payload (decimal units), and evaluates roughly 457 million scalar
products. These are counts, not measured throughput or a runtime admission.
The old all-column native implementation also retains Q, U and D*U; streaming
avoids those full arrays. Actual whole-run RSS savings remain unmeasured.

Independent controls use exact rational nonsymmetric matrix entries and the
existing inverse-action residual. A 1024-state/rank16 allocation test stays
below half the full basis payload. Ordinary binary64 arithmetic provides no
outward error bound. A compressed inverse is not a full-space conditioning
certificate and does not establish a physical current or response.

Next: source-qualified 2 K derivative/residual extraction, matched M and inverse
action readback, then an independently justified full-operator/error-transport
gate. Keep failed 8.05 K conditioning evidence separate.

Validation: nine focused inverse/matrix/compact-state tests passed in 0.865 s;
the required macOS runner passed all 781 tests in 100.543 s. All 569 Python
sources compiled with `py_compile(..., doraise=True)`; moment refinement replay
and `git diff --check` passed. Native fixture builds run inside that suite.
No separate typecheck is configured. These checks qualify this primitive,
not a real-data conditioning result.
