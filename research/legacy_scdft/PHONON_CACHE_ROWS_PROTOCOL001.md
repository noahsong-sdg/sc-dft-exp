# Selected native row cache benchmark001 — prospective protocol

Scientific purpose: determine whether the exact bounded cache can reduce native
row work without changing material outputs. This is a cost-enabling step toward
fresh-temperature calculations, not equilibrium or physical-response acceptance.
Root cause and cache qualification: PHONON_WEIGHT_REUSE_AUDIT001.md and
PHONON_WEIGHT_CACHE001.md. Existing frozen sources stay unchanged.

Use all16 accepted selected-field evaluations, all67940 partner states and both
Coulomb channels. Fresh compile qualified native kernel and Gauss sources,
minimal existing global declarations/initialization, original selected_field_row,
new bounded cache, narrowly generated cached row and new driver. No old objects
or executables. Generation is restricted to the pinned row SHA; only function
calls are replaced, surrounding products/additions unchanged. Reusing saved
expanded inputs is explicit; interaction expansion is not re-benchmarked.

Load frozen partners and eight expansions before timing. Run original/cache/
cache/original (ABBA), each containing16rows. Clear cache before each pass;
reuse inside a pass only. Record system_clock elapsed and hits/misses. Time
includes the row routine's input validation; excludes build/input loading,
which remain included in overall guard wall time. Compile identical flags
-O2 -ffp-contract=off -fcheck=all -ffree-line-length-none.

Acceptance: all192 finite doubles present; each48double pass exactly matches
first baseline bytes; all16rows visited. Each cached pass has2,671,296 total
hits+misses, with both positive; baseline counters zero. Exactly four positive
finite timings. Native completion marker, unchanged closure/manifest and
terminal guard PASS required. Record mean-baseline/mean-cache ratio and each
individual time; two passes do not provide a statistical confidence interval.
No requirement that optimization wins: a slowdown is a valid negative result.
No full-Z or whole-study speedup inferred from selected rows.

Admission: only one owned job/watcher;120continuous normal-pressure seconds,
fresh directory,3GiB group/workspace caps, forecast<30s/192MiBindividual,
hard90s. Prior accepted campaign charge25366.210371793564s; admitted cap26100s.
This fits remaining733.7896282064357s, without budget expansion. Charge actual
guarded time including build/readback/failures. No automatic retry, tolerance or
deadline increase. Leave Brave, Docker and other studies untouched. Cache array
payload2.75MiB; report measured process/group RSS separately, no RAM-saving claim.

After acceptance decide from equality, hit rate and measured timing whether a
full-Z-specific pilot is worth admitting. Do not integrate on metadata alone.
