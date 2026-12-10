# Matched rank58 2 K inverse diagnostic passes

The one admitted saved-action diagnostic completed with a PASS guard receipt:
32.3570946669206 s, exit0, no error, unchanged hard180 s deadline. Peak individual
process RSS was 81920000 B (78.125 MiB); sampled group peak was 79052800 B
(75.391 MiB). Group sampling every2 s is not a bound on unobserved peaks.
Watcher12598/owner15814 and launcher session3308 are terminal. No owned job
remains. This is measured memory for this inverse preparation, not a matched
speedup or memory comparison with the full native kernel calculation.

Exact source03024404ff73b37557d40bd1b830362ad61d10a9 / public CI46266906611
passed. The3158-pin manifest and one-attempt admission were public7ff9998
before launch; f87577e recorded the sole watcher. The accepted public record is
`temperature_inverse001_manifest.json` / `temperature_inverse001_result.json`;
accepted-parent replay binds3172 pins. It uses accepted rank58 candidate007,
preparation007, full validation002 and2K Z, preserving their frozen records.

The input replay inside the guard took5.571738458 s and streamed M construction
18.945838708 s. M is the nonsymmetric `I-Q^T D U`, not a full Jacobian. The
stored correction `B residual` has infinity norm1.6824954557284406e-11 Ry.
Independent model inverse-action error1.5550026163716585e-26 is below its
2.0806210957925743e-21 control bound. Fixed compact W has both MW-I and WM-I
max errors1.1102230246251565e-15. Compact/padded inverse actions differ by
9.693522803355793e-27, below1.682495456728441e-21.

Post-guard verification independently reloaded the accepted full residual and
all matched inputs, checked every output hash, replayed all compact Q/U columns
and five state vectors, checked both stored small-inverse products, replayed
the correction and compact action, and compared nine selected M entries with
a differently associated contraction. Selected M max difference was
1.734723475976807e-18; six centered derivative finite differences had max error
8.826717134979845e-12, below5e-8. These selected checks are not exhaustive
independent recomputation of every matrix entry or an outward rounding bound.
Post-guard work13.4540081252 s /81117184 B peak RSS is additional preparation
cost; staging8.8501009578 s /78823424 B peak is also additional.

Conservatively charging the whole guard updates the campaign native ledger
34926.579662707954 ->34958.936757374875 s, cap35300 unchanged, remaining
341.063242625125 s. No new kernel sweep occurred. Historical11357.646588 s
remain separate; tests, source builds, staging, replay, quiet waits and model/
publication work are not erased from whole-project cost by this ledger.

One future-driver compatibility issue is now concrete: a Python reproduction
of `compact_defect_native_pass.f90`'s subtractive `1-tanh^2` derivative differs
from the stored exponential-tail convention enough to exceed that driver's
1e-12 relative comparison at17 active states. Max absolute difference is
5.828670879282072e-16, max relative1.7542905585121038e-12. This is formula-level
evidence, not execution of that native driver on these inputs. It motivates a
native regression and versioned replacement using the frozen nonlinear
solver's exponential derivative; do not widen the tolerance or edit pinned
historical source. Temperature/native-state/provenance compatibility also
requires qualification before reusing the streamed defect path.

The passing full residual plus this compressed inverse do not bound distance
to a true equilibrium. No full-operator defect norm/radius/evaluation-error
bound, conditioned equilibrium, physical current, stiffness, penetration
depth or1% response result is accepted. Next qualify the matched native state/
derivative path, then assess a bounded full-operator pilot and its information
gain.4K, grids, reference/current interpretation and public cold start remain
open. The scientific objective is not achieved.
