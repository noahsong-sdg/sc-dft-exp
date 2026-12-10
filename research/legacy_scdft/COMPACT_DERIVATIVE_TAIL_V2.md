# Stable derivative checks for both streamed native passes

The matched 2 K inverse uses the normalized occupation derivative from the
frozen nonlinear solver. The historical compact P and defect drivers each
recomputed its thermal term as `1-tanh(beta*E/2)^2`. For sufficiently large
beta*E, tanh rounds to one and subtracting its square loses the positive
thermal tail. In simple terms, subtracting two nearly equal numbers erased
the small quantity the compatibility check was supposed to verify.

This is now reproduced in the actual native drivers on a controlled fixture,
not just inferred from Python. At beta=78943.75620101669, xi=0 and gap=40/beta,
the frozen nonlinear solver exports a positive derivative below1e-15. The old
P driver exits with `Different compact native derivative` before writing P.
Using a complete P checkpoint from the stable first pass, the old defect
driver rejects the same state before writing C. The fixture is synthetic;
this does not claim an old native material run failed at the17 states found
by the earlier Python comparison.

The versioned `compact_p_native_pass_v2.f90` and
`compact_defect_native_pass_v2.f90` call the existing
`reduced_nonlinear_core.occupation_ratio` for the normalized derivative. That
routine uses the exponential tail, so it avoids the cancellation. The stored-D
comparison remains `1e-30 + 1e-12*scale`; zero-energy handling, native state
checks, padding, checkpoint identity/coverage, tile orientation and output
formats are preserved. The versioned makefiles add the shared module to the
compile dependencies and link objects. Historical sources/makefiles and all
pinned runtime artifacts remain untouched.

Calling the existing producer is the smallest coherent fix: it removes the
divergent derivative formula from both new consumers. A tolerance increase
would accept the incorrect zero tail; a third copied formula would retain
the risk of future convention drift. No fallback or new approximation is
introduced. Matrix and kernel work remain unchanged.

Native regression controls show that both new drivers accept the tail and
still reject a stored D changed to zero. Ordinary-fixture P, C, defect-row and
sampled kernel binaries are bitwise equal between old and new paths. Actual
make dry-runs verify the new module compiles before each driver and is linked
exactly once. Existing dense nonsymmetric/checkpoint tests still exercise the
frozen historical paths; their continued success is not a material v2 run.

The old build owners are frozen and still select their old sources. A new
source-qualified build/owner must explicitly select these v2 makefiles before
a matched 2 K material pilot. No pilot, full P sweep, full-space norm/radius
bound or physical response is admitted by this source change. Native ledger
remains34958.936757374875 s, cap35300, remaining341.063242625125 s. Tests and
fixture builds are additional campaign cost. Scientific goal remains open.

Validation: initial native failure reproduction passed1 test in1.356 s before
the fix. The final four native/make/bitwise/stale regression tests passed in
10.507 s. The final required macOS runner passed all792 tests in107.931 s,
including native builds. All574 Python sources compiled; moment refinement
replay and diff whitespace checks passed. No separate typecheck is configured.
An earlier791-test run passed before the added ordinary-fixture control; the
792-test run is the final gate for this published source.
