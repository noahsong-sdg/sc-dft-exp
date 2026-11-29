# Four-column saved projection: controlled result

Source ba442e9091593a14ec7ff49349693047ae4b9c66 passed
[CI46292064357](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46292064357).
Prospective admission8353670 preceded launch; watcher b37ef6d recorded ownership.
Public manifest/result: temperature_blocked_projection001_manifest.json and
 temperature_blocked_projection001_result.json. Accepted closure:3467 pins.

The reference NN contraction rereads the rank-major test factor for each output
column. Four-column updates reuse each loaded factor across four outputs while
preserving ascending reductions and binary64 precision. Scalar remainders cover
all three possible tails. This is a small local change with no factor copy,
vendor-library change, extra threads, new kernels or physics changes.

Eight ordered repeats per variant on the SAME saved first64 LEFT rows measured
reference 3.851883s wall/3.847572s CPU and blocked
1.789674s wall/1.7888849999999996s CPU: **2.1523×**
contraction speedup in this run. Within-variant repeats were bitwise identical.
All 7818806 output coefficients were compared, including
unvisited zeros; maximum difference 3.2526065174565133e-19. All18
independent original-factor oriented controls passed; maximum error/bound
0.00011399410078484811. Separate terminal readback
replayed source, parent, state, kernel, control, output and library identities.
Executable arm64; static reference BLAS/LAPACK; no Accelerate dependency.

Guard PASS: 26.061188583262265s of90, peak individual RSS347226112B
(331.14MiB), sampled group378519552B (360.98MiB). These RSS
figures overlap and must not be added. Staging20.73082720907405s/35700736B;
post-guard readback27.97978933295235s/244662272B additional.
Local focused5 tests PASS3.001s/full843 PASS253.935s,614 Python compiled,
moment/diff PASS. No separate typecheck configured.

Native35801.910440623615 → **35827.97162920688s** /36500; headroom672.028370793123s.
Historical11357.646588s separate; combined47185.61821720688s. Tests, preparation,
quiet waits, model and publication remain additional. No owned job/watcher live.

The previous 1.58× and this 2.15× ratio are separate reference-first runs, not a
paired comparison between candidates. No confidence interval or whole-workflow
speedup is established. This test does not reduce observed peak memory relative
to the preceding projection test; both were about361MiB group RSS. It avoids
adding another factor copy. Whole-laptop memory-pressure improvement is unmeasured.

Complete H, transformed full-space norm, rounding enclosures, conditioned root,
4K and physical current/response remain open. The next scientific question is
whether a single kernel sweep can collect H, the U-transposed cross projection,
and weighted squared-kernel sums to bound the transformed Frobenius norm. This
requires separate algebra/rounding tests, source qualification, forecast and
prospective admission. No full pass or inverse adoption is authorized here.
The scientific campaign is incomplete.
