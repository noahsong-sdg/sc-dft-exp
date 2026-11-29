# Independent complete-P check using the saved nonlinear field

The complete-P owner accepts ordered coverage, finite values and preserved
predecessor columns; it deliberately leaves full-action qualification false.
A structural checkpoint can still contain a contraction/normalization error.
The frozen compact_p_actions.compare checks P(Dv)=Q^T D(A Dv). The saved2K
nonlinear image instead supplies A phi directly. Forcing it into that API would
require v=phi/D, undefined at zero D and potentially unstable for tiny D.
In simple terms, dividing a known field into artificial intermediate values
would add a numerical problem without adding evidence.

Versioned compact_p_field_action.compare checks P phi=Q^T D(A phi) directly.
It streams P in1024-active-column chunks and Q one rank column at a time,
using Python fsum with the unchanged family of1e-28+1e-10sum(abs(terms)) control
bounds. It stores no full P/Q matrix and performs no kernel evaluation or field
inverse. Zero and tiny D are supported; nontrivial field/image inputs are
required so the whole check cannot be vacuous. The historical API stays frozen.

The matching owner temperature_complete_p_action.py replays the accepted full-P
result with its frozen owner, traces bound pilot/build/inverse/full-residual
parents and independently reloads the full residual/candidate/Z/basis inputs.
It requires the complete input closure to contain these parents, compares all
five compact state columns bitwise with the independently loaded state using
one column at a time, then constructs the normalized occupation field

 phi = [Delta/E tanh(beta E/2)] / [tanh(beta |xi|/2)/|xi|].

The xi=0 denominator is beta/2; the E=0 occupation is zero, using the frozen
candidate readback function. Multiplying phi by the native linear weight
 dk/2*tanh(beta |xi|/2)/|xi|
gives the nonlinear occupation dk/2*Delta/E*tanh(beta E/2) used by the accepted
native residual sweep. Its stored kernel sum is unnormalized: the owner applies
-1/(1+Z) exactly once to obtain A phi. It reads that raw checkpoint directly,
not gap+residual subtraction/addition and not another native action.

Active/padded state ordering is handled by the frozen compact function. Input
and output identities, raw native checkpoint, source identities and derived
field/image hashes are retained and consumed files rechecked after the
contractions. All58rank coordinates are compared on ONE checked input field;
this must not be described as58independent directions. The saved native image
and contractions are independently checked; no held-out or basis-independent
status is claimed for this equilibrium occupation field. Successful
controls qualify this implementation check, not every possible P action or
all individual entries. They do not bound a full defect norm, kernel evaluation
error, contraction radius or physical response.

This is the smallest coherent fix: add a direct saved-field control and matching
parent-bound owner, preserve historical producers/readbacks, and reuse an
already accepted complete native image. It avoids unstable division and a new
expensive native sweep while keeping both independent contractions explicit.

Pure focused tests pass exact nonsymmetric Fraction products with D=0 and
D=1e-25, corrupted P/wrong image/stale shape/vacuous-input rejection, and mocked
owner parent contracts. The owner fixture verifies once-only sign/Z normalization,
matching five-column state, asymmetric active/padded ordering (including nonzero
Z padding), wrong counts, stale accepted result and wrong raw image. Mocked
receipts isolate readback contracts; they are not real full-QE execution.
Four focused tests passed in 0.009s. Final gate:
`python3.13 research/macos_research_checks_v2.py`: 819 tests PASS in 129.558s,
including native fixture builds. All 590 research Python files passed
`py_compile.compile(..., doraise=True)`.
`python3.13 research/moment_refinement.py` and `git diff --check` passed.
No separate typecheck is configured.
No real complete-P field-action result is accepted yet.
