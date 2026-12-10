# Ordered Z path profile001 — prospective protocol

Purpose: test the phonon cache on the actual ordered Z arithmetic with its
existing Coulomb basis reuse. Previous complete gap-row benchmark gave only
1.04829mean timing ratio; its direct Coulomb calls and one-orientation phonon
path differ from `z_sweep_driver -> prefix_operator:accumulate_Z_block`.
No full-Z speedup, new equilibrium or physical response is presumed.

## Exact path and compact storage

Compile the unchanged SHA-qualified prefix_operator and zsf_workspace against
qualified unmodified native kernel/Gauss sources and existing quadrature setup.
Compact global declarations supply the four previously accepted band7targets
(indices90,100,111,66810), their actual left weights, all67940right partners,
and direct non-TR saved material expansions for cells1/512. Relabel just these
two target-cell storage indices1/2, with exact corresponding interactions.
`ensure_slab` verifies that loaded compact domain; it performs no interaction
reconstruction. This is a saved-material arithmetic profile, not a fresh QE
initialization or a complete geometry/full Z calculation.

The new cached-prefix module changes only its module name and Zweight import.
Every loop, branch, product, left/right addition and Coulomb call remains
verbatim. Its wrapper uses the separately qualified2.75MiB pair cache, including
its extra Kweight evaluation on misses; this overhead remains in the timing.
No kernel formula, summation ordering, table size or thresholds are tuned.

## Six passes and acceptance

Reset Z, Coulomb cache and phonon cache before every pass. Cache allocation and
reset occur outside row timing, matching the existing sweep boundary; complete
build/setup/readback cost stays inside the guard. Passes1–4 are baseline/cache/
cache/baseline, each using native Coulomb basis reuse. Check the entire padded
67940x2 Z array bitwise against pass1, not just four left outputs. The four left
baseline doubles must also replay the accepted selected-field row bytes.

Pass5 disables phonons by setting the active band interval27:27; all four
left target bands remain7. Pass6 disables Coulomb with lsf=0/lz_coulomb=false.
These are timing ablations only; their outputs do not replace the combined Z
and are not added to reconstruct native arithmetic. Times need not sum because
loop/branch/cache overhead differs. No per-partner clocks are added.

Require six positive finite timings, four-combined-pass native bitwise marker,
finite complete baseline array with zero unused left slots, all input/output
pins unchanged and terminal guard PASS. In combined/coulomb passes each visits
271760Coulomb pairs, with no context reset and <=64MiB Coulomb cache storage.
Each cached combined pass has1335648two-orientation phonon calls as hits+misses,
both positive; other passes have zero phonon cache counts. Phonon-only has no
Coulomb calls. A slowdown is valid; no post-result threshold adjustment/retry.
Report every timing, counts, mean baseline/cache ratio and limitations. No
statistical confidence interval from two timed repetitions.

## Admission

One owned job/watcher;120continuous normal-pressure seconds; fresh root;3GiB
group/workspace; forecast<20s/192MiB individual; hard90s. Current accepted
charge25372.79639929332s/26100, remaining727.2036007066818s. No budget expansion.
Include actual guarded build/setup/readback and failures. Avoid changing Brave,
Docker or other studies. Fresh source build and full local/CI gates precede run.
Use the result to decide whether a whole-geometry pilot warrants admission;
never extrapolate four selected near-Fermi band7rows directly to the full sweep.
