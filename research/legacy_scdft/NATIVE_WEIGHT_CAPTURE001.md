# Capture the normalization actually used by native contractions

## Root cause and execution path

The accepted v1 native cross driver computes weights internally from libm tanh
and discards them after the process. Its H/G/raw/maxima checkpoints therefore
cannot establish each native weight's distance from the independent mathematical
weight interval. Reconstructing weights with Python tanh need not reproduce the
native expression, compiler or library. In simple terms, we had a reference
answer but had not saved what the actual calculation used.

cross_projection_native_pass_v2.f90 is a versioned copy of the accepted driver.
After native state/C/weight checks and BEFORE kernel work, it writes the actual
weights array once to fresh cross-weights.bin. No arithmetic or contraction
ordering changes. Added output is8*nbytes (~1.03MiB for134807states); no second
weight array or kernel sweep. The new control/checkpoint protocol is explicitly
v2. v1 control files reject; existing weight outputs reject without replacement.
Historical v1 source, makefile, binaries, receipts and readers remain unchanged.
The v2 makefile changes only the selected driver source. Existing v1 owners
must not be pointed at this version; a new source/build/material owner is needed.

This is chosen over libm assumptions or full-tile recomputation because it
observes the exact consumed values at negligible storage cost. It preserves
point behavior while making its error measurable. A successful synthetic fixture
is not a real source-stack build or a material-weight comparison.

## Independent readback and invariants

native_weight_readback.check consumes exact emitted native weights and already
justified low/high intervals in the SAME state order. For each entry it returns
an upward bound max(|native-low|,|native-high|). This bounds distance to every
true value in the supplied interval, including native points outside it.
Outside-reference counts are reported; such points are not silently rejected
or called exact, since their discrepancy is the quantity being bounded.
Nonfinite/wrong-size payloads, reversed/negative intervals or negative weights
reject. If any reference lower endpoint is zero, no global relative-error
claim is made; valid absolute bounds remain. No global uncertainty is guessed.

The reader deliberately supplies no provenance or terminal acceptance. A future
owner must bind the exact2K state/counts/beta/order, independent interval output
hash and evaluator/source CI, current v2 executable/controls, fresh output,
terminal receipt and unchanged inputs. It must compare every weight and retain
the native per-entry errors for A/CD/H/G/raw error propagation. A uses INPUT w_j
and OUTPUT Z_i; same-state scalar normalizers are insufficient for cross blocks.
Kernel, D, C/M and physical-input errors remain separate. This code is not a
material norm certificate, inverse adoption or physical-response calculation.

## Controls

Seven compiled v2 tests PASS20.928s, including inherited full/partial/tail,
wrong-rounding/native-state/short-C controls. A paired old/new synthetic run
compares ALL H/G/maxima/kernel bytes and the four raw/maxima summary values
bitwise; emitted weights also match an independent scalar reconstruction.
CPU timings are intentionally excluded from bit comparisons. v1 control and
stale weight payload reject before checkpoint; stale bytes are preserved.
Versioned make text differs solely in driver selection; the inherited make-plan
checks compile/source dependencies and reference-library flags.

Three independent readback tests PASS0.003s: exact-rational endpoint/interior
errors including outside-reference values; zero lower endpoints; stale shapes,
nonfinite data, reversed/negative intervals and invalid count. No real material
or source-stack build run. No study admission or cap change.

Previous thermal evaluator source08d0b0c CI46321017772 nowPASS; final exact
public CI details and new v2 source qualification are recorded in campaign state.
Actual reliable2/4/8.05K response,<=1% uncertainty, full conditioning, current
functional/reference, convergence and public cold start remain incomplete.

## Native v2 weight capture/readback qualified locally

Traced gap: v1 computes and discards actual weights, so mathematical intervals
cannot measure native errors from reconstructed Python tanh. Versioned native
driver/make emit actual weights once before kernels, fresh-only/v2protocol,
~1.03MiB output/no new array or sweep. Historical sources/artifacts untouched.
Paired compiled baseline/v2 all H/G/maxima/kernel/raw bits equal;7native tests
PASS20.928s incl stale weights/v1 protocol/rounding/state/tails. Readback3PASS
0.003s bounds every native-to-interval discrepancy including outside points;
invalid payloads reject, zero lower prevents global relative claim.
Final python3.13 research/macos_research_checks_v2.py PASS923tests178.603s incl
native builds;655Pythonfiles compiled(doraise=True),moment_refinement.py and
git diff --check PASS. No separate typecheck configured. SourceCI pending.
See research/NATIVE_WEIGHT_CAPTURE001.md. No actual v2 material build/run or
native-error adoption. Next versioned build and material owners must bind actual
weights/source/state/order/beta/interval hashes/receipt and compare every entry
before A formation propagation. No old v1 owner reuse or silent cap increase.
Previous thermal source08d0b0c CI46321017772 PASS913tests123.806s+moment.
Native35917.76106216558s/cap36500 unchanged;tests/preparation additional.
No owned study/watcher, goal incomplete. Brave/Docker/OrbStack untouched.
