# Paired optimization material pilot result 001

The paired workspace/locality candidate preserves every projection entry but
shows no meaningful practical speedup in this single controlled pilot. Stop
this optimization round; do not spend the remaining budget on another variant
or infer a full-study speedup from static allocation counts.

The real costs addressed were two automatic scratch allocations per hot kernel
call and repeated scans of the RIGHT point array across LEFT columns. Private
context-owned scratch and row reuse remove those operations while retaining
scalar accumulation order. The exact same state, 64 LEFT rows, rank58, counts
66867/67940, startup, kernels, reference libraries and inputs were used. The
point of this paired trial was to test whether those local changes matter at
material scale before making them the research path. A broader rewrite or
full sweep would have cost more without resolving this question first.

| Measurement | Accepted baseline | Paired candidate | Change |
| --- | ---: | ---: | ---: |
| Whole guard seconds | 30.8854442 | 32.8978139 | +6.516% |
| Kernel CPU seconds | 0.454156 | 0.430281 | -5.257% |
| Direct plus summary CPU seconds | 0.20363 | 0.207455 | +1.878% |
| Peak process bytes | 1.03579648e+09 | 1.03558349e+09 | -0.021% |

These are one old/new observation, not repeated statistics. Whole guard includes
startup and differs from reported phase CPU. Their difference is not an
independent startup measurement. Phase savings are small and total runtime is
higher; no established speedup or material RAM reduction is claimed. Persistent
scratch adds16*nmf bytes to cache ownership; unchanged large retained kernel and
point arrays dominate the measured peak. Neither this pilot nor its baseline
shows all laptop memory pressure, which also depends on unrelated processes.

Both post-guard processes independently replayed the qualified checker.
All7818806 G entries match the accepted baseline bitwise, including uncomputed
zero entries; both retained kernels and all134807 weights match the accepted
complete parent. Complete ordered amax/column-square/raw-D summaries, finite
and zero coverage, 384 thin RIGHT overlaps,18 independent fsum projections,
checkpoint IDs/fingerprint/beta and both progress records passed. All134807
thermal interval comparisons replayed:3448 native points outside reference
intervals are covered by explicit error upper bounds, maxabsolute
6.938893903907228e-18; kernel construction error is not enclosed. The helper's
provenance_and_guard_checked=false is intentional: provenance and guard are
checked by the owner separately, not by that numerical helper.

Source0b8d9a2ae03288db48b31f6ae899387a8cabc250/CI46461440391SUCCESS remains
unchanged:1130 tests/10 platform skips/all9 owner tests ran,755 local Python
compile checks and moment checks passed. Four prospective recipe blocks compile
and identical inherited/conflicting identity regression pass. The first staging
recipe incorrectly rejected evidence already pinned by accepted parents. It
stopped before native launch;24.64s/44498944B/zero swaps extra. The corrected
recipe uses the qualified identity merge and a fresh root002;26.21s/44793856B/
zero swaps. Partial root001 is preserved with no watcher/native outputs.

Public admission and915480-byte manifest/3967 pins at
b33fc7517d547c1315ab9d617e66a0ac2b778006 were downloaded byte for byte before
launch. Session44546 terminal0; scoped launcher/guard/caffeinate exited and are
absent. Guard32.89781391667202s PASS; whole launcher160.623687416s includes quiet
wait. Receipt and full350th charge were published at
8cad10f01bda347440d4c1eae935900f24ab97c8 and downloaded byte for byte before
numerical readback. Accounting0.16s/31342592B extra. Readback28.05s/210747392B;
separate persisted recheck29.75s/210862080B; zero swaps, additional unguarded work.
Persisted acceptance checks3983 bindings. Raw readback remains terminal false;
public accepted result records successful guard and independent persisted check.

Ledger350 receipts: new41706.7020919146/42000s; remaining293.2979080853984s.
Historical11357.646588291973s; cumulative53064.348680206574s. No full run, retry,
cap increase or more candidate builds are admitted. Full scaling from this
64-row prefix is not an admission. The complete old run (991.45s) is a better
whole-workload anchor than the small local phase improvement.

Scientific scope remains partial:64 LEFT input columns complete; RIGHT input
columns only have64 LEFT-output-row contributions. There is no full operator
norm, conditioned equilibrium radius or response error transport. Physical
current/functional qualification, missing4K solution, temperature/grid studies,
1% stiffness/penetration-depth accuracy and public cold start remain open.
The next work should use saved evidence to decide which conditioning/physical
acceptance gap can be resolved within resources; this result does not justify
another optimization round or automatic expansion of compute. Goal incomplete.
