# Nonlinear residual weight enclosure001

The saved corrected-residual proxy traces through temperature_inverse_run and
temperature_block_resolvent to a full native residual, whose actual inputs include
nonlinear-weights.bin. temperature_residual_candidate.nonlinear_weights computes
chi=dk/2*(gap/hypot(xi,gap))*tanh(beta*hypot(xi,gap)/2); temperature_residual_apply
then applies BOTH independent kernel planes via DGEMV, saves unnormalized sums,
and temperature_inverse_inputs divides by1+Z and subtracts gap. The saved weights
are available; kernel regeneration is not necessary just to check their error.

The old independent readback compares native chi to a second libm expression
with a tolerance. That check detects gross discrepancies but does not enclose
mathematical occupation error. In plain terms, two close calculations still do
not tell us a guaranteed error bar for the residual. Do not promote that tolerance
or the stored corrected-vector norm to an accepted eta.

New nonlinear_weight_enclosure.py encloses the EXACT stated chi for exact stored
binary64 xi/gap/dk/beta. It reuses the qualified positive square-root interval and
monotone thermal tanh bounds, transports all products/quotients as exact Fractions,
and rounds endpoints outward. Gap sign is retained; gap or quadrature zero yields
exact zero. The exact invariant |chi|<=dk/2 bounds the positive high endpoint
before sign restoration; binary64 endpoint rounding may exceed this rational
boundary by one representable step. Invalid finite/domain inputs reject.

This is the smallest missing input primitive for the saved residual route; no
new normalization, approximation, kernel assumption, solver or fallback is added.
The existing derivative/thermal helpers and all historical source paths remain
unchanged. Four focused tests PASS.003s: exact zero limits; independent110digit
Decimal direct formula/small-argument series at8scales; odd symmetry; extreme
finite and subnormal output; invalid finite/domain cases. This is input-error
arithmetic only, not native agreement, a residual or B error bound.

Next full local/compile/moment and exact-source public CI gates. Then bind the
accepted2K residual parent, candidate/geometry/state, full nonlinear-weight file,
original kernel/normalization context and current factor context; evaluate ALL
active weight intervals and independently check them. Original DGEMV/checkpoint,
normalization/subtraction and B-evaluation errors remain required. A result may
show saved-reuse bounds are too loose; that is not an actual residual failure.
Do not regenerate kernels or increase the cap merely to obtain these weights.
No material study/build/guard/cap increase admitted;351ledger unchanged,
new41706.9638246228/42000s,remaining293.0361753772013s. Goal incomplete.

Source gate PASS: local1154tests248.278s (whole248.60s),188973056B peak
(~180.22MiB),zero swaps;762projectPython compilePASS,moment exit0. Native
fixtures compile/run in suite; no separate application build/typecheck configured.
Exact63e43bd publicCI46484727509 PASS1154tests203.788s/10platform skips;all4new
enclosure tests ran,momentPASS. Sourcequalification only; no actual eta accepted.
