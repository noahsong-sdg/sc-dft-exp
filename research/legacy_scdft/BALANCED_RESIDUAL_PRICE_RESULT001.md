# Balanced residual reduction scalar result001

The proposed balanced tree lowers the conditional B-amplified residual-input
allowance from1.2822372368978358e-6 to1.4139915918645125e-10Ry (about9068x).
The residual allowance before B is7.982257999720593e-16Ry. This is an error-bound
improvement, not measured speed, actual error, eta or a root certificate.

Root cause: the original long sequential reduction bound is amplified by the
conservative B factor norm. In simple terms, too many potentially accumulated
rounding errors prevent certification. A complete balanced tree gives18product/
addition steps per leaf rather than the205952-operation reference ceiling.
The proposed change is restricted to the nonlinear residual RHS; existing probe
arithmetic and stored factor definitions need not change. It is preferred for
qualification before a broader B-norm refinement because this scalar price
already clears the necessary residual-input budget using about9.33MiB extra
carry scratch and potentially no extra full kernel sweep. Runtime and full
process memory remain unmeasured. A tree-preserving final merge is essential.

Prospective recipe31ce8f5 was public-byte-verified before execution. Exact
Fraction calculation with outward binary64 endpoints PASS; independent120digit
Decimal replay of both reported error bounds PASS. Whole scalar run.05s,
21004288B maximum RSS (~20.03MiB),zero swaps, within5s/50MiB forecast.
No production source edited, no required source suite rerun, diff checkPASS.

This only removes one predicted obstacle. Frozen B application rounding,
powered residual transport, intermediate norms, complete immutable kernel
coverage and strict compiled arithmetic still require qualification. Kernel
construction error and physical response remain open. Next implement/qualify
the small tree accumulator with exact controls, then price the complete eta
path before material admission. No full kernel job is authorized by this result.

351material receipts and41706.9638246228/42000s unchanged;293.0361753772013s
remaining. This was additional saved-scalar overhead. No native build, kernel
call, cap increase, app/system setting change, or background job. Brave,
Docker, OrbStack and unrelated processes were untouched.
