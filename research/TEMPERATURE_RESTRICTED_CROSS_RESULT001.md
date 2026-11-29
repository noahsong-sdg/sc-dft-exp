# Complete RIGHT-output / first64 LEFT-input point result

[Source19cee47](https://github.com/noahsong-sdg/sc-dft-exp/commit/19cee47daaa5920cb747dee38b886043aacbcc85)
passed [CI46309812390](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46309812390):
866tests128.286s+moment. Local866PASS138.226s; focused6PASS0.002s;
627Pythoncompiled/moment/diffPASS. No separate typecheck configured.
Persisted evidence: temperature_restricted_cross_screen001_result.json,
3496 checked identities, exact source and accepted parent manifest/result hashes.

For ALL67940 RIGHT output states and FIRST64 LEFT input columns, the
stored-small-system corrected-cross Frobenius POINT value is
**0.10630622026197152**, squared0.011301012466386803. Signed terms:

| Term | Value |
| --- | ---: |
| Original weighted kernel squares | 0.019175122137168037 |
| Cross term | -0.02714372548520924 |
| Low-rank quadratic term | 0.019269615814428008 |

The point calculation retains (I-WM)C as well as W(H+C). Stored small-inverse
residual max1.5543122344752192e-15. It uses the matched unit-scaled U spectrum
to reconstruct Gram, with nine entries independently summed from original U.
Maximum Gram error/control-bound0.00015098907430830506.

Three independently reconstructed COMPLETE original-factor output columns pass:

| LEFT input column | Direct squared column norm | Error/control-bound |
| --- | ---: | ---: |
| 1 | 7.156165578423123e-05 | 6.70299770207499e-05 |
| 32 | 1.1744417802684294e-09 | 3.3159507901323184e-05 |
| 64 | 0.0011937952049632292 | 9.799290664736864e-05 |

These columns vary greatly. They are not a random or representative sampling
of all66867 LEFT inputs. Do not extrapolate or scale the64-column result to
unvisited columns. Opposite-orientation H/G remain partial.

## What this changes

The proposed early screen does NOT exclude the full-Frobenius<1 route. It also
supplies no full-space norm bound, conditioned root, inverse adoption or
physical prediction. Below1 on these columns is inconclusive. The screen
checks the implementation/coverage and shows a nonzero transformed error that
survives block correction; it does not show that missing columns are small.

This is ordinary binary64 point algebra, not outward certification. Stored M
formation, U SVD/Gram errors, unsampled Gram entries, H/G/raw formation,
previous C errors and physical kernel uncertainty are not enclosed. Same-side
residual blocks are not included. Direct columns independently check the
reconstructed POINT correction, not the omitted error sources. The endpoint
oracle has not been used to relabel point values as certified intervals.

Read-only postprocessing took17.111676999833435s, peak179191808B
(170.890625MiB). That is additional whole-study processing cost. Zero new native
kernel calls and no new executable/native guard; native remains
35859.99018979058s/cap36500, headroom640.00981020942s. Historical11357.646588s
separate. Different workload from the537.5MiB combined benchmark: this is not
a demonstrated memory optimization of that workload. Brave/unrelated jobs
untouched. No owned material job/watcher live.

The saved-data screen cannot create a full-pass timing margin. Before another
material action, reassess the whole completion path and governing resource
policy, including kernel cost, full enclosures and independent response/current,
4K, reference/grids/1% and public-cold-start requirements. This result admits no
new material pass or cap increase. Scientific goal remains incomplete.
