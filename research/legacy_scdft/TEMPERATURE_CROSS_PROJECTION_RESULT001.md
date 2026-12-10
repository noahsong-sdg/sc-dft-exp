# Rank-major saved-tile projection is1.58× faster under the same reference BLAS

The real saved first64LEFT-row/rank58 benchmark passed all controls:

| Variant | wall for8 ordered repeats | CPU |
|---|---:|---:|
| original n×rank,TT/TN |1.806733s|1.805450s|
| rank×n,NT/NN |1.143184s|1.142661s|

Saved-tile wall speedup1.5804393693403687. EVERY7,818,806 output coefficients
were compared, including unvisited zeros;maximum difference3.2526065174565133e-19.
All18 independently reconstructed oriented C D A coefficients pass with maximum
error/bound0.00011399410078484811. Repeats within each variant are bitwise
identical. They are repeats of one fixed workload, not independent material
experiments. Fixed reference-first ordering and short times limit precision
and extrapolation; no statistical uncertainty or universal speedup is claimed.

The optimization changes storage/multiplication orientation only. The inspected
reference dgemm.f uses scalar dot-product loops for transposed first operands,
versus contiguous rank updates for non-transposed first operands. The observed
gain is consistent with that source structure under pinned -O2/-ffp-contract=off.
It is not evidence of hardware counter measurements or proof of a unique cause.
No vendor BLAS, new threads, singular-value truncation, changed kernel/state or
new physical approximation was introduced. Historical source/results are frozen.

The earlier complete P guard took713.8353831251152s and its cumulative counters
recorded443.021856s kernel/241.801075s contraction CPU, including its accepted
predecessor. Applying ONLY this measured contraction ratio to that old workload
would give roughly625.03s, about1.14× overall. This is an illustrative conditional
cost calculation, NOT an H forecast or newly measured full-pass time. Regenerating
kernels and startup/control work remain. The candidate has not computed complete
H, a full norm, a conditioned equilibrium or a physical response.

## Actual costs and evidence

Sole guard PASS/exit0 in11.192699624691159s/hard90. Individual peak347209728B
(~331.125MiB), sampledgroup378175488B (~360.656MiB). Different process/sampled
measures are not additive. Whole guard charged: native35790.71774099892 ->
35801.910440623615s/cap36500,698.089559376385s remain. Historical11357.646588s
separate;combined47159.55702862362s. Additional final parentpreflight
3.15461662504822s/37814272B (earlier3.7456984161399305s/31801344B),staging
6.136998792178929s/37601280B,persistedterminalrecheck9.76468245871365s/243630080B.
Tests,model,publication and quiet waits additional;no fabricated energy/bill.
No owned native job/watcher remains;normal pressure. Brave/Docker/OrbStack and
unrelated workloads untouched.

Public manifest3432pins,result3445accepted closure pins. Admission28a1da6
preceded launch. Source533f3912f450ecf3d342e814e59e9e25936ec332,
[CI46283075964PASS](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46283075964):
838tests110.523s+momentPASS. Local838tests132.152s,finalfocused4tests0.767s,
610Pythoncompile/moment/diffPASS;no separate typecheck. Independent terminal
parent/context/control/numerical/output replay passed. Mach-O arm64 executable
links pinned static reference archives;no Accelerate dependency.

## Next allocation

This qualifies a saved-tile layout improvement, not a full material path.
Current headroom is too tight to assume a fresh build,pilot,full H and later
norm work fit with a credible margin. Do not spend the entire remainder on a
borderline forecast or silently increase the cap.

One further exact optimization hypothesis is column-blocking the rank-major
products. The inspected reference NN branch loops output columns outside the
entire reduction, rereading the roughly31.5MB RIGHT test factor for each of32
LEFT output columns. A four-column update can reuse that factor before moving
on, without changing each coefficient's reduction order or precision. It needs
separate source/unequal-side/remainder/original-factor controls and one bounded
saved-tile benchmark; no assumed speedup or full H admission. If the gain is
insufficient, record it and revisit scientific allocation rather than repeat
near-identical benchmarks.

For eventual complete H, independent action controls can use the already
measured native phi/Aphi: for each orientation,

    H_st phi_t = C_s D_s (A phi)_s.

This gives116 rank-coordinate controls from ONE field without inherited U=AQ.
It does not bound the worst direction. New native H source must retain separate
protocol/fingerprints/checkpoints, exact normalized kernel conventions and a
qualified forecast/admission. Current/normalization/reference,4K,grids/1% and
public cold start remain open. The original scientific goal is incomplete.
