# Broader saved-row diagnosis before more material compute

Candidate66 fits its three original training checks but fails five of six
validation rows. The first64-left-only augmentation loop is stopped. This
analysis tests remaining structure across both grids without another kernel
pass. It is not a material inverse, global norm, uncertainty or physical result.

## Verified input coverage and prospective validation

saved_row_input_coverage001.json binds the same state and inventory. It partitions
all134807states by grid, |xi| relative to1/beta and10/beta, and dk above/below the
within-grid/energy upper-middle median (ties belong to low). Every state belongs
to exactly one bin. Original64training rows occupy only the left grid.

| Grid/energy | Original low/high weight | Available88 low/high weight |
|---|---:|---:|
| Left, <=kBT |9/12|11/13|
| Left, kBT..10kBT |6/6|6/6|
| Left, >10kBT |24/7|29/11|
| Right, <=kBT |0/0|4/1|
| Right, kBT..10kBT |0/0|0/0|
| Right, >10kBT |0/0|0/7|

The broader88 still misses three right-grid bins. Energy/weight coverage does
not prove angular, band or k-point coverage. compact_defect_state.compact
preserves the active left sequence then the active right sequence while removing
padding; no spatial mapping is inferred from consecutive indices. Coverage
extraction0.08001833269372582s is separate read-only workflow cost.

both_grid_validation001_registration.json fixes one fresh row per bin, excluding
all88viewed rows. The winner is the smallestSHA256 of seed/state/grid/bin/index;
no residual output enters selection. The fixed seed is
sc-dft-exp-both-grid-validation-2026-11-28-v1. Local left indices, in energy/weight
bin order:46960/13177/10704/26760/30120/13876; local right indices:
66923/45119/42373/38971/51030/20887. Outcomes remain unevaluated. These12rows
must not select directions; all88saved rows are now training history. A future
candidate must report all12complete validation rows, with any row>=1 rejecting
unweighted contraction. No future candidate/material pass is admitted here.

## Traced implementation and qualification boundary

Frozen defect_row_spectrum only accepts64leftrows/rank<=64. A separate native
both_grid_spectrum accepts at most88rows/rank66, sorted unique global indices
and nonempty samples on both grids. It forms E=(A+UC)D using saved kernels and
fixed diagnostic C66, preserving all state/weight/Z/sign conventions. Kernels
are packed as exact opposite-grid vectors with explicit same-grid zeros.

The analysis weights each row by1/sqrt(number of saved rows on its grid). Thus
its Gram matrix measures the sum of the two grid mean squared row errors;
76left samples cannot dominate solely by count. This is a declared training
objective, not quadrature weighting, an operator norm or a physical uncertainty.
Largest at most6resolved directions use the fixed1e-10largest-eigenvalue cutoff.

The new stage rechecks the accepted failed-data diagnosis plus allfour complete
action parents. The oldest action parent is absent from the later inverse's
consumed closure, so its verified closure must be explicitly merged. Inventory
public artifact paths are repository-relative; they are normalized at this
artifact boundary, preserving byte/hash identities. Changing the inventory after
validation registration or conflicting ancestry fails before creating outputs.
Original pinned producers and shared path helpers remain unchanged.

The native analysis recomputes all88rows, weighted Gram/eigenpairs, directions,
basis overlaps and unweighted row/A-only norms. Independent readback compares
every element of all9previously checked complete rows, scalar entries on every
new row, allrow norms/A-only baselines, Gram samples/eigenpairs/trace, all
sensitivity actions and orthogonality. It does not independently recompute every
new row element or every C66entry. Original native_run_accepted staysfalse;
new analysis cannot convert the sleep-failed original run into a pass.

Analysis-only Q66/U66 copies are original Q63/U63 plus accepted trial/action3.
Physical state is unchanged. This view has no W and is not a native-ready
material checkpoint; frozen compact IO still limits rank64. No bound bypass.

## Prospective spectrum001 only

2398pins/90s/quiet120/3GiB. Charge25097.71125933513s/25200 leaves
102.28874066487s; worst90 leaves12.28874066487s. Final successful parent staging
16.17863495927304s is separate workflow cost. Earlier staging failures occurred
before outputs and motivated the ancestry/path regression cases. No new kernels.
Array sizes imply a peak below0.5GiB, not a measured resource result. The88-row
native fixture qualifies shapes; actual material analysis cost remains unmeasured.
Use a temporary job-only caffeinate-i assertion; unchanged pressure/continuous
clock checks still apply. Brave/Docker and other study untouched.

Fixed next decision before this result: consider at most6mapped inputs only if
all6directions are resolved, retained training energy fraction>=0.999, and
subsequent derivative-mapped inputs independently reconstruct and orthogonalize
against Q66. Do not increase the cap or tune cutoffs on this result. Even passing
that gate does not admit a kernel pass or establish global efficacy, especially
in missing coverage bins. No retry/material/inverse/fullnorm/adoption/budget
expansion admitted. Stop on guard/provenance/numeric failure.

Focused6testsPASS2.861s include independent dense B*J rows at small and explicit
88-row/rank66bound, reject rank67/row89/duplicate/same-side/stale controls, data
corruption, owner/console/finalpins, signedzero packing, legacy relative artifact
identity, stale registered inventory and conflicting extra parent closures.
362Python sources compilePASS; moment_refinement exit0. Final full source gate375testsPASS81.280s, including compiled native fixtures;
no configured separate typecheck.

## Terminal result and decision

Analysis001 terminalPASS12.107899541966617s; individual peak323158016B
(308.19MiB), sampled group62930944B. Two-second samples miss short peaks;
these are not a measured simultaneous process-group maximum. All2398inputpins/2415acceptedclosurepins and
independent shared-row/scalar/Gram/eigenpair/action/orthogonality controls PASS.
Source3889b87 public CI46197098438PASS;375testsPASS81.280s.

Top1/3/6 weighted training energy fractions .43666330657393493 /
.6846596002688595 / .8140865911933409. Six-direction gate FAILS .999.
Even13 retain only .9612890480664399; do not tune rank on this outcome.
Shared9complete rows match prior readback exactly; scalar row maxerror
5.21772295508649e-19; sensitivity action maxerror9.80118763926896e-17.
Selected unweighted row maxima left4.55361459025543/right5.121713875012146
also reject candidate66; they are lower bounds, not full-space norms.

Stop proposed six-input augmentation: no mapping/action/inverse run admitted.
The earlier first64-only near-rank3 pattern does not generalize to these88
viewed rows under the registered two-grid weighting. This is a numerical
coverage diagnosis, not proof of physical causation or computational impossibility.
Twelve prospective validation outcomes remain untouched.

Charged25109.819158877097s/25200 leaves90.180841122903s. No retry or
budget expansion. Next useful work is source-level comparison of a matrix-free
residual/response solve versus repeated low-rank enrichment, with a concrete
acceptance and cost argument before any new material compute. Physicalresponse
functional, conditioning and uncertainty gates remain open.
